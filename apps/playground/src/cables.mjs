const palette = { Amber: '#f48b38', Mint: '#21bca0', Blue: '#498bec', Rose: '#de5278', Violet: '#9367db' }

export function cableEditor({ session, view, show, el, button, actions, command, dismiss }) {
  let rollback
  function cancel() {
    rollback?.()
    rollback = null
  }
  function open(id) {
    const { active, ui, mode, revision } = session.state
    if (mode !== 'physical') return
    const ticket = session.capture()
    const draft = structuredClone(ui)
    const cables = active.sound.cables
    const select = el('select')
    select.ariaLabel = 'Cable'
    select.add(new Option('All cables', ''))
    for (const cable of cables) select.add(new Option(cable.from + ' → ' + cable.to, cable.id))
    select.value = id ?? ''
    const custom = el('input')
    custom.type = 'color'
    custom.ariaLabel = 'Custom color'
    const preview = () => view.paint(draft)
    const change = value => {
      for (const cable of cables) {
        if (select.value && select.value !== cable.id) continue
        if (value) draft.cables[cable.id] = value
        else delete draft.cables[cable.id]
      }
      if (value) custom.value = value
      preview()
    }
    custom.oninput = () => change(custom.value)
    select.onchange = () => { custom.value = draft.cables[select.value] ?? draft.defaults.color ?? palette.Amber }
    select.onchange()
    const swatches = Object.entries(palette).map(([name, hex]) => {
      const node = button(name, () => change(hex))
      node.style.borderBottom = '5px solid ' + hex
      return node
    })
    const range = (name, key, min) => {
      const label = el('label')
      const caption = el('span')
      const input = el('input')
      input.type = 'range'
      input.min = min
      input.max = 100
      input.value = draft.defaults[key]
      const update = () => { caption.textContent = name + ' · ' + input.value + '%' }
      update()
      input.oninput = () => { draft.defaults[key] = input.valueAsNumber; update(); preview() }
      label.append(caption, input)
      return label
    }
    const status = el('p')
    const describe = () => { status.textContent = 'New cables · ' + (draft.defaults.color ?? 'Signal color') }
    describe()
    show('Cables', [select, actions(...swatches), actions(custom, button('Signal color', () => change(null))),
      status, actions(button('Use selected color', () => { draft.defaults.color = custom.value; describe() }),
        button('Automatic', () => { draft.defaults.color = null; describe() })),
      range('Rack sag', 'sag', 0), range('Rack opacity', 'opacity', 10),
      actions(button('Cancel', () => dismiss()), button('Apply', () => command({ type: 'presentation', ui: draft },
        session.state.revision === revision && session.state.ui === ui ? undefined : ticket)))])
    rollback = () => view.paint(session.state.ui)
  }
  return { open, cancel }
}
