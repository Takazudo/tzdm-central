import { snap } from './virtual.mjs'
import { nearestSpan } from './placement.mjs'
import { diagramFrame, revision } from './diagram.mjs'
import { descriptor, limits } from '@tzdm/contracts/rack-v3'
import { reduce } from '@tzdm/editor/commands'

export function moduleMenu(session, index, { details, show, el, button, actions, command, partList, otherView }) {
  const rack = () => session.state.active
  const layout = () => rack().layout.rack
  const module = id => rack().sound.modules.find(m => m.id === id)
  const width = id => index.faces[module(id).variant].hp
  const position = id => layout().placements.find(p => p.id === id)
  const title = id => module(id).model + ' · ' + id
  const upgrades = {
    13: ['OSC 3 · FM / PWM / SYNC', 'Enables 1V/OCT, FM, PWM and hard SYNC. PW starts at 50 %. Phase can restart.'],
    14: ['AR 3 · RISE CV / FALL CV', 'Needs SIG. A loop stops. Each volt at RISE CV or FALL CV doubles the time.'],
    15: ['VCF 2 · RES CV / GAIN CV', 'Enables RES CV, GAIN CV and OUT. GAIN starts at 0 and acts on OUT only.'],
    16: ['MIX4 2 · four channels', 'Enables channels 2 to 4 and M CV. Their levels start at 0. The sum stops at 11 V.'],
  }
  const place = p => p.row + ' · ' + p.left + ' HP'

  function addRow() {
    const rows = layout().rows
    let i = 1
    while (rows.some(r => r.id === 'row-' + i)) ++i
    command({ type: 'addRow', id: 'row-' + i, hp: 84, u: 3 })
  }
  function list() {
    show('Modules', [
      actions(button('Add module', add), button('Add 84 HP row', addRow, layout().rows.length >= limits.rows)),
      button('Module library', details.library), button('Row pattern & guides', details.guides),
      ...session.state.ui.panels.map(p => button(p.panel + ' · Layout only · ' + p.left + ' HP', () => details.placed(p))),
      ...layout().placements.map(p => button(title(p.id) + ' · ' + place(p) + (p.locked ? ' · locked' : ''), () => detail(p.id))),
    ])
  }
  function nodeSpace() {
    // Place new nodes in a free column, including around imported positions.
    const frame = diagramFrame(rack(), index)
    const nodes = [...frame.panels.values()]
    let x = 0
    while (nodes.some(n => Math.abs(n.x + frame.left - x) < n.face.w + 40)) {
      x += 360
      if (x > limits.coordinate) x = -limits.coordinate
    }
    return { x, y: 0 }
  }
  function add(target, origin) {
    const direct = !!target?.rows
    const search = el('input')
    search.type = 'search'
    search.ariaLabel = search.placeholder = 'Find a module'
    const full = rack().sound.modules.length >= limits.modules
    const revision = session.state.revision
    const features = {
      1: 'Classic · four waveforms, no inputs',
      2: 'Loop · cycles freely, no inputs',
      3: 'IN · FOLD CV · BIAS CV',
      4: '1V/OCT · pitch modulation',
      5: 'SIG · ASR needs a gate or waveform',
      6: 'A + B · three outputs per bank',
      7: 'IN · FREQ CV · LP output',
      8: 'IN 1 + CV 1 only · raise LEVEL 1',
      13: '1V/OCT · FM · PWM · SYNC',
      14: 'SIG · RISE CV · FALL CV',
      15: 'IN · FREQ, RES and GAIN CV · LP + OUT',
      16: 'Four IN + CV · MASTER CV · raise LEVEL 1–4',
    }
    const entries = [...descriptor.registry].sort((a, b) => b.model.revision - a.model.revision).map(({ code, variant: v, model }) => {
      const label = v.model + ' · revision ' + model.revision + ' · ' + v.hp + ' HP · ' + v.units + 'U'
      const slot = direct && nearestSpan(target, v, layout().placements, width)
      const action = { type: 'add', code }
      const outside = target?.point && (target.index < 0 || target.index >= target.rows.length ||
        target.left < -0.5 || target.left >= target.rows[0]?.hp)
      if (outside && slot) action.virtual = { row: target.index, left: snap(session.state.ui, target.left, v.hp) }
      const hint = action.virtual ? place(action.virtual) + ' · v3 → ' + place(slot)
        : !direct ? '' : slot ? place(slot) : 'No free span'
      const choice = button(label, () => {
        if (session.state.revision !== revision) return show('Rack changed', [el('p', 'Choose a position again.')])
        if (!slot) return choose(action, v.units)
        command({ ...action, ...slot, ...nodeSpace() })
      }, full)
      choice.append(el('small', features[code]))
      if (hint) choice.append(el('small', hint))
      return choice
    })
    const status = el('p')
    status.setAttribute('role', 'status')
    search.oninput = () => {
      const query = search.value.normalize('NFKC').trim().toLowerCase()
      for (const entry of entries) entry.hidden = !entry.textContent.toLowerCase().includes(query)
      status.textContent = full ? '32 modules · Remove a module to add another.'
        : entries.every(e => e.hidden) ? 'No matching module. Try OSC or FOLD.'
        : direct ? 'Choose to add at the shown Left HP. No free span? Choose a precise position or add a row.' : ''
      status.hidden = !status.textContent
    }
    search.oninput()
    const extra = direct ? [button('Precise placement', () => add())] : []
    show('Add module', [search, status, ...entries, ...extra, button('Module library', details.library),
      button('Add 84 HP row', addRow, layout().rows.length >= limits.rows)], origin, false, target?.point)
  }
  // With a panel ref, only when the newer revision makes that part work.
  function upgradeAction(id, ref) {
    const m = module(id)
    const next = m && descriptor.registry
      .findLast(t => t.variant.model === m.model && t.model.revision > m.revision)
    if (!next || (ref && !index.faces[m.variant].capabilities[next.code].parts[ref].enabled)) return []
    const [name, effect] = upgrades[next.code]
    const s = session.state
    const blocked = s.mode !== 'physical' ? 'Read-only playback' : s.cablesLocked ? 'Unlock cables first'
      : position(id).locked ? 'Unlock placement first' : s.pending || s.audio.phase === 'starting' ? 'Edit pending' : ''
    if (blocked) return [el('p', name + ' · ' + blocked)]
    return [button('Switch to ' + name + '…', () => {
      if (s.revision !== session.state.revision || session.state.pending || session.state.gesture ||
          session.state.audio.phase === 'starting') return show('Rack changed', [el('p', 'Select the module again.')])
      const ticket = session.capture()
      show('Switch ' + id + ' to ' + name + '?', [
        el('p', effect),
        el('p', 'Keeps settings and cables. Connected notes may release. Undo restores revision ' + m.revision + '.'),
        button('Cancel', () => detail(id)),
        button('Switch revision', () => command({ type: 'upgrade', id, revision: next.model.revision }, ticket)),
      ])
    })]
  }
  function detail(id) {
    const p = position(id)
    const diagram = session.state.view === 'diagram'
    show(title(id), [
      el('p', place(p) + ' · ' + width(id) + ' HP wide' + (p.locked ? ' · locked' : '')),
      actions(button('Move', () => diagram ? moveNode(id) : choose({ type: 'move', id }), p.locked),
        button('Duplicate', () => choose({ type: 'duplicate', id }), rack().sound.modules.length >= limits.modules)),
      button(p.locked ? 'Unlock placement' : 'Lock placement', () => command({ type: 'lock', id, locked: !p.locked })),
      button('Controls & jacks', () => partList(id)),
      button('Details', () => details.inspect(module(id))),
      button(session.state.ui.muted.includes(id) ? 'Unmute' : 'Mute outputs…', () => {
        const ui = structuredClone(session.state.ui)
        if (ui.muted.includes(id)) {
          ui.muted = ui.muted.filter(value => value !== id)
          return command({ type: 'presentation', ui })
        }
        ui.muted.push(id)
        show('Mute ' + id + '?', [el('p', 'Outgoing signals and monitor will disconnect until unmuted. Normalled inputs can become active. Original JSON keeps all cables.'),
          button('Keep', () => detail(id)), button('Mute outputs', () => command({ type: 'presentation', ui }))])
      }, session.state.cablesLocked),
      ...upgradeAction(id),
      button('Remove…', () => remove(id), p.locked),
      button(diagram ? 'Show in Rack' : 'Show in Diagram', () => otherView(id)),
      el('p', revision(module(id))),
    ])
  }
  function moveNode(id) {
    const start = rack().layout.diagram.positions.find(p => p.id === id)
    const form = el('form')
    const fields = ['x', 'y'].map(axis => {
      const field = el('input')
      field.type = 'number'
      field.required = true
      field.step = 'any'
      field.min = -limits.coordinate
      field.max = limits.coordinate
      field.value = start[axis]
      field.ariaLabel = 'Diagram ' + axis
      form.append(el('label', field.ariaLabel), field)
      return field
    })
    form.onkeydown = e => {
      if (!['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'].includes(e.key)) return
      e.preventDefault()
      const field = fields[Number(['ArrowUp', 'ArrowDown'].includes(e.key))]
      const delta = ['ArrowUp', 'ArrowLeft'].includes(e.key) ? -1 : 1
      field.value = field.valueAsNumber + delta * (e.shiftKey ? 1 : 10)
    }
    form.onsubmit = e => {
      e.preventDefault()
      command({ type: 'position', id, x: fields[0].valueAsNumber, y: fields[1].valueAsNumber })
    }
    form.append(el('p', 'Arrows move 10 px. Hold Shift for 1 px.'), el('button', 'Place node'))
    show('Move · ' + id, [form])
  }
  function remove(id) {
    const { sound, bindings } = rack()
    const incident = address => address?.startsWith(id + '.')
    const edges = sound.cables.filter(c => incident(c.from) || incident(c.to))
    const blocked = session.state.cablesLocked && edges.length
    show('Remove ' + id + '?', [
      ...edges.map(c => el('p', 'Disconnect ' + c.from + ' → ' + c.to)),
      ...[...bindings.macros, ...bindings.legacy].filter(b => incident(b.target)).map(b => el('p', 'Deactivate ' + b.target)),
      ...(incident(sound.monitor) ? [el('p', 'Silence monitor · ' + sound.monitor)] : []),
      ...(blocked ? [el('p', 'Unlock cables first')] : []),
      actions(button('Keep', () => detail(id)), button('Remove module', () => command({ type: 'remove', id }), !!blocked)),
    ])
  }

  function choose(action, units = 3) {
    const { rows, placements } = layout()
    const moving = action.type === 'move'
    const original = position(action.id)
    const row = el('select')
    row.ariaLabel = 'Rack row'
    for (const r of rows) {
      const option = new Option(r.id + ' · ' + r.u + 'U · ' + r.hp + ' HP', r.id)
      option.disabled = r.u !== units
      row.add(option)
    }
    row.value = original?.row ?? rows.find(r => r.u === units)?.id ?? ''
    if (!row.value) return show('No compatible row', [button('Add 84 HP row', addRow, rows.length >= limits.rows)])
    const hp = el('input')
    hp.type = 'number'
    hp.min = 0
    hp.step = 1
    hp.ariaLabel = 'Left HP'
    const peers = el('select')
    peers.ariaLabel = 'Neighbour'
    const summary = el('p')
    summary.setAttribute('role', 'status')
    const revision = session.state.revision
    const commit = button('Place module', () => {
      if (revision !== session.state.revision) return show('Rack changed', [el('p', 'Choose a position again.')])
      command(edit())
    })
    commit.className = 'apply'
    const node = moving ? {} : nodeSpace()
    function edit() {
      return { ...action, row: row.value, left: hp.valueAsNumber, ...node }
    }
    function preview() {
      commit.disabled = true
      try {
        if (!hp.validity.valid || !Number.isInteger(hp.valueAsNumber)) throw Error()
        const next = reduce(rack(), edit())
        const shifts = next.layout.rack.placements.filter(p => position(p.id) && (!moving || p.id !== action.id) && p.left !== position(p.id).left)
        summary.textContent = [place(edit()), ...shifts.map(p => p.id + ' → ' + p.left + ' HP')].join(' · ')
        commit.disabled = false
      } catch (reason) {
        summary.textContent = reason.code === 'LOCKED' ? 'Locked neighbour' : 'Choose a whole HP with room for every panel'
      }
    }
    const beside = after => {
      const p = position(peers.value)
      hp.value = p.left + (after ? width(p.id) : 0)
      preview()
    }
    const before = button('Before', () => beside(false)), after = button('After', () => beside(true))
    function reset() {
      peers.replaceChildren()
      let end = 0
      for (const p of placements.filter(p => p.row === row.value).sort((a, b) => a.left - b.left)) {
        if (moving && p.id === action.id) continue
        peers.add(new Option(title(p.id), p.id))
        end = p.left + width(p.id)
      }
      before.disabled = after.disabled = peers.disabled = !peers.length
      hp.value = moving && row.value === original.row ? original.left : end
      preview()
    }
    row.onchange = reset
    hp.oninput = preview
    hp.onkeydown = e => {
      if (e.key === 'Enter') {
        e.preventDefault()
        if (!e.repeat) commit.click()
      }
      if (['ArrowLeft', 'ArrowRight'].includes(e.key)) {
        e.preventDefault()
        hp.stepUp(e.key === 'ArrowLeft' ? -1 : 1)
        preview()
      }
    }
    reset()
    show('Place · ' + (action.id ?? descriptor.registry.find(t => t.code === action.code).variant.model),
      [row, el('p', 'Left HP · starts at 0'), hp, summary, commit, peers, actions(before, after)])
  }
  return { list, detail, add, upgradeAction }
}
