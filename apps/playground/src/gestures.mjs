import { adjust } from '@tzdm/editor/commands'
import { pickup } from './plugs.mjs'
import { byId, clamp } from './rack.mjs'

const point = e => ({ x: e.clientX, y: e.clientY })
const distance = (a, b) => Math.hypot(a.x - b.x, a.y - b.y)
const centre = (a, b = a) => ({ x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 })
const arrows = { ArrowLeft: -1, ArrowDown: -1, ArrowRight: 1, ArrowUp: 1 }

export function gestures(session, view, { cable, context, select, edit, reset, error, fine, dismiss, plugs, placing, tap, disambiguate }) {
  const stage = byId('stage')
  const pointers = new Map()
  for (const type of ['pointerdown', 'focusin', 'contextmenu', 'wheel']) {
    stage.addEventListener(type, event => {
      if (pointers.size) {
        const pane = event.target.closest('[data-pane]')
        if (pane && pane.dataset.pane !== session.state.view) {
          event.preventDefault()
          event.stopImmediatePropagation()
        }
      } else if (!view.target(event)) event.stopImmediatePropagation()
    }, true)
  }
  let active, timer, firstTap, tapTimer
  // A value sheet can cover the dial on a phone. Keep the second mouse
  // click on that dial available for reset before displaying the sheet.
  const interruptTap = () => clearTimeout(tapTimer)
  document.addEventListener('pointerdown', interruptTap, true)
  document.addEventListener('keydown', interruptTap, true)
  const getItem = node => view.items.get(node.closest('.hit'))
  function pickupAt(e) {
    const item = getItem(e.target)
    if (item || session.state.mode !== 'physical') return item
    const ids = view.wire.shoulder(point(e))
    if (ids?.length > 1) return ids.map(id => view.ports.get(id))
    return view.ports.get(ids?.[0])
  }
  function clear() {
    interruptTap()
    placing.clear()
    plugs.clear()
    clearTimeout(timer)
    active = null
    pointers.clear()
  }
  function cancel() {
    const g = active
    interruptTap()
    if (plugs.picking) dismiss()
    clear()
    if (g?.ticket && session.state.gesture) session.cancel(g.ticket, g.id).catch(error)
  }
  function open(e) {
    e.preventDefault()
    cancel()
    const item = e.type === 'contextmenu' ? pickupAt(e) : getItem(e.target)
    if (Array.isArray(item)) return disambiguate(item)
    if (!item && e.type === 'contextmenu') {
      const id = view.wire.cableAt(point(e))
      if (id) return cable(id)
    }
    context(item, e.target.closest('.face')?.dataset.instance, false,
      e.type === 'contextmenu' ? point(e) : undefined)
  }
  stage.addEventListener('contextmenu', e => {
    e.preventDefault()
    if (!active?.ticket && !active?.nav && byId('sheet').hidden && e.pointerType !== 'touch') open(e)
  })
  stage.addEventListener('focusin', e => {
    const item = getItem(e.target)
    if (e.target.matches('button.node-head')) {
      select(null, e.target.closest('.face').dataset.instance)
      if (!active) view.reveal(e.target)
    }
    if (item) {
      select(item)
      if (!active) view.reveal(item.hit)
    }
  })
  stage.addEventListener('keydown', e => {
    if (e.ctrlKey || e.metaKey || e.altKey) return
    const item = getItem(e.target)
    if (active?.ticket) return
    if (e.key === 'ContextMenu' || (e.key === 'F10' && e.shiftKey)) return open(e)
    if (active) return
    if (item?.hit.dataset.port && e.key === 'Delete') {
      e.preventDefault()
      const start = pickup(session.state, item)
      if (!e.repeat && start.cable) plugs.submit(start, 'unplug')
      return
    }
    if (e.key === '[' || e.key === ']') {
      const faces = [...stage.querySelectorAll('#world .face')]
      const i = faces.indexOf(e.target.closest('.face'))
      faces.at((i + (e.key === '[' ? -1 : 1)) % faces.length)?.querySelector('.hit')?.focus({ preventScroll: true })
      return
    }
    if (item?.param && (e.key in arrows || ['Home', 'End'].includes(e.key))) {
      e.preventDefault()
      const { spec } = item.part
      const value = e.key === 'Home' ? spec.min : e.key === 'End' ? spec.max
        : adjust(spec, item.value, arrows[e.key] * .01, fine() || e.shiftKey)
      if (!session.state.pending) edit(item, value)
    } else if (item?.param && e.key === 'Delete') {
      e.preventDefault()
      reset(item)
    } else if (e.key in arrows) {
      e.preventDefault()
      const amount = arrows[e.key] * 45
      if (['ArrowUp', 'ArrowDown'].includes(e.key)) view.navigate(0, amount)
      else view.navigate(-amount, 0)
    } else if (['+', '=', '-'].includes(e.key)) {
      e.preventDefault()
      view.navigate(0, 0, e.key === '-' ? .8 : 1.25)
    } else if (e.key.toLowerCase() === 'f') view.fit(true)
  })
  // Chromium can retarget a touch click to the sheet opened on up.
  // Discard only that contact's compatibility click, even outside the stage.
  // A fresh press (including Panic) always takes precedence.
  const released = new Set()
  document.addEventListener('pointerdown', e => released.delete(e.pointerId), true)
  stage.addEventListener('pointerup', e => {
    released.add(e.pointerId)
    setTimeout(() => released.delete(e.pointerId), 800)
  }, true)
  document.addEventListener('click', e => {
    if (e.detail && released.delete(e.pointerId)) {
      e.preventDefault()
      e.stopImmediatePropagation()
    }
  }, true)
  // Keep click for keyboard and assistive activations.
  stage.addEventListener('click', e => {
    const item = getItem(e.target)
    if (e.detail || active) return
    if (e.target.matches('button.node-head')) return context(null, e.target.closest('.face').dataset.instance)
    if (!item) return
    if (item.hit.dataset.port) tap(item, plugs.picking)
    else context(item)
  })
  stage.addEventListener('pointerdown', e => {
    if (e.button !== 0 && e.button !== 1) return
    e.preventDefault()
    if (active?.ticket || pointers.size >= 2) return
    const picking = plugs.picking
    dismiss(false)
    stage.setPointerCapture(e.pointerId)
    const start = point(e)
    pointers.set(e.pointerId, start)
    clearTimeout(timer)
    if (pointers.size > 1 || e.button === 1) {
      active = { nav: true }
      return
    }
    const item = pickupAt(e)
    if (Array.isArray(item)) {
      clear()
      disambiguate(item)
      return
    }
    const g = active = {
      layout: e.target.closest('.layout-panel'), picking, cable: !item && !picking && view.wire.cableAt(start),
      // A second tap completes a choice. A fresh drag always lifts the
      // actual jack under this contact, even with a prior choice open.
      plug: item?.hit.dataset.port && pickup(session.state, item),
      item, id: e.pointerId, start, last: start, threshold: e.pointerType === 'touch' ? 8 : 4,
      module: e.target.closest('.face')?.dataset.instance,
    }
    if (!item && !g.cable && g.module && session.state.mode === 'physical' &&
        (session.state.view === 'rack' || e.target.closest('button.node-head'))) {
      const face = e.target.closest('.face')
      g.offset = view.offset(start, g.module) ?? undefined
      g.face = face
    }
    const target = item?.hit ?? stage
    target.focus({ preventScroll: true })
    select(item, g.module)
    if (item?.param) {
      const r = item.cap?.getBoundingClientRect()
      g.value = item.value
      g.slider = !!item.cap && !!item.part.motion.min
      g.onTrack = g.slider && (start.y < r.top || start.y > r.bottom)
      if (g.slider) {
        const { motion } = item.part
        const hit = item.hit.getBoundingClientRect()
        g.length = hit.height / motion.hit[1] * (motion.min[1] - motion.max[1])
        g.bottom = hit.y + (hit.height + g.length) / 2
      } else g.length = 140
    }
    timer = setTimeout(() => {
      clear()
      if (g.plug && (!item.hit.isConnected || g.plug.revision !== session.state.revision)) return
      if (g.cable) return cable(g.cable)
      context(item, g.module, false, g.start)
    }, 500)
  })

  function moveControl(g, p, shiftKey) {
    const { part, module } = g.item
    try {
      if (!g.ticket) g.ticket = session.begin({ kind: 'parameter', id: module, key: part.id }, g.id)
      const slow = fine() || shiftKey
      // A switch takes one step per 14 px. Smaller moves add up.
      if (part.spec.type === 'choice' && Math.abs(g.last.y - p.y) < 14) return
      if (g.onTrack) {
        g.value = adjust(part.spec, part.spec.min, clamp((g.bottom - g.start.y) / g.length, 0, 1))
        g.onTrack = false
      }
      g.value = adjust(part.spec, g.value, (g.last.y - p.y) / g.length, slow)
      g.last = p
      session.preview(g.ticket, g.id, g.value).catch(reason => {
        if (active === g) { cancel(); error(reason) }
      })
    } catch (reason) { cancel(); error(reason) }
  }

  stage.addEventListener('pointermove', e => {
    const g = active, p = point(e)
    if (!g || !pointers.has(e.pointerId)) return
    const before = [...pointers.values()]
    if (!g.nav && !g.ticket) {
      // A slow drag can still be below the drag threshold at 500 ms.
      // Movement ends a stationary hold before it commits an edit.
      const travel = distance(g.start, p)
      if (!travel) return
      clearTimeout(timer)
      if (travel < g.threshold) return
    }
    pointers.set(e.pointerId, p)
    if (g.plug) {
      try { plugs.move(g, p) } catch (reason) { cancel(); error(reason) }
      return
    }
    if (g.item?.param) return moveControl(g, p, e.shiftKey)
    if (g.item) { g.moved = true; return }
    if (g.offset !== undefined) {
      if (!g.face.isConnected) return cancel()
      try { placing.move(g, p) } catch (reason) { cancel(); error(reason) }
      return
    }
    g.nav = true
    const after = [...pointers.values()]
    const a = centre(...before), b = centre(...after)
    const zoom = before.length === 2 ? distance(...after) / Math.max(1, distance(...before)) : 1
    view.navigate(b.x - a.x, b.y - a.y, zoom, a)
  })

  stage.addEventListener('pointerup', e => {
    const g = active
    if (!g || !pointers.delete(e.pointerId)) return
    clearTimeout(timer)
    if (g.nav) {
      if (!pointers.size) clear()
      return
    }
    if (g.layout) { clear(); return context(null, null, false, g.start) }
    if (g.cable) { clear(); return cable(g.cable) }
    if (g.plug) {
      if (g.ticket) plugs.drop(g, point(e))
      else if (g.plug.revision === session.state.revision && g.item.hit.isConnected) tap(g.item, g.picking)
      clear()
      return
    }
    if (g.face) {
      if (g.ticket) placing.drop(g, point(e))
      else if (g.face.isConnected) context(null, g.module, e.pointerType === 'touch')
      clear()
      return
    }
    if (g.onTrack && !g.ticket) moveControl(g, g.start, e.shiftKey)
    if (active !== g) return
    clear()
    if (g.ticket) {
      session.drop(g.ticket, g.id, g.value).catch(error)
    } else if (g.item && !g.moved) {
      const now = performance.now()
      if (e.pointerType === 'mouse' && g.item.param && firstTap?.hit === g.item.hit && now - firstTap.time < 320) {
        firstTap = null
        reset(g.item)
      } else if (e.pointerType === 'mouse' && g.item.param && !g.slider) {
        firstTap = { hit: g.item.hit, time: now }
        tapTimer = setTimeout(() => context(g.item), 320)
      } else context(g.item)
    }
  })
  for (const event of ['pointercancel', 'lostpointercapture']) {
    stage.addEventListener(event, e => { if (pointers.has(e.pointerId)) cancel() })
  }
  for (const event of ['blur', 'resize', 'orientationchange', 'pagehide']) window.addEventListener(event, cancel)
  document.addEventListener('visibilitychange', () => { if (document.hidden) cancel() })
  stage.addEventListener('wheel', e => {
    if (e.ctrlKey || e.metaKey || active) return
    e.preventDefault()
    view.navigate(0, 0, Math.exp(-e.deltaY / 600), point(e))
  }, { passive: false })
  return { cancel, clear }
}
