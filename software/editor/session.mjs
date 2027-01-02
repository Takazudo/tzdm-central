import { lesson } from '../contracts/lesson.mjs'
import { freeze } from '../contracts/models.mjs'
import {
  limits, openPatch, exportOriginal, previewConversion, saveRack, PatchError,
} from '../contracts/rack-v3.mjs'
import { keepsNotes, parameter, reduce, selectable, socket } from './commands.mjs'

export const storageKey = 'tzdm.playground.v3'
const legacyKey = 'tzdm.playground.v1'
const append = (list, item) => [...list.slice(1 - limits.undo), item]
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b)
const isView = view => view === 'rack' || view === 'diagram'
const check = (ok, code = 'STALE') => { if (!ok) throw new PatchError(code) }

function restore(storage, initial, fallback, supported = () => {}) {
  let saved = null, recovery = null
  if (storage) {
    try {
      saved = storage.getItem(storageKey)
      if (saved !== null) {
        const opened = openPatch(saved)
        check(opened.source.version === 3, 'VERSION')
        supported(opened.rack)
        if (initial === undefined) return { opened, saved, recovery }
      }
    } catch (error) {
      recovery = { key: storageKey, code: error?.code ?? 'READ' }
    }
    if (initial === undefined) {
      try {
        const old = storage.getItem(legacyKey)
        if (old !== null) return { opened: openPatch(old), saved, recovery }
      } catch (error) {
        recovery ??= { key: legacyKey, code: error?.code ?? 'READ' }
      }
    }
  }
  return { opened: openPatch(initial ?? fallback ?? JSON.stringify(lesson.patch)), saved, recovery,
    usedFallback: initial === undefined && fallback !== undefined }
}

// In-document navigation uses the same validated choice as a bare launch.
// Keep the live session's saved bytes and conflict checks until an explicit save.
export function guestInput(storage, fallback) {
  const { opened, usedFallback } = restore(storage, undefined, fallback)
  // Like a file import, a stored document has no bundled lesson provenance.
  return usedFallback ? fallback : new TextEncoder().encode(opened.original)
}

// The source, conflicts and original bytes follow a document through undo.
// A boundary is an import/conversion in either direction and always resets
// the processor, even when IDs and parameter values happen to be identical.
export function createSession({ audio, storage, initial, fallback, presentation, now = Date.now, onError = () => {} }) {
  let { opened, saved, recovery, usedFallback } = restore(storage, initial, fallback, audio.check)
  // Standalone launches can select a fixture instead of the saved document.
  // Only its owner may autosave over an existing copy. Other callers retain
  // their original persistence policy. History restores the source identity.
  let owner = initial === undefined ? opened : null
  let active = opened.rack, revision = 0, serial = 0
  let ui = presentation?.initial(active, initial === undefined && !usedFallback && saved !== null)
  let past = [], future = [], pending = false, disposed = false
  let view = 'rack', selection = null, cablesLocked = false, gesture = null
  let dirty = false, storageError = null
  let probeRequest, probePacket, probeTime, scopeEnd = 0
  const listeners = new Set(), notes = new Map()
  let tickets = new WeakSet()
  const physical = () => active.version === 3
  const projectAudio = (rack, settings) => presentation?.audio?.(rack, settings) ?? rack
  audio.open(projectAudio(active, ui))

  function snapshot() {
    // An acknowledgement resolves the host promise before the editor adopts
    // its candidate. Do not expose a new generation against the old document.
    const transport = pending && audio.state.generation > state.audio.generation
      ? state.audio : audio.state
    return freeze({
      active, revision, ...(presentation ? { ui } : {}), mode: physical() ? 'physical' : 'legacy',
      source: opened.source, conflicts: physical() ? [] : opened.conflicts,
      view, selection, cablesLocked, gesture: gesture?.display ?? null,
      pending, undoDepth: past.length, redoDepth: future.length,
      audio: transport, held: [...notes.values()].map(({ owner, note }) => ({ owner, note })),
      dirty, storageError, recovery,
      ...(fallback === undefined ? {} : { replaceOnSave: saved !== null && owner !== opened }),
    })
  }
  let state = snapshot()
  function publish() {
    state = snapshot()
    for (const fn of listeners) {
      try { fn(state) } catch (error) { onError(error) }
    }
  }

  function invalidateProbes() {
    probeRequest = probePacket = undefined
  }
  audio.subscribe(status => {
    if (status.phase !== 'running' || status.muted) {
      clear()
    } else if (status.generation !== state.audio.generation) invalidateProbes()
    publish()
  })
  audio.onScope(({ frame, samples }) => { scopeEnd = frame + samples.length })
  audio.onProbes(packet => {
    const receipt = probeRequest?.receipt
    if (!receipt || packet.session !== receipt.session || packet.selection !== receipt.sequence ||
        packet.generation !== receipt.generation || packet.generation !== audio.state.generation ||
        (probePacket && packet.frame <= probePacket.frame)) return
    probeTime = now()
    probePacket = freeze(packet)
    publish()
  })

  async function observe(ids) {
    check(!disposed && physical() && !pending && audio.state.phase === 'running')
    check(Array.isArray(ids) && ids.length <= 8 && new Set(ids).size === ids.length, 'CAPACITY')
    for (const id of ids) socket(active, id)
    const request = probeRequest = {}
    probePacket = undefined
    const selection = audio.selectProbes([...ids])
    publish()
    request.receipt = await selection
    return request.receipt
  }

  function voltage(id) {
    if (audio.state.phase !== 'running') return { status: 'stopped' }
    const reading = probePacket?.readings.find(item => item.id === id)
    if (!reading) return { status: 'unavailable' }
    const elapsed = now() - probeTime
    const behind = scopeEnd - (probePacket.frame + probePacket.frames)
    const ageMs = Math.max(elapsed, behind * 1000 / probePacket.sampleRate)
    // A missing packet may exhaust credit indefinitely. Never keep showing
    // the last voltage, extrapolate a value or restart the graph to recover.
    if (elapsed < 0 || !Number.isFinite(ageMs) || ageMs > 250) return { status: 'unavailable' }
    const { readings, ...window } = probePacket
    return { status: 'live', ...window, ...reading, ageMs }
  }

  function persist(explicit = false) {
    dirty = true
    if (!physical()) return
    if (!storage) { storageError = 'UNAVAILABLE'; return }
    if (recovery?.key === storageKey) { storageError = 'PROTECTED'; return }
    try {
      if (storage.getItem(storageKey) !== saved) {
        storageError = 'CHANGED'
        return
      }
      const text = saveRack(active)
      if (fallback !== undefined && !explicit && saved !== null && owner !== opened && (presentation || text !== saved)) {
        storageError = 'REPLACE'
        return
      }
      const write = () => storage.setItem(storageKey, text)
      if (presentation) presentation.save(text, ui, write)
      else write()
      owner = opened
      saved = text
      dirty = false
      storageError = null
    } catch { storageError = 'WRITE' }
  }

  function idle() {
    check(!disposed && !pending && !gesture && audio.state.phase !== 'starting')
  }

  // Identity is local to a session. A command captured before an asynchronous
  // file read cannot land on another session, or after undo back to the same ID.
  function capture() {
    idle()
    const ticket = Object.freeze({ serial: ++serial, revision, expected: active })
    tickets.add(ticket)
    return ticket
  }
  function consume(ticket) {
    idle()
    check(tickets.delete(ticket) && ticket.revision === revision && ticket.expected === active)
  }

  function candidate(command) {
    check(physical(), 'LEGACY')
    if (cablesLocked) check(!['connect', 'movePlug', 'unplug', 'upgrade'].includes(command.type), 'LOCKED')
    const history = [...past, ...future].map(item => item.rack)
    const rack = reduce(active, command, history)
    if (cablesLocked) check(same(rack.sound.cables, active.sound.cables), 'LOCKED')
    return rack
  }

  async function apply(next, { direction, boundary = false, opening = false, audition } = {}) {
    const previous = { rack: active, opened, boundary, ui }
    // Validate before posting audio. History carries the exact associated UI
    // across document boundaries even if two patches reuse every ID.
    const nextUI = direction ? next.ui : presentation?.next(ui, active, next.rack, next.command, boundary)
    if (!boundary && same(active, next.rack) && same(ui, nextUI)) {
      if (audition) await restorePreview(audition)
      else if (state.gesture) publish()
      return active
    }
    // Addresses identify jacks only within a document. An import, conversion
    // or history step across that boundary can reuse every cable and port ID.
    if (cablesLocked) check(!boundary && same(active.sound.cables, next.rack.sound.cables), 'LOCKED')
    const output = projectAudio(next.rack, nextUI)
    const sound = boundary || !same(projectAudio(active, ui).sound, output.sound)
    const release = boundary || (sound && notes.size && !keepsNotes(active, next.rack))
    pending = true
    try {
      if (sound) {
        // Post first. A synchronous subscriber can then release a key or
        // panic on the same ordered port, even while the result is pending.
        const accepted = audition ? audition.commit() : audio.apply(output, boundary)
        publish()
        await accepted
      }
      if (direction === 'undo') {
        past = past.slice(0, -1)
        future = append(future, previous)
      } else {
        past = append(past, previous)
        future = direction === 'redo' ? future.slice(0, -1) : []
      }
      if (release) notes.clear()
      if (sound) invalidateProbes()
      ui = nextUI
      opened = next.opened
      active = boundary ? next.rack : withCameras(next.rack, active.layout.cameras)
      if (boundary || !selectable(active, selection)) selection = null
      revision++
      if (opening || !physical()) {
        dirty = true
        storageError = null
      } else persist()
      return active
    } finally {
      pending = false
      publish()
    }
  }

  async function dispatch(command, ticket = capture()) {
    consume(ticket)
    const { type } = command
    if (type === 'open') {
      const source = openPatch(command.input)
      return apply({ rack: source.rack, opened: source, command }, { boundary: true, opening: true })
    }
    if (type === 'undo' || type === 'redo') {
      const next = (type === 'undo' ? past : future).at(-1)
      check(next)
      return apply(next, { direction: type, boundary: next.boundary })
    }
    if (type === 'presentation') {
      check(presentation && physical(), 'SHAPE')
      return apply({ rack: active, opened, command })
    }
    return apply({ rack: candidate(command), opened, command })
  }

  function conversion(choices) {
    idle()
    check(!physical(), 'CONVERSION')
    const ticket = capture()
    const proposal = previewConversion(opened.original, choices)
    return {
      report: proposal.report,
      async confirm() {
        consume(ticket)
        return apply({ rack: proposal.confirm(), opened }, { boundary: true })
      },
    }
  }

  function withCameras(rack, cameras) {
    if (same(cameras, rack.layout.cameras)) return rack
    return freeze(JSON.parse(saveRack({ ...rack, layout: { ...rack.layout, cameras } })))
  }
  function camera(name, { panX, panY, zoom }) {
    // Edge scrolling can move a camera during a gesture or a pending edit.
    check(!disposed && physical() && isView(name), 'SHAPE')
    const cameras = { ...active.layout.cameras, [name]: { panX, panY, zoom } }
    active = withCameras(active, cameras)
    publish()
  }

  function begin(intent, pointer) {
    idle()
    check(typeof pointer === 'string' || Number.isSafeInteger(pointer), 'SHAPE')
    const ticket = Object.freeze({ serial: ++serial, revision, expected: active })
    check(physical(), 'LEGACY')
    const { kind, id, key, address } = intent
    let display, live
    if (kind === 'parameter') {
      parameter(active, id, key)
      const value = active.sound.modules.find(m => m.id === id).params[key]
      display = { kind, id, key, value }
      if (audio.state.phase === 'running' && !audio.state.muted) live = audio.beginAudition(id, key)
    } else if (kind === 'plug') {
      check(!cablesLocked, 'LOCKED')
      socket(active, address)
      const cable = active.sound.cables.find(c => c.from === address || c.to === address)
      display = { kind, address, cable: cable?.id ?? null }
    } else {
      check(kind === 'move' || kind === 'position', 'SHAPE')
      const p = active.layout.rack.placements.find(p => p.id === id)
      check(p)
      check(!p.locked, 'LOCKED')
      display = { kind, id }
    }
    gesture = { ticket, live, display: { ...display, pointer, serial: ticket.serial } }
    publish()
    return ticket
  }

  function current(ticket, pointer) {
    check(gesture && ticket === gesture.ticket && pointer === gesture.display.pointer &&
      ticket.revision === revision)
    return gesture
  }

  function dropCommand(display, value) {
    const { kind, id, key, address, cable } = display
    if (kind === 'parameter') return { type: 'set', id, key, value }
    if (kind === 'plug') {
      if (value === null) return null // background drop
      if (value === 'unplug') {
        check(cable)
        return { type: 'unplug', id: cable, oldEnd: address }
      }
      if (cable) return { type: 'movePlug', id: cable, oldEnd: address, end: value }
      return { type: 'connect', start: address, end: value }
    }
    return kind === 'move' ? { type: kind, id, row: value.row, left: value.left }
      : { type: kind, id, x: value.x, y: value.y }
  }

  // Preserve the host's single replaceable promise for all queued callers.
  function preview(ticket, pointer, value) {
    try {
      const g = current(ticket, pointer)
      if (g.display.kind !== 'parameter') {
        const command = dropCommand(g.display, value)
        return Promise.resolve(command ? candidate(command) : active)
      }
      const { min, max, type } = parameter(active, g.display.id, g.display.key)
      check(Number.isFinite(value) && value >= min && value <= max && (type !== 'choice' || Number.isInteger(value)), 'RANGE')
      g.display = { ...g.display, value }
      const receipt = g.live?.preview(value)
      publish()
      return Promise.resolve(receipt)
    } catch (error) {
      return Promise.reject(error)
    }
  }

  async function restorePreview(live) {
    pending = true
    try {
      const cancelled = live?.cancel()
      publish()
      return await cancelled
    } finally {
      pending = false
      publish()
    }
  }
  async function cancel(ticket, pointer) {
    const g = current(ticket, pointer)
    gesture = null
    return restorePreview(g.live)
  }
  async function drop(ticket, pointer, value) {
    const g = current(ticket, pointer)
    gesture = null
    let rack
    try {
      const command = dropCommand(g.display, value)
      rack = command ? candidate(command) : active
    } catch (error) {
      await restorePreview(g.live)
      throw error
    }
    return apply({ rack, opened }, {
      audition: g.live && { commit: () => g.live.commit(value), cancel: () => g.live.cancel() },
    })
  }

  async function switchView(name) {
    check(!disposed && isView(name), 'SHAPE')
    if (gesture) await cancel(gesture.ticket, gesture.display.pointer)
    view = name
    publish()
  }

  // Owners are performance contacts, independent from a captured edit.
  // Removal and panic forget them without synthesizing a new press on undo.
  async function noteOn(owner, note, velocity = 127) {
    if (velocity === 0) return noteOff(owner)
    if (notes.has(owner)) return
    check(Number.isInteger(owner) && owner >= 0 && owner < 16 &&
      Number.isInteger(note) && note >= 0 && note <= 127 &&
      Number.isInteger(velocity) && velocity >= 1 && velocity <= 127, 'RANGE')
    check(!disposed && !pending && audio.state.phase === 'running' && !audio.state.muted)
    const contact = { owner, note }
    notes.set(owner, contact)
    try {
      const receipt = audio.noteOn(owner, note, velocity)
      publish()
      return await receipt
    } catch (error) {
      if (notes.get(owner) === contact) notes.delete(owner)
      publish()
      throw error
    }
  }
  async function noteOff(owner) {
    const contact = notes.get(owner)
    if (!contact) return
    notes.delete(owner)
    const receipt = audio.noteOff(owner, contact.note)
    publish()
    return receipt
  }
  function clear() {
    tickets = new WeakSet()
    scopeEnd = 0
    notes.clear()
    gesture = null
    invalidateProbes()
  }
  function stop() {
    clear()
    audio.stop()
    publish()
  }

  return {
    get state() { return state },
    usedFallback: !!usedFallback,
    subscribe(fn) {
      check(!disposed)
      listeners.add(fn)
      return () => listeners.delete(fn)
    },
    capture, dispatch, conversion, camera, switchView, begin, preview, drop, cancel,
    select(id) {
      check(!disposed && selectable(active, id))
      selection = id
      publish()
    },
    async lockCables(locked) {
      check(!disposed && typeof locked === 'boolean', 'SHAPE')
      if (gesture?.display.kind === 'plug') await cancel(gesture.ticket, gesture.display.pointer)
      cablesLocked = locked
      publish()
    },
    exportText: () => physical() ? saveRack(active) : opened.original,
    exportOriginal: () => exportOriginal(opened, active),
    save() {
      idle()
      check(physical(), 'LEGACY')
      persist(true)
      publish()
    },
    observe, voltage, noteOn, noteOff,
    cc1: value => audio.cc1(value),
    onScope: fn => audio.onScope(fn),
    start() {
      idle()
      return audio.start()
    },
    stop,
    panic() {
      clear()
      const receipt = audio.panic()
      publish()
      return receipt
    },
    resume: () => audio.resume(),
    dispose() {
      disposed = true
      clear()
      audio.dispose()
      listeners.clear()
    },
  }
}
