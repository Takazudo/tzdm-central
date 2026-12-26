"""Turn a module's own simulation deck into a netlist that can be joined with other modules.

    python3 adapters.py <checkout> <module> <sheet> <settings as JSON>

Runs in its own process, because every module has files named spec.py and run.py. It prints JSON: the netlist with the module's alias in
front of every node and part, the node of every jack and supply rail, and values that a patch needs from the module's own code.
A module's deck() is the source: nothing about a circuit is written here, only how to call it. The op amps are the SIMPLE model (10 MHz, clipping
and current limited) everywhere, because TI's licence does not allow its model to be stored and it often finds no operating point.
"""
from __future__ import annotations

import fcntl
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys
import time

sys.dont_write_bytecode = True

# OPA4197 data sheet: 10 MHz, 120 dB, 20 V/us, output to 0.2 V from the rails, 65 mA. Same text as in tzdm-ar and tzdm-fold.
SIMPLE = '''.subckt SIMPLE p n vp vm o
CD p n 1.6p
CP p 0 6.4p
CN n 0 6.4p
G1 0 x value={limit(1e-3*(v(p)-v(n))*62.83, 1.99e-2, -1.99e-2)}
R1 x 0 15.9Meg
C1 x 0 1n
D1 x hi DCL
D2 lo x DCL
BH hi 0 V=max(v(vp)-0.9,(v(vp)+v(vm))/2)
BL lo 0 V=min(v(vm)+0.9,(v(vp)+v(vm))/2)
.model DCL D (IS=1e-14 N=1)
B2 y 0 V=v(x)
R2 y o 50
.ends'''
NODES = {'R': 2, 'C': 2, 'L': 2, 'V': 2, 'I': 2, 'D': 2, 'F': 2, 'H': 2, 'Q': 3, 'M': 4, 'S': 4, 'E': 4, 'G': 4}
NOWHERE = Path('/nonexistent/opamp.lib')


def load(folder: Path, name='run'):
    source = importlib.util.spec_from_file_location(name, folder / f'{name}.py')
    module = importlib.util.module_from_spec(source)
    sys.modules[name] = module
    sys.path.insert(0, str(folder))
    source.loader.exec_module(module)
    return module


# Each function returns (deck text, {jack: node}, (positive bus node, negative bus node) or None, extra values).

def with_jacks(sim, settings, libraries):
    """tzdm-fold, tzdm-mix4, tzdm-ar, tzdm-vcf and tzdm-sel-v: deck(control, knobs=, sources=) with JACKS as {reference: (name, net)}."""
    for name, value in (('LIBRARIES', libraries), ('LIBRARY', [NOWHERE])):
        if hasattr(sim, name):
            getattr(sim, name)[:] = value
    return sim.deck('', **settings), {name: sim.at(ref, 'T') for ref, (name, _) in sim.spec.JACKS.items()}, ('pos_raw', 'neg_raw'), {}


def ar(sim, _, settings):
    return with_jacks(sim, settings, [NOWHERE, model(sim, sim.OTA)])


def fold(sim, _, settings):
    # The trimmers as tzdm-fold's own calibrate() leaves them with nominal parts.
    settings['knobs'] = {'DRIVE': 0.2168, 'OFFSET': 0.3987} | settings.get('knobs', {})
    return with_jacks(sim, settings, [NOWHERE, model(sim, sim.OTA)])


def plain(sim, _, settings):
    return with_jacks(sim, settings, [])


def b_mult(sim, _, settings):
    nets = sim.spec.nets(sim.VARIANT)
    jacks = {'IN': 'J1', **{f'OUT {n}': ref for ref, n in sim.OUTS.items()}}
    return sim.deck(NOWHERE, '', **settings), {k: sim.node(nets[r, 'T']) for k, r in jacks.items()}, rails(sim, nets), {}


def minmax(sim, _, settings):
    """plugs: the inputs with a cable. An empty input is joined to the other input of its set by its switch contact."""
    names = {name: f'{s}_{port}' for s in sim.spec.SETS for name, port in ((f'{s}1', 'IN1'), (f'{s}2', 'IN2'), (f'{s} MAX', 'MAX'), (f'{s} MIN', 'MIN'))}
    inputs = {names[jack]: 'DC 0' for jack in settings.pop('plugs', [])}
    nets = sim.spec.nets(sim.spec.CORE)
    return sim.deck('', inputs, **settings), {jack: sim.node('/' + net) for jack, net in names.items()}, tuple(sim.node(nets['P5', pin]) for pin in '91'), {}


def ab(sim, _, settings):
    # The two inputs have a source behind a resistor of 1 mohm; the cable goes to the source side of it.
    nets = sim.spec.nets(sim.VARIANT)
    return sim.deck(NOWHERE, '', **settings), {'IN A': 'srcA', 'IN B': 'srcB', 'OUT': sim.net(sim.OUT, 'T')}, rails(sim, nets), {}


def noise(sim, _, settings):
    """chip: {white, pink: SPICE source} replaces the outputs of the noise chip, for which no model exists."""
    chip = settings.pop('chip', {})
    text, nets = sim.deck(NOWHERE, '', **settings), sim.spec.nets(sim.VARIANT)
    for name, source in chip.items():
        text, count = re.subn(rf'(?m)^(V{name.upper()} \S+ 0) .*$', lambda g: f'{g[1]} {source}', text)
        assert count == 1, name
    return text, {colour: sim.node(nets[ref, 'T']) for ref, colour in sim.spec.JACKS.items()}, rails(sim, nets), {}


def mix5(sim, _, settings):
    names = {'LEVEL': 'RV6', **{f'MIX {n}': f'RV{n}' for n in sim.spec.CHANNELS}}
    knobs = {names[k]: v for k, v in ({k: 0.5 for k in names} | settings.pop('knobs', {})).items()}
    nets = sim.spec.nets()
    return sim.deck(NOWHERE, '', knobs, **settings), {name: sim.node(nets[ref, 'T']) for ref, name in sim.spec.JACKS.items()}, rails(sim, nets), {}


def sh(sim, sheet, settings):
    if sheet == 'control':
        text = sim.control_deck('', **settings)
        shot = {'trigger': sim.AT['U4', sim.COMPARATOR[1][0]], 'high': sim.VIH * 5, 'low': sim.VIL * 5, 'width': sim.pulse_width(0.7)}
        return text, {'TRIG': sim.AT['J1', 'T']}, None, shot
    nets = sim.spec.nets()
    return sim.signal_deck(NOWHERE, '', **settings), {'IN': sim.IN, 'OUT': sim.OUT}, rails(sim, nets), {'select': sim.AT['U3', '1']}


def osc(sim, sheet, settings):
    """The oscillator chip has no model. sheet shape: ideal waves of its data sheet drive the real output circuits, at settings['hertz'].
    sheet pitch: the voltages up to the summing current, which the chip holds at 0 V. pwm: up to the pulse width pin. vco: the sync comparator."""
    jacks = {name: sim.node(net) for name, net in sim.spec.JACKS.values()}
    extra = {}
    if sheet == 'shape':
        period, vcc = 1 / settings['hertz'], sim.VCC_NOM
        waves = {'TRI_RAW': (vcc / 3, period / 2, period / 2, 1e-9), 'SAW_RAW': (2 * vcc / 3, period * 0.999, period * 0.001, 1e-9), 'PULSE_RAW': (vcc - 1.5, 2e-6, 2e-6, period / 2)}
        text = sim.deck('shape', {n: f'PULSE(0 {top:g} 0 {up:g} {down:g} {flat:g} {period:g})' for n, (top, up, down, flat) in waves.items()}, '', NOWHERE)
        keep = ('SIN', 'TRI', 'SAW', 'PUL')
    elif sheet == 'pitch':
        # The panel controls are on the other board: octave 0, TUNE and FINE in the middle, FM depth at zero.
        fixed = {'SUM': 'DC 0', 'OCT_SEL': 'DC 2', 'TUNE_W': 'DC 2.5', 'FINE_W': 'DC 2.5', 'FM_W': 'DC 0'}
        text, keep = sim.deck('pitch', fixed, '', NOWHERE), ('1V/OCT', 'FM')
        extra = {'sum': 'VS0', 'per_octave': sim.PER_OCTAVE}
    else:
        keep = ('PWM',) if sheet == 'pwm' else ('SYNC',)
        text = sim.deck(sheet, {'PW_W': 'DC 2.5', 'PWM_W': 'DC 0'} if sheet == 'pwm' else {}, '', NOWHERE)
        extra = {'gate': sim.node('SYNC_GATE')}
    return text, {k: jacks[k] for k in keep}, None, extra


def p_mult(_, __, settings):
    """Copper only: every jack of a group is the same node. Read from the module's netlist, not assumed."""
    spec = sys.modules['spec']
    nets, groups = spec.nets('tzdm-p-mult-1u'), spec.groups('tzdm-p-mult-1u')
    return '* no parts\n', {f'{n + 1}': re.sub(r'\W', '_', nets[ref, 'T']) for n, ref in enumerate(groups['A'])}, None, {}


def scopes(sim, _, settings):
    # IN and OUT of a row are one net. Every row has a source behind a resistor of 1 mohm; the cable goes to the source side of it.
    text = '* title\n' + sim.inputs_deck(source_ohm=1e-3, **settings) + '\n' + sim.params()
    return text, {f'{jack} {n}': f's{n}' for n in sim.spec.ROWS for jack in ('IN', 'OUT')}, None, {}


def ao(sim, _, settings):
    """The signal bench of tzdm-ao without its lamps, on ideal supplies and references. Parts come from gen/spec.py instead of a KiCad export."""
    folder = Path(sim.__file__).parent
    spec, netlist, bench, circuit = load(folder.parent / 'gen', 'spec'), sys.modules['netlist'], sys.modules['bench'], sys.modules['circuit']
    parts = {}
    for p in ao_parts(spec):
        comp = parts.setdefault(p['ref'], netlist.Comp(p['ref'], p['symbol'], p['value'], p['mpn'], p['role'], ''))
        comp.pins.update(p['pins'])
    circuit.vendor_includes = lambda noise=False: []
    knobs = settings.get('knobs', {})
    cond = circuit.Cond(a=knobs.get('ATTEN', 0.5), b=knobs.get('OFFSET', 0.5), rs_in=1e-3, rs_cv=1e-3, rl=100e3,
                        extra=['VCUT1 vcc 0 DC 11.4', 'VCUT2 vee 0 DC -11.4', 'VCUT3 ref5 0 DC 5', 'VCUT4 refn5 0 DC -5'])
    text = circuit.deck(bench.signal_dc(netlist.classify(parts)), cond, '')
    return text, {'IN': 'srcj1', 'OFFSET CV': 'srcj2', 'OUT': re.search(r'(?m)^RLOADJ3 (\S+)', text)[1]}, None, {}


def ao_parts(spec):
    for p in spec.build().parts:
        yield {'ref': f'{p.prefix}{p.ordinal}', 'symbol': p.symbol.split(':')[1], 'value': p.value, 'mpn': p.attributes.get('MPN', ''), 'role': p.attributes.get('Role', ''), 'pins': p.pins}


ADAPTERS = {'tzdm-ao': ao, 'tzdm-p-mult': p_mult, 'tzdm-b-mult': b_mult, 'tzdm-osc': osc, 'tzdm-ab': ab, 'tzdm-noise': noise, 'tzdm-mix5': mix5, 'tzdm-sh': sh, 'tzdm-fold': fold,
            'tzdm-mix4': plain, 'tzdm-ar': ar, 'tzdm-vcf': plain, 'tzdm-scopes': scopes, 'tzdm-sel-v': plain, 'tzdm-minmax': minmax}


def rails(sim, nets):
    return sim.node(nets['P1', '9']), sim.node(nets['P1', '1'])


def model(sim, source) -> Path:
    """The module downloads its transistor model once and compares it with the hash in its own code."""
    sim.CACHE.mkdir(parents=True, exist_ok=True)
    with open(sim.CACHE / 'lock', 'w') as lock:     # adapters run side by side: nobody may read a half-written file
        fcntl.flock(lock, fcntl.LOCK_EX)
        for wait in (5, 20, 60, None):              # the vendors' servers answer 503 now and then
            try:
                sim.fetch(source)
                break
            except OSError:
                if wait is None:
                    raise
                time.sleep(wait)
    return sim.CACHE / source['sha256'][:16]


def flat(text: str, alias: str, jacks: dict, bus, wired: set[str]) -> tuple[list[str], dict[str, str]]:
    """Netlist lines with the alias in front of every name, and the shared libraries by hash.

    A wired jack loses the source or load that the module's own deck puts there, and the bus rails lose theirs."""
    prefix = re.sub(r'\W', '', alias).lower()
    lines, libraries, block = [], {}, None
    for line in re.split(r'(?m)^\.control|^\.end$', text)[0].split('\n')[1:]:
        found = re.match(r'(?i)\.include "(.*)"', line)
        if not found:
            lines.append(line)
        elif Path(found[1]) != NOWHERE:
            content = Path(found[1]).read_text(encoding='latin-1')
            if Path(found[1]).suffix == '.lib':     # the module's own fits: their names repeat with other values in other modules
                lines += content.split('\n')
            else:
                libraries[hashlib.sha256(content.encode()).hexdigest()] = content
    if any(' OPAx197' in line for line in lines):
        lines = [*SIMPLE.split('\n'), *(re.sub(r' OPAx197\b', ' SIMPLE', line) for line in lines)]
    own, depth = set(), 0
    for line in lines:
        found = re.match(r'(?i)\.(subckt|model|ends)\s*(\S*)', line)
        if found and not depth and found[1].lower() != 'ends':
            own.add(found[2].split('(')[0])
        depth += {'subckt': 1, 'ends': -1}.get(found[1].lower(), 0) if found else 0
    rename = re.compile(r'(?<![\w/])(' + '|'.join(sorted(map(re.escape, own), key=len, reverse=True)) + r')(?![\w/])') if own else None
    node = lambda n: '0' if n.lower() in ('0', 'gnd') else f'{prefix}_{n.lower()}'
    part = lambda n: f'{n[0]}{prefix.upper()}_{n[1:]}'

    def expression(e):
        return re.sub(r'(?i)\b([vi])\(([^()]*)\)', lambda g: f"{g[1]}({','.join((node if g[1].lower() == 'v' else part)(a.strip()) for a in g[2].split(','))})", e)

    cut = {jacks[j].lower() for j in wired} | {b.lower() for b in bus or ()}
    out, depth = [], 0
    for line in lines:
        if not line.strip() or line[0] == '*':
            continue
        if rename:
            line = rename.sub(lambda g: f'{g[1]}_{prefix.upper()}', line)
        start = re.match(r'(?i)\.(subckt|ends)\b', line)
        if depth or start or line[0] in '.+':
            depth += {'subckt': 1, 'ends': -1}[start[1].lower()] if start else 0
            if not line.lower().startswith('.options'):
                out.append(line)
            continue
        name, *rest = line.split()
        kind = name[0].upper()
        if (kind == 'V' or name.upper().startswith(('RL', 'CL'))) and rest[1] == '0' and rest[0].lower() in cut:
            continue
        if kind == 'B':
            out.append(f'{part(name)} {node(rest[0])} {node(rest[1])} {expression(" ".join(rest[2:]))}')
        elif kind == 'A':
            ports = re.sub(r'[^\s\[\]]+', lambda g: node(g[0]), ' '.join(rest[:-1]))
            out.append(f'{part(name)} {ports} {rest[-1]}')
        else:
            if kind == 'X':
                count = next((n for n, word in enumerate(rest) if word.upper().startswith('PARAMS') or '=' in word), len(rest)) - 1
            else:
                count = NODES[kind]
            tail = rest[count:]
            if kind in 'FH':
                tail[0] = part(tail[0])
            out.append(' '.join([part(name), *map(node, rest[:count]), expression(' '.join(tail))]))
    return out, libraries


def main() -> int:
    checkout, module, sheet, settings = Path(sys.argv[1]), sys.argv[2], sys.argv[3], json.loads(sys.argv[4])
    alias, wired = settings.pop('alias'), set(settings.pop('wired'))
    folder = checkout / 'hardware/shared/sim'
    text, jacks, bus, extra = ADAPTERS[module](load(folder) if folder.exists() else load(folder.parent / 'gen', 'spec'), sheet, settings)
    if wired - set(jacks):
        raise SystemExit(f'{module} {sheet} has no jack {sorted(wired - set(jacks))}: {sorted(jacks)}')
    lines, libraries = flat(text, alias, jacks, bus, wired)
    prefix = re.sub(r'\W', '', alias).lower()
    print(json.dumps({'lines': lines, 'libraries': libraries, 'jacks': {k: f'{prefix}_{v.lower()}' for k, v in jacks.items()},
                      'bus': [f'{prefix}_{b.lower()}' for b in bus] if bus else None, 'prefix': prefix, 'extra': extra}))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
