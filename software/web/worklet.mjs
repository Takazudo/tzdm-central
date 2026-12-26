// The published worklet is a single ES module. Only the compiled module,
// fixed-size plans and commands cross the port. No fetch or compile here.
const capacity = 2048
const uint = n => Number.isInteger(n) && n >= 0 && n <= 0xffffffff

function scope() {
  const size = Math.ceil(sampleRate / 24)
  return { type: 'scope', frame: 0, peak: 0, samples: new Float32Array(size), raw: new Float64Array(size) }
}

class RackProcessor extends AudioWorkletProcessor {
  constructor({ processorOptions }) {
    super()
    const api = this.api = new WebAssembly.Instance(processorOptions.module).exports
    const engine = this.engine = api.tzdm_create(sampleRate)
    if (!engine) throw new Error('Unsupported rack sample rate')
    this.plan = new Uint8Array(api.memory.buffer, api.tzdm_plan_buffer(engine), api.tzdm_plan_bytes())
    this.monitor = new Float32Array(api.memory.buffer, api.tzdm_monitor(engine), capacity)
    this.raw = new Float64Array(api.memory.buffer, api.tzdm_volts(engine), capacity)
    this.generation = this.latest = this.sequence = this.frame = 0
    this.abi = 0
    this.pending = null
    this.events = []
    this.failed = false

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
      this.events.length = 0
      generation = api.tzdm_generation(engine) >>> 0
      if (this.pending && (this.abi === 2 || this.pending.abi === 2)) {
        this.port.postMessage({ type: 'rejected', generation: this.pending.generation, cancelled: true })
        this.pending = null
      }
      code = 0
    } else if (type === 'resume') {
      if (uint(message.generation)) code = api.tzdm_resume(engine, message.generation)
    } else if (generation !== message.generation &&
        !(release && generation === message.nextGeneration && message.generation === this.previous)) {
      code = 3
    } else if (uint(offset)) {
      frame += offset
      if (type === 'control') {
        if (!this.pending && uint(node) && uint(slot) && Number.isFinite(value))
          code = api.tzdm_set(engine, generation, offset, node, slot, value)
        if (!code) this.events.push({ offset, node, slot, value })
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

  stage({ generation, plan, remap, reset }) {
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
        new DataView(plan.buffer, plan.byteOffset).getUint32(4, true) === generation) {
      this.plan.set(plan)
      code = reset ? api.tzdm_stage_reset(engine, this.plan.byteOffset) : api.tzdm_stage(engine, this.plan.byteOffset)
    }
    if (code) {
      this.port.postMessage({ type: 'rejected', generation, code })
      return
    }
    // Only slot automation needs rebinding. The engine owns the adapter
    // timeline and decides whether the new graph can retain it.
    if (reset) this.events.length = 0
    let keep = 0
    for (const event of this.events) {
      event.node = remap[event.node]
      if (event.node === -1) continue
      if (!uint(event.node) || api.tzdm_set(engine, generation, event.offset, event.node, event.slot, event.value))
        return this.fail('Control remap failed')
      this.events[keep++] = event
    }
    this.events.length = keep
    this.previous = this.generation
    this.pending = { type: 'applied', generation, frame: this.frame, abi: this.plan[0] }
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
    const hadCredit = this.credit
    if (!this.render(out)) {
      out.fill(0)
      return this.fail('Invalid engine output or generation')
    }

    this.frame += out.length
    let keep = 0
    for (let i = 0; i < this.events.length; ++i) {
      const event = this.events[i]
      event.offset -= out.length
      if (event.offset >= 0) this.events[keep++] = event
    }
    this.events.length = keep
    if (this.pending) {
      this.generation = this.pending.generation
      this.abi = this.pending.abi
      this.port.postMessage(this.pending)
      this.pending = null
    }
    if (hadCredit && !this.credit) this.port.postMessage(this.delivery)
    return true
  }

  render(out) {
    const { api, engine, monitor, raw } = this
    const expected = this.pending?.generation ?? this.generation
    for (let base = 0; base < out.length; base += capacity) {
      const frames = Math.min(capacity, out.length - base)
      if (api.tzdm_render(engine, frames) || (api.tzdm_generation(engine) >>> 0) !== expected) return false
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
    }
    return true
  }
}

registerProcessor('tzdm-rack', RackProcessor)
