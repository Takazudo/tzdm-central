import { freeze } from '../models.mjs'
import { canonical, check, fields, list } from '../v3/wire.mjs'
import { limits } from './wire.mjs'

// Pure one-step reduction. The session retains the old state until the
// gesture succeeds. It owns revision checks, acknowledgement and origin.
export function historyStep(state, change, validateRack) {
  fields(state, '', ['past', 'present', 'future'])
  const present = validateRack(state.present)
  list(state.past, '/past', limits.undo)
  list(state.future, '/future', limits.undo)
  check(state.past.length + state.future.length <= limits.undo, 'CAPACITY')
  const past = state.past.map(validateRack)
  const future = state.future.map(validateRack)
  if (change === 'undo' || change === 'redo') {
    const [from, to] = change === 'undo' ? [past, future] : [future, past]
    check(from.length, 'STALE')
    to.push(present)
    return freeze({ past, present: from.pop(), future })
  }
  const next = validateRack(change)
  if (canonical(next) === canonical(present)) return freeze({ past, present, future })
  return freeze({ past: [...past.slice(1 - limits.undo), present], present: next, future: [] })
}
