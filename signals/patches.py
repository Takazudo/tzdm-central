"""The patches: which modules are joined, how the knobs stand and what must come out.

Each function returns a list of checks. Limits come from the modules' own pages or from the reason that stands beside them. A limit is not
widened to make a patch pass: if the circuits are right and the expectation was wrong, the reason must change with it.
"""
from __future__ import annotations

import math

import numpy as np

from engine import Rig, pwl

PATCHES = {}
CLOSED = {f'LEVEL {n}': 0.0 for n in (1, 2, 3, 4)}
ENV_DEPTH = 0.8125                 # CV depth at which 8 V does what 5 V does at full depth: (2 x 0.8125 - 1) x 8 V = 5 V
GATE = 'PULSE(0 5 %g 1u 1u %g 10)'


def patch(name: str, title: str, *modules: str):
    def add(function):
        PATCHES[name] = {'title': title, 'modules': [f'tzdm-{m}' for m in modules], 'run': function}
        return function
    return add


def check(what: str, value: float, low: float | None, high: float | None, unit: str, why: str) -> dict:
    ok = math.isfinite(value) and (low is None or value >= low) and (high is None or value <= high)
    return {'check': what, 'value': float(f'{value:.4g}'), 'low': low, 'high': high, 'unit': unit, 'why': why, 'status': 'PASS' if ok else 'FAIL'}


def cycles(t, wave, hertz: float, start: float, stop: float) -> tuple[np.ndarray, np.ndarray]:
    """(middle of each period, half of the peak-to-peak voltage in it)"""
    period = 1 / hertz
    edges = np.arange(start, stop - period / 2, period)
    return edges + period / 2, np.array([np.ptp(wave[(t >= a) & (t < a + period)]) / 2 for a in edges])


def envelope(stop: float, load: float, start=0.12, hold=0.13, name='envelope', **settings) -> tuple:
    """ENV of tzdm-ar into a load. Its logic makes a joint simulation with audio circuits too slow, so it runs first and is played back."""
    settings = {'mode': 'ASR', 'knobs': {'RISE': 0.42, 'FALL': 0.5}} | settings
    rig = Rig().add('ar', 'tzdm-ar', **settings).source('ar.SIG', GATE % (start, hold))
    rig.load('ar.ENV', load)
    t, y = rig.tran(stop, 1e-4, 'ar.ENV', name=name)
    keep = np.unique(np.searchsorted(t, np.arange(0, stop, 2e-4)).clip(0, len(t) - 1))
    return t[keep], y['ar.ENV'][keep]


def at_full(times, gain, t, env) -> float:
    """ENV voltage at which a rising gain first comes within 3 % of its highest value."""
    n = int(np.argmax(gain > 0.97 * gain.max()))
    return float(np.interp(times[n], t, env))


@patch('voice', 'A complete voice: oscillator, wavefolder, filter and mixer, opened by one envelope through a buffered multiple',
       'ar', 'b-mult', 'osc', 'fold', 'vcf', 'mix4')
def voice() -> list[dict]:
    hertz, stop, start = 220, 0.4, 0.12
    t, env = envelope(stop, 1e6, start)
    rig = (Rig().add('mult', 'tzdm-b-mult').add('osc', 'tzdm-osc', 'shape', hertz=hertz).add('fold', 'tzdm-fold', knobs={'FOLD': 0.45})
           .add('vcf', 'tzdm-vcf', knobs={'FREQ': 0.35, 'RES': 0.3, 'FREQ CV depth': 0.65})
           .add('mix', 'tzdm-mix4', knobs=CLOSED | {'CV depth 1': ENV_DEPTH})
           .source('mult.IN', pwl(t, env), 1e-3)          # ENV was recorded at the jack, behind its own output resistor
           .cable('mult.OUT 1', 'vcf.FREQ CV').cable('mult.OUT 2', 'mix.CV 1')
           .cable('osc.TRI', 'fold.IN').cable('fold.OUT', 'vcf.IN').cable('vcf.LP', 'mix.IN 1'))
    time, y = rig.tran(stop, 2e-5, 'mult.IN', 'mult.OUT 1', 'mult.OUT 2', 'fold.OUT', 'vcf.LP', 'mix.OUT', name='voice')
    middle, low = cycles(time, y['vcf.LP'], hertz, 0.1, stop)
    _, out = cycles(time, y['mix.OUT'], hertz, 0.1, stop)
    before, top, after = middle < start - 0.003, (middle > 0.2) & (middle < 0.245), middle > 0.37
    gain = out / low
    copies = max(np.abs(y[f'mult.OUT {n}'] - y['mult.IN']).max() for n in (1, 2))
    return [
        check('ENV at its top', env.max(), 7.6, 8.45, 'V', '1.6 times the 5 V supply of tzdm-ar'),
        check('largest error of the b-mult copies', copies * 1e3, None, 1, 'mV', 'half a millivolt at rest, doubled for the moving envelope'),
        check('level behind the wavefolder', cycles(time, y['fold.OUT'], hertz, 0.2, 0.245)[1].max(), 2.5, 5, 'V peak', 'tzdm-fold: about 3 to 4 V'),
        check('the filter opens: LP at the top against LP at rest', low[top].mean() / low[before].mean(), 3, None, 'times', 'an envelope must be clearly audible in the filter'),
        check('silence before the gate, at mix4 OUT', out[before].max() * 1e3, None, 1, 'mV peak', '74 dB below 5 V'),
        check('gain of the mix4 channel at the top', gain[top].mean(), 0.97, 1.06, 'times', 'tzdm-mix4: gain 1 within 6 %'),
        check('ENV voltage at which mix4 is fully open, depth at 81 %', at_full(middle, gain, t, env), 7.3, 8.1, 'V', 'the whole envelope must be heard'),
        check('silence after the release, at mix4 OUT', out[after].max() * 1e3, None, 1, 'mV peak', '74 dB below 5 V'),
    ]


@patch('env-full-depth', 'The envelope into two amplifiers with the CV depth fully right, and scaled by tzdm-ao first', 'ar', 'mix4', 'vcf', 'ao')
def env_full_depth() -> list[dict]:
    stop = 0.2
    t, env = envelope(stop, 1 / (1 / 66e3 + 1 / 66e3 + 1 / 101e3), 0.02, 0.13)
    source = pwl(t, env)
    direct = (Rig().add('mix', 'tzdm-mix4', knobs=CLOSED | {'CV depth 1': 1.0}).add('vcf', 'tzdm-vcf', knobs={'GAIN': 0.0, 'GAIN CV depth': 1.0})
              .source('mix.CV 1', source, 1e-3).source('vcf.GAIN CV', source, 1e-3).source('mix.IN 1', 'DC 1', 1e-3).source('vcf.IN', 'DC 1', 1e-3))
    time, y = direct.tran(stop, 1e-4, 'mix.OUT', 'vcf.OUT', name='env-direct')
    scaled = (Rig().add('ao', 'tzdm-ao', knobs={'ATTEN': ENV_DEPTH, 'OFFSET': 0.5}).add('mix', 'tzdm-mix4', knobs=CLOSED | {'CV depth 1': 1.0})
              .source('ao.IN', source, 1e-3).cable('ao.OUT', 'mix.CV 1').source('mix.IN 1', 'DC 1', 1e-3))
    time2, z = scaled.tran(stop, 1e-4, 'ao.OUT', 'mix.OUT', name='env-scaled')
    why = 'documented: 5 V at full depth covers the whole range, so the top of an 8 V envelope is cut flat'
    return [
        check('gain of mix4 when it is fully open', y['mix.OUT'].max(), 0.97, 1.06, 'times', 'tzdm-mix4: gain 1 within 6 %'),
        check('gain of vcf from IN to OUT when it is fully open', y['vcf.OUT'].max(), 0.9, 1.1, 'times', 'gain 1 at the top of the GAIN knob'),
        check('ENV voltage at which mix4 is fully open, depth fully right', at_full(time, y['mix.OUT'], t, env), 4.5, 5.5, 'V', why),
        check('ENV voltage at which the GAIN of vcf is fully open, depth fully right', at_full(time, y['vcf.OUT'], t, env), 4.5, 5.5, 'V', why),
        check('top of the envelope behind tzdm-ao, ATTEN at +0.625', z['ao.OUT'].max(), 4.75, 5.25, 'V', '0.625 times 8 V'),
        check('ENV voltage at which mix4 is fully open behind tzdm-ao', at_full(time2, z['mix.OUT'], t, env), 7.3, 8.1, 'V', 'the whole envelope must be heard'),
    ]


@patch('pitch', 'One pitch CV to an oscillator: directly, through b-mult and ab, split with the passive multiple, and watched by a scope', 'b-mult', 'ab', 'p-mult', 'osc', 'scopes')
def pitch() -> list[dict]:
    def cents(rig: Rig, name: str) -> np.ndarray:
        """Error of the summing current against 1 V per octave, relative to 0 V."""
        text, extra = rig.netlist('')
        meter, octave = extra['osc'], extra['osc']['per_octave']
        source = f"i(V{meter['prefix'].upper()}_{meter['sum'][1:]})"
        rows = rig.spice(f'dc VGEN0 0 5 1\nwrdata out {source}', name=name)[0]
        current = rows[:, 1]
        return ((current - current[0]) / octave - np.arange(6)) * 1200

    osc = lambda: Rig().add('osc', 'tzdm-osc', 'pitch')
    exact = cents(osc().source('osc.1V/OCT', 'DC 0', 1e-3), 'pitch-exact')
    through = cents(osc().add('mult', 'tzdm-b-mult').add('ab', 'tzdm-ab').source('mult.IN', 'DC 0', 1e-3).cable('mult.OUT 1', 'ab.IN A').cable('ab.OUT', 'osc.1V/OCT'), 'pitch-through')
    split = cents(osc().add('other', 'tzdm-osc', 'pitch').add('mult', 'tzdm-p-mult').source('mult.1', 'DC 0', 1000).cable('mult.2', 'osc.1V/OCT').cable('mult.3', 'other.1V/OCT'), 'pitch-split')
    plain = cents(osc().source('osc.1V/OCT', 'DC 0', 1000), 'pitch-plain')
    watched = cents(osc().add('scopes', 'tzdm-scopes').source('scopes.IN 1', 'DC 0', 1000).cable('scopes.OUT 1', 'osc.1V/OCT'), 'pitch-watched')
    # The absolute scale is set by a trimmer of tzdm-osc. What a patch adds is the difference to a perfect source.
    return [
        check('error over five octaves that b-mult and ab add', np.abs(through - exact).max(), None, 1, 'cents', 'about the smallest difference that anyone hears is 3 to 5 cents'),
        check('error per octave of a 1 kohm source that feeds two oscillators through the passive multiple', np.abs(split - exact).max() / 5, 15, 30, 'cents',
              'documented limit of a passive multiple: 1 kohm into 50 kohm loses 2 %. Use b-mult for pitch'),
        check('error per octave that a row of scopes adds between a 1 kohm source and the oscillator', np.abs(watched - plain).max() / 5, 0.6, 1.5, 'cents',
              'documented load of the scope: 1 kohm into 1 Mohm loses 0.1 %'),
    ]


def samples(trigger_times, trigger_volts, stop: float, name: str) -> tuple:
    """(start of every sample, its length, gate voltage) of tzdm-sh. Its one-shot has no model: it is the same rule as in the module's own run.py."""
    control = Rig().add('sh', 'tzdm-sh', 'control').source('sh.TRIG', pwl(trigger_times, trigger_volts), 1e-3)
    _, extra = control.netlist('')
    shot = extra['sh']
    node = f'{shot["prefix"]}_{shot["trigger"].lower()}'
    t, y = control.tran(stop, 2e-5, node, name=f'{name}-trigger')
    level, up, starts = y[node], bool(y[node][0] > shot['high']), []
    for time, volt in zip(t, level):
        if not up and volt > shot['high']:
            up = True
            if not starts or time > starts[-1] + shot['width']:
                starts.append(float(time))
        elif up and volt < shot['low']:
            up = False
    points = [(0.0, 0.0)]
    for start in starts:
        points += [(start, 0), (start + 5e-8, 4), (start + shot['width'], 4), (start + shot['width'] + 5e-8, 0)]
    return starts, shot['width'], pwl(*zip(*points))


@patch('random-melody', 'Sample and hold: noise in, one sample at the end of every envelope, the held voltage to the pitch of an oscillator', 'noise', 'ar', 'sh', 'osc')
def random_melody() -> list[dict]:
    stop = 0.1
    clock = Rig().add('ar', 'tzdm-ar', mode=('DC 0', 'PWL(0 0 2m 0 2.001m 1)'), knobs={'RISE': 0.05, 'FALL': 0.3}).source('ar.SIG', 'DC 0')
    clock.load('ar.EOC', 100e3).load('ar.ENV', 100e3)
    t, y = clock.tran(stop, 1e-5, 'ar.EOC', name='melody-clock')
    eoc = y['ar.EOC']
    edges = int(((eoc[:-1] < 2.5) & (eoc[1:] >= 2.5)).sum())
    starts, width, gate = samples(t, eoc, stop, 'melody')
    # Two tones that do not fit the clock stand in for the noise chip. They go through the module's WHITE amplifier.
    rig = (Rig().add('noise', 'tzdm-noise', chip={'white': 'SIN(2.5 1 137)', 'pink': 'SIN(2.3 0.4 53)'}).add('sh', 'tzdm-sh', 'signal', gate=gate)
           .add('osc', 'tzdm-osc', 'pitch').cable('noise.WHITE', 'sh.IN').cable('sh.OUT', 'osc.1V/OCT'))
    time, z = rig.tran(stop, 1e-5, 'sh.IN', 'sh.OUT', name='melody')
    late, hold, spread = [], [], []
    for begin, end in zip(starts, [*starts[1:], stop]):
        inside = (time > begin + width + 5e-3) & (time < end - 1e-4)
        if inside.sum() > 3:
            hold.append(float(np.ptp(z['sh.OUT'][inside])))
            spread.append(float(np.ptp(z['sh.IN'][inside])))
            # How long before the switch opened did IN have the voltage that is held? 1 mV at rest is allowed on top.
            ago = np.arange(0, width, 1e-7)
            close = np.abs(np.interp(begin + width - ago, time, z['sh.IN']) - z['sh.OUT'][inside].mean()) < 1e-3
            late.append(float(ago[np.argmax(close)]) if close.any() else math.inf)
    return [
        check('samples for each EOC pulse', len(starts) / max(edges, 1), 1, 1, 'samples', 'one pulse, one sample'),
        check('held notes that were measured', len(hold), 3, None, 'notes', 'enough to judge'),
        check('the held voltage is the voltage at IN this long before the switch opened', max(late) * 1e6, None, 20, 'us', 'tzdm-sh charges its capacitor with a time constant of 20 us or less. Within 1 mV'),
        check('movement of OUT while it holds', max(hold) * 1e3, None, 1, 'mV', 'about one cent, while the output drives the 100 kohm of 1V/OCT'),
        check('movement of IN in the same time', max(spread), 0.5, None, 'V', 'shows that the hold was tested'),
    ]


@patch('gates', 'Pulses as triggers: EOC starts a second envelope, STG drives SYNC, a pulse wave clocks the sample and hold', 'ar', 'osc', 'sh')
def gates() -> list[dict]:
    stop = 0.12
    knobs = {'RISE': 0.05, 'FALL': 0.2}
    # Two envelopes in one netlist do not finish, so the second one gets the recorded EOC of the first. The load is the SIG input.
    first = (Rig().add('first', 'tzdm-ar', mode='AR', knobs=knobs).source('first.SIG', 'PULSE(0 5 5m 1u 1u 1m 50m)')
             .load('first.EOC', 71e3).load('first.STG', 91e3).load('first.ENV', 100e3))
    t, y = first.tran(stop, 2e-5, 'first.EOC', 'first.STG', name='gates-first')
    second = Rig().add('second', 'tzdm-ar', mode='AR', knobs=knobs).source('second.SIG', pwl(t, y['first.EOC']), 1e-3).load('second.ENV', 100e3)
    t2, y2 = second.tran(stop, 2e-5, 'second.ENV', name='gates-second')
    count = lambda wave, level: int(((wave[:-1] < level) & (wave[1:] >= level)).sum())
    sync = Rig().add('osc', 'tzdm-osc', 'vco').source('osc.SYNC', pwl(t, y['first.STG']), 1e-3)
    _, extra = sync.netlist('')
    node = f"{extra['osc']['prefix']}_{extra['osc']['gate']}"
    _, s = sync.tran(stop, 2e-5, node, name='gates-sync')
    pulse = Rig().add('osc', 'tzdm-osc', 'shape', hertz=100)
    pulse.load('osc.PUL', 83e3)
    tp, p = pulse.tran(stop, 2e-5, 'osc.PUL', name='gates-pulse')
    starts, _, _ = samples(tp, p['osc.PUL'], stop, 'gates')
    return [
        check('EOC pulses for three gates', count(y['first.EOC'], 2.5), 3, 3, 'pulses', 'one at the end of each envelope'),
        check('second envelopes for three EOC pulses', count(y2['second.ENV'], 6), 3, 3, 'envelopes', 'each EOC starts one'),
        check('height of the second envelope', y2['second.ENV'].max(), 7.6, 8.45, 'V', 'a short trigger gives the full height in AR'),
        check('SYNC pulses for three STG pulses', count(s[node], 5), 3, 3, 'pulses', 'the comparator of tzdm-osc switches cleanly'),
        check('samples for a pulse wave of 100 Hz and 5 V', len(starts) / (stop * 100), 0.9, 1.1, 'per period', 'also with a wave that goes below 0 V'),
    ]


@patch('highest', 'Two envelopes and two gates through minmax: the higher envelope opens mixer and filter, either gate starts one envelope, both gates another', 'ar', 'minmax', 'mix4', 'vcf')
def highest() -> list[dict]:
    stop, later = 0.18, 0.06
    t0, env = envelope(stop, 1.23e6, 0.02, 0.05, 'highest-envelope')      # recorded once and played twice
    rig = (Rig().add('m', 'tzdm-minmax', plugs=['A1', 'A2']).add('mix', 'tzdm-mix4', knobs=CLOSED | {'CV depth 1': ENV_DEPTH})
           .add('vcf', 'tzdm-vcf', knobs={'GAIN': 0.0, 'GAIN CV depth': ENV_DEPTH})
           .source('m.A1', pwl(t0, env), 1e-3).source('m.A2', pwl(t0, np.interp(t0 - later, t0, env)), 1e-3)
           .source('mix.IN 1', 'DC 1', 1e-3).source('vcf.IN', 'DC 1', 1e-3).cable('m.A MAX', 'mix.CV 1').cable('m.A MAX', 'vcf.GAIN CV'))
    t, y = rig.tran(stop, 1e-4, 'm.A1', 'm.A2', 'm.A MAX', 'm.A MIN', 'mix.OUT', 'vcf.OUT', name='highest')
    first, second = y['m.A1'], y['m.A2']
    apart = np.abs(first - second) > 0.05
    dip = np.maximum(first, second) - y['m.A MAX']
    # The gates overlap by 10 ms. The logic of tzdm-ar is slow in a joint simulation, so it gets the recorded outputs.
    gate = Rig().add('m', 'tzdm-minmax', plugs=['B1', 'B2']).source('m.B1', GATE % (0.02, 0.05)).source('m.B2', GATE % (0.06, 0.05)).load('m.B MAX', 71e3).load('m.B MIN', 71e3)
    tg, g = gate.tran(stop, 2e-6, 'm.B MAX', 'm.B MIN', name='highest-gates')
    either, both = (tg > 0.0201) & (tg < 0.1099), (tg > 0.0601) & (tg < 0.0699)
    rows = []
    for jack, name in (('m.B MAX', 'either'), ('m.B MIN', 'both')):
        moving = np.flatnonzero(np.abs(np.diff(g[jack])) > 1e-3)
        keep = np.unique(np.r_[moving, moving + 1, np.arange(0, len(tg), 500), len(tg) - 1])
        ar = Rig().add('ar', 'tzdm-ar', mode='AR', knobs={'RISE': 0.05, 'FALL': 0.2}).source('ar.SIG', pwl(tg[keep], g[jack][keep]), 1e-3).load('ar.ENV', 100e3)
        ta, a = ar.tran(stop, 2e-5, 'ar.ENV', name=f'highest-{name}')
        wave = a['ar.ENV']
        rows.append(int(((wave[:-1] < 6) & (wave[1:] >= 6)).sum()))
    return [
        check('MAX against the higher envelope, while they are more than 50 mV apart', np.abs(dip[apart]).max() * 1e3, None, 5, 'mV', 'tzdm-minmax: a copy within 5 mV. The offsets of its op amps are not in this run and add up to 1.7 mV'),
        check('MIN against the lower envelope, in the same time', np.abs(y['m.A MIN'] - np.minimum(first, second))[apart].max() * 1e3, None, 5, 'mV', 'the same'),
        check('dip of MAX where the envelopes cross', dip[~apart].max() * 1e3, 1, 30, 'mV', 'the next cell must first move its output by 1.2 V through 22 kohm and 47 pF: sqrt(2 x 1.2 V x 1.03 us x 0.35 V/ms) = 30 mV'),
        check('gain of mix4 at the top', y['mix.OUT'].max(), 0.97, 1.06, 'times', 'tzdm-mix4: gain 1 within 6 %. Two overlapping envelopes must not add up'),
        check('gain of vcf at the top', y['vcf.OUT'].max(), 0.9, 1.1, 'times', 'gain 1 at the top of the GAIN knob'),
        check('lowest voltage of MAX while either gate is high', g['m.B MAX'][either].min(), 3, None, 'V', 'tzdm-minmax: never below 3 V when one gate ends under the other'),
        check('envelopes for the two gates at MAX', rows[0], 1, 1, 'envelopes', 'the gates overlap, so OR gives one long gate'),
        check('voltage of MIN while both gates are high', g['m.B MIN'][both].min(), 4.9, 5.1, 'V', 'AND of two 5 V gates'),
        check('envelopes for the two gates at MIN', rows[1], 1, 1, 'envelopes', 'one, from the time in which both are high'),
    ]


@patch('mixdown', 'Oscillator, noise and wavefolder chosen with ab and mixed with mix5, then turned over and halved by ao', 'osc', 'noise', 'ab', 'fold', 'mix5', 'ao')
def mixdown() -> list[dict]:
    hertz, stop, start = 200, 0.16, 0.12           # the coupling capacitor of tzdm-fold needs 0.1 s to settle
    rig = (Rig().add('osc', 'tzdm-osc', 'shape', hertz=hertz).add('noise', 'tzdm-noise', chip={'white': 'SIN(2.5 1.6 1k)', 'pink': 'DC 2.3'})
           .add('ab', 'tzdm-ab', lever='B').add('fold', 'tzdm-fold', knobs={'FOLD': 0.45}).add('mix', 'tzdm-mix5', knobs={'MIX 1': 0.75, 'MIX 2': 0.75, 'MIX 3': 0.25, 'LEVEL': 1.0})
           .add('ao', 'tzdm-ao', knobs={'ATTEN': 0.25, 'OFFSET': 0.5})
           .cable('noise.WHITE', 'ab.IN A').cable('osc.SIN', 'ab.IN B').cable('ab.OUT', 'fold.IN')
           .cable('fold.OUT', 'mix.IN 1').cable('osc.TRI', 'mix.IN 2').cable('osc.SAW', 'mix.IN 3').cable('mix.OUT', 'ao.IN'))
    names = ('osc.SIN', 'ab.OUT', 'fold.OUT', 'osc.TRI', 'osc.SAW', 'mix.OUT', 'ao.OUT', 'noise.WHITE')
    t, y = rig.tran(stop, 1e-5, *names, start=start, name='mixdown')
    # The 100 kohm resistor behind a MIX knob loads its 100 kohm track: gain = 1.07 x (2w - 1) / (1 + w (1 - w)).
    wanted = 1.07 * 0.5 / (1 + 0.75 * 0.25) * (y['fold.OUT'] + y['osc.TRI'] - y['osc.SAW'])
    # The saw falls in 5 us, faster than the filters of the mixer. Those 100 us of each period are left out.
    calm = (t * hertz) % 1 > 100e-6 * hertz
    calm &= (t * hertz) % 1 < 1 - 50e-6 * hertz
    slope = np.polyfit(y['mix.OUT'][calm], y['ao.OUT'][calm], 1)[0]
    grid = np.linspace(start, stop, 8001)[:-1]
    difference = np.interp(grid, t, y['ab.OUT'] - y['osc.SIN'])
    leak = abs(np.mean(difference * np.exp(-2j * np.pi * 1000 * grid))) * 2
    return [
        check('the ab output follows the chosen input', np.abs(y['ab.OUT'] - y['osc.SIN']).max() * 1e3, None, 5, 'mV', 'exact at the jack; a few millivolts while the wave moves'),
        check('noise that leaks from the other input of ab', 20 * math.log10(max(leak, 1e-9) / (np.ptp(y['noise.WHITE']) / 2)), None, -60, 'dB', 'not audible beside the chosen signal'),
        check('mix5 against the sum that its knobs ask for', np.abs(y['mix.OUT'] - wanted)[calm].max() / np.abs(wanted).max() * 100, None, 3, '%', '100 kohm sources and pots at their nominal values; the edge of the saw is left out'),
        check('highest peak at mix5 OUT', np.abs(y['mix.OUT']).max(), 2, 10, 'V', 'three 5 V signals at half gain stay below clipping'),
        check('gain of ao with ATTEN at -0.5', slope, -0.51, -0.49, 'times', 'inverted and halved'),
    ]


@patch('selected-offset', 'Three voltages and an offset LFO of tzdm-sel-v, chosen by its lever, open the filter', 'sel-v', 'osc', 'vcf')
def selected_offset() -> list[dict]:
    hertz, slow, stop, start = 500, 10, 0.2, 0.1
    knobs = {'V 1': 0.5, 'V 2': 0.2, 'V 3': 0.8, 'ATTEN 1': 0.75}
    volts = {}
    for position, volt in ((1, 'v1'), (2, 'v2'), (3, 'v3')):
        rig = Rig().add('sel', 'tzdm-sel-v', knobs=knobs, position=position).add('vcf', 'tzdm-vcf', knobs={'FREQ CV depth': 0.0, 'RES CV depth': 0.0}).cable('sel.MAIN', 'vcf.FREQ CV').cable('sel.OUT 3', 'vcf.RES CV')
        volts[position] = rig.point('v(<sel.MAIN>)', f'v(sel_{volt})', 'v(<sel.OUT 3>)', name=f'selected-{position}')
    rig = (Rig().add('sel', 'tzdm-sel-v', knobs=knobs, position=1).add('osc', 'tzdm-osc', 'shape', hertz=hertz)
           .add('vcf', 'tzdm-vcf', knobs={'FREQ': 0.25, 'RES': 0.0, 'FREQ CV depth': 1.0})
           .source('sel.IN 1', f'SIN(0 5 {slow})').cable('sel.MAIN', 'vcf.FREQ CV').cable('osc.TRI', 'vcf.IN'))
    t, y = rig.tran(stop, 2e-5, 'sel.MAIN', 'osc.TRI', 'vcf.LP', name='selected-lfo')
    late = t > start
    main = y['sel.MAIN'][late]
    middle, low = cycles(t, y['vcf.LP'], hertz, start, stop)
    _, wave = cycles(t, y['osc.TRI'], hertz, start, stop)
    return [
        check('MAIN against the chosen channel, worst of the three positions', max(abs(a - b) for a, b, _ in volts.values()) * 1e3, None, 1, 'mV', 'MAIN corrects its own output resistor, also with the 50 kohm of a CV input'),
        check('step of MAIN from one position to the next, the smaller one', min(volts[1][0] - volts[2][0], volts[3][0] - volts[1][0]), 1.3, 1.7, 'V', 'sliders at 20, 50 and 80 %: 1.5 V apart'),
        check('OUT 3 into the same 50 kohm, below its channel', (1 - volts[3][2] / volts[3][1]) * 100, 2.5, 3.3, '%', 'documented: OUT has 1.5 kohm. Use MAIN for 1 V per octave'),
        check('lowest voltage of the LFO at MAIN', main.min(), -0.15, 0.15, 'V', 'an LFO of 5 V peak at half depth, plus the slider in the middle: 0 to 5 V'),
        check('highest voltage of the LFO at MAIN', main.max(), 4.7, 5.05, 'V', 'the same'),
        check('the filter follows: LP at the top of the LFO against LP at its bottom', (low / wave).max() / (low / wave).min(), 5, None, 'times', 'five octaves of cutoff must be clearly audible'),
    ]
