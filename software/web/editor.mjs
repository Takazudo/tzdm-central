import { mountRack } from './rack.mjs'
import { lesson } from '../contracts/lesson.mjs'
import { voiceLesson } from '../contracts/voice-lesson.mjs'
import { createInstance, descriptorFor, editRack, limits, migrateStudy, openPatch, registry, saveRack, sources } from '../contracts/rack-v2.mjs'
import { noteStrip } from './editor.notes.mjs'

const storageKey = 'tzdm.playground.v1'
const lessons = [
  { label: '01 · ' + lesson.title, rack: migrateStudy(lesson.patch) },
  { label: '02 · ' + voiceLesson.title, rack: voiceLesson.patch },
]
function guided({ version, sound }) {
  return lessons.find(({ rack }) => rack.version === version &&
    rack.sound.modules.length === sound.modules.length && rack.sound.modules.every((m, i) => {
      const other = sound.modules[i]
      return m.id === other.id && m.model === other.model && m.revision === other.revision
    }))
}
const green = id => id.endsWith('.env') || id.startsWith('@test.') || /\.[ab]-out-\d$/.test(id)
const short = model => model.slice(5).toUpperCase()
const button = (text, onclick) => element('button', { textContent: text, type: 'button', onclick })
function element(tag, props = {}, ...children) {
  const node = Object.assign(document.createElement(tag), props)
  node.append(...children)
  return node
}
const block = (...children) => element('div', { className: 'pg-group' }, ...children)
const svg = (name, attrs) => {
  const node = document.createElementNS('http://www.w3.org/2000/svg', name)
  for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, value)
  return node
}
const fraction = (v, p) => p.taper === 'log'
  ? Math.log(v / p.min) / Math.log(p.max / p.min) : (v - p.min) / (p.max - p.min)
const fromFraction = (t, p) => Number((p.taper === 'log'
  ? p.min * (p.max / p.min) ** t : p.min + t * (p.max - p.min)).toFixed(5))

function cable(layer, a, b, green, destination) {
  const slack = Math.min(134, Math.max(a.y, b.y) + 9 + Math.abs(a.x - b.x) * .24)
  const d = `M${a.x} ${a.y} C${a.x} ${slack} ${b.x} ${slack} ${b.x} ${b.y}`
  const color = green ? '#33e1af' : '#ffa043'
  const group = svg('g', { 'data-to': destination })
  for (const [stroke, width] of [['#15181b', 2.2], [color, 1.35], ['#ffffff66', .32]])
    group.append(svg('path', { d, fill: 'none', stroke, 'stroke-width': width }))
  for (const point of [a, b]) {
    group.append(svg('circle', { cx: point.x, cy: point.y, r: 2.45, fill: color, stroke: '#17191b', 'stroke-width': .6 }),
      svg('circle', { cx: point.x, cy: point.y, r: 1.1, fill: '#363b3e', stroke: '#ffffff88', 'stroke-width': .35 }))
  }
  layer.append(group)
}

// Only the host may advance the patch. Gestures hold their starting snapshot
// until release. The SVG, sheet and file all follow the acknowledged state.
export function activate(root) {
  const find = name => root.querySelector('.pg-' + name)
  const row = find('row'), scroll = find('scroll'), editor = find('editor'), sheet = find('sheet')
  const templates = find('faces')
  const faces = new Map([...row.children, ...templates.children].map(node => [node.dataset.model, node]))
  const status = element('span', { role: 'status' })
  const say = message => { status.textContent = message }
  let initial = lessons[0].rack
  try {
    const saved = localStorage.getItem(storageKey)
    if (saved !== null) initial = openPatch(saved)
  } catch { say('Could not restore this browser’s patch. Open a file or use the lesson.') }
  const audio = mountRack(initial, { notes: true })
  const active = () => audio.state.active
  const events = new AbortController()
  const print = matchMedia('print')
  const ports = new Map()
  const wires = svg('svg', { class: 'pg-wires', 'aria-hidden': true })
  // Only the moving cable escapes the rack's scrolling viewport.
  const overlay = svg('svg', { class: 'pg-tether', 'aria-hidden': true })
  let rangeDrag
  let shown, gesture, selected, locked = false, hidden = false, zoom = 0, width
  let free = !guided(initial)
  const strip = element('div', { className: 'pg-notes' })
  const player = noteStrip(audio, strip, button, events.signal, say)

  const canvas = element('canvas', { width: 640, height: 90, ariaLabel: 'Monitor waveform' })
  const ctx = canvas.getContext('2d')
  audio.onScope(({ samples, frame, peak }) => {
    canvas.dataset.frame = frame
    canvas.dataset.peak = peak
    ctx.clearRect(0, 0, 640, 90)
    ctx.strokeStyle = '#65e3c0'
    ctx.lineWidth = 2
    ctx.beginPath()
    samples.forEach((value, index) => ctx.lineTo(index * 640 / samples.length, 45 - value * 178))
    ctx.stroke()
  })
  const phase = element('span', { role: 'status' })
  const play = button('Start audio', () => {
    cancel()
    if (['starting', 'running'].includes(audio.state.phase)) audio.stop()
    else audio.start().catch(failure)
  })
  const undo = button('Undo', () => transact(() => audio.undo(), 'Undid last edit.'))
  function loadLesson(choice) {
    audio.stop()
    free = false
    zoom = 0
    transact(async () => {
      const before = active()
      await audio.reset(choice.rack)
      // An equal graph has no host publication, but the view still changed.
      if (active() === before) render()
      scroll.scrollTo(0, 0)
      root.scrollIntoView({ block: 'start' })
    }, 'Lesson restored. Audio stopped.')
  }
  const reset = button('Reset patch', () => loadLesson(lessons[active().version - 1]))
  find('transport').append(play, undo, reset, strip, phase, status)
  const hide = button('Hide cables', () => {
    cancel()
    hidden = !hidden
    hide.textContent = hidden ? 'Show cables' : 'Hide cables'
    draw()
  })
  const lock = button('Lock cables', () => {
    cancel()
    locked = !locked
    lock.textContent = locked ? 'Unlock cables' : 'Lock cables'
    render()
  })
  const unplug = button('Unplug', () => {
    if (selected?.old) connect(selected, null)
    else say('Choose a connected input first.')
  })
  unplug.className = 'pg-unplug'
  function scale() {
    const fit = Math.min(4.5, (scroll.clientWidth - 16) / width)
    // Leave room for fingers. Fit is an explicit overview on small screens.
    const size = zoom || (active().version === 2 && zoom !== null ? Math.max(3.8, fit) : fit)
    row.style.fontSize = Math.max(.15, size) + 'px'
  }
  const resize = new ResizeObserver(scale)
  const magnify = factor => {
    zoom = factor ? Math.max(.15, Math.min(9, parseFloat(getComputedStyle(row).fontSize) * factor)) : null
    scale()
    if (!factor) scroll.scrollTo(0, 0)
  }
  find('tools').append(hide, lock, unplug, button('Cancel', () => cancel()),
    button('−', () => magnify(.8)), button('+', () => magnify(1.25)), button('Fit', () => magnify(0)))

  function failure(error) {
    if (error.name !== 'AbortError') say('Patch unchanged. ' + error.message)
  }
  async function transact(action, message) {
    cancel()
    try {
      await action()
      say(message)
      try { localStorage.setItem(storageKey, saveRack(active())) }
      catch { say(message + ' Browser storage unavailable. Save a file.') }
    } catch (error) {
      render()
      failure(error)
    }
  }
  function edit(change, message, before = active()) {
    return transact(() => audio.commit(editRack(before, rack => change(rack.sound, rack)), before), message)
  }

  function positionTether() {
    if (!gesture?.tip) return overlay.remove()
    // The static wires use panel millimetres. Map the captured pointer back
    // through the same transform, including rack zoom and page/rack scrolling.
    const matrix = wires.getScreenCTM()
    if (!matrix || !matrix.a) return
    const { anchor, tip } = gesture
    if (!overlay.isConnected) root.append(overlay)
    const layer = svg('g', {})
    const transform = overlay.getScreenCTM().inverse().multiply(matrix)
    layer.transform.baseVal.initialize(overlay.createSVGTransformFromMatrix(transform))
    cable(layer, ports.get(anchor), tip.matrixTransform(matrix.inverse()), green(anchor), 'preview')
    overlay.replaceChildren(layer)
  }
  function draw() {
    wires.replaceChildren()
    for (const { from, to } of active().sound.cables) {
      if (print.matches || (!hidden && to !== gesture?.old)) cable(wires, ports.get(from), ports.get(to), green(from), to)
    }
    positionTether()
    for (const [id, port] of ports) {
      port.node.classList.toggle('pg-ready', !!selected && compatible(selected, id))
      port.node.classList.toggle('pg-picked', id === selected?.id)
      port.node.disabled = locked
    }
  }
  function cancel(message = '') {
    rangeDrag?.restore()
    rangeDrag = null
    gesture?.restore?.()
    gesture = selected = null
    draw()
    say(message)
  }
  function pick(id) {
    const old = active().sound.cables.find(c => c.to === id)
    return { id, old: old?.to, anchor: old?.from ?? id, before: active() }
  }
  function compatible(source, id) {
    return ports.has(id) && ports.get(source.anchor).out !== ports.get(id).out &&
      !source.before.sound.cables.some(c => c.to === id)
  }
  function connect(source, id) {
    if (locked || !(id !== null ? compatible(source, id) : source.old)) return cancel('Drop cancelled. Patch unchanged.')
    const [from, to] = ports.get(source.anchor).out ? [source.anchor, id] : [id, source.anchor]
    edit(sound => {
      sound.cables = sound.cables.filter(c => c.to !== source.old)
      if (id) sound.cables.push({ from, to })
    }, id ? from + ' → ' + to : source.old + ' unplugged.', source.before)
  }
  function tap(id) {
    if (locked) return
    if (selected) return connect(selected, id)
    selected = pick(id)
    say(id + ' selected. Choose a marked jack' + (selected.old ? ' or Unplug.' : '.'))
    draw()
  }
  function begin(e, data) {
    if (!e.isPrimary || e.button || gesture || audio.state.pending) return
    e.currentTarget.setPointerCapture(e.pointerId)
    gesture = { ...data, pointer: e.pointerId, x: e.clientX, y: e.clientY }
  }
  function move(e) {
    const g = gesture
    if (!g || g.pointer !== e.pointerId) return
    if (!g.moved && Math.hypot(e.clientX - g.x, e.clientY - g.y) < 4) return
    g.moved = true
    if (g.adjust) return g.adjust(e)
    g.tip = new DOMPoint(e.clientX, e.clientY)
    if (selected === g) return positionTether()
    selected = g
    draw()
  }
  function release(e) {
    const g = gesture
    if (!g || g.pointer !== e.pointerId) return
    gesture = null
    if (g.adjust) return g.moved ? g.apply() : g.focus()
    if (!g.moved) return tap(g.id)
    const target = document.elementFromPoint(e.clientX, e.clientY)
    if (target === unplug) return connect(g, null)
    connect(g, target?.closest('[data-port]')?.dataset.port ?? '')
  }
  const options = { signal: events.signal }
  window.addEventListener('scroll', positionTether, { ...options, capture: true })
  window.addEventListener('resize', positionTether, options)
  const geometry = new ResizeObserver(positionTether)
  geometry.observe(row)
  window.addEventListener('pointerup', e => {
    if (rangeDrag?.pointer === e.pointerId) rangeDrag = null
  }, options)
  window.addEventListener('pointercancel', e => {
    if (rangeDrag?.pointer === e.pointerId) cancel('Cancelled.')
  }, options)
  print.addEventListener('change', () => draw(), options)
  // Leave native touch scrolling on the panel background. A mouse can
  // also grab the rail to pan a zoomed rack in either axis.
  scroll.addEventListener('pointerdown', e => {
    if (e.pointerType !== 'mouse' || e.button || e.target.closest('button')) return
    const x = scroll.scrollLeft, y = scroll.scrollTop
    scroll.setPointerCapture(e.pointerId)
    scroll.onpointermove = move => {
      scroll.scrollLeft = x + e.clientX - move.clientX
      scroll.scrollTop = y + e.clientY - move.clientY
    }
    scroll.onlostpointercapture = () => { scroll.onpointermove = null }
  }, options)
  row.addEventListener('pointermove', move, options)
  row.addEventListener('pointerup', release, options)
  for (const type of ['lostpointercapture', 'pointercancel'])
    row.addEventListener(type, e => { if (gesture?.pointer === e.pointerId) cancel('Cancelled.') }, options)
  window.addEventListener('keydown', e => { if (e.key === 'Escape') cancel('Stopped.') }, options)
  window.addEventListener('blur', () => cancel(), options)

  function hotspot(face, part, panel, name) {
    const node = button('', null)
    node.className = 'pg-hit'
    node.title = node.ariaLabel = name
    node.style.left = part.x / panel.width * 100 + '%'
    node.style.top = part.y / panel.height * 100 + '%'
    face.append(node)
    return node
  }
  function controls(m, face, panel, model) {
    const box = element('div', { className: 'pg-controls' })
    for (const [key, p] of Object.entries(model.params)) {
      const addr = m.id + '.' + key
      const part = panel.bindings[key]
      const hit = hotspot(face, part, panel, addr)
      hit.dataset.param = addr
      const value = m.params[key]
      const unit = ['s', 'Hz'].includes(p.unit) ? ' ' + p.unit : ''
      const range = element('input', { type: 'range', min: 0, max: 1, step: 'any', ariaLabel: addr })
      const output = element('output')
      const shape = face.querySelector('[data-part="' + part.ref + '"]')
      const base = shape.getAttribute('transform')
      const slider = part.kind === 'slider'
      if (slider) hit.style.height = '34em'
      function preview(v) {
        const t = fraction(v, p)
        output.textContent = v + unit
        range.value = t
        range.setAttribute('aria-valuetext', output.textContent)
        if (slider) {
          // The 38 mm cutout surrounds a 30 mm PTL30 stroke. Subtract
          // the lever's illustrated rest position in the shared Hardware art.
          const offset = (.5 - t) * 30 - Number(shape.querySelector('circle').getAttribute('cy'))
          for (const item of shape.querySelectorAll('circle, rect + path, rect ~ rect'))
            item.setAttribute('transform', 'translate(0 ' + offset + ')')
        } else shape.setAttribute('transform', base + ' rotate(' + (t * 280 - 140) + ')')
      }
      preview(value)
      const apply = v => edit(sound => {
        sound.modules.find(item => item.id === m.id).params[key] = v
      }, addr + ' set to ' + v + unit)
      const adjust = e => {
        if (['ArrowUp', 'ArrowRight', 'ArrowDown', 'ArrowLeft'].includes(e.key)) {
          e.preventDefault()
          const step = (e.shiftKey ? .001 : .01) * (['ArrowUp', 'ArrowRight'].includes(e.key) ? 1 : -1)
          apply(fromFraction(Math.max(0, Math.min(1, fraction(value, p) + step)), p))
        }
      }
      // Native sliders may keep emitting input and a final change after
      // Escape. Ignore that drag through release, retaining native focus.
      let cancelled = false
      range.onpointerdown = e => {
        if (!e.isPrimary || e.button) return
        cancelled = false
        rangeDrag = { pointer: e.pointerId, restore() { cancelled = true; preview(value) } }
      }
      hit.onkeydown = adjust
      range.onkeydown = e => {
        if (['Home', 'End', 'PageUp', 'PageDown'].includes(e.key)) cancelled = false
        adjust(e)
      }
      range.oninput = () => preview(cancelled ? value : fromFraction(range.valueAsNumber, p))
      range.onchange = () => cancelled ? preview(value) : apply(fromFraction(range.valueAsNumber, p))
      hit.onclick = e => { if (!e.detail) range.focus() }
      hit.onpointerdown = e => begin(e, {
        adjust: event => {
          const t = fraction(value, p) + (e.clientY - event.clientY) / (event.shiftKey ? 1400 : 140)
          preview(fromFraction(Math.max(0, Math.min(1, t)), p))
        },
        apply: () => apply(fromFraction(range.valueAsNumber, p)), restore: () => preview(value), focus: () => range.focus(),
      })
      const resetOne = button('↺', () => apply(p.default))
      resetOne.ariaLabel = 'Reset ' + addr
      box.append(element('div', { className: 'pg-control' }, p.label, range, output, resetOne))
    }
    return box
  }

  function moduleActions(m, i, count) {
    function moveBy(delta) {
      edit(sound => {
        const [item] = sound.modules.splice(i, 1)
        sound.modules.splice(i + delta, 0, item)
      }, 'Moved ' + m.id)
    }
    const left = button('←', () => moveBy(-1)), right = button('→', () => moveBy(1))
    left.disabled = !i
    right.disabled = i === count - 1
    const copy = button('Duplicate', () => edit(sound => {
      sound.modules.splice(i + 1, 0, { ...structuredClone(m), id: fresh(m.model) })
    }, 'Copied settings to an independent module.'))
    const remove = button('Remove', () => edit((sound, rack) => {
      const owns = addr => addr?.startsWith(m.id + '.')
      sound.modules.splice(i, 1)
      sound.cables = sound.cables.filter(c => !owns(c.from) && !owns(c.to))
      if (owns(sound.monitor)) sound.monitor = null
      if (rack.view) rack.view.positions = rack.view.positions.filter(pos => pos.id !== m.id)
      if (rack.bindings) rack.bindings = rack.bindings.filter(b => !owns(b.target))
    }, 'Removed ' + m.id + ' and its connections.'))
    return block(left, right, copy, remove)
  }
  function fresh(model) {
    let n = 1
    const prefix = short(model).toLowerCase()
    while (active().sound.modules.some(m => m.id === prefix + n)) n++
    return prefix + n
  }
  function guidedRoutes(sound) {
    const route = to => sound.cables.find(c => c.to === to)?.from
    function choice(text, from, to, current) {
      const node = button(text, () => edit(s => {
        s.cables = s.cables.filter(c => from === 'motion.env'
          ? !(c.from === from && ['tone.fold-cv', 'tone.bias-cv'].includes(c.to))
          : c.to !== to)
        if (to) s.cables.push({ from, to })
      }, to ? from + ' → ' + to : 'Envelope disconnected.'))
      node.setAttribute('aria-pressed', current)
      node.disabled = locked || (to && route(to) && route(to) !== from && from === 'motion.env')
      return node
    }
    const env = to => route('tone.' + to) === 'motion.env'
    return [
      element('strong', {}, '1 · Choose a wave'),
      block(...['sin', 'tri', 'saw', 'pul'].map(k =>
        choice(k.toUpperCase(), 'source.' + k, 'tone.in', route('tone.in') === 'source.' + k))),
      element('strong', {}, '2 · Move the green ENV plug'),
      block(...['fold-cv', 'bias-cv'].map(k => choice(k.toUpperCase().replace('-', ' '), 'motion.env', 'tone.' + k, env(k))),
        choice('Unplug ENV', 'motion.env', null, !env('fold-cv') && !env('bias-cv'))),
      element('div', {}, [env('fold-cv') && 'Depth controls how far the loop folds the peaks.',
        env('bias-cv') && 'The loop shifts the wave off centre, making the folds uneven.'].filter(Boolean).join(' ') ||
        'ENV no longer sweeps either CV input.'),
      element('strong', {}, '3 · Shape the movement'),
    ]
  }

  // The same hit handling serves module jacks and software sources. The
  // latter sit above the row and never change a face's width or origin.
  function addPort(id, node, out, x, y, list) {
    const connected = active().sound.cables.some(c => c.to === id || c.from === id)
    const label = id + (out ? ' output' : ' input') + (connected ? ' connected' : '')
    node.title = node.ariaLabel = label
    node.dataset.port = id
    node.onpointerdown = e => begin(e, pick(id))
    node.onclick = e => { if (!e.detail) tap(id) }
    node.onkeydown = e => {
      if (!locked && e.key === 'Delete' && pick(id).old) connect(pick(id), null)
    }
    ports.set(id, { node, x, y, out })
    const item = button(label, () => tap(id))
    item.disabled = locked
    list.append(item)
  }

  function render() {
    const before = active()
    const { sound } = before
    const focus = [...root.querySelectorAll('button,input,select')].indexOf(document.activeElement)
    const previousScroll = scroll.scrollLeft
    shown = before
    const guide = guided(before)
    if (!guide) free = true
    const voice = before.version === 2
    root.classList.toggle('pg-voice', voice)
    row.replaceChildren()
    ports.clear()
    const side = find('lesson')
    side.replaceChildren(canvas)
    editor.replaceChildren()
    const total = sound.modules.reduce((sum, m) => sum + descriptorFor(m.model, m.revision).variant.hp, 0)
    const title = !free && guide ? guide.label : 'Free rack'
    sheet.replaceChildren(element('strong', {}, 'Patch sheet · 3U · ' + total + ' HP · ' + title))
    width = 0
    if (voice) {
      const caption = element('div', { className: 'pg-caption' },
        element('strong', {}, title), ' · ' + total + ' HP · Hold a note with a pointer, Space or Enter.',
        free ? '' : ' Release and compare mix.out with filter.lp.')
      side.append(caption)
      sheet.append(element('div', {}, 'Software strip · Notes 60 / 72 · pitch 0 / +1 V · gate 0 / +5 V · velocity 127 · CC1 starts at 0'))
    }
    if (!free && !voice) side.append(...guidedRoutes(sound))
    if (free) {
      const add = registry.map(({ variant, model }) => {
        const name = short(variant.model) + (model.revision === 2 ? (model.fixed.mode ? ' ASR' : ' 1V/OCT') : '')
        return button('Add ' + name, () => edit(s => {
          s.modules.push(createInstance(fresh(variant.model), variant.model, model.revision))
        }, 'Added ' + name))
      })
      if (!voice) side.append(element('strong', {}, 'Free rack'))
      side.append(block(...add))
      if (voice) {
        const send = value => audio.cc1(value).then(() => say('Sent CC1 ' + value), e => say(e.message))
        side.append(block('Send CC1', button('CC1 0', () => send(0)), button('CC1 127', () => send(127))))
      }
    }
    const monitor = element('select', { ariaLabel: 'Monitor' }, new Option('Silent', ''))
    const list = block()
    const refs = new Map()
    if (voice) {
      const rail = element('div', { className: 'pg-rail' })
      row.append(rail)
      Object.keys(sources).forEach((id, i) => {
        const x = 6 + 26 * i
        const node = hotspot(rail, { x, y: 7 }, { width: 106, height: 14 }, id)
        addPort(id, node, true, x, -8, list)
        const label = element('span', {}, id.slice(6).toUpperCase())
        label.style.left = x + 6 + 'em'
        rail.append(label)
      })
    }
    const settingsGrid = element('div', { className: 'pg-settings' })
    sound.modules.forEach((m, i) => {
      const { variant: { panel, hp }, model } = descriptorFor(m.model, m.revision)
      const face = faces.get(m.model).cloneNode(true)
      face.className = 'pg-face'
      const image = face.querySelector('img[data-src]')
      if (image) image.src = image.dataset.src
      face.dataset.instance = m.id
      row.append(face)
      if (free) face.append(element('span', { className: 'pg-id', textContent: m.id, title: m.id }))
      const title = short(m.model) + ' · ' + m.id + ' · ' + hp + ' HP'
      const knobs = controls(m, face, panel, model)
      if (m.fixed.mode && (free || voice)) knobs.prepend(element('div', {}, 'MODE · ' + m.fixed.mode.toUpperCase() + ' · Linear'))
      if (m.model === 'tzdm-b-mult') knobs.append('IN B copies A until you patch B.')
      if (free) editor.append(element('div', { className: 'pg-module' },
        element('strong', {}, title), moduleActions(m, i, sound.modules.length), knobs))
      else if (voice) settingsGrid.append(element('div', { className: 'pg-module' }, element('strong', {}, title), knobs))
      else side.append(knobs)
      const settings = Object.entries({ ...m.fixed, ...m.params }).map(([k, v]) =>
        k + ' ' + v + (k === 'hz' ? ' Hz' : ['rise', 'fall'].includes(k) ? ' s' : ''))
      sheet.append(element('div', {}, [title, ...settings].join(' · ')))
      for (const [key, port] of Object.entries(model.ports)) {
        const id = m.id + '.' + key, part = panel.bindings[key], out = port.direction === 'out'
        refs.set(id, short(m.model) + ' ' + part.name + ' ' + part.ref)
        addPort(id, hotspot(face, part, panel, id), out, width + part.x, part.y, list)
        if (out) monitor.add(new Option(id, id))
      }
      width += panel.width
    })
    if (!width) {
      width = 100
      side.append('Empty rack. Add a module or undo.')
    }
    row.style.width = width + 'em'
    row.style.setProperty('--print-size', Math.min(3, 590 / Math.max(width, 106)) + 'px')
    wires.setAttribute('viewBox', '0 0 ' + width + ' 128.5')
    row.append(wires)
    scale()
    scroll.scrollLeft = previousScroll
    draw()
    monitor.value = sound.monitor ?? ''
    monitor.onchange = () => edit(s => { s.monitor = monitor.value || null }, 'Monitor changed.')
    const choices = block()
    if (!free) choices.append(button('Edit in free rack', () => { cancel(); free = true; render() }))
    for (const choice of lessons) {
      if (choice !== guide || free) choices.append(button(choice.label, () => loadLesson(choice)))
    }
    side.append(choices, block('Monitor', monitor))
    if (!free && voice) editor.append(settingsGrid)
    const instructions = element('div', {}, 'Drag a ringed jack or choose two jacks in either order. Move a connected input to another input or drop on Unplug. Unmarked parts are fixed. Drag controls vertically or use arrows. Hold Shift for fine steps.')
    editor.append(instructions, list)
    for (const { from, to } of sound.cables) {
      const remove = button('Disconnect ' + to, () => connect(pick(to), null))
      remove.disabled = locked
      const detail = voice ? ' · ' + (refs.get(from) ?? 'Software') + ' → ' + refs.get(to) : ''
      sheet.append(block(from + ' → ' + to + detail, remove))
    }
    const output = sound.monitor
    sheet.append(element('div', {}, 'Monitor · ' + (output ?? 'silent') + (voice && output ? ' · ' + refs.get(output) : '')),
      element('div', {}, free ? '' : voice
        ? 'For lesson 02 use a linear ASR, buffered split, low-pass filter and CV mixer. Keep LEVEL 1 at zero for silence between notes.'
        : 'Substitutions · Use an oscillator, linear looping envelope and wavefolder with drive and offset CV. Match levels by ear.'),
      block(button('Save JSON', download), button('Open JSON', () => file.click()), file, button('Print patch', () => window.print())))
    if (focus >= 0 && !root.contains(document.activeElement))
      root.querySelectorAll('button,input,select')[focus]?.focus({ preventScroll: true })
  }

  function download() {
    const url = URL.createObjectURL(new Blob([saveRack(active())], { type: 'application/json' }))
    element('a', { href: url, download: 'tzdm-rack.json' }).click()
    setTimeout(() => URL.revokeObjectURL(url), 30000)
  }
  const file = element('input', { type: 'file', accept: '.json,application/json', hidden: true })
  file.onchange = async () => {
    const [source] = file.files
    file.value = ''
    if (!source) return
    const before = active()
    await transact(async () => {
      if (source.size > limits.bytes) throw new Error('File exceeds 32 KiB.')
      const text = new TextDecoder('utf-8', { fatal: true }).decode(await source.arrayBuffer())
      await audio.commit(text, before)
      player.clear()
      free = !guided(active())
      zoom = 0
      render()
      scroll.scrollTo(0, 0)
    }, 'Patch opened.')
  }

  function update(state) {
    player.update(state)
    play.textContent = ({ running: 'Stop', starting: 'Stop', error: 'Retry audio', stopped: 'Start audio' })[state.phase]
    phase.textContent = state.phase + (state.sampleRate ? ' · ' + state.sampleRate + ' Hz' : '') +
      (state.error ? ' · ' + state.error : '')
    undo.disabled = state.pending || !state.undo.length
    if (state.phase !== 'running') {
      ctx.clearRect(0, 0, 640, 90)
      delete canvas.dataset.frame
      delete canvas.dataset.peak
    }
    if (shown !== state.active) render()
    else if (state.phase === 'stopped' || state.phase === 'error') cancel()
  }
  update(audio.state)
  audio.subscribe(update)
  resize.observe(scroll)
  return () => {
    events.abort()
    resize.disconnect()
    geometry.disconnect()
    overlay.remove()
    audio.dispose()
  }
}
