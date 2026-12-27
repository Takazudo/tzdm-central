// One set of at most eight processor probes, shared by the inspector and
// the diagram. Prefer the selected route, then the monitor and connected
// receivers. An unobserved socket never inherits another socket's voltage.
export function readings(session, view, error) {
  let inspector, requested, busy = false
  function display(node, id) {
    const v = session.state.pending ? { status: 'unavailable' } : session.voltage(id)
    const text = v.status === 'live'
      ? (v.last >= 0 ? '+' : '') + v.last.toFixed(3) + ' V · ' + Math.round(v.ageMs) + ' ms'
      : v.status
    if (node.textContent !== text) {
      node.textContent = text
      node.classList.toggle('live', v.status === 'live')
    }
  }
  function refresh() {
    const { view: name, audio, pending, mode, selection, active: { sound } } = session.state
    const running = mode === 'physical' && audio.phase === 'running' && !audio.muted
    if (!running) requested = null
    const diagram = name === 'diagram'
    // The selected route is still the same on the panel. Keep its bounded
    // probe set instead of clearing and restarting the processor window on
    // every switch. A new selection, generation or inspector supersedes it.
    if (!diagram && !inspector && (!requested ||
      (requested.generation === audio.generation && requested.first === selection))) return
    const ids = new Set()
    if (inspector) ids.add(inspector.id)
    if (diagram) {
      if (view.ports.has(selection)) {
        ids.add(selection)
        const edge = sound.cables.find(c => [c.from, c.to].includes(selection))
        if (edge) ids.add(edge.from === selection ? edge.to : edge.from)
      }
      if (sound.monitor) ids.add(sound.monitor)
      for (const c of sound.cables) ids.add(c.to)
      for (const c of sound.cables) ids.add(c.from)
      for (const id of view.ports.keys()) ids.add(id)
    }
    const probes = [...ids].slice(0, 8)
    const token = audio.generation + '/' + probes.join('/')
    if (running && !pending && !busy && requested?.token !== token && (probes.length || requested)) {
      busy = true
      requested = probes.length ? { token, generation: audio.generation, first: probes[0] } : null
      session.observe(probes).catch(error).finally(() => { busy = false })
    }
    if (inspector) display(inspector.node, inspector.id)
    if (diagram) for (const [id, item] of view.ports) display(item.meter, id)
  }
  setInterval(refresh, 50)
  return {
    inspect(id, node) { inspector = { id, node }; refresh() },
    clear() { requested = null },
    close() { inspector = null },
    refresh,
  }
}
