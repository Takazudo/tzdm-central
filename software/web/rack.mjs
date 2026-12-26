import { models } from '../contracts/models.mjs'
import { importState, saveRack } from '../contracts/patch.mjs'
import { compileRack, slots } from '../engine/compile.mjs'

// Share ownership even if two independently hydrated islands bundle this file.
const owner = Symbol.for('tzdm.audio.owner')
const maxControls = 128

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

function prepare(previous, candidate) {
  return importState(previous, typeof candidate === 'string' ? candidate : saveRack(candidate))
}

async function loadEngine(url, signal) {
  const response = await fetch(url, { signal, mode: 'same-origin', redirect: 'error' })
  if (!response.ok) throw new Error('Rack engine HTTP ' + response.status)
  if (response.headers.get('content-type')?.split(';')[0].trim() !== 'application/wasm')
    throw new Error('Expected application/wasm')
  return WebAssembly.compile(await response.arrayBuffer())
}

// Call on mount in the browser, once per consumer. No audio or asset requests
// until start() runs synchronously in the user's click/key handler.
export function mountRack(initial, { base = '/playground-audio/', sampleRate } = {}) {
  const directory = new URL(base, location.href)
  if (directory.origin !== location.origin || !directory.pathname.endsWith('/'))
    throw new Error('Expected a same-origin audio directory')
  const states = new Set(), scopes = new Set()
  let session = null, disposed = false
  let state = Object.freeze({
    ...prepare(null, initial), phase: 'stopped', sampleRate: null, requestedRate: sampleRate ?? null,
    generation: 0, pending: false, error: null,
  })

  function publish(change) {
    state = Object.freeze({ ...state, ...change })
    notify(states, state)
  }

  function finish(s, error = null) {
    if (s !== session || !s) return
    session = null
    if (window[owner] === stop) delete window[owner]
    const reason = error ?? new DOMException('Rack stopped', 'AbortError')
    clearTimeout(s.timeout)
    s.abort.abort()
    s.pending?.reject(reason)
    for (const control of s.controls.values()) control.reject(reason)
    s.controls.clear()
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
    if (data.type === 'scope') {
      notify(scopes, data)
      if (session === s) post(s, { type: 'credit' })
      return
    }
    if (data.type === 'control') {
      const command = s.controls.get(data.id)
      if (!command) return
      s.controls.delete(data.id)
      if (!s.pending) {
        if (s.controls.size) deadline(s)
        else clearTimeout(s.timeout)
      }
      if (data.code) command.reject(new Error('Control refused (' + data.code + ')'))
      else command.resolve()
      return
    }
    if (data.type === 'fatal') return finish(s, new Error(data.reason))
    const edit = s.pending
    if (!edit || data.generation !== edit.generation) return
    if (data.type !== 'applied' && data.type !== 'rejected') return
    if (s.context.state !== 'running' || document.hidden) return stop()
    if (!s.controls.size) clearTimeout(s.timeout)
    if (data.type === 'rejected') {
      const error = new Error('Graph refused (' + data.code + ')')
      if (!state.generation) return finish(s, error)
      s.pending = null
      edit.reject(error)
      publish({ pending: false, error: error.message })
      return
    }
    s.pending = null
    publish({ ...edit.history, generation: edit.generation, pending: false, phase: 'running',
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
      loadEngine(new URL('engine.wasm', directory), s.abort.signal),
    ])
    if (session !== s) return
    if (document.hidden || context.state !== 'running') throw new Error('Audio unavailable')
    const node = s.node = new AudioWorkletNode(context, 'tzdm-rack', {
      numberOfInputs: 0, numberOfOutputs: 1, outputChannelCount: [1], processorOptions: { module },
    })
    node.onprocessorerror = () => finish(s, new Error('Rack processor failed'))
    node.port.onmessageerror = () => finish(s, new Error('Unreadable rack response'))
    node.port.onmessage = event => receive(s, event.data)
    node.connect(context.destination)
    post(s, { type: 'edit', generation: 1, plan: compileRack(state.active, 1), remap: [] })
  }

  async function start() {
    if (disposed || document.hidden || navigator.userActivation?.isActive === false)
      throw new Error('Start from a user gesture on a visible page')
    if (session) return session.pending?.promise ?? state.active
    const pending = { ...deferred(), generation: 1, history: { active: state.active, undo: state.undo } }
    const s = session = { pending, abort: new AbortController(), controls: new Map(), sequence: 0 }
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

  async function replace(candidate, expected, undo) {
    if (disposed || state.pending || expected !== state.active) throw new Error('Rack busy or changed')
    if (undo && !state.undo.length) throw new Error('No edit to undo')
    const history = undo
      ? { active: state.undo.at(-1), undo: Object.freeze(state.undo.slice(0, -1)) }
      : prepare(state, candidate)
    if (!undo && saveRack(history.active) === saveRack(state.active)) return state.active
    const generation = state.generation + 1
    const plan = compileRack(history.active, generation)
    if (!session) {
      publish({ ...history, error: null, phase: 'stopped' })
      return history.active
    }
    const s = session
    const remap = state.active.sound.modules.map(old =>
      history.active.sound.modules.findIndex(next => next.id === old.id && next.model === old.model))
    const pending = s.pending = { ...deferred(), generation, history }
    deadline(s)
    publish({ pending: true, error: null })
    if (session === s) post(s, { type: 'edit', plan, generation, remap })
    return pending.promise
  }

  // Transient, timestamped modulation in engine units. Persistent knob edits
  // go through commit() so save, print and undo use the acknowledged settings.
  async function schedule(instance, key, value, offset = 0) {
    const s = session
    if (!s || state.pending || s.controls.size >= maxControls) throw new Error('Control queue unavailable')
    const modules = state.active.sound.modules
    const node = modules.findIndex(m => m.id === instance)
    const model = modules[node]?.model
    const slot = model ? slots[model].params.indexOf(key) : -1
    if (slot < 0 || !Number.isInteger(offset) || offset < 0 || offset > 0xffffffff)
      throw new RangeError('Invalid control or offset')
    const { min, max } = models[model].params[key]
    if (!Number.isFinite(value) || value < min || value > max) throw new RangeError('Invalid control value')
    const id = ++s.sequence, command = deferred()
    if (!s.controls.size) deadline(s)
    s.controls.set(id, command)
    post(s, { type: 'control', id, generation: state.generation, node, slot, value, offset })
    return command.promise
  }

  const lifecycle = new AbortController()
  const options = { signal: lifecycle.signal, capture: true }
  window.addEventListener('keydown', event => { if (event.key === 'Escape') stop() }, options)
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
    commit: (candidate, expected = state.active) => replace(candidate, expected, false),
    undo: () => replace(null, state.active, true),
    schedule, start, stop,
    dispose() {
      disposed = true
      lifecycle.abort()
      stop()
      states.clear()
      scopes.clear()
    },
  }
}
