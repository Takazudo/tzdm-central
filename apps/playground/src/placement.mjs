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
    const slot = view.slot(point, g.offset)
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
    session.preview(g.ticket, g.id, slot).then(next => {
      if (drag?.token !== token) return
      const layout = next.layout.rack
      view.previewLayout(layout, g.module)
      say(slot.row + ' · ' + layout.placements.find(p => p.id === g.module).left + ' HP')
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
      g.ticket = session.begin({ kind: 'move', id: g.module }, g.id)
      drag = { g, camera: view.snapshot() }
    }
    drag.point = point
    paint()
    cancelAnimationFrame(frame)
    frame = requestAnimationFrame(scroll)
  }
  async function drop(g, point) {
    const slot = view.slot(point, g.offset)
    const pan = slot && drag.scrolled && drag.camera
    clear(!pan)
    try {
      if (pan) view.saveCamera()
      if (slot) await session.drop(g.ticket, g.id, slot)
      else await session.cancel(g.ticket, g.id)
      say(slot ? 'Placed ' + g.module : 'Cancelled')
    } catch (reason) {
      if (pan) { view.restore(pan); view.saveCamera() }
      say(reason.code === 'LOCKED' ? 'Locked neighbour' : 'Cannot place here')
    }
  }
  return { move, drop, clear }
}
