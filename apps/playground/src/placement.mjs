import { checkLayout } from './virtual.mjs'
// Keep drag state local. Only drop consumes the editor ticket.
export function placement(session, view, say) {
  let drag, frame
  function clear(restore = true) {
    if (!drag) return
    cancelAnimationFrame(frame)
    if (restore && drag.scrolled) view.restore(drag.camera)
    view.previewLayout()
    drag = null
    say('')
  }
  function paint() {
    const { g, point } = drag
    const slot = view.slot(point, g.offset, g.module)
    if (drag.kind === 'position') {
      if (!slot) {
        view.previewLayout()
        return say('Drop on the diagram')
      }
      view.previewLayout({ positions: [{ id: g.module, ...slot }] }, g.module)
      return say(g.module + ' · ' + slot.x + ', ' + slot.y)
    }
    // Ignore sub-slot motion. Revalidate the exact pointer on release.
    const hp = slot && Math.ceil(slot.left - .5)
    if (drag.hp === hp && drag.row === slot?.row) return
    drag.hp = hp
    drag.row = slot?.row
    const token = drag.token = {}
    if (!slot) {
      view.previewLayout()
      return say('Drop inside a rack row')
    }
    if (slot.virtual) {
      const ui = structuredClone(session.state.ui)
      ui.positions[g.module] = { row: slot.row, left: hp }
      try {
        checkLayout(ui, session.state.active)
        view.previewLayout({ virtual: ui.positions }, g.module)
        return say('Virtual row ' + slot.row + ' · ' + hp + ' HP · audio slot unchanged')
      } catch (error) {
        view.previewLayout()
        return say(error.message)
      }
    }
    // A ticket fixes the layout revision. Reuse only the layout of a
    // previously visited slot on this drag, never its sound or camera.
    const key = slot.row + '/' + hp
    const show = layout => {
      view.previewLayout(layout, g.module)
      say(slot.row + ' · ' + layout.placements.find(p => p.id === g.module).left + ' HP')
    }
    if (drag.cache.has(key)) return show(drag.cache.get(key))
    session.preview(g.ticket, g.id, slot).then(next => {
      if (drag?.token !== token) return
      if (drag.cache.size === 32) drag.cache.delete(drag.cache.keys().next().value)
      drag.cache.set(key, next.layout.rack)
      show(next.layout.rack)
    }, reason => {
      if (drag?.token !== token) return
      view.previewLayout()
      say(reason.code === 'LOCKED' ? 'Locked neighbour' : 'No room in this row')
    })
  }
  function scroll() {
    if (!view.onStage(drag.point) || !view.edgeScroll(drag.point, true)) return
    drag.scrolled = true
    paint()
    frame = requestAnimationFrame(scroll)
  }
  function move(g, point) {
    if (!drag) {
      if (g.face.classList.contains('locked')) throw Error('Unlock placement to move this module')
      const kind = session.state.view === 'diagram' ? 'position' : 'move'
      g.ticket = session.begin({ kind, id: g.module }, g.id)
      drag = { g, kind, camera: view.snapshot(), cache: new Map() }
    }
    drag.point = point
    paint()
    cancelAnimationFrame(frame)
    frame = requestAnimationFrame(scroll)
  }
  async function drop(g, point) {
    const slot = view.slot(point, g.offset, g.module)
    const { kind } = drag
    const pan = slot && drag.scrolled && drag.camera
    clear(!pan)
    let restore
    try {
      if (slot?.virtual) {
        const ui = structuredClone(session.state.ui)
        ui.positions[g.module] = { row: slot.row, left: slot.left }
        await session.cancel(g.ticket, g.id)
        const action = { type: 'presentation', ui }
        restore = view.prepare(action, true)
        await session.dispatch(action)
        return say('Virtual position saved · audio slot unchanged')
      }
      if (slot) {
        try { restore = view.prepare({ type: kind, id: g.module, ...slot }, true) }
        catch (reason) {
          await session.cancel(g.ticket, g.id)
          throw reason
        }
      }
      if (slot) await session.drop(g.ticket, g.id, slot)
      else await session.cancel(g.ticket, g.id)
      say(slot ? 'Placed ' + g.module : 'Cancelled')
    } catch (reason) {
      restore?.()
      if (pan) view.restore(pan)
      say(reason.code === 'LOCKED' ? 'Locked neighbour' : 'Cannot place here')
    }
  }
  return { move, drop, clear }
}

// Search free gaps, never the reducer's displacement path. Visit in HP order
// and keep the first candidate on ties, including half-slot invocations.
export function nearestSpan(target, variant, placements, width) {
  const row = target.rows.find(r => r.u === variant.units)
  if (!row) return null
  const peers = placements.filter(p => p.row === row.id).sort((a, b) => a.left - b.left)
  let start = 0, best, distance = Infinity
  for (const peer of [...peers, { left: row.hp }]) {
    const end = peer.left - variant.hp
    if (start <= end) {
      const left = Math.max(start, Math.min(end, Math.ceil(target.left - .5)))
      const delta = Math.abs(left - target.left)
      if (delta < distance) {
        best = { row: row.id, left }
        distance = delta
      }
    }
    if (peer.id) start = peer.left + width(peer.id)
  }
  return best
}
