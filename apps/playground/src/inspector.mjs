import { negotiateCapabilities, routingFor } from '@tzdm/contracts/authoring'
import { models } from './models.mjs'
import { panels, units } from './virtual.mjs'
import { local } from './chrome.mjs'
import { panelParts } from '@tzdm/editor/commands'

// Deliberately small Markdown subset. No HTML, URL, or resource loading.
function markdown(el, text) {
  const article = el('article')
  for (const line of text.split('\n')) {
    const tag = line.startsWith('## ') ? 'h3' : line.startsWith('### ') ? 'h4' : 'p'
    const node = el(tag)
    for (const [i, token] of line.replace(/^#{2,3} /, '').split('**').entries())
      node.append(i % 2 ? el('strong', token) : document.createTextNode(token))
    article.append(node)
  }
  return article
}

export function inspector(session, index, { show, el, button, actions, command, problem, byId, refreshDock }) {
  const state = () => session.state
  const english = () => document.documentElement.lang !== 'ja'
  const t = (en, ja) => english() ? en : ja
  const edit = ui => command({ type: 'presentation', ui })
  function input(label, value, type = 'number') {
    const field = el('input')
    field.type = type
    field.ariaLabel = label
    field.value = value
    return field
  }
  function field(label, control) {
    const node = el('label', label)
    node.append(control)
    return node
  }
  function guides() {
    const draft = structuredClone(state().ui)
    const rows = input('Row pattern', draft.pattern.join(' '), 'text')
    const origin = input('Origin row', draft.origin)
    const list = el('div')
    const render = () => {
      list.replaceChildren(...draft.guides.map((g, i) => {
        const hp = input('HP', g.hp), color = input('Guide color', g.color, 'color')
        hp.oninput = () => { g.hp = hp.valueAsNumber }
        color.oninput = () => { g.color = color.value }
        const toggle = (key, label) => {
          const b = button(label, () => { g[key] = !g[key]; b.ariaPressed = g[key] })
          b.ariaPressed = g[key]
          return b
        }
        const handle = button('↔ HP', () => hp.focus())
        handle.ariaLabel = 'Drag guide or enter HP'
        handle.style.touchAction = 'none'
        handle.onpointerdown = event => {
          handle.setPointerCapture(event.pointerId)
          const start = g.hp
          handle.onpointermove = move => {
            if (handle.hasPointerCapture(move.pointerId)) hp.value = g.hp = start + Math.round((move.clientX - event.clientX) / 3)
          }
          handle.onpointercancel = () => { hp.value = g.hp = start }
        }
        return actions(handle, hp, color, toggle('repeat', t('Repeat', '繰り返し')), toggle('snap', t('Snap', '吸着')),
          button(t('Remove', '削除'), () => { draft.guides.splice(i, 1); render() }))
      }))
    }
    render()
    const add = hp => button('+ ' + hp + ' HP', () => {
      draft.guides.push({ hp, color: '#dc803b', repeat: false, snap: true })
      render()
    })
    show('Row pattern & guides', [field(t('Repeat rows · 3 3 1 for 7U', '段構成 · 7U は 3 3 1'), rows),
      field(t('Origin row', '起点の段'), origin), actions(add(40), add(60)), list,
      button('Apply', () => {
        draft.pattern = rows.value.trim().split(/[ ,/]+/).map(Number)
        draft.origin = origin.valueAsNumber
        edit(draft)
      })])
  }
  function library() {
    const search = input('Search modules', '', 'search')
    search.placeholder = t('Search modules', 'モジュール検索')
    const entries = Object.entries(models).map(([code, model]) => {
      const node = button(code + ' · ' + local(model.name), () => detail(model))
      node.append(el('small', model.panels.map(p => p.hp + 'HP ' + p.u + 'U').join(' / ')))
      return node
    })
    search.oninput = () => {
      for (const entry of entries) entry.hidden = !entry.textContent.toLowerCase().includes(search.value.trim().toLowerCase())
    }
    show('Module library', [search, ...entries])
  }
  function position(panel, instance, placed) {
    const draft = structuredClone(state().ui)
    const existing = instance && state().active.layout.rack.placements.find(p => p.id === instance.id)
    const current = placed ?? draft.positions[instance?.id]
    const row = input('Row', current?.row ?? (existing ? state().active.layout.rack.rows.findIndex(r => r.id === existing.row) : panel.u === 1 ? 2 : 0))
    const left = input('Left HP', current?.left ?? existing?.left ?? 0)
    show(panel.id, [el('p', instance ? t('Virtual position only. The original JSON keeps the audio slot.', '表示位置だけを変更します。元のJSONの音声スロットは維持します。')
      : t('Layout only · no sound or jacks', '配置専用 · 音声・端子なし')),
      field(t('Row', '段'), row), field(t('Left HP', '左端 HP'), left),
      button('Apply', () => {
        const pos = { row: row.valueAsNumber, left: left.valueAsNumber }
        if (panel.u !== units(draft, pos.row)) return problem('Needs ' + panel.u + 'U · Edit row pattern first')
        if (instance) draft.positions[instance.id] = pos
        else if (placed) Object.assign(draft.panels.find(p => p.id === placed.id), pos, { panel: panel.id })
        else draft.panels.push({ id: crypto.randomUUID(), panel: panel.id, ...pos })
        edit(draft)
      }, existing?.locked),
      ...(placed ? [button('Remove…', () => { draft.panels = draft.panels.filter(p => p.id !== placed.id); edit(draft) })] : []),
      button('Row pattern & guides', guides)])
  }
  const tabs = new Map()
  function detail(model, instance, placed) {
    const rack = state().active
    const id = instance?.id ?? placed?.id
    const key = state().ui.id + '/' + (id ?? model.id)
    const selected = instance?.variant ?? placed?.panel
    const content = el('div')
    const tablist = el('div')
    tablist.className = 'actions'
    const live = instance ? panelParts(index, instance) : []
    const panel = panels.get(selected) ?? model.panels[0]
    function panelInfo() {
      const options = model.panels.map(p => button(p.family + ' · ' + p.hp + ' HP · ' + p.u + 'U', () => {
        if (instance && p.id !== instance.variant) {
          const used = live.filter(part => part.spec?.direction && !p.ports.includes(part.ref) &&
            (rack.sound.monitor === part.address || rack.sound.cables.some(c => [c.from, c.to].includes(part.address))))
          return problem(used.length ? 'Connected · ' + used.map(part => part.ref + ' ' + part.address).join(', ')
            : t('Layout only. Add separately from the library.', '配置専用です。一覧から別に追加してください。'))
        }
        position(p, instance, placed)
      }))
      const points = panel.points.map((point, i) => {
        const line = el('p', (i + 1) + ' · ' + point.ref + ' · ' + local(point.label) + ' — ' + local(point.body))
        line.style.borderInlineStart = '4px solid ' + point.color
        line.style.paddingInlineStart = '8px'
        return line
      })
      return [el('p', local(model.description)), ...options, ...points]
    }
    function routing() {
      const graph = routingFor(model, panel)
      if (!graph.nodes.length) return [el('p', t('No signal path', '信号経路はありません'))]
      const output = el('p')
      const trace = (id, direction) => {
        const seen = new Set([id])
        for (const current of seen) for (const edge of graph.edges) {
          if (edge[direction] === current) seen.add(edge[1 - direction])
        }
        return [...seen].slice(1).join(', ') || '—'
      }
      return [el('p', t('Explanatory paths only', '説明用の内部経路')), el('p', local(graph.description)), output,
        ...(graph.conditional ?? []).map(([from, to, condition]) => el('p',
          (typeof condition === 'string' ? condition : local(condition) || t('Conditional', '条件付き')) + ' · ' + from + ' → ' + to)),
        ...graph.nodes.map(n => button(n.id + ' · ' + local(n.label), () => {
          output.textContent = n.id + ' · ↑ ' + trace(n.id, 1) + ' · ↓ ' + trace(n.id, 0)
          output.scrollIntoView({ block: 'nearest' })
        }))]
    }
    function properties() {
      const availability = negotiateCapabilities(model, ['layout', 'guide', ...(live.length ? ['audio'] : [])])
      const external = model.ports.filter(p => panel.ports.includes(p.ref))
      const refs = new Set([...panel.ports, ...panel.controls])
      const extensions = (model.extensions ?? []).filter(e => !e.requires || refs.has(e.requires))
      return [el('p', local(model.spec)),
        ...(availability.unsupported.length ? [el('p', t('Unavailable here · ', 'この表示では無効 · ') + availability.unsupported.join(', '))] : []),
        el('p', [state().ui.id, model.id, id, selected].filter(Boolean).join(' · ')),
        el('p', Object.keys(model.baseProperties ?? {}).join(' · ')),
        ...extensions.map(e => el('p', local(e.label) + ' · ' + e.default + ' ' + (e.unit ?? '') + ' · ' + t('reference', '参考値'))),
        el('h3', t('External ports', '外部端子')),
        ...(instance ? live.filter(p => p.spec?.direction).map(p => el('p', p.ref + ' · ' + p.spec.direction + ' · ' + p.address))
          : external.map(p => el('p', p.ref + ' · ' + p.dir + ' · ' + local(p.label))))]
    }
    let note
    function notes() {
      const nodes = [markdown(el, local(model.markdown))]
      if (!instance) return nodes
      const draft = structuredClone(state().ui)
      note ??= draft.notes[id] ?? { en: '', ja: '' }
      const lang = document.documentElement.lang
      const area = el('textarea')
      area.ariaLabel = t('Notes', 'ノート')
      area.maxLength = 4096
      area.value = note[lang]
      const preview = el('div')
      area.oninput = () => {
        note[lang] = area.value
        preview.replaceChildren(markdown(el, local(note)))
      }
      area.oninput()
      return [area, preview, button('Save notes', () => { draft.notes[id] = note; edit(draft) }), ...nodes]
    }
    const sections = [panelInfo, routing, properties, notes]
    const activate = i => {
      tabs.set(key, i)
      content.replaceChildren(...sections[i]())
      Array.from(tablist.children).forEach((node, j) => { node.ariaPressed = i === j })
    }
    tablist.append(...[t('Panel', 'パネル'), t('Routing', '経路'), t('Properties', '属性'), 'Notes'].map((name, i) => button(name, () => activate(i))))
    activate(tabs.get(key) ?? 0)
    show(local(model.name), [tablist, content])
    byId('sheet').classList.add('inspector')
    refreshDock()
    tablist.querySelector('[aria-pressed=true]').focus({ preventScroll: true })
  }
  return { library, guides,
    inspect: m => detail(panels.get(m.variant).model, m),
    placed: p => detail(panels.get(p.panel).model, null, p) }
}

export function docking(sheet) {
  const grip = document.getElementById('grip')
  const dock = document.getElementById('dock')
  const minimize = document.getElementById('minimize')
  const compact = matchMedia('(max-width:760px), (max-width:1000px) and (max-height:500px)')
  let desktop = 'side'
  const heading = sheet.querySelector('#heading')
  const update = () => {
    if (sheet.classList.contains('inspector')) {
      heading.before(grip)
      heading.after(dock, minimize)
    } else {
      grip.remove()
      dock.remove()
      minimize.remove()
    }
    const ja = document.documentElement.lang === 'ja'
    const half = sheet.classList.contains('half')
    sheet.dataset.dock = compact.matches ? 'phone' : desktop
    dock.textContent = compact.matches ? (half ? (ja ? '全画面' : 'Full screen') : (ja ? '半画面' : 'Half screen'))
      : desktop === 'side' ? (ja ? '下へ' : 'Bottom') : (ja ? '右へ' : 'Side')
    minimize.ariaExpanded = !sheet.classList.contains('minimized')
  }
  function toggle() {
    if (compact.matches) sheet.classList.toggle('half')
    else desktop = desktop === 'side' ? 'bottom' : 'side'
    sheet.style.removeProperty('width')
    sheet.style.removeProperty('height')
    update()
  }
  compact.addEventListener('change', update)
  minimize.onclick = () => { sheet.classList.toggle('minimized'); update() }
  dock.onclick = toggle
  grip.onkeydown = event => {
    if (!event.key.startsWith('Arrow') || compact.matches) return
    event.preventDefault()
    const step = ['ArrowLeft', 'ArrowUp'].includes(event.key) ? -16 : 16
    const horizontal = ['ArrowLeft', 'ArrowRight'].includes(event.key)
    if (event.shiftKey) {
      const name = horizontal ? 'width' : 'height'
      sheet.style[name] = Math.max(horizontal ? 260 : 140, sheet.getBoundingClientRect()[name] + step) + 'px'
    } else move(horizontal ? step : 0, horizontal ? 0 : step)
  }
  function move(dx, dy) {
    const parent = sheet.offsetParent
    desktop = 'floating'
    const x = Math.max(0, Math.min(sheet.offsetLeft + dx, parent.clientWidth - sheet.offsetWidth))
    const y = Math.max(0, Math.min(sheet.offsetTop + dy, parent.clientHeight - sheet.offsetHeight))
    sheet.style.left = x + 'px'
    sheet.style.top = y + 'px'
    update()
  }
  grip.onpointerdown = event => {
    grip.setPointerCapture(event.pointerId)
    let x = event.clientX, y = event.clientY
    grip.onpointermove = e => {
      if (!grip.hasPointerCapture(e.pointerId) || compact.matches) return
      move(e.clientX - x, e.clientY - y)
      x = e.clientX
      y = e.clientY
    }
    grip.onpointerup = e => {
      if (compact.matches && Math.abs(e.clientY - y) > 24) {
        sheet.classList.toggle('half', e.clientY > y)
        update()
      }
    }
  }
  return update
}
