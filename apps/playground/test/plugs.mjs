import assert from 'node:assert/strict'
import { createInstance } from '@tzdm/contracts/rack-v2'
import { compilePhysicalRack } from '@tzdm/engine/compile-v3'
import { observe, initial, voice } from './audio.mjs'
import { geometry } from './geometry.mjs'

const port = (p, id) => p.locator('#world [data-port="' + id + '"]')
const action = (p, name) => p.locator('#items').getByRole('button', { name, exact: true })
const cables = p => p.evaluate(() => [...document.querySelectorAll('#world .wire [data-cable]')].map(group => {
  const [from, to] = Array.from(group.querySelectorAll('[data-plug]'), e => e.dataset.plug)
  return { id: group.dataset.cable, from, to }
}))
const centre = node => node.evaluate(n => {
  const r = n.getBoundingClientRect()
  return { x: r.x + r.width / 2, y: r.y + r.height / 2 }
})
const state = p => p.evaluate(() => ({
  printed: document.querySelector('#print').textContent,
  stored: JSON.parse(localStorage.getItem('tzdm.playground.v3')),
  history: document.querySelector('#undo').title,
  writes, plans: trace.edits, generation: trace.events.findLast(e => e.type === 'applied').generation,
}))
const waitWrites = (p, count) => p.waitForFunction(n => window.writes === n, count)
const down = async (p, point) => {
  await p.mouse.move(point.x, point.y)
  await p.mouse.down()
}
async function drag(p, start, end) {
  await down(p, await centre(port(p, start)))
  const q = typeof end === 'string' ? await centre(port(p, end)) : end
  await p.mouse.move(q.x, q.y, { steps: 6 })
  await p.mouse.up()
}

async function tip(p, target) {
  const ends = p.locator('.tether circle')
  assert.equal(await ends.count(), 1)
  const pt = await centre(ends)
  const error = Math.max(Math.abs(pt.x - target.x), Math.abs(pt.y - target.y))
  assert(error <= 1, 'plug tip error ' + error)
  return error
}

export async function lifecycle(p, capture) {
  await p.click('#scale')
  await p.click('#power')
  await p.waitForFunction(() => window.trace?.peak > 0)
  const original = await state(p)
  assert.deepEqual([original.history, original.stored, original.plans, original.generation, original.writes],
    ['0 to undo · 0 to redo', null, 1, 1, 0])
  const source = 'tone.fold-cv', bias = 'tone.bias-cv'
  const a = await centre(port(p, source)), b = await centre(port(p, bias))
  const lead = p.locator('#world [data-cable=cable-2] path').first()
  // Measure along the rendered curve from its IN, including a point just
  // outside the 1x socket. The latter cannot pass via the button hit area.
  for (const offset of [0, 8, 25]) {
    const point = await lead.evaluate((n, px) => {
      const m = n.getScreenCTM()
      const q = n.getPointAtLength(n.getTotalLength() - px / m.a).matrixTransform(m)
      return { x: q.x, y: q.y, direct: !!document.elementFromPoint(q.x, q.y).closest('.hit') }
    }, offset)
    assert.equal(point.direct, offset !== 25)
    const before = await state(p)
    await down(p, point)
    await p.mouse.move(b.x, b.y, { steps: 10 })
    await tip(p, b)
    assert.equal(await p.locator('.lifted').getAttribute('data-cable'), 'cable-2')
    assert.equal(await p.locator('.eligible.hover-end').getAttribute('data-port'), bias)
    assert.deepEqual(await state(p), before)
    assert.deepEqual(await cables(p), initial.sound.cables)
    if (offset === 0) await capture(p, 'plug-1x-preview')
    await p.mouse.up()
    await waitWrites(p, before.writes + 1)
    const next = await state(p)
    const moved = [{ ...initial.sound.cables[0] }, { ...initial.sound.cables[1], to: bias }]
    assert.deepEqual(next.stored.sound, { ...initial.sound, cables: moved })
    assert.deepEqual(await cables(p), moved)
    assert.deepEqual([next.history, next.plans, next.generation], ['1 to undo · 0 to redo', before.plans + 1, before.generation + 1])
    assert.equal(await p.locator('.tether,.lifted').count(), 0)
    await p.keyboard.press('Control+z')
    await waitWrites(p, before.writes + 2)
    const undo = await state(p)
    assert.equal(undo.history, '0 to undo · 1 to redo')
    assert.deepEqual(undo.stored.sound, initial.sound)
    assert.deepEqual(await cables(p), initial.sound.cables)
    await p.keyboard.press('Control+Shift+z')
    await waitWrites(p, before.writes + 3)
    assert.deepEqual((await state(p)).stored, next.stored)
    await p.click('#undo')
    await waitWrites(p, before.writes + 4)
  }

  const before = await state(p)
  await p.keyboard.down('Shift')
  await drag(p, bias, 'motion.env')
  await p.keyboard.up('Shift')
  assert.match(await p.innerText('#message'), /B-MULT/)
  await capture(p, 'plug-occupied')
  for (const [start, end] of [[source, 'tone.in'], [source, 'source.saw'], [bias, 'source.tri'],
    ['source.tri', 'motion.env'], ['source.saw', 'source.sin'], [source, { x: 40, y: 320 }]]) {
    await drag(p, start, end)
    assert.deepEqual(await state(p), before)
    assert.equal(await p.locator('.tether,.lifted').count(), 0)
  }
  for (const cancel of ['original', 'capture', 'resize']) {
    await down(p, a)
    await p.mouse.move(b.x, b.y, { steps: 5 })
    if (cancel === 'capture') await p.evaluate(() => document.querySelector('#stage').releasePointerCapture(1))
    if (cancel === 'resize') await p.setViewportSize({ width: 1440, height: 988 })
    await p.mouse.move(a.x, a.y)
    await p.mouse.up()
    assert.deepEqual(await state(p), before)
    assert.equal(await p.locator('.tether,.lifted').count(), 0)
  }
  await p.setViewportSize({ width: 1440, height: 990 })
  await p.click('#menu')
  await action(p, 'Lock cables').click()
  await drag(p, source, bias)
  await port(p, source).press('Delete')
  await p.keyboard.press('Control+Shift+z')
  await p.click('#menu')
  await action(p, 'Open JSON').click()
  await p.setInputFiles('#file', { name: 'voice.json', mimeType: 'application/json', buffer: Buffer.from(JSON.stringify(voice)) })
  await p.locator('#problem').waitFor()
  assert.match(await p.innerText('#problem'), /Unlock cables/)
  assert.deepEqual(await state(p), before)
  await p.click('#close')
  await p.click('#menu')
  await action(p, 'Unlock cables').click()
  const invalid = structuredClone(initial)
  invalid.sound.cables.push({ id: 'branch', from: 'source.tri', to: bias })
  await p.click('#menu')
  await action(p, 'Open JSON').click()
  await p.setInputFiles('#file', { name: 'branch.json', mimeType: 'application/json', buffer: Buffer.from(JSON.stringify(invalid)) })
  await p.locator('#problem').waitFor()
  assert.match(await p.innerText('#problem'), /Output already connected/)
  assert.deepEqual(await state(p), before)
  await p.click('#close')

  await drag(p, 'source.tri', 'source.saw')
  await waitWrites(p, 13)
  assert.deepEqual((await cables(p))[0], { ...initial.sound.cables[0], from: 'source.saw' })
  await down(p, await centre(port(p, 'source.saw')))
  await p.mouse.move(750, 650, { steps: 3 })
  const zone = await centre(p.locator('#unplug'))
  await p.mouse.move(zone.x, zone.y, { steps: 6 })
  await p.mouse.up()
  await waitWrites(p, 14)
  assert.deepEqual(await cables(p), [initial.sound.cables[1]])
  await drag(p, 'tone.in', 'source.tri')
  await waitWrites(p, 15)
  assert.deepEqual((await cables(p))[1], { ...initial.sound.cables[0], id: 'cable-3' })
  await port(p, 'source.tri').press('Delete')
  await waitWrites(p, 16)
  assert.deepEqual(await cables(p), [initial.sound.cables[1]])
  // Keyboard only, starting at the empty IN. Use the real focused buttons.
  await port(p, 'tone.in').press('Enter')
  await p.keyboard.press('Enter')
  await capture(p, 'plug-picker-focus')
  assert.match(await p.locator(':focus').innerText(), /@test.pitch/)
  for (let i = 0; i < 5; ++i) await p.keyboard.press('Tab')
  assert.match(await p.locator(':focus').innerText(), /source.tri/)
  await p.keyboard.press('Space')
  await waitWrites(p, 17)
  assert.equal(await p.locator(':focus').getAttribute('data-port'), 'source.tri')
  assert.deepEqual((await cables(p))[1], { ...initial.sound.cables[0], id: 'cable-4' })
  await port(p, source).press('Shift+F10')
  await p.keyboard.press('Enter')
  assert.match(await p.locator(':focus').innerText(), /tone.bias-cv/)
  await p.keyboard.press('Enter')
  await waitWrites(p, 18)
  assert.deepEqual((await cables(p))[0], { ...initial.sound.cables[1], to: bias })
  const end = await state(p)
  assert.deepEqual([end.writes, end.plans, end.generation, end.history], [18, 19, 19, '6 to undo · 0 to redo'])
  await down(p, b)
  await p.mouse.move(a.x, a.y)
  await p.keyboard.press('Escape')
  await p.mouse.up()
  assert.equal(await p.textContent('#power'), 'Start')
  assert.equal(await p.locator('.tether,.lifted').count(), 0)
  assert.deepEqual(await state(p), end)
  console.log('J centre, 8/25 px shoulders, keyboard, reverse and rollback · writes/plans/generation', end.writes, end.plans, end.generation, end.history)
}

// The two files deliberately reuse the exact same cable ID and addresses.
// MIX4 OUT is J5 and FOLD OUT is J4. VCF IN and FOLD IN are both J1.
async function lockedHistory(p, capture, input) {
  const side = input ? 'in' : 'out'
  const address = 'tone.' + side
  const cable = input ? { from: 'source.tri', to: address } : { from: address, to: 'source.sig' }
  const source = createInstance('source', input ? 'tzdm-osc' : 'tzdm-ar', 2)
  const current = input ? 'tzdm-vcf' : 'tzdm-mix4'
  const menu = async name => { await p.click('#menu'); await action(p, name).click() }
  const camera = () => p.locator('#world').evaluate(n => n.style.transform)
  const snapshots = []
  for (const model of ['tzdm-fold', current]) {
    const sound = { modules: [source, createInstance('tone', model, 1)], cables: [cable], monitor: cable.from }
    await menu('Open JSON')
    await p.setInputFiles('#file', { name: model + '.json', mimeType: 'application/json',
      buffer: Buffer.from(JSON.stringify({ format: 'tzdm.rack', version: 2, sound })) })
    await p.locator('#sheet').waitFor({ state: 'hidden' })
    if (model === current) {
      await p.click('#scale')
      await p.locator('#stage').press('ArrowRight')
    }
    await menu('Save locally')
    if (model === current) await action(p, 'Replace local rack').click()
    snapshots.push({ camera: await camera(), bytes: await p.evaluate(() => localStorage.getItem('tzdm.playground.v3')) })
  }
  assert.notEqual(snapshots[0].camera, snapshots[1].camera)
  const key = p.locator('[data-note="60"]')
  const hold = async () => {
    await key.focus()
    await p.keyboard.down('Space')
    await p.waitForFunction(() => trace.events.at(-1)?.type === 'noteOn')
    assert.equal(await key.getAttribute('aria-pressed'), 'true')
  }
  const undo = () => input ? p.keyboard.press('Control+z') : p.click('#undo')
  const read = async () => ({
    ...await state(p), camera: await camera(), wires: await cables(p),
    panel: await p.getAttribute('[data-instance="tone"] img', 'src'),
    ref: await port(p, address).getAttribute('data-ref'), held: await key.getAttribute('aria-pressed'),
    events: await p.evaluate(() => trace.events),
  })
  await p.click('#power')
  await p.waitForFunction(() => window.trace?.events.length)
  for (const index of [1, 0]) {
    const direction = index ? 'undo' : 'redo'
    const change = index ? undo : () => menu('Redo')
    await menu('Lock cables')
    await hold()
    const before = await read()
    assert.equal(before.stored.sound.modules[1].model, index ? current : 'tzdm-fold')
    assert.equal(before.panel, '/playground/panels/' + before.stored.sound.modules[1].variant + '.svg')
    assert.equal(before.ref, input ? 'J1' : index ? 'J5' : 'J4')
    assert.deepEqual(before.wires, [{ id: 'cable-1', ...cable }])
    assert.equal(before.history, index ? '2 to undo · 0 to redo' : '1 to undo · 1 to redo')
    assert.deepEqual([before.plans, before.generation, before.writes], [2 - index, 2 - index, 3 - index])
    assert.equal(before.camera, snapshots[index].camera)
    await change()
    assert.match(await p.innerText(index ? '#message' : '#problem'), /Unlock cables/)
    assert.deepEqual(await read(), before)
    assert.equal(await p.evaluate(() => localStorage.getItem('tzdm.playground.v3')), snapshots[index].bytes)
    await capture(p, 'plug-lock-' + side + '-' + direction)
    if (!index) await p.click('#close')
    await menu('Unlock cables')
    await change()
    await p.waitForFunction(() => document.querySelector('#message').textContent.includes('Unsaved'))
    assert.equal(await p.evaluate(() => writes), before.writes)
    await menu('Save locally')
    await action(p, 'Replace local rack').click()
    await waitWrites(p, before.writes + 1)
    assert.equal(await key.getAttribute('aria-pressed'), 'false')
    await p.keyboard.up('Space')
    assert.equal(await camera(), snapshots[1 - index].camera)
    assert.equal(await p.evaluate(() => localStorage.getItem('tzdm.playground.v3')), snapshots[1 - index].bytes)
  }
  // A locked parameter edit and its history still preserve the key and camera.
  await menu('Lock cables')
  await hold()
  const parameter = p.locator(input ? '[data-param="source.hz"]' : '[data-param="source.rise"]')
  const initial = await state(p)
  await parameter.press('ArrowUp')
  await waitWrites(p, 5)
  const edited = await state(p)
  assert.notDeepEqual(edited.stored, initial.stored)
  await undo()
  await waitWrites(p, 6)
  assert.deepEqual((await state(p)).stored, initial.stored)
  await menu('Redo')
  await waitWrites(p, 7)
  const final = await read()
  assert.deepEqual(final.stored, edited.stored)
  assert.deepEqual([final.history, final.plans, final.generation, final.held], ['3 to undo · 0 to redo', 6, 6, 'true'])
  assert.equal(final.camera, snapshots[1].camera)
  await p.keyboard.up('Space')
  await p.waitForFunction(() => trace.events.at(-1).type === 'noteOff')
  const events = await p.evaluate(() => trace.events)
  assert.deepEqual(events.map(e => [e.type, e.generation]), [
    ['applied', 1], ['noteOn', 1], ['applied', 2], ['noteOn', 2], ['applied', 3], ['noteOn', 3],
    ['applied', 4], ['applied', 5], ['applied', 6], ['noteOff', 6],
  ])
  for (const e of events) {
    if (e.type === 'noteOn') assert.equal(e.note, 60)
    if (e.type !== 'applied') assert.equal(e.code, 0)
  }
  console.log('J locked history', side, 'cameras', snapshots.map(s => s.camera), 'receipts',
    events.map(e => [e.type, e.generation, e.frame]))
}

export async function plugTests(browser, url, wasm, capture) {
  const errors = []
  const create = async (width, height, colorScheme) => {
    const page = await browser.newPage({ viewport: { width, height }, hasTouch: true,
      deviceScaleFactor: width <= 844 ? 2 : 1, colorScheme, locale: 'en-US' })
    page.on('pageerror', e => errors.push(e.message))
    page.setDefaultTimeout(5000)
    await page.addInitScript(observe)
    await page.goto(url + '?lesson=01')
    return page
  }
  for (const input of [false, true]) {
    const locked = await create(1440, 990, input ? 'dark' : 'light')
    await lockedHistory(locked, capture, input)
    await locked.close()
  }
  const phone = await create(390, 844, 'light')
  await touch(phone, capture)
  await phone.close()
  for (const theme of ['light', 'dark']) {
    const matrix = await create(theme === 'light' ? 1440 : 390, 990, theme)
    await targets(matrix, capture, theme)
    await matrix.close()
  }
  const p = await create(1440, 990, 'light')
  await lifecycle(p, capture)
  await p.close()
  const player = await create(1440, 990, 'dark')
  await signal(player, wasm, capture)
  await player.close()
  assert.deepEqual(errors, [])
}

// Instrument the existing observed port only in this browser context. The
// refusal goes through the actual processor's physical validator. Hold one
// genuine receipt to inspect the editor while a successful edit is pending.
export function faultInjection(delayRefusal = false) {
  window.AudioWorkletNode = class extends AudioWorkletNode {
    constructor(...args) {
      super(...args)
      const send = this.port.postMessage.bind(this.port)
      this.port.postMessage = message => {
        if (message.type === 'edit' && message.generation === 2) {
          // A second consumer of @test.gate on B-MULT B.
          // ABI 3: cable count at 20, pairs of addresses after 32 nodes.
          const plan = new DataView(message.plan.buffer), count = plan.getUint32(20, true)
          plan.setUint32(32 + 32 * 152 + 8 * count, 258, true)
          plan.setUint32(36 + 32 * 152 + 8 * count, 261 + 12 * 2 + 1, true)
          plan.setUint32(20, count + 1, true)
        }
        send(message)
      }
      this.port.addEventListener('message', event => {
        const { data } = event
        if (data.type === 'rejected') {
          window.refusal = data
          if (delayRefusal) {
            event.stopImmediatePropagation()
            window.rejectEdit = () => this.port.onmessage(event)
          }
        }
        if (data.type === 'applied' && data.generation === 3) {
          event.stopImmediatePropagation()
          window.acknowledge = () => this.port.onmessage(event)
        }
        if (data.type === 'probes' && data.generation === 4) window.receiver = data.readings[0]
      })
    }
  }
}

// Compare raw V and monitor samples at the worklet's actual command frames.
// The second handle omits only the final audio → SIG reroute.
function verifySignal(wasm, { events, windows, rate }, patches) {
  const api = new WebAssembly.Instance(wasm).exports
  const live = api.tzdm_create(rate), control = api.tzdm_create(rate)
  const handles = [live, control]
  const raw = handles.map(h => new Float64Array(api.memory.buffer, api.tzdm_volts(h), 2048))
  const monitor = handles.map(h => new Float32Array(api.memory.buffer, api.tzdm_monitor(h), 2048))
  let frame = 0, index = 0, pairs = 0, different = 0, after = 0
  const change = events.find(e => e.generation === 4 && e.type === 'applied').frame
  function advance(end, packet) {
    while (frame < end) {
      while (events[index]?.frame === frame) {
        const { type, generation, owner, note, velocity, code } = events[index++]
        for (const h of handles) {
          if (type === 'applied') {
            if (h === control && generation === 4) continue
            const plan = compilePhysicalRack(patches[generation], generation)
            const address = api.tzdm_plan_buffer(h)
            new Uint8Array(api.memory.buffer, address, plan.byteLength).set(plan)
            assert.equal(api.tzdm_stage_physical_remap(h, address, plan.byteLength), 0)
          } else {
            assert.equal(code, 0)
            if (type === 'noteOn') assert.equal(api.tzdm_note_on(h, generation, 0, owner, note, velocity), 0)
            else {
              assert.equal(type, 'noteOff')
              assert.equal(api.tzdm_note_off(h, generation, 0, 0, 60), 0)
            }
          }
        }
      }
      const n = Math.min(2048, end - frame, (events[index]?.frame ?? Infinity) - frame)
      assert(n > 0)
      for (const h of handles) assert.equal(api.tzdm_render(h, n), 0)
      if (packet) for (let i = 0; i < n; i++) {
        const j = frame + i - packet.frame
        assert.equal(raw[0][i], packet.raw[j])
        assert.equal(monitor[0][i], packet.samples[j])
        ++pairs
        if (frame + i >= change) {
          ++after
          if (raw[0][i] !== raw[1][i] && monitor[0][i] !== monitor[1][i]) ++different
        }
      }
      frame += n
    }
  }
  for (const packet of windows) {
    advance(packet.frame)
    advance(packet.frame + packet.samples.length, packet)
  }
  for (const h of handles) api.tzdm_destroy(h)
  assert.equal(index, events.length)
  assert(different > 0 && after >= rate / 10)
  console.log('J held note, refusal and SIN → SIG', { rate, pairs, after, different, events })
}

async function signal(p, wasm, capture) {
  await p.evaluate(faultInjection)
  await p.click('#lessons')
  await p.locator('#items button').filter({ hasText: /^02 · One envelope/ }).click()
  // Isolate bank B from A's normal before playing. Moving an OUT within
  // that independent feedback loop leaves the held voice path unchanged.
  await drag(p, 'split.b-out-2', 'split.b-in')
  await waitWrites(p, 1)
  await p.click('#power')
  const key = p.locator('[data-note="60"]')
  await p.waitForFunction(() => window.trace?.events.length)
  await key.focus()
  await p.keyboard.down('Space')
  await p.waitForFunction(() => trace.peak > 0)
  const initialVoice = await state(p)
  assert.equal(initialVoice.history, '2 to undo · 0 to redo')
  await drag(p, 'tone.bias-cv', '@test.gate')
  assert.match(await p.textContent('#message'), /B-MULT/)
  assert.deepEqual(await state(p), initialVoice)
  await drag(p, 'source.tri', 'source.saw')
  await p.waitForFunction(() => window.refusal && document.querySelector('#message').textContent.includes('Graph refused'))
  assert.deepEqual(await p.evaluate(() => [refusal.generation, refusal.code]), [2, 1])
  assert.deepEqual(await state(p), { ...initialVoice, plans: 2 })
  assert.equal(await p.locator(':focus').getAttribute('data-port'), 'source.tri')
  assert.equal(await key.getAttribute('aria-pressed'), 'true')
  assert.deepEqual(await cables(p), initialVoice.stored.sound.cables)
  await capture(p, 'plug-processor-refused')

  await drag(p, 'split.b-out-2', 'split.b-out-3')
  await p.waitForFunction(() => !!window.acknowledge)
  assert.deepEqual(await state(p), { ...initialVoice, plans: 3, generation: 3 })
  assert.deepEqual(await cables(p), initialVoice.stored.sound.cables)
  // Start another press while busy. A late threshold crossing must not
  // borrow the next revision, even with the same socket DOM nodes.
  await down(p, await centre(port(p, 'source.tri')))
  await p.evaluate(() => window.acknowledge())
  await waitWrites(p, 2)
  const held = await state(p)
  assert.equal(held.history, '3 to undo · 0 to redo')
  assert.equal(held.stored.sound.cables.length, 9)
  assert.deepEqual(held.stored.sound.cables.at(-1), { id: 'cable-9', from: 'split.b-out-3', to: 'split.b-in' })
  const free = await centre(port(p, 'source.sin'))
  await p.mouse.move(free.x, free.y, { steps: 4 })
  await p.mouse.up()
  assert.deepEqual(await state(p), held)
  assert.equal(await key.getAttribute('aria-pressed'), 'true')
  await p.keyboard.up('Space')
  await p.waitForFunction(() => trace.peak === 0 && trace.events.some(e => e.type === 'noteOff'))
  await key.focus()
  await p.keyboard.down('Space')
  await p.waitForFunction(() => trace.peak > 0)
  await down(p, await centre(port(p, '@test.gate')))
  const q = await centre(port(p, 'source.sin'))
  await p.mouse.move(q.x, q.y, { steps: 9 })
  assert.deepEqual(await state(p), held)
  assert.equal(await key.getAttribute('aria-pressed'), 'true')
  await capture(p, 'plug-held-note')
  await p.mouse.up()
  await waitWrites(p, 3)
  // Replacing a required strip path releases ownership. A later key-up
  // cannot release an unrelated key or replay the old note.
  assert.equal(await key.getAttribute('aria-pressed'), 'false')
  await p.keyboard.up('Space')
  const next = await state(p)
  assert.deepEqual([next.plans, next.generation, next.history], [4, 4, '4 to undo · 0 to redo'])
  assert.deepEqual(next.stored.sound.cables[1], { id: 'cable-2', from: 'source.sin', to: 'motion.sig' })
  await port(p, 'motion.sig').click()
  await p.waitForFunction(() => window.receiver && trace.windows.at(-1).frame > trace.events.at(-1).frame + trace.rate / 10)
  const { trace, receiver } = await p.evaluate(() => ({ trace: window.trace, receiver: window.receiver }))
  assert(receiver.min < 0 && receiver.max > 0)
  assert.deepEqual(trace.events.map(e => e.type), ['applied', 'noteOn', 'applied', 'noteOff', 'noteOn', 'applied'])
  verifySignal(wasm, trace, { 1: initialVoice.stored, 3: held.stored, 4: next.stored })
  console.log('J actual motion.sig window', receiver)
  await capture(p, 'plug-receiver')
}

async function touch(p, capture) {
  const cdp = await p.context().newCDPSession(p)
  const send = (type, ...touchPoints) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints })
  const a = await centre(port(p, 'tone.fold-cv'))
  const b = await centre(port(p, 'tone.bias-cv'))
  await send('touchStart', a)
  await send('touchMove', b)
  await tip(p, b)
  await p.mouse.move(a.x, a.y)
  await p.mouse.down()
  await p.mouse.up()
  await tip(p, b)
  await send('touchCancel')
  assert.equal(await p.locator('.tether,.lifted').count(), 0)
  await send('touchStart', a)
  await send('touchStart', a, b)
  await send('touchMove', a, { x: b.x, y: b.y + 32 })
  await send('touchEnd')
  assert.equal(await p.evaluate(() => writes), 0)
  assert.equal(await p.locator('.tether,.lifted').count(), 0)
  await p.click('#fit')
  await send('touchStart', a)
  await send('touchMove', b)
  await capture(p, 'plug-touch')
  await send('touchEnd')
  await waitWrites(p, 1)
  assert.deepEqual((await cables(p))[1], { ...initial.sound.cables[1], to: 'tone.bias-cv' })
  await port(p, 'tone.bias-cv').tap()
  assert(await p.isVisible('#sheet.choosing'))
  await port(p, 'tone.fold-cv').tap()
  await waitWrites(p, 2)
  assert.deepEqual(await cables(p), initial.sound.cables)
  await send('touchStart', a)
  await action(p, 'Unplug').waitFor()
  await send('touchEnd')
  await action(p, 'Unplug').tap()
  await waitWrites(p, 3)
  await port(p, 'tone.fold-cv').tap()
  await port(p, 'motion.env').tap()
  await waitWrites(p, 4)
  assert.deepEqual((await cables(p))[1], { ...initial.sound.cables[1], id: 'cable-3' })

  // At 1x most of the 40 HP rack is outside the phone. Scroll it under
  // the held plug, check a single unchanged SVG node on every frame, then
  // cancel. Camera, topology and saved bytes must all return together.
  await p.tap('#lessons')
  await p.locator('#items button').filter({ hasText: /^02 · One envelope/ }).tap()
  await p.tap('#scale')
  const transform = () => p.locator('#world').evaluate(n => n.style.transform)
  const before = await transform()
  const start = await centre(port(p, 'tone.in'))
  await send('touchStart', start)
  const edge = { x: 388, y: 320 }
  await send('touchMove', edge)
  const max = await p.evaluate(async edge => {
    const circle = document.querySelector('.tether circle')
    let error = 0
    for (let i = 0; i < 12; ++i) {
      await new Promise(requestAnimationFrame)
      const tips = document.querySelectorAll('.tether circle')
      if (tips.length !== 1 || circle !== tips[0]) throw Error('Tether replaced during edge scroll')
      const r = circle.getBoundingClientRect()
      error = Math.max(error, Math.abs(r.x + r.width / 2 - edge.x), Math.abs(r.y + r.height / 2 - edge.y))
    }
    return error
  }, edge)
  assert(max <= 1)
  assert.notEqual(await transform(), before)
  assert.equal(await p.evaluate(() => writes), 4)
  await geometry(p, voice)
  await capture(p, 'plug-edge')
  await send('touchCancel')
  assert.equal(await transform(), before)
  assert.deepEqual(await cables(p), voice.sound.cables)
  assert.equal(await p.locator('.tether,.lifted').count(), 0)
  assert.equal(await p.evaluate(() => writes), 4)
  await p.tap('#fit')
  await port(p, '@test.gate').tap()
  await port(p, 'source.saw').tap()
  assert.equal(await p.evaluate(() => writes), 4)
  await p.tap('#menu')
  await action(p, 'Save locally').tap()
  await action(p, 'Replace local rack').tap()
  await waitWrites(p, 5)
  assert.deepEqual((await cables(p))[1], { id: 'cable-2', from: 'source.saw', to: 'motion.sig' })
  console.log('J touch, wrong owner, tap-tap, pinch and edge scroll · max CSS px', max)
}

async function targets(p, capture, theme) {
  const peak = []
  for (const [width, height] of [[1440, 990], [1024, 768], [844, 390], [390, 844], [320, 640]]) {
    await p.setViewportSize({ width, height })
    await p.click('#fit')
    const a = await centre(port(p, 'tone.fold-cv')), b = await centre(port(p, 'tone.bias-cv'))
    await down(p, a)
    await p.mouse.move(b.x, b.y, { steps: 4 })
    peak.push(await tip(p, b), await geometry(p, initial))
    assert.equal(await p.locator('.hover-end').getAttribute('data-port'), 'tone.bias-cv')
    await capture(p, 'plug-' + width + '-' + theme)
    await p.mouse.move(a.x, a.y)
    await p.mouse.up()
    await port(p, 'source.saw').tap()
    assert(await p.evaluate(() => {
      const root = document.documentElement
      return root.scrollWidth <= innerWidth && root.scrollHeight <= innerHeight &&
        [...document.querySelectorAll('.hit[data-port],#sheet button,#panic')].every(el => {
          const r = el.getBoundingClientRect()
          const hit = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2)
          return el.contains(hit) && (el.matches('.hit') || (r.height >= 44 && r.width >= 44))
        })
    }), width + ' visible jack centres and controls')
    await p.tap('#close')
    assert.equal(await p.evaluate(() => writes), 0)
  }
  console.log('J transformed anchors and moving plugs', theme, 'max CSS px', Math.max(...peak))
}
