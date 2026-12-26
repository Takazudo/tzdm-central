// Synthetic patch values and independent expected results. No renderer is needed.
import { lesson } from '../lesson.mjs'

const settings = { hz: 110, rise: 0.18, fall: 0.76, fold: 0.28, depth: 0.38, bias: 0, level: 0.68 }
const destinations = [null, 'tone.fold-cv', 'tone.bias-cv']

export function* studies() {
  for (const [route, to] of destinations.entries()) {
    for (const wave of ['sin', 'tri', 'saw', 'pul']) {
      const patch = structuredClone(lesson.patch)
      patch.modules.reverse()
      patch.cables = to ? [{ from: 'motion.env', to }] : []
      patch.cables.push({ from: 'source.' + wave, to: 'tone.in' })
      yield { patch, expected: { ...settings, wave, route } }
    }
  }
}

export function* faults() {
  const changes = [
    p => { p.format = 'other' },
    p => { p.version++ },
    p => { p.profile = 'unknown' },
    p => { p.modules[1].model = 'tzdm-noise' },
    p => { p.modules[1].revision++ },
    p => { p.modules[0] = structuredClone(p.modules[2]) },
    p => { p.modules.pop() },
    p => { p.cables[1] = { from: 'source.pul', to: 'tone.in' } },
    p => { p.cables[0].from = 'source.sync' },
    p => { p.cables[0].to = 'tone.out' },
    p => { p.cables[1].from = 'absent.env' },
    p => { p.monitor = 'tone.in' },
    p => { delete p.modules[2].params.depth },
    p => { p.modules[2].params.bias = 1.001 },
    p => { p.modules[0].params.hz = '110' },
    p => { p.cables.shift() },
    p => { p.modules[2].params.pan = 0 },
  ]
  for (const change of changes) {
    const patch = structuredClone(lesson.patch)
    change(patch)
    yield patch
  }
}
