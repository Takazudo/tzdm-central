// Generate a real, silent project. Open it with More actions → Open project.
import { pathToFileURL } from 'node:url'
import { emptyRack } from '../src/lessons.mjs'
import { encodeProject, presentation } from '../src/project.mjs'
import { models } from '../src/models.mjs'

export function layoutExample(code) {
  if (!Object.hasOwn(models, code)) throw new Error('Unknown module code')
  const rack = JSON.parse(emptyRack)
  const ui = presentation({ getItem: () => null }).initial(rack, false)
  const { panels } = models[code]
  ui.pattern = panels.map(panel => panel.u)
  ui.panels = panels.map((panel, row) => ({ id: 'example-' + row, panel: panel.id, row, left: 0 }))
  return encodeProject(rack, ui)
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href)
  process.stdout.write(layoutExample(process.argv[2]))
