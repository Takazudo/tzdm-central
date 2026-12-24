"""Join the circuits of several modules with patch cables and simulate them with ngspice."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import functools
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / 'signals'
CACHE = ROOT / '.circuit-cache/signals'
HUB = {m['id']: m for m in json.loads((ROOT / 'catalog/hub.json').read_text())['modules']}
SECONDS = 300                      # limit for one ngspice run
OVERRIDES: dict[str, Path] = {}    # {module: folder} to use instead of the commit in hub.json


def command(*words, **kw) -> str:
    result = subprocess.run(list(map(str, words)), capture_output=True, text=True, **kw)
    if result.returncode:
        raise RuntimeError(f'{" ".join(map(str, words[:6]))}:\n{(result.stdout + result.stderr)[-2500:]}')
    return result.stdout


def checkout(module: str) -> Path:
    """The module at the commit in catalog/hub.json, fetched once, or the folder that --with names."""
    if module in OVERRIDES:
        return OVERRIDES[module]
    commit = HUB[module]['commit']
    folder = CACHE / f'{module}-{commit[:12]}'
    if not folder.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=CACHE) as d:
            new = Path(d) / 'new'
            command('git', 'init', '-q', new)
            command('git', '-C', new, 'fetch', '-q', '--depth', '1', f'https://github.com/{HUB[module]["repository"]}', commit)
            command('git', '-C', new, 'checkout', '-q', 'FETCH_HEAD')
            new.rename(folder)
    return folder


@functools.lru_cache(maxsize=None)
def _adapted(module: str, sheet: str, settings: str) -> str:
    return command(sys.executable, HERE / 'adapters.py', checkout(module), module, sheet, settings)


def adapted(module: str, sheet: str, settings: dict) -> dict:
    return json.loads(_adapted(module, sheet, json.dumps(settings, sort_keys=True)))


def jacks(module: str) -> dict:
    """The jack table: the module's own circuit/jacks.json in a folder that --with names, else the copy in central."""
    own = OVERRIDES.get(module, Path('/nonexistent')) / 'circuit/jacks.json'
    return json.loads((own if own.exists() else HERE / 'jacks' / f'{module}.json').read_text())['jacks']


def pwl(times, volts) -> str:
    """A recorded or drawn voltage as a source. Times must rise."""
    points = [f'{t:.8g} {v:.6g}' for t, v in zip(times, volts)]
    return 'PWL(' + '\n+ '.join(' '.join(points[n:n + 4]) for n in range(0, len(points), 4)) + ')'


class Rig:
    """Modules, cables and sources of one simulation. A jack is written 'alias.JACK', and the alias is chosen in add()."""

    def __init__(self):
        self.modules, self.cables, self.lines, self.loads = {}, [], [], []

    def add(self, alias: str, module: str, sheet: str = '', **settings):
        self.modules[alias] = (module, sheet, settings)
        return self

    def cable(self, *jacks: str):
        """Join jacks. With more than two, the first one feeds the others, as with a passive multiple."""
        for other in jacks[1:]:
            self.cables.append((jacks[0], other))
        return self

    def source(self, jack: str, text: str, ohm: float = 1000.0):
        """A generator with this output resistance at an input jack. 1 kohm is usual in Eurorack."""
        self.lines.append((jack, text, ohm))
        return self

    def load(self, jack: str, ohm: float):
        """The input of a module that is simulated later, at an output jack."""
        self.loads.append((jack, ohm))
        return self

    def netlist(self, control: str, options: str = '', shunt: str = '1e-15') -> tuple[str, dict]:
        wired = {alias: set() for alias in self.modules}
        for jack in [j for pair in self.cables for j in pair] + [s[0] for s in (*self.lines, *self.loads)]:
            alias, name = jack.split('.', 1)
            wired[alias].add(name)
        built, nodes, extra, libraries, text = {}, {}, {}, {}, []
        with ThreadPoolExecutor(4) as pool:
            jobs = {a: pool.submit(adapted, m, sheet, settings | {'alias': a, 'wired': sorted(wired[a])}) for a, (m, sheet, settings) in self.modules.items()}
            built = {a: job.result() for a, job in jobs.items()}
        for alias, b in built.items():
            text += [f'* --- {alias}: {self.modules[alias][0]}', *b['lines']]
            libraries |= b['libraries']
            nodes |= {f'{alias}.{name}': node for name, node in b['jacks'].items()}
            extra[alias] = b['extra'] | {'prefix': b['prefix']}
            if b['bus']:
                text += [f'VBUSP_{b["prefix"]} {b["bus"][0]} bus_p 0', f'VBUSN_{b["prefix"]} {b["bus"][1]} bus_n 0']
        for n, (a, b) in enumerate(self.cables):
            text.append(f'VCABLE{n} {nodes[a]} {nodes[b]} 0')
        for n, (jack, source, ohm) in enumerate(self.lines):
            text += [f'VGEN{n} gen{n} 0 {source}', f'RGEN{n} gen{n} {nodes[jack]} {ohm:g}']
        head = ['* tzdm modules joined by signals/engine.py', *libraries.values(), 'VCASEP bus_p 0 DC 12', 'VCASEN bus_n 0 DC -12', 'RCASEP bus_p 0 1Meg', 'RCASEN bus_n 0 1Meg',
                # Gear: trapezoidal integration rings on the op amp models. cshunt and rshunt keep the LM13700 model from stalling.
                f'.options method=gear cshunt={shunt} rshunt=1e12 abstol=1e-10 temp=25 {options}']
        text += [f'RCABLELOAD{n} {nodes[jack]} 0 {ohm:g}' for n, (jack, ohm) in enumerate(self.loads)]
        resolve = lambda name: nodes.get(name, name)
        control = re.sub(r'<([^<>]+)>', lambda g: resolve(g[1]), control)
        return '\n'.join([*head, *text, '.control', 'set numdgt=10', control, '.endc', '.end']) + '\n', extra

    def spice(self, control: str, options: str = '', name: str = 'rig'):
        """The output files of ngspice. A joined circuit can stall at one instant ("Timestep too small"), and which one does changes with
        every small edit of a module. Then 10 fF instead of 1 fF at each node, still far below any real wiring, gets it over that instant."""
        for shunt in ('1e-15', '1e-14'):
            log, files = self._ngspice(self.netlist(control, options, shunt)[0], name)
            if 'Timestep too small' not in log:
                break
        if not files or re.search(r'(?m)^Error|Timestep too small|aborted', log):
            raise RuntimeError(f'{name}: ngspice failed:\n{log[-2000:]}')
        return files

    def _ngspice(self, text: str, name: str) -> tuple[str, list]:
        import numpy as np
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            # optran: the last resort of the operating point search. Its default of 10 us ends before the op amps have settled.
            (folder / '.spiceinit').write_text('set ngbehavior=psa\nset num_threads=1\nset noaskquit\noptran 1 1 1 1u 5m 0\n')
            (folder / 'deck.cir').write_text(text, encoding='latin-1')
            if os.environ.get('SIGNALS_KEEP'):
                shutil.copy(folder / 'deck.cir', Path(os.environ['SIGNALS_KEEP']) / f'{name}.cir')
            r = subprocess.run(['ngspice', '-b', 'deck.cir'], cwd=d, capture_output=True, text=True, errors='replace', timeout=SECONDS, stdin=subprocess.DEVNULL, env=dict(os.environ, HOME=d))
            log = r.stdout + r.stderr
            return log, [np.loadtxt(f, ndmin=2) for f in sorted(folder.glob('out*')) if f.stat().st_size]

    def tran(self, stop: float, step: float, *signals: str, start: float = 0.0, name: str = 'rig') -> tuple:
        """(time, {signal: volts}). A signal is a jack or a node of the netlist."""
        vectors = ' '.join(f'v(<{s}>)' for s in signals)
        rows = self.spice(f'tran {step:g} {stop:g} {start:g} {step:g}\nwrdata out {vectors}', name=name)[0]
        if rows[-1, 0] < stop * 0.999:
            raise RuntimeError(f'{name}: the simulation stopped at {rows[-1, 0]:g} s of {stop:g} s')
        return rows[:, 0], dict(zip(signals, rows[:, 1::2].T))

    def point(self, *vectors: str, name: str = 'rig') -> list[float]:
        """Operating point of SPICE expressions, with jacks written as <alias.JACK>."""
        return [float(v) for v in self.spice('op\nwrdata out ' + ' '.join(vectors), name=name)[0][0, 1::2]]
