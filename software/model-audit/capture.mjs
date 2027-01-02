// Offline SCOPES sizing oracle. Input is the already delayed group voltage
// from a valid graph. The processor and the worklet do not import this file.
const columns = 320
const widths = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000]

function checkRate(rate) {
  if (!Number.isInteger(rate) || rate < 8000 || rate > 384000) throw new RangeError('Sample rate')
}

export class History {
  constructor(rate) {
    checkRate(rate)
    this.rate = rate
    this.raw = new Float32Array(32768)
    this.tiers = [4096, 2048, 4096].map((length, i) => ({
      hz: 32000 / 10 ** i, length, pairs: new Float32Array(2 * length),
    }))
    this.reset()
  }

  reset() {
    this.frame = 0
    for (const tier of this.tiers) tier.last = -1
  }

  push(volts) {
    const frame = this.frame++
    this.raw[frame % this.raw.length] = volts
    for (let i = 0; i < this.tiers.length; ++i) {
      const tier = this.tiers[i]
      if (tier.hz > this.rate) continue
      // Bin b includes exactly ceil(b*rate/hz) through ceil((b+1)*rate/hz)-1.
      const bin = Math.floor(frame * tier.hz / this.rate)
      const pos = 2 * (bin % tier.length)
      if (tier.last !== bin) {
        tier.last = bin
        tier.pairs[pos] = tier.pairs[pos + 1] = volts
      } else {
        if (volts < tier.pairs[pos]) tier.pairs[pos] = volts
        if (volts > tier.pairs[pos + 1]) tier.pairs[pos + 1] = volts
      }
    }
  }

  // Read one completed interval per column. A staggered picture may refer
  // back by one delivery period. Negative time is zero after a reset.
  picture(ms, output, offset = 0, end = this.frame) {
    if (!widths.includes(ms) || end < 0 || end > this.frame || this.frame - end > Math.ceil(this.rate / 24))
      throw new RangeError('Capture window')
    const tier = this.tiers[ms >= 1000 ? 2 : ms >= 100 ? 1 : 0]
    const raw = ms < 10 || tier.hz > this.rate
    const count = raw ? Math.ceil(ms * this.rate / 1000) : ms * tier.hz / 1000
    const start = (raw ? end : Math.floor(end * tier.hz / this.rate)) - count
    for (let x = 0; x < columns; ++x) {
      const first = start + Math.floor(x * count / columns)
      // Hold one sample across sub-frame columns.
      const after = Math.max(first + 1, start + Math.floor((x + 1) * count / columns))
      let lo = Infinity, hi = -Infinity
      for (let i = first; i < after; ++i) {
        const pos = 2 * (i % tier.length)
        const sample = i < 0 ? 0 : raw ? this.raw[i % this.raw.length] : tier.pairs[pos]
        lo = Math.min(lo, sample)
        hi = Math.max(hi, raw || i < 0 ? sample : tier.pairs[pos + 1])
      }
      output[offset++] = lo
      output[offset++] = hi
    }
  }
}

// plugs is a two-bit occupancy mask for the physical pair. A floating row
// draws zero with slot -1, even if one or both contacts have plugs.
export class Capture {
  constructor(rate, screens) {
    checkRate(rate)
    if (screens.length > 128 || new Set(screens.map(s => s.id)).size !== screens.length)
      throw new RangeError('Screen inventory')
    if (screens.filter(s => !s.floating).length > 64) throw new RangeError('Driven group capacity')
    this.period = Math.ceil(rate / 24)
    this.histories = []
    this.widths = new Uint16Array(screens.length).fill(20)
    this.rows = screens.map(({ id, plugs, floating }, index) => {
      if (![0, 1, 2, 3].includes(plugs) || typeof floating !== 'boolean' || (!floating && !plugs))
        throw new RangeError('Contact state')
      if (floating) return { id, plugs, floating, slot: -1 }
      const slot = this.histories.length
      this.histories.push({ index, history: new History(rate) })
      return { id, plugs, floating, slot }
    })
    this.buffers = [0, 1].map(() => ({
      widths: new Uint16Array(screens.length),
      ranges: new Float32Array(this.histories.length * columns * 2),
      frame: 0, generation: 0, serial: 0, dropped: 0,
    }))
    this.writing = this.serial = this.generation = 0
    this.pending = null
    this.reset(1)
  }

  reset(generation) {
    if (!Number.isSafeInteger(generation) || generation <= this.generation) throw new RangeError('Stale generation')
    this.generation = generation
    this.frame = this.dropped = this.next = 0
    for (const { history } of this.histories) history.reset()
    // Never reuse an outstanding buffer, including one from the last generation.
  }

  setTime(index, ms) {
    if (!this.rows[index] || !widths.includes(ms)) throw new RangeError('Screen setting')
    this.widths[index] = ms
  }

  acknowledge(generation, serial) {
    if (!this.pending || this.pending.generation !== generation || this.pending.serial !== serial) return false
    this.pending = null
    return true
  }

  push(values) {
    const count = this.histories.length
    if (values.length !== count) throw new RangeError('Missing group voltage')
    for (let i = 0; i < count; ++i) this.histories[i].history.push(values[i])
    const phase = this.frame++ % this.period
    if (this.frame <= this.period) return null
    const packet = this.buffers[this.writing]
    if (!phase) {
      this.next = 0
      packet.frame = this.frame - 1
      packet.widths.set(this.widths)
    }
    // At least 334 frames per period. Spread at most 64 rows over that
    // period, all referring to the same end frame and settings.
    if (this.next < count && phase === Math.floor(this.next * this.period / count)) {
      const { index, history } = this.histories[this.next]
      history.picture(packet.widths[index], packet.ranges, this.next * columns * 2, packet.frame)
      ++this.next
    }
    if (phase + 1 !== this.period) return null
    if (this.pending) {
      ++this.dropped
      return null
    }
    packet.generation = this.generation
    packet.serial = ++this.serial
    packet.dropped = this.dropped
    this.writing ^= 1
    this.pending = packet
    return packet
  }
}
