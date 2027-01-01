import { createInstance, descriptorFor } from '@tzdm/contracts/rack-v2'
import { lesson } from '@tzdm/contracts/lesson'
import { voiceLesson } from '@tzdm/contracts/voice-lesson'
import { openPatch, saveRack } from '@tzdm/contracts/rack-v3'

const camera = { panX: 0, panY: 0, zoom: 1 }
export const emptyRack = saveRack({
  format: 'tzdm.rack', version: 3,
  sound: { modules: [], cables: [], monitor: null },
  bindings: { macros: [], legacy: [] },
  layout: {
    cameras: { rack: camera, diagram: camera },
    diagram: { positions: [] },
    rack: { rows: [{ id: 'row-1', u: 3, hp: 84 }], placements: [] },
  },
})

export const lessons = [lesson, voiceLesson].map(({ title, patch }, i) => {
  const id = '0' + (i + 1), input = JSON.stringify(patch)
  return { id, title: id + ' · ' + title, input, rack: openPatch(input).rack }
})

// Treat the query only as a choice among bundled fixtures.
export function launch(search) {
  const ids = new URLSearchParams(search).getAll('lesson')
  const fixture = ids.length === 1 && lessons.find(l => l.id === ids[0])
  return { initial: fixture?.input, fallback: emptyRack, invalid: !!ids.length && !fixture }
}

export function chooseLesson(index, button, replace) {
  return lessons.map(({ title, input, rack }) => {
    const hp = rack.sound.modules.reduce((sum, m) => sum + index.faces[m.variant].hp, 0)
    return button(title + ' · ' + hp + ' HP · ' + rack.sound.cables.length + ' cables', () => replace(input))
  })
}

// Opening a file, even one with the same module IDs, is not a lesson launch.
// Camera movement is navigation. Patch edits, including wiring, change the title.
export function patchTitle(fixture, rack) {
  if (!fixture) return 'Custom rack'
  const contents = ({ sound, bindings, layout }) => JSON.stringify([sound, bindings, layout.rack, layout.diagram])
  return contents(fixture.rack) === contents(rack) ? fixture.title : 'Custom rack'
}

// Explicit menu choices only. No query aliases or storage migration.
function sketch(title, description, connected) {
  const rack = JSON.parse(emptyRack)
  let left = 0
  function add(id, model, revision, params = {}) {
    const m = createInstance(id, 'tzdm-' + model, revision)
    const i = rack.sound.modules.length
    rack.sound.modules.push({ ...m, params: { ...m.params, ...params } })
    rack.layout.rack.placements.push({ id, row: 'row-1', left, locked: false })
    rack.layout.diagram.positions.push({ id, x: (i % 3) * 360, y: Math.floor(i / 3) * 420 })
    left += descriptorFor(m.model, m.revision).variant.hp
  }
  add('source', 'osc', 2)
  add('split', 'b-mult', 1)
  add('motion', 'ar', 2, { rise: .016, fall: .04 })
  add('tone', 'fold', 1, { depth: .35, level: .45 })
  if (!connected) {
    add('filter', 'vcf', 1)
    add('mix', 'mix4', 1, { level1: .5 })
  } else {
    rack.sound.cables = [
      ['source.sin', 'split.a-in'], ['split.a-out-1', 'tone.fold-cv'],
      ['split.a-out-2', 'motion.sig'], ['source.tri', 'tone.in'], ['motion.env', 'tone.bias-cv'],
    ].map(([from, to], i) => ({ id: 'cable-' + (i + 1), from, to }))
  }
  rack.sound.monitor = connected ? 'tone.out' : 'source.tri'
  const input = saveRack(rack)
  return { title, description, input, rack: openPatch(input).rack }
}

export const examples = [
  sketch('Patch lab', 'Choose OSC SIN to try 11 free inputs, including its own pitch. Monitoring TRI leaves the jack free.', false),
  sketch('One oscillator, several jobs', 'SIN drives FOLD CV and ASR through B-MULT. TRI feeds FOLD. Inspect ENV in Diagram or move its plug to another input.', true),
]
