import { limits } from '@tzdm/contracts/rack-v3'
import { byId } from './rack.mjs'

const split = 'OUT occupied · Use B-MULT to split'
const combine = 'IN occupied · Choose jack to review a replacement'

// The editor validates and commits every route. This read model exists only
// to name the fixed end and offer the same choices on the rack and in a list.
export function pickup(state, item) {
  const { address, spec } = item.part
  const { cables } = state.active.sound
  const used = new Map(cables.flatMap(c => [[c.from, c], [c.to, c]]))
  const cable = used.get(address)
  const fixed = !cable ? address : cable.from === address ? cable.to : cable.from
  const direction = cable ? spec.direction : spec.direction === 'in' ? 'out' : 'in'
  const hint = (cable ? 'Move to free ' : 'Choose free ') + direction.toUpperCase()
  const blocked = state.mode !== 'physical' ? 'Legacy playback · read only'
    : state.cablesLocked ? 'Cables locked'
    : state.pending || state.audio.phase === 'starting' ? 'Wait for the pending edit'
    : !cable && cables.length >= limits.cables ? 'Cable limit reached' : ''
  function reason(target) {
    if (target.part.address === address) return 'Original jack'
    if (blocked) return blocked
    const dir = target.part.spec?.direction
    if (!target.part.address || !dir) return 'Inactive jack'
    if (used.has(target.part.address)) return dir === 'out' ? split : combine
    return dir === direction ? '' : 'Wrong direction · ' + hint
  }
  function choices(ports) {
    const free = [], occupied = []
    for (const target of ports.values()) {
      if (!reason(target)) free.push(target)
      else if (target !== item && target.part.spec?.direction === direction) {
        const edge = used.get(target.part.address)
        if (edge) occupied.push({ target, edge })
      }
    }
    return { free, occupied }
  }
  return { item, address, revision: state.revision, fixed, cable, hint, blocked, direction, reason, choices }
}

export function plugs(session, view, { say, error, dismiss }) {
  const unplug = byId('unplug')
  let drag, frame, picking

  function highlight(start) {
    for (const item of view.ports.values()) {
      const reason = start?.reason(item)
      item.hit.classList.toggle('eligible', !!start && !reason)
      item.hit.classList.toggle('blocked', !!reason && item !== start.item)
    }
  }

  function pick(start) {
    picking = start
    highlight(start)
    say(start ? start.address + ' · ' + start.hint : '')
  }

  function begin(start, owner) {
    if (start.blocked) throw Error(start.blocked)
    if (!start.item.hit.isConnected || start.revision !== session.state.revision)
      throw Error('Patch changed · Select the jack again')
    return session.begin({ kind: 'plug', address: start.address }, owner)
  }

  function target(p) {
    // Capture makes event.target the stage. Re-hit the visible surface even
    // for the final up, including when auto-pan moved it under a still hand.
    const hit = document.elementFromPoint(p.x, p.y)
    if (hit === unplug) return 'unplug'
    const socket = hit?.closest('.hit')
    if (socket?.matches('.in,.out') && !socket.dataset.port) return 'inactive'
    return socket?.dataset.port ?? null
  }

  function paint() {
    const { start, point, draw } = drag
    draw(point)
    const end = target(point)
    if (drag.end === end) return
    drag.end = end
    const item = view.ports.get(end)
    drag.hover?.classList.remove('hover-end')
    drag.hover = end === 'unplug' ? unplug : item?.hit
    drag.hover?.classList.add('hover-end')
    if (item) say(start.reason(item) || end)
    else if (end === 'inactive') say('Inactive jack')
    else say(end === 'unplug' ? 'Release to unplug' : start.hint)
  }

  function scroll() {
    if (drag.end || !byId('stage').contains(document.elementFromPoint(drag.point.x, drag.point.y))) return
    if (!view.edgeScroll(drag.point)) return
    drag.scrolled = true
    paint()
    frame = requestAnimationFrame(scroll)
  }

  function move(g, point) {
    if (!drag) {
      g.ticket = begin(g.plug, g.id)
      const start = g.plug
      drag = { start, camera: view.snapshot(), draw: view.wire.lift(start.fixed, start.cable) }
      document.body.classList.add('patching')
      unplug.hidden = !start.cable
      highlight(start)
    }
    drag.point = point
    paint()
    cancelAnimationFrame(frame)
    frame = requestAnimationFrame(scroll)
  }

  function clear(restore = true) {
    if (!drag) return
    cancelAnimationFrame(frame)
    drag.hover?.classList.remove('hover-end')
    if (restore && drag.scrolled) view.restore(drag.camera)
    view.wire.clear()
    drag = null
    highlight(null)
    unplug.hidden = true
    document.body.classList.remove('patching')
    say('')
  }

  // An explicit list selection, two taps and a pointer drop all use the same
  // editor ticket path. No edits on pickup, no disconnect before a reroute.
  async function submit(start, end, owner = 'picker', ticket) {
    const original = () => view.ports.get(start.address)?.hit
    const destination = view.ports.get(end)
    const invalid = end === 'inactive' ? 'Inactive jack' : destination && start.reason(destination)
    const changed = end === 'unplug' || (destination && !invalid)
    const pan = drag?.scrolled && changed && drag.camera
    clear(!pan)
    dismiss(false)
    try {
      ticket ??= begin(start, owner)
      if (pan) view.saveCamera()
      await session.drop(ticket, owner, changed ? end : null)
      const focus = changed && destination ? view.ports.get(end)?.hit : original()
      if (focus?.isConnected && byId('sheet').hidden) focus.focus({ preventScroll: true })
      if (changed) say(end === 'unplug' ? 'Unplugged' : 'Connected · ' + end)
      else say(invalid || 'Cancelled')
    } catch (reason) {
      if (pan) view.restore(pan, true)
      if (original()?.isConnected && byId('sheet').hidden) original().focus({ preventScroll: true })
      error(reason)
    }
  }

  function drop(g, p) {
    return submit(g.plug, target(p), g.id, g.ticket)
  }
  return { move, drop, clear, submit, pick, get picking() { return picking } }
}
