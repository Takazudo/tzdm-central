import assert from 'node:assert/strict'
import { compilePhysicalRack } from '@tzdm/engine/compile-v3'
import { openPatch } from '@tzdm/contracts/rack-v3'
import { lesson } from '@tzdm/contracts/lesson'
import { voiceLesson } from '@tzdm/contracts/voice-lesson'

// Test process only. Observe the production port without modifying commands,
// processor bytes or render scheduling. Keep the trace bounded.
export function observe() {
  const write = Storage.prototype.setItem
  window.writes = 0
  Storage.prototype.setItem = function (key, ...args) {
    if (key === 'tzdm.playground.v3') window.writes++
    return write.call(this, key, ...args)
  }
  window.AudioWorkletNode = class extends AudioWorkletNode {
    constructor(context, name, options) {
      super(context, name, options)
      const t = window.trace = { rate: context.sampleRate, events: [], windows: [], edits: 0 }
      const sent = new Map()
      const send = this.port.postMessage.bind(this.port)
      this.port.postMessage = (message, ...args) => {
        if (['preview', 'noteOn', 'noteOff'].includes(message.type)) sent.set(message.id, message)
        if (message.type === 'edit') ++t.edits
        send(message, ...args)
      }
      this.port.addEventListener('message', event => {
        const { data } = event
        if (window.dropProbe && data.type === 'probes') {
          event.stopImmediatePropagation()
          window.lostProbe = true
          return
        }
        const { type, id, frame, generation, code } = data
        if (type === 'scope') {
          t.peak = data.peak
          if (t.windows.length < 192) t.windows.push({ frame, raw: [...data.raw], samples: [...data.samples] })
        } else if (['preview', 'cancelPreview', 'applied', 'noteOn', 'noteOff', 'panic'].includes(type)) {
          t.events.push({ ...sent.get(id), type, frame, generation, code })
          sent.delete(id)
        }
      })
    }
  }
}

// Re-run the entire pre-release trace in a fresh instance. Compare against
// a second render without the current drag to prove the sound changed.
export function replay(wasm, { rate, events, windows }, snapshots, start) {
  const api = new WebAssembly.Instance(wasm).exports
  const baseline = api.tzdm_create(rate), actual = api.tzdm_create(rate)
  const handles = [baseline, actual]
  const raw = handles.map(h => new Float64Array(api.memory.buffer, api.tzdm_volts(h), 2048))
  const monitor = handles.map(h => new Float32Array(api.memory.buffer, api.tzdm_monitor(h), 2048))
  let frame = 0, index = 0, pairs = 0, changed = 0, monitorChanges = 0
  const previews = events.slice(start).filter(e => e.type === 'preview')
  assert(new Set(previews.map(e => e.value)).size >= 2)
  function render(end, packet) {
    while (frame < end) {
      while (events[index]?.frame === frame) {
        const { type, value, node, slot, generation, code } = events[index]
        for (const h of handles) {
          if (type === 'applied') {
            const plan = compilePhysicalRack(snapshots[generation - 1], generation)
            const ptr = api.tzdm_plan_buffer(h)
            new Uint8Array(api.memory.buffer, ptr, plan.length).set(plan)
            assert.equal(api.tzdm_stage_physical_remap(h, ptr, plan.length), 0)
          } else if (type === 'noteOn') {
            const { offset, owner, note, velocity } = events[index]
            assert.equal(code, 0)
            assert.equal(offset, 0)
            assert.equal(note, 60)
            assert.equal(api.tzdm_note_on(h, generation, offset, owner, note, velocity), 0)
          } else {
            assert.equal(type, 'preview')
            assert.equal(code, 0)
            if (index < start || h === actual) assert.equal(api.tzdm_preview(h, generation, node, slot, value), 0)
          }
        }
        index++
      }
      const n = Math.min(2048, end - frame, (events[index]?.frame ?? Infinity) - frame)
      assert(n > 0)
      for (const h of handles) assert.equal(api.tzdm_render(h, n), 0)
      if (packet) for (let i = 0; i < n; i++) {
        const j = frame + i - packet.frame
        assert.equal(packet.raw[j], raw[1][i], 'raw frame ' + (frame + i))
        assert.equal(packet.samples[j], monitor[1][i], 'monitor frame ' + (frame + i))
        if (frame + i >= previews[0].frame) {
          pairs++
          if (raw[0][i] !== raw[1][i]) changed++
          if (monitor[0][i] !== monitor[1][i]) monitorChanges++
        }
      }
      frame += n
    }
  }
  for (const packet of windows) {
    render(packet.frame)
    render(packet.frame + packet.samples.length, packet)
  }
  handles.forEach(h => api.tzdm_destroy(h))
  assert(changed > 0 && monitorChanges > 0 && pairs > 0)
  assert(frame > previews[1].frame)
  return { pairs, changed, monitorChanges, values: previews.map(e => +e.value.toFixed(5)), frames: previews.map(e => e.frame) }
}

export const initial = openPatch(JSON.stringify(lesson.patch)).rack
export const voice = openPatch(JSON.stringify(voiceLesson.patch)).rack
