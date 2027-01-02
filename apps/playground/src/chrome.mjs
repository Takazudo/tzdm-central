import { icons } from './icons.mjs'

const ja = {
  __proto__: null,
  'Patch view': 'パッチの表示', 'Hold a note': '長押しで発音', 'Monitor waveform': 'モニター波形',
  'tzdm patch book': 'tzdm パッチ集', 'Monitor output': 'モニター出力',
  'Play the rack': 'ラックの使い方', 'Read the patch book': 'パッチ集を読む',
  'Free': '空き', 'Unavailable': '利用不可', 'no active binding': '有効な割り当てなし',
  'Feedback cycle': 'フィードバック経路', 'Legacy playback': '旧形式の再生', 'read only': '読み取り専用',
  'module actions': 'モジュール操作', 'drag to move': 'ドラッグして移動', locked: '固定中',
  'Rack. Arrows pan, plus and minus zoom, F fits all.': 'ラック。矢印で移動、＋と−で拡大縮小、Fで全体表示。',
  'Diagram. Arrows pan, plus and minus zoom, F fits all.': '配線図。矢印で移動、＋と−で拡大縮小、Fで全体表示。',
  'Saved': '保存しました', 'Unsaved': '未保存', 'Save failed': '保存失敗', 'Applying…': '適用中…',
  'Save locally to replace the previous rack': '端末に保存すると前のラックを置き換えます',
  'Virtual position saved': '表示位置を保存しました', 'audio slot unchanged': '音声スロットは変更していません',
  'Opened': '開きました', 'Save locally to keep': '残すには端末に保存してください',
  'Local project unavailable': '端末のプロジェクトを利用できません', 'Download a project to keep changes': 'プロジェクトを保存して変更を残してください',
  'Silent': '無音', 'Choose a monitor output': 'モニター出力を選んでください', 'Muted': '消音中',
  'Resume when ready': '再開を押してください', 'Test': 'テスト', 'Locked': '固定中',
  'Classic · four waveforms, no inputs': '従来版 · 4波形、入力なし', 'Loop · cycles freely, no inputs': 'ループ · 自走、入力なし',
  'SIG · ASR needs a gate or waveform': 'SIG · ASRにはゲートか波形が必要です', 'A + B · three outputs per bank': 'A + B · 各バンクに3出力',
  'IN · FREQ CV · LP output': 'IN · FREQ CV · LP出力', 'IN 1 + CV 1 only · raise LEVEL 1': 'IN 1 と CV 1 のみ · LEVEL 1を上げてください',
  'Four IN + CV · MASTER CV · raise LEVEL 1–4': '4入力＋CV · MASTER CV · LEVEL 1〜4を上げてください',
  '1V/OCT · pitch modulation': '1V/OCT · 音程変調', 'No free span': '空き幅が不足しています',
  'No matching module. Try OSC or FOLD.': '該当なし。OSC や FOLD で検索してください。',
  'Choose to add at the shown Left HP. No free span? Choose a precise position or add a row.': '表示された左端HPに追加します。空きがなければ位置を指定するか段を追加してください。',
  'Replace unsaved patch?': '未保存のパッチを置き換えますか？', 'Start a new rack?': '新しいラックを作成しますか？',
  'Replace local rack': '端末のラックを置換', 'Replace local rack?': '端末のラックを置き換えますか？',
  'Hide notes & scope': '鍵盤と波形を隠す', 'Show notes & scope': '鍵盤と波形を表示', 'Set CC1…': 'CC1の設定…',
  'Mute outputs…': '出力をミュート…', Unmute: 'ミュート解除', 'Mute outputs': '出力をミュート',
  'Cable': 'ケーブル', 'Rack sag': 'たるみ', 'Rack opacity': 'ラックの不透明度', 'New cables': '新しい配線',
  'Move with arrows, resize with Shift and arrows': '矢印で移動、Shiftと矢印でサイズ変更',
  'Minimize or restore': '最小化または復元', 'Drag guide or enter HP': 'ガイドをドラッグ、またはHPを入力',
  'Find a module': 'モジュールを検索', 'Precise placement': '位置を指定', 'Add 84 HP row': '84 HPの段を追加',
  'Patch examples · digital sketches': 'パッチの例', 'Rack row': '段', 'Left HP': '左端 HP',
  'Row pattern': '段構成', 'Origin row': '起点の段', 'Guide color': 'ガイドの色', 'Monitor tap': 'モニター出力',
  'Selected part actions': '選択した部品の操作', 'Note 60': 'ノート60', 'Note 72': 'ノート72',
  'Language & appearance': '言語と外観', 'Set CC1': 'CC1の設定', 'Choose jack': '端子を選ぶ',
  'Connect': '接続', 'Move this end': 'この端を移動', Unplug: '取り外す', 'Monitor this output': 'この出力を聴く',
  'Show on panel': 'パネルで表示', 'Show on node': 'ノードで表示', 'Move destination…': '接続先を移動…',
  'Remove module': 'モジュールを削除', 'Keep': '残す', 'Place module': '配置する', 'Neighbour': '隣のモジュール',
  'Amber': '琥珀', Mint: 'ミント', Blue: '青', Rose: 'ローズ', Violet: '紫',

  Rack: 'ラック', Diagram: '配線図', Split: '分割', Cables: 'ケーブル', Details: '詳細',
  Start: '開始', Stop: '停止', Panic: '消音', Resume: '再開', Retry: '再試行',
  'More actions': 'メニュー', 'Add a module': 'モジュール追加', 'Add module': 'モジュール追加',
  'Empty rack': '空のラック', 'Try a patch': 'パッチを試す', 'Choose output': '出力を選択',
  Close: '閉じる', Undo: '元に戻す', Redo: 'やり直す', Apply: '適用', Cancel: 'キャンセル',
  'Open JSON': 'JSONを開く', 'Download JSON': 'JSONを保存', 'Open project': 'プロジェクトを開く',
  'Download project': 'プロジェクトを保存', 'Save locally': '端末に保存', 'New rack': '新規ラック',
  'Rack actions': 'ラック操作', 'Diagram actions': '配線図の操作', Lessons: 'レッスン',
  'Controls & jacks': '操作と端子', 'Print patch': '印刷',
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
export function initialLocale() {
  document.documentElement.lang = read('tzdm.playground.language', ['en', 'ja'])
}
export function chrome({ byId, show, button, actions, dismiss, say }) {
  const root = document.documentElement
  const trigger = byId('language')
  const themes = ['system', 'light', 'dark']
  const prefix = 'tzdm.playground.'
  root.dataset.theme = read(prefix + 'theme', themes)
  const original = new WeakMap()
  function translate(node, key) {
    const value = node[key]
    if (!value) return
    const fields = original.get(node) ?? {}
    const previous = fields[key]
    const source = previous?.translated === value ? previous.source : value
    const translated = root.lang === 'ja' ? ja[source] ?? source.split(' · ').map(part => ja[part] ?? part).join(' · ') : source
    if (translated !== value) node[key] = translated
    fields[key] = { source, translated }
    original.set(node, fields)
  }
  function refresh() {
    for (const container of [document.querySelector('header'), byId('items'), byId('empty'), byId('tools'), byId('sheet').querySelector('.top')]) {
      const walker = document.createTreeWalker(container, NodeFilter.SHOW_TEXT)
      while (walker.nextNode()) {
        if (!walker.currentNode.parentElement.closest('article, textarea')) translate(walker.currentNode, 'nodeValue')
      }
      for (const node of container.querySelectorAll('[aria-label]')) translate(node, 'ariaLabel')
    }
  }
  const observer = new MutationObserver(refresh)
  for (const id of ['sheet', 'empty', 'power', 'panic', 'lessons']) {
    observer.observe(byId(id), { childList: true, subtree: true, characterData: true })
  }
  function accessible(node) {
    translate(node, 'ariaLabel')
    if (node.hasAttribute('title')) translate(node, 'title')
  }
  const stage = byId('stage')
  new MutationObserver(records => {
    if (root.lang !== 'ja') return
    for (const record of records) {
      if (record.type === 'attributes') accessible(record.target)
      for (const node of record.addedNodes) if (node.nodeType === Node.ELEMENT_NODE) {
        accessible(node)
        node.querySelectorAll('[aria-label]').forEach(accessible)
      }
    }
  }).observe(stage, { childList: true, attributes: true, attributeFilter: ['aria-label'], subtree: true })
  const status = byId('message')
  const feedback = () => { if (status.firstChild) translate(status.firstChild, 'nodeValue') }
  new MutationObserver(feedback).observe(status, { childList: true })
  function label() {
    document.querySelectorAll('#strip [aria-label], #feedback [aria-label], #views').forEach(accessible)
    accessible(stage)
    stage.querySelectorAll('[aria-label]').forEach(accessible)
    feedback()
    for (const node of document.querySelectorAll('.layout-panel span')) node.textContent = root.lang === 'ja' ? '配置専用' : 'Layout only'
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
