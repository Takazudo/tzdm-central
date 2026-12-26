import { freeze } from '../models.mjs'
import * as old from '../rack-v2.mjs'
import { canonical, check, fields, limits, list, PatchError, range, read } from './wire.mjs'
import { snapshot, validateRack } from './document.mjs'
import { initialLayout } from './layout.mjs'
import { reserve } from './commands.mjs'

function legacyRack(text) {
  try {
    return old.openPatch(text)
  } catch {
    throw new PatchError('LEGACY')
  }
}

function identify({ modules, cables, monitor }) {
  const ids = new Set(modules.map(m => m.id))
  return { modules, monitor, cables: cables.map(c => ({ id: reserve(ids, 'cable-'), ...c })) }
}

function branches(cables) {
  const groups = new Map()
  for (const { id, from, to } of cables) {
    if (!groups.has(from)) groups.set(from, { from, destinations: [] })
    groups.get(from).destinations.push({ id, to })
  }
  return [...groups.values()].filter(group => group.destinations.length > 1)
}

function project(rack, sound, hp) {
  return snapshot({
    format: 'tzdm.rack', version: 3, sound, layout: initialLayout(sound, rack.view, hp),
    bindings: { legacy: rack.bindings ?? [], macros: [] },
  })
}

// The original always travels separately. A legacy playback result contains
// only the frozen old rack, never an invalid v3 document.
export function openPatch(input) {
  const { text: original, value, legacy } = read(input)
  const source = { format: value.format, version: value.version }
  if (!legacy) return freeze({ mode: 'physical', original, source, rack: snapshot(value) })
  const rack = legacyRack(original)
  const sound = identify(rack.sound)
  const conflicts = branches(sound.cables)
  if (conflicts.length) return freeze({ mode: 'legacy', original, source, rack, conflicts })
  return freeze({ mode: 'physical', original, source, rack: project(rack, sound) })
}

export function exportOriginal(opened, candidate = opened.rack) {
  const { original, mode, rack } = openPatch(opened.original)
  if (Object.getOwnPropertyDescriptor(candidate ?? {}, 'version')?.value === 3) validateRack(candidate)
  else {
    try {
      old.validateRack(candidate)
    } catch {
      throw new PatchError('LEGACY')
    }
  }
  const differences = ['version', 'sound', 'bindings', 'view', 'layout']
    .filter(key => canonical(rack[key]) !== canonical(candidate[key]))
  check(!differences.length, 'LOSSY', '', { mode, differences })
  return original
}

const mult = old.descriptorFor('tzdm-b-mult', 1)

// Each new multiple consumes one existing origin and supplies six distinct
// outputs using the B normal. Feed the shallowest free socket first.
function distribute(group, ids, sound, report) {
  const available = [{ from: group.from, samples: 1 }]
  while (available.length < group.destinations.length) {
    const input = available.shift()
    const id = reserve(ids, 'split-')
    sound.modules.push(old.createInstance(id, mult.variant.model, mult.model.revision))
    sound.cables.push({ id: reserve(ids, 'cable-'), from: input.from, to: id + '.a-in' })
    for (const key of mult.slots.outputs) {
      available.push({ from: id + '.' + key, samples: input.samples + 1 })
    }
  }
  for (const { id, to } of group.destinations) {
    const { from, samples } = available.shift()
    sound.cables.find(c => c.id === id).from = from
    report.timing.push({ id, to, beforeSamples: 1, afterSamples: samples })
  }
}

// Supply original bytes again so a modified conflict list cannot redirect
// an operation. Only the explicit confirmation returns an editable v3 copy.
export function previewConversion(input, choices) {
  const opened = openPatch(input)
  check(opened.mode === 'legacy', 'CONVERSION')
  fields(choices, '/choices', ['remove', 'split', 'hp'])
  const { remove, split, hp } = choices
  list(remove, '/choices/remove', limits.cables)
  list(split, '/choices/split', limits.cables)
  range(hp, 1, limits.hp, '/choices/hp', true)
  const eligible = new Set(opened.conflicts.flatMap(g => g.destinations.map(d => d.id)))
  for (const id of remove) check(eligible.delete(id), 'CONVERSION', '/choices/remove')

  const original = opened.rack.sound
  const sound = identify(structuredClone(original))
  const ids = new Set([...sound.modules, ...sound.cables].map(item => item.id))
  const removed = sound.cables.filter(c => remove.includes(c.id))
  sound.cables = sound.cables.filter(c => !remove.includes(c.id))
  const remaining = branches(sound.cables)
  const selected = new Set(split)
  check(remaining.length === split.length && remaining.every(g => selected.delete(g.from)),
    'CONVERSION', '/choices/split')

  const beforeHP = original.modules.reduce((n, m) => n + old.descriptorFor(m.model, m.revision).variant.hp, 0)
  const report = {
    removed, timing: [], limitV: remaining.length ? mult.model.ports['a-in'].response.limitV : null,
    bindings: { preserved: opened.rack.bindings?.length ?? 0, disabled: 0 },
  }
  for (const group of remaining) distribute(group, ids, sound, report)
  const added = sound.modules.slice(original.modules.length)
  report.budget = {
    hp: { before: beforeHP, after: beforeHP + added.length * mult.variant.hp, limit: hp },
    modules: { before: original.modules.length, after: sound.modules.length, limit: limits.modules },
    cables: { before: original.cables.length, after: sound.cables.length, limit: limits.cables },
  }
  check(Object.values(report.budget).every(b => b.after <= b.limit), 'CAPACITY', '/choices', { report })

  const candidate = project(opened.rack, sound, hp)
  report.added = added
  report.placements = candidate.layout.rack.placements
  report.cables = candidate.sound.cables
  return freeze({ report, confirm: () => candidate })
}
