import { freeze } from './models.mjs'

export const lesson = freeze({
  id: 'folding-a-triangle', revision: 1, title: 'Folding a triangle',
  patch: {
    format: 'tzdm.patch', version: 1, profile: 'fold-study.1',
    modules: [
      { id: 'source', model: 'tzdm-osc', revision: 1, params: { hz: 110 } },
      { id: 'motion', model: 'tzdm-ar', revision: 1, params: { rise: 0.18, fall: 0.76 } },
      { id: 'tone', model: 'tzdm-fold', revision: 1, params: { fold: 0.28, level: 0.68, depth: 0.38, bias: 0 } },
    ],
    cables: [
      { from: 'source.tri', to: 'tone.in' },
      { from: 'motion.env', to: 'tone.fold-cv' },
    ],
    monitor: 'tone.out',
  },
})
