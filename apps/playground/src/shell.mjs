import { chrome, initialLocale } from './chrome.mjs'
import { inspector, docking } from './inspector.mjs'
import { guestProject, customized, presentation, encodeProject, decodeProject } from './project.mjs'
import { cableEditor } from './cables.mjs'
import { chooseLesson, emptyRack, examples, launch, lessons, patchTitle } from './lessons.mjs'
import { limits } from '@tzdm/contracts/rack-v3'
import { createSession, guestInput } from '@tzdm/editor/session'
import { adjust } from '@tzdm/editor/commands'
import { createAudioPort } from '@tzdm/web-audio/session'
import { receiverRuntime } from '@tzdm/engine/compile-receivers'
import { readings } from './readings.mjs'
import { nominal } from './diagram.mjs'
import { byId, projections, valueText } from './rack.mjs'
import { pickup, plugs } from './plugs.mjs'
import { placement } from './placement.mjs'
import { moduleMenu } from './modules.mjs'
import { gestures } from './gestures.mjs'
import { notes } from './notes.mjs'

// The rack handles its own touch drags. Keep the shell inside the browser's
// visible area so a page zoom never requires panning through the rack.
function sizePage() {
  const { scale, offsetLeft, offsetTop, width, height } = visualViewport
  const { body } = document
  body.classList.toggle('page-zoom', scale > 1)
  if (scale <= 1) return
  body.style.setProperty('--page-x', offsetLeft + 'px')
  body.style.setProperty('--page-y', offsetTop + 'px')
  body.style.setProperty('--page-width', width + 'px')
  body.style.setProperty('--page-height', height + 'px')
}
if (window.visualViewport) {
  visualViewport.addEventListener('resize', sizePage)
  visualViewport.addEventListener('scroll', sizePage)
  sizePage()
}

initialLocale()
const route = launch(location.search)
const provenance = new WeakMap()
const storage = {
  getItem: key => localStorage.getItem(key),
  removeItem: key => localStorage.removeItem(key),
  setItem: (key, text) => localStorage.setItem(key, text),
}
let recoveryNotice
const session = createSession({ presentation: presentation(storage, warning => { recoveryNotice = warning }), audio: createAudioPort({ runtime: receiverRuntime }), storage,
  initial: route.initial, fallback: route.fallback, now: () => performance.now(), onError: reportError })
if (route.initial) provenance.set(session.state.source, lessons.find(l => l.input === route.initial))
const view = projections(session, PANEL_INDEX)
const meters = readings(session, view, error)
const keys = notes(session, error)
const stage = byId('stage'), sheet = byId('sheet'), items = byId('items')
const power = byId('power'), canvas = byId('strip').querySelector('canvas')
const ctx = canvas.getContext('2d')
let scopeFrame, scopeSamples
const fine = () => byId('fine').ariaPressed === 'true'
const wiring = plugs(session, view, { say, error, dismiss })
const refreshDock = docking(sheet)
const details = inspector(session, PANEL_INDEX, { show, el, button, actions, command, problem, byId, refreshDock })
const modulesUI = moduleMenu(session, PANEL_INDEX, { details, show, el, button, actions, command, partList, otherView })
const cables = cableEditor({ session, view, show, el, button, actions, command, dismiss })
const input = gestures(session, view, { cable: cables.open, placing: placement(session, view, say), context, select, edit, reset, error, fine, dismiss, plugs: wiring, tap, disambiguate })
let selected, returnWidth, returnTo, message, lastRevision, previousPhase, previousView, previousGesture, previousSource
const state = () => session.state
const locked = () => state().pending || ['plug', 'move', 'position'].includes(state().gesture?.kind) || state().audio.phase === 'starting'

function error(reason) {
  if (reason?.name === 'AbortError') return
  const text = reason?.code === 'LOCKED' ? 'Unlock cables to change wiring or patches' : reason?.message || 'Action unavailable'
  if (!sheet.hidden) problem(text)
  else say(text)
}

function problem(text) {
  byId('problem').textContent = text
  sheet.scrollTop = 0
}

function say(text) {
  message = text
  feedback()
}

function updateText(node, text) {
  if (node.textContent !== text) node.textContent = text
}

function recoveryAction(s) {
  return s.mode === 'physical' && customized(s.ui, s.active) ? 'Download project' : 'Download JSON'
}
function feedback() {
  const s = state()
  const status = s.mode === 'legacy' ? 'Legacy playback · read only'
    : s.storageError === 'REPLACE' ? 'Unsaved · Save locally to replace the previous rack'
    : s.storageError ? (message?.startsWith('Save failed') ? 'Unsaved' : 'Unsaved · ' + recoveryAction(s)) : s.recovery ? 'Local copy protected' : s.cablesLocked ? 'Cables locked' : ''
  let value = ''
  if (selected?.param) value = selected.part.spec.label + ' · ' + selected.hit.ariaValueText
  else if (selected?.part.spec?.direction) value = selected.part.address + ' · ' + selected.reason
  else if (selected) value = selected.part.name + ' · ' + selected.reason
  const silent = s.audio.muted ? 'Muted · Resume when ready'
    : s.audio.phase === 'running' && !s.active.sound.monitor
    ? s.active.sound.modules.length ? 'Silent · Choose a monitor output' : 'Silent · Add a module' : ''
  const detail = s.pending ? 'Applying…' : message || value || silent
  updateText(byId('message'), [status, detail !== status && detail].filter(Boolean).join(' · '))
  byId('inspect').hidden = !selected || s.gesture?.kind === 'plug'
  byId('cancel').hidden = !s.gesture
  byId('feedback').hidden = !byId('message').textContent && !selected && !s.gesture
}

function select(item, module) {
  selected = item
  view.mark(item)
  view.highlight(item?.part.address ?? null)
  const key = item?.part.address ?? item?.module ?? module ?? null
  if (state().mode === 'physical' && state().selection !== key) session.select(key)
  say('')
}

function focusPart(item, centre = false) {
  const focused = document.activeElement === item.hit
  item.hit.focus({ preventScroll: true })
  // A fresh focus already reveals the control in the shared focusin handler.
  if (centre || focused) view.reveal(item.hit, centre)
}

async function switchView(name, module, centre = false) {
  if (name === state().view) return
  dismiss(false)
  // Clear pointer ownership first. The session cancels any live audition
  // and waits for restoration, but never resubmits an edit awaiting a reply.
  input.clear()
  try {
    await session.switchView(name)
    const id = module ?? (!selected && state().selection)
    const face = view.face(id)
    if (face) {
      // Keep the module selected. Its first control has a different identity
      // and zooming in on it would overwrite the other view's camera.
      const target = face.querySelector('.node-head') ?? face
      select(null, id)
      target.focus({ preventScroll: true })
      view.reveal(target, !!module)
    } else if (selected) focusPart(selected, centre)
    else stage.focus({ preventScroll: true })
  } catch (reason) { error(reason) }
}
function otherView(module, centre = false) {
  return switchView(state().view === 'rack' ? 'diagram' : 'rack', module, centre)
}
function revealActions(item) {
  const rack = state().view === 'rack'
  return actions(button(rack ? 'Show on panel' : 'Show on node', () => {
    dismiss(false)
    focusPart(item, true)
  }), button(rack ? 'Show in Diagram' : 'Show in Rack', () => otherView(null, true)))
}

function dismiss(restore = true) {
  if (sheet.hidden) return
  cables.cancel()
  if (sheet.classList.contains('inspector')) {
    sheet.style.removeProperty('height')
    sheet.style.removeProperty('width')
  }
  sheet.hidden = true
  sheet.classList.remove('choosing', 'inspector', 'half', 'minimized')
  if (wiring.picking) wiring.pick(null)
  updateCC = undefined
  meters.close()
  if (restore) {
    // A placement rebuilds the layout while the sheet still owns focus.
    // Follow the invoking instance, including when its old title is detached.
    const id = returnTo?.matches('button.node-head') && returnTo.closest('.face')?.dataset.instance
    const resizedAdd = returnTo === byId('add') && returnWidth !== innerWidth
    const target = !resizedAdd && returnTo?.isConnected && !returnTo.closest('[hidden]') ? returnTo : view.face(id)?.querySelector('.node-head') ?? stage
    target.focus({ preventScroll: true })
    // A responsive header can hide the invoker while its sheet is open.
    if (document.activeElement !== target) stage.focus({ preventScroll: true })
    else if (view.items.has(target)) view.reveal(target)
  }
}

function show(heading, content, origin, compact = false, anchor) {
  if (['plug', 'move', 'position'].includes(state().gesture?.kind)) input.cancel()
  const previous = sheet.hidden ? document.activeElement : returnTo
  dismiss(false)
  returnTo = origin ?? previous
  returnWidth = innerWidth
  byId('heading').textContent = heading
  byId('problem').textContent = ''
  items.replaceChildren(...content)
  sheet.classList.toggle('choosing', compact)
  sheet.hidden = false
  sheet.style.removeProperty('left')
  sheet.style.removeProperty('top')
  if (anchor) {
    const rect = stage.getBoundingClientRect()
    const left = anchor.x - rect.left + 8
    const top = anchor.y - rect.top - 28
    sheet.style.left = 'clamp(8px, ' + left + 'px, 100% - ' + (sheet.offsetWidth + 8) + 'px)'
    sheet.style.top = 'clamp(8px, ' + top + 'px, 100% - ' + (sheet.offsetHeight + 8) + 'px)'
  }
  refreshDock()
  sheet.scrollTop = 0
  const focus = items.querySelector('input:enabled,button:enabled,a') ?? byId('close')
  focus.focus({ preventScroll: true })
  if (focus instanceof HTMLInputElement) focus.select()
  if (focus.getBoundingClientRect().bottom > sheet.getBoundingClientRect().bottom)
    focus.scrollIntoView({ block: 'nearest' })
}

function el(tag, text = '') {
  const node = document.createElement(tag)
  node.textContent = text
  return node
}
function button(label, click, disabled = false) {
  const node = el('button', label)
  node.type = 'button'
  node.disabled = disabled
  node.onclick = click
  return node
}
function actions(...nodes) {
  const row = el('div')
  row.className = 'actions'
  row.append(...nodes)
  return row
}
function link(label, href) {
  const node = el('a', label)
  node.href = href
  return node
}

async function command(action, ticket) {
  let restore
  try {
    restore = view.prepare(action)
    await session.dispatch(action, ticket)
    dismiss()
    say('')
  } catch (reason) {
    restore?.()
    error(reason)
  }
}
function edit({ module: id, part }, value) {
  return command({ type: 'set', id, key: part.id, value })
}
function reset({ module: id, part }) {
  return command({ type: 'default', id, key: part.id })
}
function toggleFine() {
  byId('fine').ariaPressed = !fine()
}
function choiceEditor(item) {
  const { spec, address, name } = item.part
  show(item.label, [
    ...spec.values.map((name, value) => {
      const option = button(name.toUpperCase(), () => edit(item, value))
      option.ariaPressed = item.value === value
      return option
    }),
    el('p', address + ' · Drag vertically or use the arrow keys.'),
    ...(name === 'SYNC' ? [el('p', 'SOFT is unavailable · no measured behaviour')] : []),
    revealActions(item), button('Macro binding', () => binding(item)), button('Help', help),
  ], item.hit)
}
function valueEditor(item) {
  const { spec } = item.part
  if (spec.type === 'choice') return choiceEditor(item)
  const field = el('input')
  field.type = 'text'
  field.inputMode = 'decimal'
  field.ariaLabel = spec.label + ' in ' + spec.unit
  field.setAttribute('aria-describedby', 'problem')
  field.value = item.value
  const form = el('form')
  const apply = el('button', 'Apply')
  apply.className = 'apply'
  function read() {
    let text = field.value.trim()
    if (text.toLowerCase().endsWith(spec.unit.toLowerCase())) text = text.slice(0, -spec.unit.length).trim()
    if (!/^[+-]?(?:\d+\.?\d*|\.\d+)(?:e[+-]?\d+)?$/i.test(text) ||
        !(Number(text) >= spec.min && Number(text) <= spec.max)) {
      field.setAttribute('aria-invalid', 'true')
      problem('Enter ' + spec.min + ' to ' + spec.max + ' ' + spec.unit + '.')
      field.focus({ preventScroll: true })
      return
    }
    field.removeAttribute('aria-invalid')
    byId('problem').textContent = ''
    return Number(text)
  }
  form.onsubmit = e => {
    e.preventDefault()
    const value = read()
    if (value !== undefined) edit(item, value)
  }
  function step(delta) {
    const value = read()
    if (value !== undefined) field.value = adjust(spec, value, delta, fine())
  }
  const slow = button('Fine', () => { toggleFine(); slow.ariaPressed = fine() })
  slow.ariaPressed = fine()
  form.append(el('label', spec.min + ' – ' + spec.max + ' ' + spec.unit + ' · ' + spec.taper), field,
    actions(button('Decrease', () => step(-.01)), slow, button('Increase', () => step(.01))),
    actions(button('Reset · ' + valueText(spec.default, spec), () => reset(item)), apply))
  const rows = [form, el('p', item.part.address + ' · Drag vertically. Hold Shift for fine adjustment.')]
  const modulator = [...view.ports.values()].find(({ part, module }) =>
    module === item.module && ([part.spec.response?.addTo, part.spec.response?.scales].includes(item.part.id) ||
      (part.spec.response?.voltsPerOctave && item.part.id === 'hz')) &&
    state().active.sound.cables.some(c => c.to === part.address))
  const live = el('p')
  if (modulator) {
    rows.push(el('p', 'Saved setting · ' + valueText(item.value, spec)),
      el('p', 'Modulation at ' + modulator.part.address), live)
  }
  rows.push(revealActions(item), button('Macro binding', () => binding(item)), button('Help', help))
  show(item.label, rows, item.hit)
  if (modulator) meters.inspect(modulator.part.address, live)
}

function binding(item) {
  const { macros } = state().active.bindings
  const rows = [el('p', 'Choose an empty macro slot or remove this binding. This only records the target in the patch.')]
  for (let slot = 1; slot <= limits.macros; slot++) {
    const existing = macros.find(m => m.slot === slot)
    const bound = existing?.target === item.part.address
    const label = bound ? 'Unbind' : existing ? existing.target ?? 'Orphaned' : 'Bind'
    const target = bound ? null : item.part.address
    rows.push(button('Macro ' + slot + ' · ' + label, () => command({ type: 'macro', slot, target }), !!existing && !bound))
  }
  show(item.label, rows, item.hit)
}

function disambiguate(choices) {
  show('Choose a plug', choices.map(item => button(item.hit.ariaLabel, () => context(item))))
}

function reviewMove(start, edge) {
  if (start.revision !== state().revision || state().gesture || locked()) return problem('Rack changed · Select the jack again')
  const source = start.direction === 'in'
  const oldEnd = source ? edge.from : edge.to
  const ticket = session.capture()
  show(source ? 'Replace driver?' : 'Move destination?', [
    el('p', 'Now · ' + edge.from + ' → ' + edge.to),
    el('p', 'After · ' + (source ? start.address : edge.from) + ' → ' + (source ? edge.to : start.address)),
    el('p', oldEnd + ' will be free. This keeps ' + edge.id + '.'),
    button('Cancel', () => picker(start)),
    button(source ? 'Replace driver' : 'Move destination',
      () => command({ type: 'movePlug', id: edge.id, oldEnd, end: start.address }, ticket)),
  ], start.item.hit)
}

function picker(start) {
  if (start.revision !== state().revision) return problem('Rack changed · Select the jack again')
  const { free, occupied } = start.choices(view.ports)
  const side = start.direction.toUpperCase()
  const rows = [el('h3', start.address + ' · Free ' + side + ' · ' + free.length)]
  function describe(choice, description) {
    const entry = el('div')
    entry.className = 'destination'
    choice.ariaDescription = description
    entry.append(choice, el('small', description))
    rows.push(entry)
  }
  if (!free.length) rows.push(el('p', occupied.length ? 'No free ' + side + '. Each jack takes one plug.'
    : 'No other active ' + side + ' in this rack. Add a module or check its revision.'))
  const modules = new Map(state().active.sound.modules.map(m => [m.id, m]))
  for (const { part, module } of free) {
    const { label, normalV, normalFrom, response } = part.spec
    const normal = normalFrom ? 'Normal from ' + module + '.' + normalFrom :
      normalV !== undefined ? 'Normal ' + normalV + ' V' : ''
    const context = response?.scaleBy ? 'Set ' + response.scaleBy : response?.addTo ? 'Modulates ' + response.addTo
      : response?.scales ? 'Scales ' + response.scales : ''
    const name = modules.get(module)?.model.slice(5).toUpperCase() ?? 'Test'
    const choice = button(name + ' · ' + (label ?? part.name), () => wiring.submit(start, part.address))
    choice.append(el('span', part.address))
    choice.className = 'route'
    describe(choice, [nominal(part.spec, true), context, normal].filter(Boolean).join(' · '))
  }
  if (occupied.length) {
    rows.push(el('h3', 'Occupied ' + side + ' · ' + occupied.length))
    for (const { edge } of occupied) {
      const text = edge.from + ' → ' + edge.to
      if (start.cable) rows.push(el('p', text))
      else {
        const move = button(text, () => reviewMove(start, edge))
        describe(move, side === 'IN' ? 'Review driver change…' : 'Review destination change…')
      }
    }
  }
  const unavailable = [...view.items.values()].filter(({ part }) => part.kind === start.direction && !part.enabled)
  if (unavailable.length) {
    rows.push(button('Unavailable ' + side + ' · ' + unavailable.length, () => {
      const details = [button('Back to jacks', () => picker(start))]
      for (const m of modules.values()) {
        const group = unavailable.filter(item => item.module === m.id)
        if (!group.length) continue
        details.push(el('h3', m.id + ' · revision ' + m.revision),
          ...group.map(item => button(item.part.name + ' · ' + item.part.ref + ' · ' + item.reason, () => context(item))))
        if (side === 'IN') details.push(...modulesUI.upgradeAction(m.id))
      }
      show('Unavailable ' + side, details, start.item.hit)
    }))
  }
  rows.push(el('p', 'Any voltage can drive any free input. B-MULT splits a signal.'))
  show((start.cable ? 'Move ' : 'Choose ') + side, rows, start.item.hit)
}

function tap(item, first) {
  if (first) return wiring.submit(first, item.part.address)
  context(item, null, true)
}

function context(item, module, quick = false, point) {
  if (!item) {
    if (point && !module) {
      const panelId = document.elementFromPoint(point.x, point.y)?.closest('.layout-panel')?.dataset.layoutId
      if (panelId) return details.placed(state().ui.panels.find(p => p.id === panelId))
    }
    if (!module) return state().mode === 'physical' && state().view === 'rack'
      ? modulesUI.add(view.addPoint(point), stage) : menu()
    select(null, module)
    if (quick && state().mode === 'physical' && matchMedia('(max-width:760px), (max-width:1000px) and (max-height:500px)').matches)
      return details.inspect(state().active.sound.modules.find(m => m.id === module))
    return state().mode === 'physical' ? modulesUI.detail(module) : partList(module)
  }
  select(item)
  if (item.param) return valueEditor(item)
  const { part, reason } = item
  const rows = [el('p', reason)]
  if (part.group === 'params') rows.push(el('p', valueText(item.value, part.spec)))
  const port = part.spec?.direction && part.address
  const reading = el('p')
  if (!port && !part.enabled) rows.push(...modulesUI.upgradeAction(item.module, part.ref))
  if (port) {
    const start = pickup(state(), item)
    quick = quick && !start.blocked
    if (quick) {
      rows.length = 0
      rows.push(button('Choose jack', () => picker(start)))
    } else {
      const cables = state().active.sound.cables.filter(c => c.from === port || c.to === port)
      rows.push(el('p', port + ' · ' + nominal(part.spec)), ...cables.map(c => el('p', c.from + ' → ' + c.to)))
      if (item.loop) rows.push(el('p', 'Feedback cycle · one sample of delay per cable'))
      if (!cables.length) {
        const { normalFrom, normalV } = part.spec
        if (normalFrom) {
          const id = item.module + '.' + normalFrom
          rows.push(button('Follow normal from ' + id, () => { dismiss(false); focusPart(view.ports.get(id), true) }))
        } else rows.push(el('p', normalV === undefined ? 'Unpatched' : 'Normal · ' + normalV + ' V'))
      }
      rows.push(el('p', start.blocked || 'One plug per jack. B-MULT splits a signal.'))
      if (!start.blocked) rows.push(button(start.cable ? 'Move this end' : 'Connect', () => picker(start)))
      if (start.cable && state().mode === 'physical') {
        if (!start.blocked && part.spec.direction === 'out')
          rows.push(button('Move destination…', () => {
            if (start.revision !== state().revision) return problem('Rack changed · Select the jack again')
            picker(pickup(state(), view.ports.get(start.fixed)))
          }))
        rows.push(button('Follow ' + start.fixed, () => {
          dismiss(false)
          focusPart(view.ports.get(start.fixed), true)
        }))
        if (!start.blocked) rows.push(button('Unplug', () => wiring.submit(start, 'unplug')))
      }
    }
    if (!quick && part.group === 'outputs' && state().mode === 'physical') {
      const current = state().active.sound.monitor === port
      const tap = button(current ? 'Monitoring ' + port : 'Monitor this output',
        () => command({ type: 'monitor', address: port }))
      tap.ariaPressed = current
      rows.push(tap)
    }
    if (!quick && port === '@test.cc1') rows.push(button('Set CC1…', ccControl))
    rows.push(reading)
    if (quick) {
      show(item.label, rows, item.hit, true)
      wiring.pick(start)
    }
  }
  if (!quick) {
    rows.push(revealActions(item))
    show(item.label, rows, item.hit)
  }
  if (port) meters.inspect(port, reading)
}

function partList(module) {
  const rows = []
  for (const item of view.items.values()) {
    if (module && item.module !== module) continue
    const label = item.hit.dataset.port ? item.hit.ariaLabel :
      item.label + ' · ' + (item.param ? item.hit.ariaValueText : item.reason)
    rows.push(button(label, () => context(item)))
  }
  show(module ?? 'Controls & jacks', rows.length ? rows : [el('p', 'Empty rack')])
}

function choose() {
  show('Lessons', [...chooseLesson(PANEL_INDEX, button, replace),
    el('h3', 'Patch examples · digital sketches'),
    ...examples.map(({ title, description, input }) => {
      const choice = button(title, () => replace(input, undefined, false, location.search ? location.pathname : undefined))
      choice.append(el('small', description))
      return choice
    }),
    el('p', '01 loops. For 02, hold a note. Start with the volume low.'),
    ...lessons.map(({ id, input }) => {
      const json = link(id + ' · Original JSON', 'data:application/json;charset=utf-8,' + encodeURIComponent(input))
      json.download = 'tzdm-lesson-' + id + '.json'
      const route = link(id + ' · Lesson link', '?lesson=' + id)
      route.onclick = event => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return
        event.preventDefault()
        replace(input, undefined, false, route.search)
      }
      return actions(route, json)
    }),
    link('03 · Catch a voltage · Reading only', '/docs/playground/#patch-book')])
}

async function replace(input, ticket, confirm = false, query) {
  try { ticket ??= session.capture() } catch (reason) { return error(reason) }
  if (state().cablesLocked) return error(Error('Unlock cables before opening a patch'))
  if (state().dirty || confirm) {
    show(state().dirty ? 'Replace unsaved patch?' : input?.ui ? 'Open project?' : 'Start a new rack?', [button('Keep editing', () => dismiss()), button('Download JSON', download), projectDownload(),
      button('Replace patch', () => open(input, ticket, query))])
  } else await open(input, ticket, query)
}
async function open(input, ticket, query) {
  if (state().cablesLocked) return error(Error('Unlock cables before opening a patch'))
  try {
    await session.dispatch({ type: 'open', ...(input?.ui ? input : { input }) }, ticket)
    if (query && query !== location.search) {
      history.pushState(null, '', query)
      currentQuery = location.search
    }
    const fixture = [...lessons, ...examples].find(l => l.input === input)
    if (fixture) {
      provenance.set(state().source, fixture)
      updateTitle(state())
    }
    if (input === emptyRack || examples.includes(fixture)) {
      if (state().view !== 'rack') await switchView('rack')
      view.fit(true)
    }
    dismiss(false)
    stage.focus()
    say(state().mode === 'legacy' ? 'Download JSON to keep the original or Undo to go back.' : 'Opened · Save locally to keep')
  } catch (reason) { error(reason) }
}

function projectDownload() {
  return button('Download project', () => exportFile(encodeProject(state().active, state().ui), 'tzdm-project.json'), state().mode !== 'physical')
}
function download() { exportFile(session.exportText(), 'tzdm-rack.json') }
function exportFile(text, filename) {
  const node = link('Download', URL.createObjectURL(new Blob([text], { type: 'application/json' })))
  node.download = filename
  node.click()
  setTimeout(() => URL.revokeObjectURL(node.href), 1000)
}
byId('project').onchange = async e => {
  const file = e.target.files[0]
  e.target.value = ''
  if (!file) return
  try {
    const ticket = session.capture()
    if (file.size > 1024 * 1024) throw Error('Project exceeds 1 MiB')
    const project = decodeProject(new Uint8Array(await file.arrayBuffer()))
    await replace(project, ticket, true)
  } catch (reason) { error(reason) }
}
byId('file').onchange = async e => {
  const file = e.target.files[0]
  e.target.value = ''
  if (!file) return
  try {
    const ticket = session.capture()
    if (file.size > limits.bytes) throw new Error('Patch exceeds 128 KiB')
    await replace(new Uint8Array(await file.arrayBuffer()), ticket)
  } catch (reason) { error(reason) }
}

// A performance event, never a stored control. Display the requested value
// separately from the measured voltage and require an explicit send.
let updateCC
function ccControl() {
  const field = el('input')
  field.type = 'number'
  field.min = 0
  field.max = 127
  field.step = 1
  field.value = 0
  field.required = true
  field.ariaLabel = 'CC1 value'
  const status = el('p')
  status.setAttribute('role', 'status')
  const apply = button('Send CC1', () => send(field.valueAsNumber))
  const reset = button('Reset to 0', () => { field.value = 0; send(0) })
  let sending = false, result = ''
  function refresh() {
    const s = state()
    const reason = s.audio.phase !== 'running' ? 'Start audio to send CC1.'
      : s.audio.muted ? 'Muted · Resume to send CC1.'
      : s.pending || sending ? 'Waiting for audio…' : ''
    field.disabled = apply.disabled = reset.disabled = !!reason
    status.textContent = reason || result
  }
  async function send(value) {
    if (apply.disabled || !field.reportValidity()) return
    const focus = document.activeElement
    sending = true
    refresh()
    try {
      await session.cc1(value)
      result = 'Sent ' + value
    } catch (reason) {
      result = reason.message
    } finally {
      sending = false
      refresh()
      if (updateCC === refresh && document.activeElement === document.body) focus.focus({ preventScroll: true })
    }
  }
  refresh()
  show('CC1 · 0–127', [el('p', 'Patch @test.cc1 to an input. Send 0–5 V while playing. Performance values are not saved.'),
    field, actions(apply, reset), status])
  updateCC = refresh
}

function monitor() {
  const tap = state().active.sound.monitor
  function choice(address) {
    const option = button(address ?? 'Silent', () => command({ type: 'monitor', address }))
    option.ariaPressed = tap === address
    return option
  }
  const rows = [choice(null)]
  for (const { part } of view.items.values()) {
    if (part.group === 'outputs') rows.push(choice(part.address))
  }
  if (rows.length === 1) rows.unshift(el('p', 'No outputs yet. Add an OSC to hear a signal.'))
  else rows.unshift(el('p', 'Choose one OUT. Monitoring leaves its jack free. Start with volume low.'))
  if (tap) rows.push(button('Follow ' + tap, () => { dismiss(false); focusPart(view.ports.get(tap), true) }))
  show('Monitor output', state().mode === 'physical' ? rows : [el('p', 'Legacy playback · read only')])
}
function help() {
  show('Play the rack', [
    el('p', document.documentElement.lang === 'ja' ? 'OSC と FOLD を追加し、TRI を FOLD の IN にドラッグします。モニターで FOLD の OUT を選んで開始します。空白を長押しするか右クリックすると、その位置に追加できます。'
      : 'Add OSC and FOLD. Drag TRI to FOLD IN. Choose FOLD OUT in the monitor, then press Start. Right-click or hold empty space to add at that position.'),
    el('p', document.documentElement.lang === 'ja' ? '音量は小さくして始めてください。レッスン01は繰り返し再生します。02では指、スペース、Enter で音を押さえます。消音後は再開を押してください。Escape で音を止められます。'
      : 'Start with the volume low. Lesson 01 loops. For 02, hold a note with a finger, Space or Enter. Panic mutes the rack. Resume explicitly. Escape stops audio.'),
    el('p', document.documentElement.lang === 'ja' ? '操作できるつまみは上下にドラッグします。微調整または Shift で変化量が10分の1になります。つまみやスライダーをタップして値を入力するか、矢印、Home、End で変更できます。Delete またはつまみのダブルクリックで初期値に戻ります。'
      : 'Drag a marked control up or down. Fine or Shift gives one tenth travel. Tap a dial or slider cap for a value. Use arrows, Home, End or Delete to reset. Double-click a dial to reset.'),
    el('p', document.documentElement.lang === 'ja' ? '背景をドラッグするかマウスの中央ボタンで移動します。ピンチまたは＋と−で拡大・縮小します。F で全体表示、[ と ] でモジュール間を移動します。小さい部品は「操作と端子」から選べます。長押し、右クリック、Shift+F10 で操作を開きます。'
      : 'Pan on the background or with the middle button. Pinch or use + and − to zoom. Press F to fit or [ and ] to move between modules. For small targets, use Controls & jacks. Hold, right-click or press Shift+F10 for actions.'),
    el('p', document.documentElement.lang === 'ja' ? 'パネルの空白をドラッグして移動します。固定したパネルや隣の移動候補は琥珀色になります。「モジュール」の「移動」では矢印でHPを調整し、Enter で配置します。場所が足りなければ段を追加してください。'
      : 'Drag a blank face to move it. Amber marks locked panels or shifted neighbours. In Modules choose Move, use arrows for HP and Enter to place. Add a row for more space.'),
    el('p', document.documentElement.lang === 'ja' ? 'プラグを同じ向きの空き端子へドラッグできます。新しい配線は入出力間をドラッグするか両端を順にタップします。どの出力も空いている入力につなげます。色は音声、CV、ゲートの目安です。B-MULT で信号を分岐できます。古い版は利用できる端子が少ないため「モジュール」で版を切り替えてください。'
      : 'Drag either plug to a free jack of the same direction. From an empty jack, drag to the opposite direction or tap two jacks. Any OUT can feed any free IN. Colours suggest audio, CV or gate roles. B-MULT splits a source. An older module revision has fewer active jacks. Open Modules to switch it.'),
    el('p', document.documentElement.lang === 'ja' ? '斜線のある端子は使えません。レッスンの Patch lab や New inputs で試してください。メニューの「CC1の設定」で制御電圧を指定できます。'
      : 'A slash marks an unavailable jack. In Lessons, open Patch lab or New inputs to try them. Use More actions → Set CC1 for manual control voltage.'),
    el('p', document.documentElement.lang === 'ja' ? '端子で Enter を押して接続先を選びます。Delete、取り外し領域へのドロップ、またはプラグの操作で外せます。「ラック操作」で配線をロックできます。'
      : 'Press Enter on a jack to choose a destination. Use Delete, drop on Unplug or open plug actions to disconnect. Lock cables in Rack actions to prevent rewiring.'),
    el('p', document.documentElement.lang === 'ja' ? '印のある部品だけを操作できます。固定値は部品を選んで確認してください。スイッチの向きは未確認です。表示値はソフトウェア上の計算値です。'
      : 'Only marked controls are editable. Check fixed software settings by selecting the part. Switch directions are unverified. Readings come from the software model.'),
    el('p', document.documentElement.lang === 'ja' ? 'ラックと配線図は同じパッチを編集します。V で切り替えます。タイトルをドラッグしてノードを移動します。値は上下にドラッグするかタップして入力できます。取り消し線のある部品は使えません。'
      : 'Rack and Diagram share the same patch. Press V to switch. Drag a node title to move it. Drag a value vertically or tap to type. Struck-through parts are unavailable.'),
    el('p', document.documentElement.lang === 'ja' ? '矢印は入力の向き、ループはフィードバック、丸はモニターの位置です。端子を選ぶと、その端子と接続先を最大8件の電圧表示に優先して含めます。設定値と変調電圧は別々に表示されます。'
      : 'Arrows point to inputs. A loop marks feedback and a ring marks the monitor tap. Select a jack to prioritise its voltage and peer among eight live readings. Settings and modulation voltages appear separately.'),
    link('Read the patch book', '/docs/playground/#patch-book'),
  ])
}
function save() {
  try {
    session.save()
    dismiss()
    say(state().dirty ? 'Save failed · ' + recoveryAction(state()) : 'Saved')
  } catch (reason) { error(reason) }
}
function menu() {
  const s = state()
  const visible = !byId('strip').hidden
  const world = byId('world')
  const rows = [
    actions(button('Undo', () => command({ type: 'undo' }), !s.undoDepth), button('Redo', () => command({ type: 'redo' }), !s.redoDepth)),
    button('New rack', () => replace(emptyRack, undefined, true), s.cablesLocked || s.pending),
    button('Lessons', choose), button('Controls & jacks', () => partList()),
    ...(s.mode === 'physical' ? [actions(button('Add module', modulesUI.add), button('Modules', modulesUI.list))] : []),
    button('Monitor output', monitor),
    ...(s.mode === 'physical' ? [button('Set CC1…', ccControl)] : []),
    actions(button('Fit all', () => { dismiss(false); view.fit(true) }), button('Actual size', () => { dismiss(false); view.actual() })),
    button(visible ? 'Hide notes & scope' : 'Show notes & scope', () => { byId('strip').hidden = visible; dismiss() }),
    button(world.classList.contains('hide-cables') ? 'Show cables' : 'Hide cables', () => { world.classList.toggle('hide-cables'); dismiss() }),
    button(s.cablesLocked ? 'Unlock cables' : 'Lock cables', () => {
      session.lockCables(!s.cablesLocked).catch(error)
      dismiss()
    }, s.pending),
    ...(s.mode === 'physical' ? [button('Module library', details.library), button('Row pattern & guides', details.guides)] : []),
    button('Cables', () => cables.open(), s.mode !== 'physical'),
    button('Open project', () => byId('project').click()),
    projectDownload(),
    button('Open JSON', () => byId('file').click()), button('Download JSON', download),
    button('Save locally', () => {
      if (!state().replaceOnSave) return save()
      show('Replace local rack?', [el('p', 'Saving replaces the rack stored on this device.'),
        button('Keep editing', () => dismiss()), button('Download JSON', download), projectDownload(), button('Replace local rack', save)])
    }, s.mode !== 'physical'),
    button('Print patch', () => window.print()), button('Help', help), link('Patch book', '/docs/playground/#patch-book'),
  ]
  if (s.mode === 'legacy') {
    rows.unshift(el('p', 'One output feeds multiple inputs. Download JSON keeps the original file.' +
      (s.undoDepth ? ' Undo restores the previous patch.' : '')))
  }
  if (!byId('keys').hidden && s.audio.phase === 'running' && !s.audio.muted) {
    for (const note of [60, 72]) {
      const key = 'action-' + note
      rows.push(actions(button('Press ' + note, () => keys.press(key, note)), button('Release ' + note, () => keys.release(key))))
    }
  }
  show(s.view === 'rack' ? 'Rack actions' : 'Diagram actions', rows)
}

function updateTitle(s) {
  const { modules, cables, monitor } = s.active.sound
  const title = patchTitle(provenance.get(s.source), s.active)
  document.title = title + ' · tzdm Playground'
  byId('empty').hidden = !!modules.length || !!s.ui.panels.length || s.mode !== 'physical'
  if (!byId('empty').hidden) {
    const { rows } = s.active.layout.rack
    const label = rows.length === 1 ? rows[0].hp + ' HP ' + rows[0].u + 'U' : rows.length + ' rows'
    byId('empty').querySelector('strong').textContent = 'Empty rack · ' + label
  }
  byId('lessons').firstElementChild.textContent = title
  byId('monitor').textContent = monitor ?? 'Choose output'
  byId('monitor').ariaLabel = 'Monitor tap · ' + (monitor ?? 'Silent · Choose output')
  byId('keys').hidden = !cables.some(c => ['@test.pitch', '@test.velocity', '@test.gate'].includes(c.from)) &&
    !modules.some(m => m.revision >= 2 && ['tzdm-osc', 'tzdm-ar'].includes(m.model))
  byId('print').textContent = [title, 'Monitor · ' + (monitor ?? 'Silent'), '',
    ...modules.map(m => m.id + ' · ' + m.model + ' · ' + Object.entries({ ...m.fixed, ...m.params }).map(([k, v]) => k + ' ' + v).join(', ')),
    '', ...cables.map(c => c.from + ' → ' + c.to)].join('\n')
}

function render(s) {
  const { phase, muted, sampleRate } = s.audio
  const running = phase === 'running'
  if (phase !== previousPhase) {
    if (!running) {
      meters.clear()
      input.clear()
      cancelAnimationFrame(scopeFrame)
      scopeFrame = null
      ctx.clearRect(0, 0, canvas.width, canvas.height)
    }
    previousPhase = phase
    message = phase === 'error' ? (s.audio.error === 'Audio suspended' ? 'Audio suspended · Retry' : 'Audio unavailable · Retry') : ''
  }
  updateText(power, running || phase === 'starting' ? 'Stop' : phase === 'error' ? 'Retry' : 'Start')
  updateText(byId('panic'), muted && running ? 'Resume' : 'Panic')
  updateText(byId('audio'), running ? muted ? 'Muted' : sampleRate + ' Hz' : phase)
  if (muted) meters.clear()
  keys.render(s)
  updateCC?.()
  byId('cables').disabled = s.mode !== 'physical'
  byId('add').hidden = s.mode !== 'physical'
  byId('undo').disabled = !s.undoDepth || locked()
  byId('undo').title = s.undoDepth + ' to undo · ' + s.redoDepth + ' to redo'
  const switched = previousView !== s.view
  const redraw = switched || s.revision !== lastRevision || s.gesture !== previousGesture
  previousGesture = s.gesture
  previousView = s.view
  if (switched) {
    byId('rack').ariaPressed = !view.split && s.view === 'rack'
    byId('diagram').ariaPressed = !view.split && s.view === 'diagram'
  }
  if (redraw) {
    const prior = selected
    const focused = prior && document.activeElement === prior.hit
    view.render(s)
    if (prior && (switched || !prior.hit.isConnected)) {
      selected = previousSource !== s.source ? null : [...view.items.values()].find(item =>
        item.module === prior.module && (prior.part.address ? item.part.address === prior.part.address : item.part.ref === prior.part.ref))
      if (selected) {
        view.mark(selected)
        view.highlight(selected.part.address)
        if (focused && !switched) focusPart(selected)
      }
    }
    previousSource = s.source
    if (switched) {
      view.mark(selected)
      view.highlight(selected?.part.address ?? null)
      view.remember(s)
      meters.refresh()
    }
  }
  if (s.revision !== lastRevision) {
    if (!switched) view.remember(s)
    lastRevision = s.revision
    if (wiring.picking) dismiss(false)
    if (!selected?.hit.isConnected) selected = null
    updateTitle(s)
  }
  feedback()
}

// Let the host return scope credit before a style read or a canvas paint.
// Only the latest waveform is visible in a frame, even on a busy display.
session.onScope(({ samples }) => {
  scopeSamples = samples
  scopeFrame ??= requestAnimationFrame(paintScope)
})
function paintScope() {
  scopeFrame = null
  const samples = scopeSamples
  ctx.clearRect(0, 0, canvas.width, canvas.height)
  ctx.beginPath()
  ctx.strokeStyle = getComputedStyle(canvas).color
  ctx.lineWidth = 2
  for (let i = 0; i < samples.length; i++) ctx.lineTo(i / samples.length * canvas.width, (.5 - samples[i] * 1.95) * canvas.height)
  ctx.stroke()
}
session.subscribe(render)
render(state())
if (recoveryNotice) say(recoveryNotice)
if (session.usedFallback) view.fit(true)
const invalidLink = 'Invalid lesson link · Choose 01 or 02 from Lessons'
if (route.invalid) say(invalidLink)
let currentQuery = location.search
window.addEventListener('popstate', () => {
  if (location.search === currentQuery) return
  currentQuery = location.search
  const next = launch(location.search)
  if (next.invalid) return say(invalidLink)
  if (next.initial) return replace(next.initial)
  try {
    replace(guestProject(storage, guestInput(storage, next.fallback)))
  } catch { say('Local rack unavailable · Keep editing or download JSON') }
})
window.addEventListener('beforeunload', event => {
  if (state().dirty) {
    event.preventDefault()
    event.returnValue = true
  }
})

byId('power').onclick = async () => {
  try {
    if (['running', 'starting'].includes(state().audio.phase)) session.stop()
    else await session.start()
  } catch (reason) { error(reason) }
}
byId('panic').onclick = async () => {
  input.clear()
  try {
    const { phase, muted } = state().audio
    if (phase === 'stopped' || phase === 'error') session.stop()
    else if (muted) await session.resume()
    else await session.panic()
  } catch (reason) { session.stop(); error(reason) }
}
function layout(name) {
  input.cancel()
  dismiss(false)
  view.setSplit(name === 'split')
  for (const id of ['split', 'rack', 'diagram']) byId(id).ariaPressed = id === name
  if (!view.split) switchView(name)
}
for (const id of ['rack', 'diagram', 'split']) byId(id).onclick = () => layout(id)
byId('cables').onclick = () => cables.open()
byId('details').onclick = () => {
  const id = state().selection
  const instance = state().active.sound.modules.find(m => m.id === (selected?.module ?? id))
  if (state().mode === 'physical' && instance) details.inspect(instance)
  else if (selected) context(selected)
  else if (state().mode === 'physical') modulesUI.list()
  else partList()
}
for (const id of ['begin', 'add']) {
  byId(id).onclick = () => modulesUI.add(view.addPoint(), byId(id))
}
byId('try').onclick = () => replace(lessons[0].input)
byId('monitor').onclick = monitor
byId('lessons').onclick = choose
byId('parts').onclick = () => partList()
byId('undo').onclick = () => command({ type: 'undo' })
byId('inspect').onclick = () => context(selected)
byId('menu').onclick = menu
byId('close').onclick = () => dismiss()
byId('cancel').onclick = input.cancel
byId('fine').onclick = toggleFine
byId('in').onclick = () => view.navigate(0, 0, 1.25)
byId('out').onclick = () => view.navigate(0, 0, .8)
byId('fit').onclick = () => view.fit(true)
byId('scale').onclick = view.actual
// A held note can move focus onto a jack or an action. Repeats still
// belong to the original press, even across a projection switch.
const activationKeys = new Set()
window.addEventListener('keydown', e => {
  if (e.key !== 'Enter' && e.key !== ' ') return
  const action = e.target.closest('button') || (e.key === 'Enter' && sheet.contains(e.target))
  if (!e.repeat) {
    if (action) activationKeys.add(e.code)
    else activationKeys.delete(e.code)
  } else if (action || activationKeys.has(e.code)) e.preventDefault()
}, true)
window.addEventListener('keyup', e => activationKeys.delete(e.code), true)
window.addEventListener('blur', () => activationKeys.clear())

window.addEventListener('keydown', e => {
  if (e.key === 'Escape') { input.cancel(); dismiss(); return }
  if (e.target instanceof HTMLTextAreaElement || e.target instanceof HTMLInputElement || e.target instanceof HTMLSelectElement) return
  if (!e.repeat && !e.ctrlKey && !e.metaKey && !e.altKey && e.key.toLowerCase() === 'v') {
    e.preventDefault()
    otherView()
  }
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'z') {
    e.preventDefault()
    if (!locked()) command({ type: e.shiftKey ? 'redo' : 'undo' })
  }
})
document.addEventListener('focusin', e => {
  if (!sheet.hidden && !sheet.contains(e.target) && !e.target.closest('header,#inspect')) dismiss(false)
})
document.addEventListener('pointerdown', e => {
  if (wiring.picking && (stage.contains(e.target) || e.target.closest('#inspect'))) return
  if (!sheet.hidden && !sheet.contains(e.target) && !e.target.closest('#panic,#power')) dismiss(false)
}, true)

chrome({ byId, show, button, actions, dismiss, say })
