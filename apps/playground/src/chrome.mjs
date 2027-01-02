import { icons } from './icons.mjs'

const ja = {
  Rack: 'ラック', Diagram: '配線図', Split: '分割', Cables: 'ケーブル', Details: '詳細',
  Start: '開始', Stop: '停止', Panic: '消音', Resume: '再開', Retry: '再試行',
  'More actions': 'メニュー', 'Add a module': 'モジュール追加', 'Add module': 'モジュール追加',
  'Empty rack': '空のラック', 'Try a patch': 'パッチを試す', 'Choose output': '出力を選択',
  Close: '閉じる', Undo: '元に戻す', Redo: 'やり直す', Apply: '適用', Cancel: 'キャンセル',
  'Open JSON': 'JSONを開く', 'Download JSON': 'JSONを保存', 'Open project': 'プロジェクトを開く',
  'Download project': 'プロジェクトを保存', 'Save locally': '端末に保存', 'New rack': '新規ラック',
  'Rack actions': 'ラック操作', 'Diagram actions': '配線図の操作', Lessons: 'レッスン',
  'Controls & jacks': '操作と端子', 'Monitor output': '出力モニター', 'Print patch': '印刷',
  'Lock cables': '配線をロック', 'Unlock cables': '配線を解除', 'Hide cables': '配線を隠す',
  'Show cables': '配線を表示', 'Fit all': '全体表示', 'Actual size': '等倍', 'Zoom in': '拡大',
  'Zoom out': '縮小', Fit: '全体', Fine: '微調整', Help: 'ヘルプ', 'Patch book': 'パッチ集',
  Controls: '操作', Modules: 'モジュール', 'Remove…': '削除…', Duplicate: '複製', Move: '移動',
  'Lock placement': '位置を固定', 'Unlock placement': '固定解除', 'Custom rack': 'カスタムラック',
  'Custom color': 'カスタム色', 'Signal color': '信号の色', 'All cables': '全ケーブル',
  'Use selected color': '選択色を使う', Automatic: '自動', System: '端末に合わせる', Light: 'ライト', Dark: 'ダーク',
  'Keep editing': '編集を続ける', 'Replace patch': 'パッチを置換', 'Open project?': 'プロジェクトを開きますか？',
  'Module library': 'モジュール一覧', 'Row pattern & guides': '段構成とガイド', Notes: 'ノート',
  'Save notes': 'ノートを保存', 'Full screen': '全画面', 'Half screen': '半画面', 'Search modules': 'モジュール検索',
  'Layout only': '配置専用', 'Show in Rack': 'ラックで表示', 'Show in Diagram': '配線図で表示',
}
export const local = field => field?.[document.documentElement.lang] || field?.en || ''
const read = (key, values) => {
  try { const value = localStorage.getItem(key); if (values.includes(value)) return value } catch {}
  return values[0]
}
function icon(name) {
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg')
  svg.setAttribute('viewBox', '0 0 24 24')
  svg.setAttribute('aria-hidden', 'true')
  svg.innerHTML = icons[name] // Only the fixed, audited Rounded glyphs
  return svg
}
export function chrome({ byId, show, button, actions, dismiss, say }) {
  const root = document.documentElement
  const trigger = byId('language')
  const themes = ['system', 'light', 'dark']
  const prefix = 'tzdm.playground.'
  root.lang = read(prefix + 'language', ['en', 'ja'])
  root.dataset.theme = read(prefix + 'theme', themes)
  const original = new WeakMap()
  function translate(node, key) {
    const value = node[key]
    if (!value) return
    const previous = original.get(node)
    const source = previous?.translated === value ? previous.source : value
    const translated = root.lang === 'ja' ? ja[source] ?? source : source
    if (translated !== value) node[key] = translated
    original.set(node, { source, translated })
  }
  function refresh() {
    for (const container of [document.querySelector('header'), byId('items'), byId('empty'), byId('tools'), byId('sheet').querySelector('.top')]) {
      const walker = document.createTreeWalker(container, NodeFilter.SHOW_TEXT)
      while (walker.nextNode()) translate(walker.currentNode, 'nodeValue')
      for (const node of container.querySelectorAll('[aria-label]')) translate(node, 'ariaLabel')
    }
  }
  const observer = new MutationObserver(refresh)
  for (const id of ['sheet', 'empty', 'power', 'panic', 'lessons']) {
    observer.observe(byId(id), { childList: true, subtree: true, characterData: true })
  }
  function label() {
    trigger.replaceChildren(icon('languages'), root.lang.toUpperCase(), icon('chevron-down'))
    trigger.ariaLabel = root.lang === 'ja' ? '言語 · JA' : 'Language · EN'
    refresh()
  }
  function set(key, value) {
    if (key === 'language') root.lang = value
    else root.dataset.theme = value
    dismiss()
    label()
    try { localStorage.setItem(prefix + key, value) } catch { say('Preferences unavailable') }
    trigger.focus({ preventScroll: true })
  }
  trigger.onclick = () => {
    const choices = ['en', 'ja'].map(lang => {
      const selected = root.lang === lang
      const option = button((selected ? '✓ ' : '') + (lang === 'ja' ? '日本語' : 'English'), () => set('language', lang))
      option.lang = lang
      option.ariaPressed = selected
      return option
    })
    show(root.lang === 'ja' ? '言語と外観' : 'Language & appearance', [...choices, actions(...themes.map(theme => {
      const choice = button(theme[0].toUpperCase() + theme.slice(1), () => set('theme', theme))
      choice.ariaPressed = root.dataset.theme === theme
      return choice
    }))], trigger)
  }
  for (const [id, glyph] of Object.entries({ rack: 'server-rack', split: 'kanban', diagram: 'mind-map', cables: 'cable', details: 'info' }))
    byId(id).prepend(icon(glyph))
  byId('menu').replaceChildren(icon('menu'))
  byId('add').replaceChildren(icon('plus'))
  label()
}
