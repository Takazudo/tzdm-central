import { freeze } from '../models.mjs'
import * as old from '../rack-v3.mjs'
import { canonical, check, fields } from '../v3/wire.mjs'
import { upgrade } from './descriptors.mjs'
import { read } from './wire.mjs'

export const guestKeys = freeze(['tzdm.playground.v4', 'tzdm.playground.v3', 'tzdm.playground.v1'])

export function migration(rackCopy, presetCopy) {
  function project(rack) {
    return rackCopy({ ...rack, version: 4, groups: [], midi: [],
      sound: { ...rack.sound, modules: rack.sound.modules.map(upgrade) } })
  }

  function dryRun(input) {
    const { text, value } = read(input)
    if (value?.format === 'tzdm.group-preset') {
      presetCopy(value)
      check(false, 'VERSION')
    }
    if (value?.format === 'tzdm.rack' && value.version === 4) {
      return freeze({ mode: 'physical', source: { format: value.format, version: 4 },
        original: text, rack: rackCopy(value) })
    }
    const opened = old.openPatch(text)
    if (opened.mode === 'legacy') return opened
    return freeze({ ...opened, rack: project(opened.rack) })
  }

  function exportOriginal(opened, candidate = opened.rack) {
    const source = dryRun(opened.original)
    if (source.mode === 'legacy') {
      check(Object.getOwnPropertyDescriptor(candidate ?? {}, 'version')?.value !== 4, 'LOSSY')
      return old.exportOriginal(source, candidate)
    }
    const current = rackCopy(candidate)
    const differences = Object.keys(source.rack).filter(k => canonical(source.rack[k]) !== canonical(current[k]))
    check(!differences.length, 'LOSSY', '', { differences })
    return source.original
  }

  function previewConversion(input, choices) {
    const preview = old.previewConversion(input, choices)
    return freeze({ report: preview.report, confirm: () => project(preview.confirm()) })
  }

  // A snapshot must distinguish a missing key (null) from a failed read.
  // No storage access here. Private callers use dryRun directly.
  function restoreGuest(values) {
    fields(values, '', guestKeys)
    for (const key of guestKeys) {
      if (values[key] === null) continue
      check(typeof values[key] === 'string', 'UTF8')
      const opened = dryRun(values[key])
      const version = opened.source.version
      check(key === guestKeys[0] ? version === 4 : key === guestKeys[1] ? version === 3 : version <= 2, 'VERSION')
      return freeze({ key, opened })
    }
    return null
  }

  function guestWrite(expected, observed, acknowledged, conversion) {
    const prior = restoreGuest(expected)
    fields(observed, '', guestKeys)
    check(guestKeys.every(k => expected[k] === observed[k]), 'STALE')
    const next = rackCopy(acknowledged)
    if (prior?.opened.mode === 'physical' && canonical(prior.opened.rack) === canonical(next)) return null
    if (prior?.opened.mode === 'legacy') {
      check(conversion, 'CONVERSION')
      const confirmed = previewConversion(prior.opened.original, conversion).confirm()
      check(canonical(confirmed) === canonical(next), 'CONVERSION')
    }
    return freeze({ key: guestKeys[0], value: canonical(next) })
  }
  return { dryRun, exportOriginal, previewConversion, restoreGuest, guestWrite }
}
