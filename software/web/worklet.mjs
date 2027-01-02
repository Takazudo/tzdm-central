// The published worklet is a single ES module. Only the compiled module,
// fixed-size plans and commands cross the port. No fetch or compile here.
const capacity = 2048
const uint = n => Number.isInteger(n) && n >= 0 && n <= 0xffffffff

function scope() {
  const size = Math.ceil(sampleRate / 24)
  return { type: 'scope', frame: 0, peak: 0, samples: new Float32Array(size), raw: new Float64Array(size) }
}

// Two reusable accumulators. A packet can cross render calls, never a
// generation/selection boundary. The processor holds at most one port credit.
function probeWindow(session) {
  return { type: 'probes', session, sampleRate, frames: Math.ceil(sampleRate / 24),
    frame: 0, generation: 0, selection: 0, serial: 0, dropped: 0,
    readings: Array.from({ length: 8 }, () => ({ min: 0, max: 0, last: 0, flags: 0 })) }
}

class RackProcessor extends AudioWorkletProcessor {
  constructor({ processorOptions }) {
    super()
    const api = this.api = new WebAssembly.Instance(processorOptions.module).exports
    const engine = this.engine = api.tzdm_create(sampleRate)
    if (!engine) throw new Error('Unsupported rack sample rate')
    // ABI 3 with the receiver feature (bit 1). Its generation is the third word.
    this.wide = !!processorOptions.wide
    const bytes = this.wide ? api.tzdm_wide_bytes(3, 2) : api.tzdm_plan_bytes()
    if (!bytes) throw new Error('Unsupported rack engine')
    this.plan = new Uint8Array(api.memory.buffer, this.wide ? api.tzdm_wide_buffer(engine) : api.tzdm_plan_buffer(engine), bytes)
    this.monitor = new Float32Array(api.memory.buffer, api.tzdm_monitor(engine), capacity)
    this.raw = new Float64Array(api.memory.buffer, api.tzdm_volts(engine), capacity)
    this.generation = this.latest = this.sequence = this.frame = 0
    this.abi = 0
    this.pending = null
    this.failed = false
    this.physical = !!processorOptions.physical
    this.preview = null
    this.selected = this.probeCursor = this.serial = this.dropped = 0
    this.probeCredit = true
    if (this.physical) {
      if (processorOptions.muted) api.tzdm_panic(engine)
      this.targets = new Uint32Array(api.memory.buffer, api.tzdm_probe_buffer(engine), 8)
      const readings = api.tzdm_probe_results(engine)
      this.values = new Float64Array(api.memory.buffer, readings, 8 * 5)
      this.words = new Uint32Array(api.memory.buffer, readings, 8 * 10)
      this.window = probeWindow(processorOptions.session)
      this.report = probeWindow(processorOptions.session)
    }

    // One outstanding scope window. Hold the first complete packet until
    // every chunk of this callback is valid. Drop whole windows without credit.
    this.packet = scope()
    this.delivery = scope()
    this.credit = true
    this.cursor = 0
    this.port.onmessageerror = () => this.fail('Unreadable command')
    this.port.onmessage = ({ data }) => {
      try { this.command(data) } catch { this.fail('Rack command failed') }
    }
  }

  command(message) {
    const { api, engine } = this
    if (!engine) return
    if (message.type === 'close') {
      api.tzdm_panic(engine)
      api.tzdm_destroy(engine)
      this.engine = 0
      this.port.close()
      return
    }
    if (this.failed) return
    if (message.type === 'credit') {
      this.credit = true
      return
    }
    if (message.type === 'probeCredit') {
      if (message.serial === this.serial) this.probeCredit = true
      return
    }
    if (message.type === 'edit') return this.stage(message)

    // MessagePort is FIFO. A duplicate must never replay a key. A gap could
    // mean we lost its release, so don't continue playing an uncertain graph.
    const { type, id, offset, node, slot, value, owner, note, velocity } = message
    if (!Number.isSafeInteger(id) || id < 1) return this.fail('Invalid command ID')
    if (id <= this.sequence) return
    if (id !== ++this.sequence) return this.fail('Missing rack command')
    const release = type === 'noteOff' || (type === 'noteOn' && velocity === 0)
    let generation = this.pending?.generation ?? this.generation
    let code = 1, frame = this.frame
    if (type === 'panic') {
      api.tzdm_panic(engine)
      if (this.preview) {
        this.preview.code = 5
        this.port.postMessage(this.preview)
        this.preview = null
      }
      generation = api.tzdm_generation(engine) >>> 0
      if (this.pending && (this.abi >= 2 || this.pending.abi >= 2)) {
        this.port.postMessage({ type: 'rejected', generation: this.pending.generation, cancelled: true })
        this.pending = null
      }
      code = 0
    } else if (type === 'resume') {
      if (uint(message.generation)) code = api.tzdm_resume(engine, message.generation)
    } else if (generation !== message.generation &&
        !(release && generation === message.nextGeneration && message.generation === this.previous)) {
      code = 3
    } else if (this.physical && !this.pending && (type === 'preview' || type === 'cancelPreview')) {
      if (this.preview) code = 4
      else if (type === 'cancelPreview') code = api.tzdm_cancel_preview(engine, generation)
      else if (uint(node) && uint(slot) && Number.isFinite(value))
        code = api.tzdm_preview(engine, generation, node, slot, value)
      if (!code) {
        this.preview = { type, id, generation, frame, code }
        return
      }
    } else if (this.physical && !this.pending && type === 'selectProbes') {
      const { addresses } = message
      if (addresses instanceof Uint32Array && addresses.length <= this.targets.length) {
        this.targets.set(addresses)
        code = api.tzdm_select_probes(engine, generation, this.targets.byteOffset, addresses.length)
        if (!code) {
          // Never include readings left over from a wider selection.
          for (let i = addresses.length; i < this.targets.length; ++i) {
            for (const packet of [this.window, this.report]) {
              const r = packet.readings[i]
              r.min = r.max = r.last = r.flags = 0
            }
          }
          this.selection = id
          this.selected = addresses.length
          this.probeCursor = this.dropped = 0
        }
      }
    } else if (uint(offset)) {
      frame += offset
      if (type === 'control') {
        if (!this.pending && uint(node) && uint(slot) && Number.isFinite(value))
          code = api.tzdm_set(engine, generation, offset, node, slot, value)
      } else if (type === 'noteOn' && uint(owner) && uint(note) && uint(velocity) && velocity > 0) {
        code = api.tzdm_note_on(engine, generation, offset, owner, note, velocity)
      } else if (release && uint(owner) && uint(note)) {
        // An acknowledged or staged switch to ABI 1 has already dropped the adapter.
        code = generation !== message.generation && (this.pending?.abi ?? this.abi) === 1 ? 0
          : api.tzdm_note_off(engine, generation, offset, owner, note)
        if (code === 2) return this.fail('Key-up reserve exhausted')
      } else if (type === 'cc1' && uint(value)) {
        code = api.tzdm_cc1(engine, generation, offset, value)
      }
    }
    this.port.postMessage({ type, id, generation, frame, code })
  }

  stage({ generation, plan, reset }) {
    const { api, engine } = this
    // Rejected and cancelled transactions consume their generation too.
    // Ignore duplicates, including a replay of the pending transaction.
    if (uint(generation) && generation <= this.latest) return
    if (!uint(generation) || generation !== this.latest + 1 || this.pending) {
      this.port.postMessage({ type: 'rejected', generation, code: this.pending ? 4 : 3 })
      return
    }
    this.latest = generation
    let code = 1
    if (plan instanceof Uint8Array && plan.length === this.plan.length &&
        new DataView(plan.buffer, plan.byteOffset).getUint32(this.wide ? 8 : 4, true) === generation) {
      this.plan.set(plan)
      // The engine retains accepted events in one transaction. A reserved
      // release must never compete with a surviving control for re-admission.
      const stage = this.wide
        ? (reset ? api.tzdm_stage_wide_reset : api.tzdm_stage_wide_remap)
        : this.physical
        ? (reset ? api.tzdm_stage_physical_reset : api.tzdm_stage_physical_remap)
        : (reset ? api.tzdm_stage_reset : api.tzdm_stage_remap)
      code = stage(engine, this.plan.byteOffset, this.plan.byteLength)
    }
    if (code) {
      this.port.postMessage({ type: 'rejected', generation, code })
      return
    }
    this.previous = this.generation
    this.pending = { type: 'applied', generation, frame: this.frame, abi: this.plan[0] }
    if (this.physical) this.pending.physical = true
  }

  fail(reason) {
    if (!this.failed) {
      this.failed = true
      this.port.postMessage({ type: 'fatal', reason })
    }
    return false
  }

  process(_inputs, outputs) {
    const out = outputs[0]?.[0]
    if (!this.engine || this.failed) {
      out?.fill(0)
      return false
    }
    if (!out?.length) return true
    if (!this.generation && !this.pending) {
      out.fill(0)
      return true
    }
    const hadCredit = this.credit, hadProbeCredit = this.probeCredit
    if (!this.render(out)) {
      out.fill(0)
      return this.fail('Invalid engine output or generation')
    }

    this.frame += out.length
    if (this.pending) {
      this.generation = this.pending.generation
      this.abi = this.pending.abi
      this.selected = this.probeCursor = 0
      this.port.postMessage(this.pending)
      this.pending = null
    }
    if (this.preview) {
      this.port.postMessage(this.preview)
      this.preview = null
    }
    if (hadProbeCredit && !this.probeCredit) this.port.postMessage(this.report)
    if (hadCredit && !this.credit) this.port.postMessage(this.delivery)
    return true
  }

  observe(frames, start) {
    const packet = this.window
    if (!this.probeCursor) packet.frame = start
    for (let i = 0; i < this.selected; i++) {
      const r = packet.readings[i]
      // tzdm_reading has a uint64 frame, three doubles, flags and count.
      const min = this.values[i * 5 + 1], max = this.values[i * 5 + 2]
      r.last = this.values[i * 5 + 3]
      r.flags = this.words[i * 10 + 8]
      if (!this.probeCursor || min < r.min) r.min = min
      if (!this.probeCursor || max > r.max) r.max = max
    }
    this.probeCursor += frames
    if (this.probeCursor !== packet.frames) return
    this.probeCursor = 0
    if (!this.probeCredit) {
      ++this.dropped
      return
    }
    this.probeCredit = false
    packet.generation = this.generation
    packet.selection = this.selection
    packet.serial = ++this.serial
    packet.dropped = this.dropped
    this.window = this.report
    this.report = packet
  }

  render(out) {
    const { api, engine, monitor, raw } = this
    const expected = this.pending?.generation ?? this.generation
    const probing = this.selected && !this.pending
    for (let base = 0; base < out.length;) {
      let frames = Math.min(capacity, out.length - base)
      if (probing) frames = Math.min(frames, this.window.frames - this.probeCursor)
      if (api.tzdm_render(engine, frames) || (api.tzdm_generation(engine) >>> 0) !== expected) return false
      if (probing) this.observe(frames, this.frame + base)
      for (let i = 0; i < frames; ++i) {
        if (!Number.isFinite(monitor[i]) || !Number.isFinite(raw[i])) return false
        const sample = out[base + i] = Math.max(-0.25, Math.min(0.25, monitor[i]))
        const packet = this.packet
        packet.raw[this.cursor] = raw[i]
        packet.samples[this.cursor++] = sample
        packet.peak = Math.max(packet.peak, Math.abs(sample))
        if (this.cursor === packet.samples.length) {
          if (this.credit) {
            this.credit = false
            this.packet = this.delivery
            this.delivery = packet
          }
          this.packet.frame = packet.frame + this.cursor
          this.packet.peak = this.cursor = 0
        }
      }
      base += frames
    }
    return true
  }
}

registerProcessor('tzdm-rack', RackProcessor)
