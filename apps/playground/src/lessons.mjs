import { createInstance, descriptorFor } from '@tzdm/contracts/registry-v3'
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
function builder() {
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
  function wire(pairs) {
    rack.sound.cables = pairs.map(([from, to], i) => ({ id: 'cable-' + (i + 1), from, to }))
  }
  return { rack, add, wire }
}
function finish(title, description, rack) {
  const input = saveRack(rack)
  return { title, description, input, rack: openPatch(input).rack }
}
function sketch(title, description, connected) {
  const { rack, add, wire } = builder()
  add('source', 'osc', 2)
  add('split', 'b-mult', 1)
  add('motion', 'ar', 2, { rise: .016, fall: .04 })
  add('tone', 'fold', 1, { depth: .35, level: .45 })
  if (!connected) {
    add('filter', 'vcf', 1)
    add('mix', 'mix4', 1, { level1: .5 })
  } else {
    wire([
      ['source.sin', 'split.a-in'], ['split.a-out-1', 'tone.fold-cv'],
      ['split.a-out-2', 'motion.sig'], ['source.tri', 'tone.in'], ['motion.env', 'tone.bias-cv'],
    ])
  }
  rack.sound.monitor = connected ? 'tone.out' : 'source.tri'
  return finish(title, description, rack)
}

// One patch that uses a new input on each of the four newest revisions.
function receiverExample() {
  const { rack, add, wire } = builder()
  add('source', 'osc', 3, { hz: 110, 'fm-depth': .3, 'pwm-depth': .6, 'sync-mode': 1 })
  add('drive', 'osc', 3, { hz: 55 })
  add('motion', 'ar', 3, { rise: .02, fall: .3 })
  add('filter', 'vcf', 2, { freq: .6, 'res-depth': .4, 'gain-depth': .6 })
  add('mix', 'mix4', 2, { level1: .6, level2: .4, 'master-depth': -.3 })
  wire([
    ['drive.sin', 'source.fm'], ['drive.tri', 'source.pwm'], ['drive.pul', 'source.sync'],
    ['drive.saw', 'motion.sig'], ['source.sin', 'motion.rise-cv'], ['source.pul', 'filter.in'],
    ['motion.env', 'filter.gain-cv'], ['filter.lp', 'mix.in1'], ['filter.out', 'mix.in2'],
    ['source.tri', 'mix.master-cv'],
  ])
  rack.sound.monitor = 'mix.out'
  return finish('New inputs', 'A second OSC drives FM, PWM and hard SYNC. ENV opens VCF GAIN. MIX4 uses two channels.', rack)
}

export const examples = [
  sketch('Patch lab', 'Choose OSC SIN to try 11 free inputs, including its own pitch. Monitoring TRI leaves the jack free.', false),
  sketch('One oscillator, several jobs', 'SIN drives FOLD CV and ASR through B-MULT. TRI feeds FOLD. Inspect ENV in Diagram or move its plug to another input.', true),
  receiverExample(),
]
