import { checkLayout } from './virtual.mjs'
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
    Object.keys(o).length === keys.split(' ').length && keys.split(' ').every(k => Object.hasOwn(o, k)))
}
function fresh(rack) {
  return { id: crypto.randomUUID(), cables: {}, notes: {}, defaults: { color: null, sag: 50, opacity: 100 },
    muted: [], positions: {}, pattern: rack?.layout?.rack.rows.some(r => r.u === 1) ? rack.layout.rack.rows.map(r => r.u) : [3], origin: 0, guides: [], panels: [] }
}
// A stock companion contains no work beyond the original v3. Compare
// against its own rows, since a different v3 can have a different pattern.
export function customized(ui, rack) {
  const base = fresh(rack)
  return Object.keys(base).some(k => k !== 'id' && (k === 'defaults'
    ? Object.keys(base.defaults).some(key => ui.defaults[key] !== base.defaults[key])
    : JSON.stringify(ui[k]) !== JSON.stringify(base[k])))
}

export function guestProject(storage, input) {
  if (!(input instanceof Uint8Array)) return input
  const rack = openPatch(input).rack
  if (rack.version !== 3) return input
  const bytes = storage.getItem(projectKey)
  if (bytes === null) return input
  const project = decodeProject(bytes)
  return project.input === saveRack(rack) ? { input, ui: project.ui } : input
}

function validate(ui, rack) {
  shape(ui, 'id cables notes defaults muted positions pattern origin guides panels')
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
  requireValid(Array.isArray(ui.muted) && new Set(ui.muted).size === ui.muted.length &&
    ui.muted.every(id => rack.sound.modules.some(m => m.id === id)))
  requireValid(ui.positions && typeof ui.positions === 'object' && !Array.isArray(ui.positions))
  for (const [id, pos] of Object.entries(ui.positions)) {
    shape(pos, 'left row')
    requireValid(integer(pos.row, -10000, 10000) && integer(pos.left, -10000, 10000) && rack.sound.modules.some(m => m.id === id))
  }
  requireValid(Array.isArray(ui.panels) && ui.panels.length <= 128)
  for (const p of ui.panels) {
    shape(p, 'id row left panel')
    requireValid(typeof p.id === 'string' && /^[a-z0-9-]{1,64}$/.test(p.id))
  }
  checkLayout(ui, rack)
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
    // A muted module releases its outgoing plugs in the audio projection.
    // The document keeps the exact cables, IDs and monitor for unmute.
    audio(rack, ui) {
      if (!ui.muted.length) return rack
      const enabled = port => !port || !ui.muted.includes(port.split('.')[0])
      const { cables, monitor } = rack.sound
      return { ...rack, sound: { ...rack.sound, cables: cables.filter(c => enabled(c.from)),
        monitor: enabled(monitor) ? monitor : null } }
    },
    initial(rack, restore) {
      try {
        saved = storage.getItem(projectKey)
        if (saved !== null) {
          const project = decodeProject(saved)
          if (restore && saveRack(rack) === project.input) return project.ui
          if (restore && customized(project.ui, JSON.parse(project.input)))
            throw Error('Project does not match local rack')
          if (!restore && storage.getItem('tzdm.playground.v3') === null)
            throw Error('Missing local rack')
        }
      } catch {
        protectedCopy = true
        warn('Local project unavailable · Download a project to keep changes')
      }
      return fresh(rack)
    },
    next(ui, prior, rack, command, boundary) {
      if (boundary) return command?.ui ? validate(structuredClone(command.ui), rack) : fresh(rack)
      if (command?.type === 'presentation') {
        const draft = validate(structuredClone(command.ui), rack)
        requireValid(draft.id === ui.id)
        return draft
      }
      if (prior.sound.modules === rack.sound.modules && prior.sound.cables === rack.sound.cables &&
          prior.layout.rack === rack.layout.rack) return ui
      const next = structuredClone(ui)
      next.muted = next.muted.filter(id => rack.sound.modules.some(m => m.id === id))
      for (const id of Object.keys(next.positions)) {
        const placement = r => r.layout.rack.placements.find(p => p.id === id)
        const before = placement(prior), after = placement(rack)
        if (!after || before.left !== after.left || before.row !== after.row) delete next.positions[id]
      }
      for (const id of Object.keys(next.notes)) if (!rack.sound.modules.some(m => m.id === id)) delete next.notes[id]
      if (command?.type === 'add' && command.virtual) {
        const added = rack.sound.modules.find(m => !prior.sound.modules.some(p => p.id === m.id))
        next.positions[added.id] = structuredClone(command.virtual)
      }
      if (command?.type === 'duplicate') {
        const copy = rack.sound.modules.find(m => !prior.sound.modules.some(p => p.id === m.id))
        if (Object.hasOwn(ui.notes, command.id)) next.notes[copy.id] = structuredClone(ui.notes[command.id])
        if (ui.muted.includes(command.id)) next.muted.push(copy.id)
      }
      for (const id of Object.keys(next.cables)) if (!rack.sound.cables.some(c => c.id === id)) delete next.cables[id]
      for (const { id } of rack.sound.cables) {
        if (next.defaults.color && !prior.sound.cables.some(c => c.id === id)) next.cables[id] = next.defaults.color
      }
      return validate(next, rack)
    },
    save(rack, ui, writeRack) {
      if (protectedCopy || storage.getItem(projectKey) !== saved) throw Error('Project changed')
      const value = encodeProject(JSON.parse(rack), ui)
      storage.setItem(projectKey, value)
      // Write the larger companion first. A quota failure leaves the
      // playable document untouched. If its write fails, restore the pair.
      try {
        writeRack()
      } catch (error) {
        if (storage.getItem(projectKey) === value) {
          if (saved === null) storage.removeItem(projectKey)
          else storage.setItem(projectKey, saved)
        }
        throw error
      }
      saved = value
    },
  }
}
