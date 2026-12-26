"""The jack tables: does every output suit every input, and do the tables tell the truth about the circuits?"""
from __future__ import annotations

from engine import HUB, Rig, jacks

KINDS = {'audio', 'cv', 'pitch', 'gate'}
CENT = 1200


def tables() -> dict:
    return {module: jacks(module) for module in HUB}


def shape(module: str, table: dict) -> list[str]:
    """What is wrong with a table itself."""
    bad = []
    for name, jack in table.items():
        where, needs = f'{module} {name}', {'in': ('ohm', 'safe_v'), 'out': ('ohm', 'volts'), 'link': ()}.get(jack.get('direction'))
        if needs is None:
            bad.append(f'{where}: direction must be in, out or link')
            continue
        bad += [f'{where}: {key} is missing' for key in needs if key not in jack]
        kinds = set(jack.get('kinds', []))
        if not kinds or kinds - KINDS:
            bad.append(f'{where}: kinds must be some of {sorted(KINDS)}')
        if jack['direction'] != 'link' and kinds == {'gate'} and not {'high_v', 'low_v'} <= jack.keys():
            bad.append(f'{where}: a gate needs high_v and low_v')
        if {'high_v', 'low_v'} <= jack.keys() and jack['high_v'] <= jack['low_v']:
            bad.append(f'{where}: high_v must be above low_v')
    return bad


def cable(out: dict, into: dict) -> tuple[list[str], list[str]]:
    """(faults, notes) for one cable from an output to an input."""
    faults, notes = [], []
    share = into['ohm'] / (into['ohm'] + out['ohm'])
    low, high = (share * v for v in out['volts'])
    both = set(out['kinds']) & set(into['kinds'])
    if low < into['safe_v'][0] or high > into['safe_v'][1]:
        faults.append(f'{low:.1f} to {high:.1f} V is outside the safe range')
    if 'gate' in both and 'high_v' in out and 'high_v' in into:
        if out['high_v'] * share < into['high_v']:
            faults.append(f'a high of {out["high_v"] * share:.2f} V does not reach {into["high_v"]:g} V')
        if out['low_v'] * share > into['low_v']:
            faults.append(f'a low of {out["low_v"] * share:.2f} V is above {into["low_v"]:g} V')
    if 'cv' in both and 'follows' not in out and 'full_v' in into and high > into['full_v'] * 1.1:
        notes.append(f'{into["full_v"]:g} V is already the full range and the output reaches {high:.1f} V: CV depth at {50 + 50 * into["full_v"] / high:.0f} % of its travel uses all of it')
    if 'pitch' in both and (1 - share) * CENT > 1:
        notes.append(f'a pitch loses {(1 - share) * CENT:.0f} cents per octave')
    if 'audio' in both and 'follows' not in out and 'clean_v' in into and high > into['clean_v'] * 1.1:
        notes.append(f'the output can reach {high:.1f} V, clean is up to about {into["clean_v"]:g} V')
    return faults, notes


def pairs(only: str | None = None):
    """(faults, notes, number of cables) for every output into every input, or only those that touch one module."""
    all_, faults, notes, count = tables(), [], {}, 0
    for source, outs in all_.items():
        for target, ins in all_.items():
            if only and only not in (source, target):
                continue
            for o, out in outs.items():
                for i, into in ins.items():
                    if out['direction'] == 'out' and into['direction'] == 'in':
                        count += 1
                        f, n = cable(out, into)
                        faults += [f'{source} {o} into {target} {i}: {text}' for text in f]
                        for text in n:
                            notes.setdefault((f'{source} {o} into {target}', text), []).append(i)
    return faults, [f'{cable_} {", ".join(names)}: {text}' for (cable_, text), names in notes.items()], count


def table(only: str | None = None) -> tuple[list[str], list[str], int]:
    """The check that needs no simulator."""
    bad = [text for module, jacks_ in tables().items() if not only or module == only for text in shape(module, jacks_)]
    if bad:
        return bad, [], 0
    return pairs(only)


# --- the tables against the circuits ---

def ohms(module: str, name: str, jack: dict) -> float:
    """Resistance into a jack at 100 Hz, from the module's own circuit."""
    rig = Rig().add('m', module, jack.get('sheet', ''), **jack.get('settings', {})).source(f'm.{name}', 'DC 0 AC 0', 1e9)
    row = rig.spice(f'alter @vgen0[acmag]=1\nac lin 1 100 100\nwrdata out v(<m.{name}>) i(vgen0)', name=f'ohms-{module}')[0][0]
    return abs(complex(row[1], row[2]) / complex(row[4], row[5]))


def levels(module: str, name: str, jack: dict) -> int:
    """How many of three pulses between low_v and high_v of the table the gate input counts."""
    low, high = jack['low_v'], jack['high_v']
    count = lambda wave, level: int(((wave[:-1] < level) & (wave[1:] >= level)).sum())
    settings = jack.get('settings', {})
    if module == 'tzdm-ar':
        settings = settings | {'mode': 'AR', 'knobs': {'RISE': 0.02, 'FALL': 0.1}}
    rig = Rig().add('m', module, jack.get('sheet', ''), **settings).source(f'm.{name}', f'PULSE({low} {high} 5m 1u 1u 2m 15m)', 1e-3)
    _, extra = rig.netlist('')
    extra = extra['m']
    if module == 'tzdm-ar':
        _, y = rig.load('m.EOC', 1e5).load('m.ENV', 1e5).tran(0.049, 2e-5, 'm.EOC', name='levels-ar')
        return count(y['m.EOC'], 2.5)
    node = f"{extra['prefix']}_{(extra.get('trigger') or extra['gate']).lower()}"
    _, y = rig.tran(0.049, 2e-5, node, name=f'levels-{module}')
    # A clean count needs both logic levels of the stage behind it, not only a crossing of the middle.
    middle = 5 if 'gate' in extra else extra['high']
    assert y[node].min() < extra.get('low', 1.5)
    return count(y[node], middle)


def measure(module: str) -> list[dict]:
    """Loads, output resistances and gate levels of a table against the simulated circuit."""
    from patches import check
    result = []
    for name, jack in jacks(module).items():
        if jack['direction'] == 'link' and 'ohm' not in jack:
            continue
        try:
            value = ohms(module, name, jack)
        except KeyError as error:
            raise RuntimeError(f'{module}: the table has a jack that the circuit lacks: {error}') from error
        limit = jack['ohm']
        if jack['direction'] != 'out':
            result.append(check(f'{name}: load', value, limit * 0.97, limit * 1.15, 'ohm', 'the table holds the heaviest load over the knob positions'))
        else:
            result.append(check(f'{name}: output resistance', value, None, limit * 1.03, 'ohm', 'the table holds the highest one'))
        if jack['direction'] == 'in' and jack['kinds'] == ['gate']:
            result.append(check(f'{name}: pulses counted between {jack["low_v"]:g} and {jack["high_v"]:g} V', levels(module, name, jack), 3, 3, 'pulses', 'three were sent'))
    return result
