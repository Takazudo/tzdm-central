import { freeze } from './models.mjs'
import { createInstance, validateRack } from './rack-v2.mjs'

const source = createInstance('source', 'tzdm-osc', 2)
const motion = createInstance('motion', 'tzdm-ar', 2)
const split = createInstance('split', 'tzdm-b-mult', 1)
const tone = createInstance('tone', 'tzdm-fold', 1)
const filter = createInstance('filter', 'tzdm-vcf', 1)
const mix = createInstance('mix', 'tzdm-mix4', 1)

// The 220 Hz voice and 0.45 FOLD travel follow signals/patches.py. Times
// are digital choices in seconds. Momentary notes are never part of a rack.
source.params.hz = 220
motion.params = { rise: 0.04, fall: 0.1 }
tone.params.fold = 0.45

export const voiceLesson = freeze({
  id: 'one-envelope-two-jobs', revision: 1, title: 'One envelope, two jobs',
  patch: validateRack({
    format: 'tzdm.rack', version: 2,
    sound: {
      modules: [source, motion, split, tone, filter, mix],
      cables: [
        { from: '@test.pitch', to: 'source.pitch' },
        { from: '@test.gate', to: 'motion.sig' },
        { from: 'motion.env', to: 'split.a-in' },
        { from: 'split.a-out-1', to: 'filter.freq-cv' },
        { from: 'split.a-out-2', to: 'mix.cv1' },
        { from: 'source.tri', to: 'tone.in' },
        { from: 'tone.out', to: 'filter.in' },
        { from: 'filter.lp', to: 'mix.in1' },
      ],
      monitor: 'mix.out',
    },
  }),
})
