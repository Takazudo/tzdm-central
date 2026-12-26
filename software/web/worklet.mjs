// The published worklet is a single ES module. Only the compiled module and
// fixed-size plans cross from the control thread. No fetch or compile here.
const capacity = 2048
const maxEvents = 128
const uint = n => Number.isInteger(n) && n >= 0 && n <= 0xffffffff

class RackProcessor extends AudioWorkletProcessor {
  constructor({ processorOptions }) {
    super()
    const api = this.api = new WebAssembly.Instance(processorOptions.module).exports
    const engine = this.engine = api.tzdm_create(sampleRate)
    if (!engine) throw new Error('Unsupported rack sample rate')
    this.plan = new Uint8Array(api.memory.buffer, api.tzdm_plan_buffer(engine), api.tzdm_plan_bytes())
    this.monitor = new Float32Array(api.memory.buffer, api.tzdm_monitor(engine), capacity)
    this.generation = 0
    this.pending = null
    this.events = []
    this.failed = false

    // One contiguous window per 1/24 second. The receiver returns one credit
    // after consumption. A blocked main thread costs whole windows, never an
    // unbounded queue, and the frame number exposes any gap.
    this.packet = { type: 'scope', frame: 0, peak: 0, samples: new Float32Array(Math.ceil(sampleRate / 24)) }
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
    const { type, generation, id, offset, node, slot, value } = message
    if (type === 'control') {
      const valid = !this.pending && generation === this.generation && uint(offset) &&
        uint(node) && uint(slot) && Number.isFinite(value)
      let code = 1
      if (valid) code = this.events.length >= maxEvents ? 2
        : api.tzdm_set(engine, generation, offset, node, slot, value)
      if (!code) this.events.push({ offset, node, slot, value })
      this.port.postMessage({ type: 'control', id, code })
      return
    }
    if (type !== 'edit') throw new Error('Unknown command')
    const { plan, remap } = message
    if (this.pending || generation !== this.generation + 1 || !uint(generation) ||
        !(plan instanceof Uint8Array) || plan.length !== this.plan.length ||
        new DataView(plan.buffer, plan.byteOffset).getUint32(4, true) !== generation) {
      this.port.postMessage({ type: 'rejected', generation, code: 1 })
      return
    }
    this.plan.set(plan)
    const code = api.tzdm_stage(engine, this.plan.byteOffset)
    if (code) {
      this.port.postMessage({ type: 'rejected', generation, code })
      return
    }
    // Stage clears the engine queue. Rebind outstanding automation by the
    // surviving instance ID and model, with its remaining sample count.
    let keep = 0
    for (const event of this.events) {
      event.node = remap[event.node]
      if (event.node === -1) continue
      if (!uint(event.node) || api.tzdm_set(engine, generation, event.offset, event.node, event.slot, event.value))
        return this.fail('Control remap failed')
      this.events[keep++] = event
    }
    this.events.length = keep
    this.pending = { type: 'applied', generation }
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
    if (!this.render(out)) {
      out.fill(0)
      return this.fail('Invalid engine output or generation')
    }

    let keep = 0
    for (let i = 0; i < this.events.length; ++i) {
      const event = this.events[i]
      event.offset -= out.length
      if (event.offset >= 0) this.events[keep++] = event
    }
    this.events.length = keep
    if (this.pending) {
      this.generation = this.pending.generation
      this.port.postMessage(this.pending)
      this.pending = null
    }
    this.capture(out)
    return true
  }

  render(out) {
    const { api, engine, monitor } = this
    const expected = this.pending?.generation ?? this.generation
    for (let base = 0; base < out.length; base += capacity) {
      const frames = Math.min(capacity, out.length - base)
      if (api.tzdm_render(engine, frames) || (api.tzdm_generation(engine) >>> 0) !== expected) return false
      for (let i = 0; i < frames; ++i) {
        const sample = monitor[i]
        if (!Number.isFinite(sample)) return false
        out[base + i] = Math.max(-0.25, Math.min(0.25, sample))
      }
    }
    return true
  }

  capture(out) {
    const packet = this.packet
    for (let i = 0; i < out.length; ++i) {
      packet.samples[this.cursor++] = out[i]
      packet.peak = Math.max(packet.peak, Math.abs(out[i]))
      if (this.cursor === packet.samples.length) {
        if (this.credit) {
          this.credit = false
          this.port.postMessage(packet) // structured clone, keep the local buffer
        }
        packet.frame += this.cursor
        packet.peak = this.cursor = 0
      }
    }
  }
}

registerProcessor('tzdm-rack', RackProcessor)
