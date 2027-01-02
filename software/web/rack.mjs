import * as legacy from '../contracts/patch.mjs'
import * as voice from '../contracts/rack-v2.mjs'
import { compileRack } from '../engine/compile-v2.mjs'

// Share ownership even if two independently hydrated islands bundle this file.
const owner = Symbol.for('tzdm.audio.owner')
let sessionId = 0
const maxCommands = 128, releaseReserve = 16
const integer = (value, max) => Number.isInteger(value) && value >= 0 && value <= max
const abort = message => new DOMException(message, 'AbortError')

function notify(listeners, value) {
  for (const listener of listeners) {
    try { listener(value) }
    catch (error) {
      if (globalThis.reportError) reportError(error)
      else console.error(error)
    }
  }
}

function deferred() {
  let resolve, reject
  const promise = new Promise((yes, no) => { resolve = yes; reject = no })
  return { promise, resolve, reject }
}

async function loadEngine(url, signal) {
  const response = await fetch(url, { signal, mode: 'same-origin', redirect: 'error' })
  if (!response.ok) throw new Error('Rack engine HTTP ' + response.status)
  if (response.headers.get('content-type')?.split(';')[0].trim() !== 'application/wasm')
    throw new Error('Expected application/wasm')
  return WebAssembly.compile(await response.arrayBuffer())
}

function physicalState(v3, previous, text) {
  const { mode, rack } = v3.openPatch(text)
  if (mode !== 'physical') throw new Error('Legacy fan-out requires separate playback or explicit conversion')
  const undo = previous ? [...previous.undo.slice(1 - v3.limits.undo), previous.active] : []
  return { active: rack, undo: Object.freeze(undo) }
}

// Call on mount in the browser, once per consumer. No audio or asset requests
// until start() runs synchronously in the user's click/key handler.
export function mountRack(initial, { base = '/playground-audio/', sampleRate, notes = false, physical = false, history = true } = {}) {
  // Opt in explicitly. The original island still refuses v2 files.
  notes ||= !!physical
  const { importState, saveRack } = physical ? { importState: physicalState.bind(null, physical), saveRack: physical.saveRack }
    : notes ? voice : legacy
  const compile = physical ? physical.compile : compileRack
  // ABI 3 is a separate engine file with its own plan functions.
  const { abi = 2, engine = 'engine.wasm', descriptorFor = voice.descriptorFor } = physical || {}
  // The editor supplies its own bounded undo/redo. The island keeps the original API.
  const prepare = (previous, candidate) =>
    importState(history ? previous : null, typeof candidate === 'string' ? candidate : saveRack(candidate))
  const replacements = new WeakSet()
  const directory = new URL(base, location.href)
  if (directory.origin !== location.origin || !directory.pathname.endsWith('/'))
    throw new Error('Expected a same-origin audio directory')
  const states = new Set(), scopes = new Set(), probes = new Set()
  let recoverMuted = false
  let session = null, disposed = false
  let state = Object.freeze({
    ...prepare(null, initial), phase: 'stopped', sampleRate: null, requestedRate: sampleRate ?? null,
    generation: 0, appliedFrame: null, pending: false, muted: false, error: null,
  })

  if (physical) compile(state.active, 1)

  function publish(change) {
    state = Object.freeze({ ...state, ...change })
    notify(states, state)
  }

  function finish(s, error = null) {
    if (s !== session || !s) return
    session = null
    if (window[owner] === stop) delete window[owner]
    const reason = error ?? abort('Rack stopped')
    clearTimeout(s.timeout)
    s.abort.abort()
    s.pending?.reject(reason)
    s.gesture?.abandon(reason)
    if (error && physical) recoverMuted = true
    for (const command of s.commands.values()) {
      clearTimeout(command.timeout)
      command.reject(reason)
    }
    s.commands.clear()
    const { context, node } = s
    if (node) {
      node.onprocessorerror = node.port.onmessage = node.port.onmessageerror = null
      node.disconnect()
      try { node.port.postMessage({ type: 'close' }) } catch { /* already gone */ }
      node.port.close()
    }
    if (context) {
      context.onstatechange = null
      if (context.state !== 'closed') context.close().catch(() => {})
    }
    publish({ phase: error ? 'error' : 'stopped', generation: 0, pending: false, sampleRate: null,
      muted: false, appliedFrame: null,
      error: error?.message ?? null })
  }

  function stop() { finish(session) }

  function deadline(s) {
    clearTimeout(s.timeout)
    s.timeout = setTimeout(() => finish(s, new Error('Rack acknowledgement timed out')), 15000)
  }

  function post(s, message) {
    try { s.node.port.postMessage(message) }
    catch (error) { finish(s, error) }
  }

  function receive(s, data) {
    if (session !== s) return
    if (!data) return finish(s, new Error('Unreadable rack response'))
    if (physical && data.type === 'probes') {
      // Return credit even for a late packet from a previous selection.
      if (data.session !== s.id || !Number.isSafeInteger(data.serial) || data.serial <= s.serial) return
      s.serial = data.serial
      post(s, { type: 'probeCredit', serial: data.serial })
      if (!s.selection || data.generation !== state.generation || data.selection !== s.selection.id) return
      const readings = s.selection.ids.map((id, i) => {
        const { min, max, last, flags } = data.readings[i]
        return { id, min, max, last, connected: !!(flags & 1),
          normal: flags & 2 ? 'zero' : flags & 4 ? 'a-in' : null,
          high: flags & 8 ? !!(flags & 16) : null }
      })
      notify(probes, { ...data, readings })
      return
    }
    if (data.type === 'scope') {
      notify(scopes, data)
      if (session === s) post(s, { type: 'credit' })
      return
    }
    if (data.id !== undefined) {
      const command = s.commands.get(data.id)
      if (!command || command.type !== data.type ||
          (data.generation !== command.generation && data.generation !== command.nextGeneration)) return
      if (!Number.isSafeInteger(data.frame) || data.frame < 0 || !integer(data.code, 5))
        return finish(s, new Error('Invalid rack response'))
      clearTimeout(command.timeout)
      s.commands.delete(data.id)
      if (data.type === 'selectProbes' && !data.code) s.selection = { id: data.id, ids: command.ids }
      if (data.type === 'panic' || data.type === 'resume') {
        s[data.type] = null
        if (!data.code && data.id > s.transport) {
          s.transport = data.id
          publish({ muted: data.type === 'panic' })
        }
      }
      if (data.code) {
        const error = new Error(data.type + ' refused (' + data.code + ')')
        command.reject(error)
        if (data.type === 'noteOff' || data.type === 'panic') finish(s, error)
      } else {
        const receipt = { generation: data.generation, frame: data.frame }
        if (physical) Object.assign(receipt, { session: s.id, sequence: data.id })
        command.resolve(receipt)
      }
      return
    }
    if (data.type === 'fatal') return finish(s, new Error(data.reason))
    const edit = s.pending
    if (!edit || data.generation !== edit.generation) return
    if (data.type !== 'applied' && data.type !== 'rejected') return
    if (s.context.state !== 'running' || document.hidden) return stop()
    clearTimeout(s.timeout)
    if (data.type === 'rejected') {
      const error = data.cancelled ? abort('Edit cancelled by panic') : new Error('Graph refused (' + data.code + ')')
      if (!state.generation) return finish(s, error)
      s.pending = null
      edit.reject(error)
      publish({ pending: false, error: data.cancelled ? null : error.message })
      return
    }
    if ((physical && data.physical !== true) || data.abi !== (physical ? abi : edit.history.active.version) ||
        !Number.isSafeInteger(data.frame) ||
        (state.generation ? data.frame <= state.appliedFrame : data.frame !== 0))
      return finish(s, new Error('Invalid graph acknowledgement'))
    s.pending = null
    s.selection = null
    const muted = state.muted || (!state.generation && recoverMuted)
    recoverMuted = false
    publish({ ...edit.history, muted, generation: edit.generation, appliedFrame: data.frame, pending: false, phase: 'running',
      sampleRate: s.context.sampleRate, error: null })
    edit.resolve(edit.history.active)
  }

  async function boot(s) {
    const context = s.context = new AudioContext({ sampleRate })
    context.onstatechange = () => {
      if (s !== session || context.state === 'running') return
      if (s.resumed || context.state !== 'suspended') finish(s, new Error('Audio ' + context.state))
    }
    if (!context.audioWorklet) throw new Error('AudioWorklet unavailable')
    // Resume inside the activation. Loading can take arbitrarily longer.
    const resumed = context.resume().then(() => { s.resumed = true })
    const worklet = async () => context.audioWorklet.addModule(new URL('worklet.js', directory))
    const [, , module] = await Promise.all([
      resumed, worklet(),
      loadEngine(new URL(engine, directory), s.abort.signal),
    ])
    if (session !== s) return
    if (document.hidden || context.state !== 'running') throw new Error('Audio unavailable')
    const node = s.node = new AudioWorkletNode(context, 'tzdm-rack', {
      numberOfInputs: 0, numberOfOutputs: 1, outputChannelCount: [1],
      processorOptions: { module, physical: !!physical, wide: abi === 3, session: s.id, muted: recoverMuted },
    })
    node.onprocessorerror = () => finish(s, new Error('Rack processor failed'))
    node.port.onmessageerror = () => finish(s, new Error('Unreadable rack response'))
    node.port.onmessage = event => receive(s, event.data)
    node.connect(context.destination)
    post(s, { type: 'edit', generation: 1, plan: compile(state.active, 1) })
  }

  async function start() {
    if (disposed || document.hidden || navigator.userActivation?.isActive !== true)
      throw new Error('Start from a user gesture on a visible page')
    if (session) return session.pending?.promise ?? state.active
    const pending = { ...deferred(), generation: 1, history: { active: state.active, undo: state.undo } }
    const s = session = { id: ++sessionId, serial: 0, pending, abort: new AbortController(), commands: new Map(), sequence: 0, latest: 1, transport: 0 }
    const old = window[owner]
    window[owner] = stop
    old?.()
    if (session === s) {
      deadline(s)
      publish({ phase: 'starting', error: null, pending: true })
      if (session === s) boot(s).catch(error => finish(s, error))
    }
    return pending.promise
  }

  async function replace(candidate, expected, undo, reset = false, gesture = null) {
    if ((session?.gesture ?? null) !== gesture || disposed || state.pending || expected !== state.active) throw new Error('Rack busy or changed')
    if (undo && !state.undo.length) throw new Error('No edit to undo')
    let history = undo
      ? { active: state.undo.at(-1), undo: Object.freeze(state.undo.slice(0, -1)) }
      : prepare(state, candidate)
    // File imports and lesson/reset boundaries invalidate even matching IDs.
    // Undo across a boundary must not move a new held key back into the old lesson.
    if (notes && (undo ? replacements.has(state.active) : typeof candidate === 'string')) reset = true
    const equal = !undo && saveRack(history.active) === saveRack(state.active)
    if (equal) {
      if (!reset || !session) return state.active
      history = { active: state.active, undo: state.undo }
    } else if (reset && !undo) replacements.add(history.active)
    const generation = (session?.latest ?? 0) + 1
    const plan = compile(history.active, generation)
    if (!session) {
      publish({ ...history, error: null, phase: 'stopped' })
      return history.active
    }
    const s = session
    const pending = s.pending = { ...deferred(), generation, history }
    s.latest = generation // never reuse a rejected or panic-cancelled generation
    deadline(s)
    // Post before notifying subscribers. Even a synchronous key-up or panic
    // from a subscriber will follow this edit on the same ordered port.
    post(s, { type: 'edit', plan, generation, reset })
    if (session === s) publish({ pending: true, error: null })
    return pending.promise
  }

  // The response timestamps the target frame relative to this session's first
  // rendered graph. Nothing here is part of the patch, storage or undo list.
  async function send(type, fields = {}, ids) {
    const s = session
    const release = type === 'noteOff'
    const transport = type === 'panic' || type === 'resume'
    if (notes && type === 'panic' && state.phase === 'starting') return stop()
    if (!s || state.phase !== 'running' || (type !== 'control' && !notes))
      throw new Error('Rack command unavailable')
    if (transport && s[type]) return s[type]
    if (type === 'panic') s.gesture?.abandon(abort('Audition cancelled by panic'))
    if (!release && type !== 'panic' && (s.pending || s.panic || (state.muted && type !== 'resume')))
      throw new Error('Rack busy or muted')
    if (!transport && s.commands.size >= maxCommands + (release ? releaseReserve : 0)) {
      const error = new Error('Command queue unavailable')
      if (release) finish(s, error)
      throw error
    }
    const id = ++s.sequence
    const generation = state.generation
    // If the new image was refused, the old generation still needs its release.
    // If it was staged or already rendered, release the staged generation instead.
    const nextGeneration = s.pending?.generation ?? generation
    const command = { ...deferred(), type, generation, nextGeneration, ids }
    if (transport) s[type] = command.promise
    // Later traffic must never extend a lost release's deadline.
    command.timeout = setTimeout(() => finish(s, new Error(type + ' acknowledgement timed out')),
      release || type === 'panic' || type === 'preview' || type === 'cancelPreview' ? 1000 : 15000)
    s.commands.set(id, command)
    post(s, { type, id, generation, nextGeneration, ...fields })
    return command.promise
  }

  function target(instance, key) {
    const modules = state.active.sound.modules
    const node = modules.findIndex(m => m.id === instance)
    const m = modules[node]
    const descriptor = m && descriptorFor(m.model, m.revision)
    const slot = descriptor && typeof key === 'string' ? descriptor.slots.params.indexOf(key) : -1
    if (slot < 0) throw new RangeError('Invalid control or offset')
    const { min, max, type } = descriptor.model.params[key]
    function check(value) {
      if (!Number.isFinite(value) || value < min || value > max || (type === 'choice' && !Number.isInteger(value))) throw new RangeError('Invalid control value')
    }
    return { node, slot, check }
  }

  async function schedule(instance, key, value, offset = 0) {
    const { node, slot, check } = target(instance, key)
    if (!integer(offset, 0xffffffff)) throw new RangeError('Invalid control or offset')
    check(value)
    return send('control', { node, slot, value, offset })
  }

  async function selectProbes(ids, expected = state.active) {
    if (!physical || expected !== state.active) throw new Error('Rack changed or unavailable')
    if (!Array.isArray(ids) || ids.length > 8 || new Set(ids).size !== ids.length)
      throw new RangeError('Expected up to eight distinct probes')
    const names = [...ids]
    const addresses = Uint32Array.from(names, id => physical.probeAddress(expected.sound.modules, id))
    return send('selectProbes', { addresses }, names)
  }

  // One live gesture, one command on the port and one replaceable value.
  // Coalesced callers share the receipt for the latest submitted value.
  function beginAudition(instance, key, expected = state.active) {
    const s = session
    if (!physical || !s || s.gesture || state.pending || state.muted || s.panic ||
        state.phase !== 'running' || expected !== state.active) throw new Error('Audition unavailable')
    const { node, slot, check } = target(instance, key)
    let flight, queued, heard = false, ending = false
    const gesture = s.gesture = {
      abandon(reason) {
        ending = true
        queued?.reject(reason)
        queued = null
        if (s.gesture === gesture) s.gesture = null
      },
    }
    function dispatch(item) {
      flight = item
      send('preview', { node, slot, value: item.value }).then(receipt => {
        heard = true
        item.resolve({ ...receipt, value: item.value })
      }, item.reject).then(() => {
        flight = null
        if (queued) {
          const latest = queued
          queued = null
          dispatch(latest)
        }
      })
    }
    function preview(value) {
      if (ending) return Promise.reject(abort('Audition ended'))
      try { check(value) } catch (error) { return Promise.reject(error) }
      if (flight) {
        queued ??= deferred()
        queued.value = value
        return queued.promise
      }
      const item = { ...deferred(), value }
      dispatch(item)
      return item.promise
    }
    async function restore() {
      if (s.gesture !== gesture || !heard) return
      try { return await send('cancelPreview') }
      catch (error) {
        if (s.gesture === gesture) finish(s, error)
        throw error
      }
    }
    async function end(commit, value) {
      if (ending) throw abort('Audition ended')
      ending = true
      queued?.resolve({ superseded: true })
      queued = null
      try {
        if (flight) await flight.promise.catch(() => {})
        if (s.gesture !== gesture) throw abort('Audition ended')
        if (!commit) return await restore()
        try {
          check(value)
          if (value === expected.sound.modules[node].params[key]) {
            await restore()
            return expected
          }
          const draft = structuredClone(expected)
          draft.sound.modules[node].params[key] = value
          return await replace(draft, expected, false, false, gesture)
        } catch (error) {
          await restore()
          throw error
        }
      } finally {
        if (s.gesture === gesture) s.gesture = null
      }
    }
    return { preview, commit: value => end(true, value), cancel: () => end(false) }
  }

  // Owner 0..15 identifies an independent input (keyboard, each pointer, ...).
  // Velocity zero shares the reserved key-up path, including during an edit.
  async function noteOn(owner, note, velocity = 127, offset = 0) {
    if (!integer(owner, 15) || !integer(note, 127) || !integer(velocity, 127) || !integer(offset, 0xffffffff))
      throw new RangeError('Invalid note, owner, velocity or offset')
    if (!physical && state.active.version !== 2) throw new Error('Notes require a v2 rack')
    return send(velocity ? 'noteOn' : 'noteOff', { owner, note, velocity, offset })
  }

  async function cc1(value, offset = 0) {
    if (!integer(value, 127) || !integer(offset, 0xffffffff)) throw new RangeError('Invalid CC1 or offset')
    if (!physical && state.active.version !== 2) throw new Error('CC1 requires a v2 rack')
    return send('cc1', { value, offset })
  }

  const lifecycle = new AbortController()
  const options = { signal: lifecycle.signal, capture: true }
  window.addEventListener('keydown', event => { if (event.key === 'Escape') stop() }, options)
  // Capture would also see focus changes between controls inside the rack.
  if (notes) window.addEventListener('blur', stop, { signal: lifecycle.signal })
  window.addEventListener('pagehide', stop, options)
  window.addEventListener('popstate', stop, options)
  document.addEventListener('freeze', stop, options)
  document.addEventListener('visibilitychange', () => { if (document.hidden) stop() }, options)

  function subscribe(listeners, listener) {
    if (disposed) throw new Error('Rack disposed')
    listeners.add(listener)
    return () => listeners.delete(listener)
  }

  return {
    get state() { return state },
    subscribe: listener => subscribe(states, listener),
    onScope: listener => subscribe(scopes, listener),
    ...(physical && { beginAudition, selectProbes, onProbes: listener => subscribe(probes, listener) }),
    commit: (candidate, expected = state.active) => replace(candidate, expected, false),
    undo: () => replace(null, state.active, true),
    // Use reset for a lesson selection or a previously parsed import.
    // commit(rawText) also resets, while commit(rack) preserves compatible state.
    reset: (candidate = state.active, expected = state.active) => replace(candidate, expected, false, true),
    noteOn, noteOff: (owner, note, offset = 0) => noteOn(owner, note, 0, offset),
    cc1, panic: () => send('panic'), resume: () => send('resume'),
    schedule, start, stop,
    dispose() {
      disposed = true
      lifecycle.abort()
      stop()
      states.clear()
      scopes.clear()
      probes.clear()
    },
  }
}
