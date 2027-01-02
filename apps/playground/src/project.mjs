import { openPatch, saveRack } from '@tzdm/contracts/rack-v3'

export const projectKey = 'tzdm.playground.project.v1'
const format = 'tzdm.playground.project'
const color = value => typeof value === 'string' && /^#[0-9a-f]{6}$/i.test(value)
const integer = (n, min, max) => Number.isInteger(n) && n >= min && n <= max
const text = v => typeof v === 'string' && v.length <= 4096
function requireValid(test) {
  if (!test) throw Error('Invalid project data · Check IDs, panel sizes and ranges')
}
function shape(o, keys) {
  requireValid(o && typeof o === 'object' && !Array.isArray(o) &&
    Object.keys(o).sort().join(' ') === keys.split(' ').sort().join(' '))
}
function fresh() {
  return { id: crypto.randomUUID(), cables: {}, notes: {}, defaults: { color: null, sag: 50, opacity: 100 },
    pattern: [3], origin: 0, guides: [], panels: [] }
}
function validate(ui, rack) {
  shape(ui, 'id cables notes defaults pattern origin guides panels')
  requireValid(typeof ui.id === 'string' && /^[a-z0-9-]{1,64}$/i.test(ui.id))
  shape(ui.defaults, 'color sag opacity')
  const { color: tint, sag, opacity } = ui.defaults
  requireValid((tint === null || color(tint)) && integer(sag, 0, 100) && integer(opacity, 10, 100))
  for (const [key, list] of [['cables', rack.sound.cables], ['notes', rack.sound.modules]]) {
    const map = ui[key]
    requireValid(map && typeof map === 'object' && !Array.isArray(map))
    for (const [id, value] of Object.entries(map)) {
      requireValid(list.some(item => item.id === id))
      if (key === 'notes') {
        shape(value, 'en ja')
        requireValid(text(value.en) && text(value.ja))
      } else requireValid(color(value))
    }
  }
  requireValid(Array.isArray(ui.pattern) && integer(ui.pattern.length, 1, 32) &&
    ui.pattern.every(u => u === 1 || u === 3) && integer(ui.origin, -10000, 10000))
  requireValid(Array.isArray(ui.guides) && ui.guides.length <= 128)
  for (const g of ui.guides) {
    shape(g, 'hp color repeat snap')
    requireValid(integer(g.hp, -10000, 10000) && color(g.color) &&
      typeof g.repeat === 'boolean' && typeof g.snap === 'boolean' && (!g.repeat || g.hp > 0))
  }
  requireValid(Array.isArray(ui.panels) && !ui.panels.length)
  return ui
}
export function encodeProject(rack, ui) {
  requireValid(rack.version === 3)
  return JSON.stringify({ format, version: 1, rack: JSON.parse(saveRack(rack)), ui: validate(ui, rack) })
}
export function decodeProject(bytes) {
  const data = JSON.parse(typeof bytes === 'string' ? bytes : new TextDecoder('utf-8', { fatal: true }).decode(bytes))
  shape(data, 'format version rack ui')
  requireValid(data.format === format && data.version === 1 && data.rack.version === 3)
  const input = JSON.stringify(data.rack)
  const rack = openPatch(input).rack
  return { input: saveRack(rack), ui: validate(data.ui, rack) }
}

export function presentation(storage, warn) {
  let saved, protectedCopy = false
  return {
    initial(rack, restore) {
      try {
        saved = storage.getItem(projectKey)
        if (saved !== null) {
          const project = decodeProject(saved)
          if (restore && saveRack(rack) === project.input) return project.ui
          if (restore) throw Error('Project does not match local rack')
        }
      } catch {
        protectedCopy = true
        warn('Local project unavailable · Download a project to keep changes')
      }
      return fresh()
    },
    next(ui, prior, rack, command, boundary) {
      if (boundary) return command?.ui ? validate(structuredClone(command.ui), rack) : fresh()
      if (command?.type === 'presentation') {
        const draft = validate(structuredClone(command.ui), rack)
        requireValid(draft.id === ui.id)
        return draft
      }
      const next = structuredClone(ui)
      for (const id of Object.keys(next.notes)) if (!rack.sound.modules.some(m => m.id === id)) delete next.notes[id]
      if (command?.type === 'duplicate' && Object.hasOwn(ui.notes, command.id)) {
        const copy = rack.sound.modules.find(m => !prior.sound.modules.some(p => p.id === m.id))
        next.notes[copy.id] = structuredClone(ui.notes[command.id])
      }
      for (const id of Object.keys(next.cables)) if (!rack.sound.cables.some(c => c.id === id)) delete next.cables[id]
      for (const { id } of rack.sound.cables) {
        if (next.defaults.color && !prior.sound.cables.some(c => c.id === id)) next.cables[id] = next.defaults.color
      }
      return validate(next, rack)
    },
    save(rack, ui) {
      if (protectedCopy || storage.getItem(projectKey) !== saved) throw Error('Project changed')
      const value = encodeProject(JSON.parse(rack), ui)
      storage.setItem(projectKey, value)
      saved = value
    },
  }
}
