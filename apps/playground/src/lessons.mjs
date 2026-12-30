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
