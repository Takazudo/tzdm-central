// The reference laws behind the document IDs, for tests only.
import { Ar3, Mix42, Osc3, Vcf2 } from './receivers.mjs'

// Slot order of ../contracts/receivers.mjs, codes of ../engine/wide.h.
export const code = { 'tzdm-osc': 13, 'tzdm-ar': 14, 'tzdm-vcf': 15, 'tzdm-mix4': 16 }
// Each unit takes controls and jacks by ID and returns its outputs in slot order.
export const units = {
  'tzdm-osc': rate => {
    const unit = new Osc3(rate)
    return (p, v) => {
      const w = unit.process({ hz: p.hz, fmDepth: p['fm-depth'], pw: p.pw, pwmDepth: p['pwm-depth'],
        mode: ['off', 'hard'][p['sync-mode']] }, v)
      return [w.sin, w.tri, w.saw, w.pul]
    }
  },
  'tzdm-ar': rate => {
    const unit = new Ar3(rate)
    return (p, v) => [unit.process(p, { sig: v.sig, riseCv: v['rise-cv'], fallCv: v['fall-cv'] })]
  },
  'tzdm-vcf': rate => {
    const unit = new Vcf2(rate)
    return (p, v) => {
      const { lp, out } = unit.process({ freq: p.freq, res: p.res, depth: p.depth, resDepth: p['res-depth'],
        gain: p.gain, gainDepth: p['gain-depth'] }, { in: v.in, freqCv: v['freq-cv'], resCv: v['res-cv'], gainCv: v['gain-cv'] })
      return [lp, out]
    }
  },
  'tzdm-mix4': rate => {
    const unit = new Mix42(rate), four = [1, 2, 3, 4]
    return (p, v) => [unit.process({ levels: four.map(n => p['level' + n]),
      depths: four.map(n => p[n === 1 ? 'depth' : 'depth' + n]), master: p.master, masterDepth: p['master-depth'] },
    { ins: four.map(n => v['in' + n]), cvs: four.map(n => v['cv' + n]), masterCv: v['master-cv'] })]
  },
}
