// Audio port for @tzdm/editor/session. Keep the island's mountRack entry
// independent of the physical runtime and the new editor.
import { physicalRuntime } from '../engine/compile-v3.mjs'
import { compileRack } from '../engine/compile-v2.mjs'
import { mountRack } from './rack.mjs'

export function createAudioPort({ base, sampleRate, runtime = physicalRuntime } = {}) {
  let host, closed = false
  const changes = new Set(), probes = new Set(), scopes = new Set()
  const emit = (listeners, data) => { for (const fn of listeners) fn(data) }
  const subscribe = (listeners, fn) => {
    listeners.add(fn)
    return () => listeners.delete(fn)
  }

  function status() {
    const { phase, generation, muted, appliedFrame, sampleRate, error } = host.state
    return Object.freeze({ phase, generation, muted, appliedFrame, sampleRate, error })
  }

  // The physical flag belongs to a processor for its entire lifetime. Check
  // the replacement before retiring an old owner. Never start on import.
  function install(rack) {
    if (closed) throw new Error('Audio port disposed')
    const physical = rack.version === 3
    if (!physical) compileRack(rack, 1)
    const next = mountRack(rack, {
      base, sampleRate, notes: true, physical: physical && runtime, history: false,
    })
    const previous = host
    host = next
    previous?.dispose()
    next.subscribe(() => { if (next === host) emit(changes, status()) })
    next.onScope(data => emit(scopes, data))
    next.onProbes?.(data => emit(probes, data))
    emit(changes, status())
  }

  return {
    get state() { return status() },
    // A saved rack can come from a build with more modules than this one.
    check(rack) { if (rack.version === 3) runtime.compile(rack, 1) },
    open(rack) {
      if (host) throw new Error('Audio port already in use')
      install(rack)
    },
    async apply(rack, reset) {
      if ((rack.version === 3) !== (host.state.active.version === 3)) return install(rack)
      if (reset) await host.reset(rack)
      else await host.commit(rack)
    },
    subscribe: fn => subscribe(changes, fn),
    onProbes: fn => subscribe(probes, fn),
    onScope: fn => subscribe(scopes, fn),
    selectProbes: ids => host.selectProbes(ids),
    beginAudition: (id, key) => host.beginAudition(id, key),
    noteOn: (...args) => host.noteOn(...args),
    noteOff: (...args) => host.noteOff(...args),
    cc1: (...args) => host.cc1(...args),
    panic: () => host.panic(),
    resume: () => host.resume(),
    async start() { await host.start() },
    stop: () => host.stop(),
    dispose() {
      closed = true
      host?.dispose()
      changes.clear()
      probes.clear()
      scopes.clear()
    },
  }
}
