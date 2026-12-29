// One complete MIDI 1.0 message per call. No running status or stream buffering.
const realtime = new Map([[248, 'tick'], [250, 'start'], [251, 'continue'], [252, 'stop']])
const integer = (n, max = Number.MAX_SAFE_INTEGER) => Number.isSafeInteger(n) && n >= 0 && n <= max
const channel = n => integer(n, 16) && n > 0

export function decode(bytes) {
  if (!(Array.isArray(bytes) || bytes instanceof Uint8Array) || !bytes.length ||
      !integer(bytes[0], 255) || bytes[0] < 128) return 'malformed'
  const status = bytes[0]
  if (status === 240) return 'unsupported'
  const family = status >> 4
  const length = family === 15 ? (status === 242 ? 3 : [241, 243].includes(status) ? 2 : 1)
    : family === 12 || family === 13 ? 2 : 3
  if (bytes.length !== length) return 'malformed'
  for (let i = 1; i < length; ++i) if (!integer(bytes[i], 127)) return 'malformed'
  if (realtime.has(status)) return { kind: realtime.get(status) }
  if (![8, 9, 11].includes(family)) return 'unsupported'
  const [, key, value] = bytes
  const kind = family === 11 ? 'cc' : family === 9 && value ? 'on' : 'off'
  if (kind === 'cc' && key >= 120 && ![120, 121, 123].includes(key)) return 'unsupported'
  return { kind, channel: (status & 15) + 1, key, value }
}

export function defaults() {
  return {
    notes: [1], source: 'internal', division: 6,
    lanes: [1, 2, 3, 4].map(cc => ({
      channel: 1, cc, mode: 'cv', depth: 1, polarity: 'unipolar',
      target: cc === 1 ? '@test.cc1' : 'cc' + cc
    }))
  }
}

function validate({ notes, source, division, lanes }) {
  if (!Array.isArray(notes) || !notes.length || notes.length > 16 ||
      ![...notes].every(channel) || new Set(notes).size !== notes.length ||
      !['internal', 'external'].includes(source) || ![6, 24].includes(division) ||
      !Array.isArray(lanes) || lanes.length !== 4) throw new RangeError('input map')
  const targets = new Set()
  const routes = Array.from(lanes, ({ channel: ch, cc, mode, depth, polarity, target }) => {
    if (!channel(ch) || !integer(cc, 119) || !['cv', 'parameter'].includes(mode) ||
        !Number.isFinite(depth) || depth < 0 || depth > 1 ||
        !['unipolar', 'bipolar'].includes(polarity) ||
        typeof target !== 'string' || !/^[@a-zA-Z0-9._-]{1,80}$/.test(target) ||
        targets.has(target)) throw new RangeError('lane')
    targets.add(target)
    return { channel: ch, cc, mode, depth, polarity, target }
  })
  return { notes: new Set(notes), source, division, lanes: routes }
}

/**
 * @typedef {{kind:'on'|'off', owner:number, channel:number, note:number, velocity:number,
 * pitch:number, gate:number, velocityV:number}} Note
 * @typedef {{kind:'cv'|'parameter', lane:number, target:string, value:number}} Control
 * @typedef {{kind:'clock', phase:number, bpm:number|null, run:number, pulseFrames:number,
 * resetFrames:number, releaseSequence:boolean, syncLost:boolean}} Clock
 * @typedef {{kind:'learn', lane:number, channel:number, cc:number}} Learn
 * @typedef {{kind:'clear', reason:string, allSources:boolean}} Clear
 * @typedef {Note|Control|Clock|Learn|Clear} Intent
 * @typedef {{session:number, generation:number, targetEpoch:number, epoch:number}} Scope
 * @typedef {{ms:number, frame:number, rate:number}} Calibration
 */
export function receiver() {
  let scope, map, rate, origin, cursor, writable, order = 0, epoch = 0, learning = null
  let pitch = 0, running = false, lost = false, deadline = null, phase = 0, bpm = null
  const ticks = [], held = [], queue = []
  const counts = { malformed: 0, unsupported: 0, stale: 0, refused: 0, duplicate: 0,
    orphan: 0, late: 0, coalesced: 0, overflow: 0, future: 0 }
  function count(key) { counts[key]++ }
  function current(token) {
    if (scope && token === scope) return true
    count('stale')
    return false
  }

  /** @returns {(Clear & {scope: Scope}) | undefined} */
  function clear(token, reason = 'reset') {
    if (!current(token)) return
    scope = undefined
    held.length = queue.length = ticks.length = 0
    pitch = phase = 0
    running = lost = false
    learning = bpm = deadline = null
    return { scope: token, kind: 'clear', reason, allSources: reason === 'panic' }
  }

  /** @param {Calibration} calibration */
  function select({ session, generation, targetEpoch }, calibration, config = defaults()) {
    const { ms, frame, rate: hz } = calibration
    if (!integer(generation, 0xffffffff) || generation === 0) throw new RangeError('generation')
    if (![session, targetEpoch, frame].every(n => integer(n)) ||
        !Number.isFinite(ms) || ms < 0 || !integer(hz, 192000) || hz < 8000)
      throw new RangeError('calibration')
    const next = validate(config)
    const previous = scope && clear(scope, 'replace')
    map = next
    scope = Object.freeze({ session, generation, targetEpoch, epoch: ++epoch })
    rate = hz
    origin = { ms, frame }
    cursor = frame
    writable = frame
    return { scope, previous }
  }

  function learn(token, lane = null) {
    if (!current(token)) return
    if (lane !== null && !integer(lane, 3)) throw new RangeError('lane')
    learning = lane === null ? null : { lane, after: order }
  }

  // Admission is separate from application. Only adjacent, same-frame continuous
  // controls can be replaced. An unsafe overflow retires the entire input.
  function receive(token, bytes, ms, feasible = cursor) {
    if (!current(token)) return
    const event = decode(bytes)
    if (typeof event === 'string') return count(event)
    if (!Number.isFinite(ms) || ms < 0 || !integer(feasible))
      throw new RangeError('time')
    const requested = origin.frame + Math.round((ms - origin.ms) * rate / 1000)
    if (!Number.isSafeInteger(requested)) throw new RangeError('timestamp')
    // Advance only from writable frames. A future event may arrive before an earlier one.
    writable = Math.max(writable, cursor, feasible)
    if (requested > writable + 2048) {
      count('future')
      return clear(scope, 'lookahead')
    }
    const accepted = Math.max(writable, requested)
    const late = accepted - requested
    if (late) count('late')
    const receipt = { scope, ms, requested, accepted, late, order: ++order }
    const later = queue.findIndex(item => item.accepted > accepted)
    let index = later < 0 ? queue.length : later
    const last = queue[index - 1]
    if (learning === null && event.kind === 'cc' && event.key < 120 &&
        last?.accepted === accepted && last.event.kind === 'cc' &&
        last.event.channel === event.channel && last.event.key === event.key) {
      queue.splice(--index, 1)
      count('coalesced')
    }
    if (queue.length === 128) {
      count('overflow')
      return clear(scope, 'overflow')
    }
    queue.splice(index, 0, { ...receipt, event })
    return receipt
  }

  /** @returns {Note} */
  function voice(contact, kind) {
    const active = held.at(-1)
    if (active) pitch = (active.note - 60) / 12
    return { ...contact, kind, pitch, gate: active ? 5 : 0,
      velocityV: active ? 5 * active.velocity / 127 : 0 }
  }

  function release(contact) {
    held.splice(held.indexOf(contact), 1)
    return voice(contact, 'off')
  }

  function notes({ channel, key, value, kind }) {
    if (!map.notes.has(channel)) return []
    const contact = held.find(h => h.channel === channel && h.note === key)
    if (kind === 'off') {
      if (contact) return [release(contact)]
      count('orphan')
      return []
    }
    if (contact || held.length === 14) {
      count(contact ? 'duplicate' : 'refused')
      return []
    }
    let owner = 2
    while (held.some(h => h.owner === owner)) ++owner
    const next = { owner, channel, note: key, velocity: value }
    held.push(next)
    return [voice(next, 'on')]
  }

  /** @returns {Intent[]} */
  function controls({ channel, key, value }, sequence) {
    if (key === 120 || key === 123) return held.filter(h => h.channel === channel).map(release)
    if (key < 120 && learning && sequence > learning.after) {
      const { lane } = learning
      learning = null
      return [{ kind: 'learn', lane, channel, cc: key }]
    }
    return map.lanes.flatMap(({ channel: ch, cc, mode, depth, polarity, target }, lane) => {
      if (ch !== channel || (key !== 121 && key !== cc)) return []
      const unit = polarity === 'bipolar' ? 2 * value / 127 - 1 : value / 127
      return [{ kind: mode, target, lane, value: key === 121 ? 0 :
        (mode === 'cv' ? 5 : 1) * depth * unit }]
    })
  }

  /** @returns {Clock} */
  function clock(kind, frame) {
    const tick = kind === 'tick'
    if (kind === 'start' || kind === 'lost') {
      phase = 0
      ticks.length = 0
      bpm = null
      lost = kind === 'lost'
    }
    if (tick) {
      ticks.push(frame)
      if (ticks.length > 25) ticks.shift()
      if (ticks.length === 25) {
        const tempo = 60 * rate / (frame - ticks[0])
        bpm = tempo >= 20 && tempo <= 300 ? tempo : null
      }
    } else running = !lost && kind !== 'stop'
    if (running && (kind !== 'continue' || deadline == null)) deadline = frame + Math.ceil(rate / 2)
    if (!running) deadline = null
    const width = Math.round(rate / 500)
    const result = { kind: 'clock', phase, bpm, run: running ? 5 : 0, syncLost: lost,
      pulseFrames: tick && running && phase % map.division === 0 ? width : 0,
      resetFrames: kind === 'start' ? width : 0,
      releaseSequence: kind === 'stop' || kind === 'lost' }
    if (running && tick) phase = (phase + 1) % 24
    return result
  }

  /** Drain through an inclusive frame. first is the first still writable sample. */
  function drain(token, through, first = cursor) {
    if (!current(token)) return []
    if (!integer(through) || !integer(first) || first < cursor || through < first)
      throw new RangeError('window')
    const results = []
    function expire(frame) {
      if (deadline !== null && deadline <= frame) {
        const applied = Math.max(first, deadline)
        results.push({ scope, accepted: deadline, applied, intents: [clock('lost', applied)] })
      }
    }
    while (queue.length && queue[0].accepted <= through) {
      const { event, ...receipt } = queue.shift()
      const applied = Math.max(receipt.accepted, first)
      if (applied > receipt.accepted && !receipt.late) count('late')
      receipt.late = applied - receipt.requested
      expire(applied)
      const intents = event.kind === 'cc' ? controls(event, receipt.order)
        : event.kind === 'on' || event.kind === 'off' ? notes(event)
        : map.source === 'external' ? [clock(event.kind, applied)] : []
      results.push({ ...receipt, applied, intents })
    }
    expire(through)
    cursor = through + 1
    return results
  }

  return { select, receive, drain, clear, learn, get counts() { return { ...counts } } }
}
