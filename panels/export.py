"""Data of the panel viewer (/docs/panels/) from the module repositories.

    python3 panels/export.py <folder with the module checkouts>     write doc/public/panels/ and doc/src/components/panels.json
    python3 panels/export.py --check                                compare both with catalog/hub.json; needs no checkouts

Every module is read at its commit in catalog/hub.json, not from its working copy. The drawings are unchanged copies of the
modules' panel-front.svg. Writing needs git and the packages of panel_art.py.
"""
from __future__ import annotations

import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DRAWINGS, DATA = ROOT / 'doc/public/panels', ROOT / 'doc/src/components/panels.json'
# Runs in the module's own cad folder, because every module names its files layout.py and panel.py
READ = '''
import json, sys
sys.path[:0] = sys.argv[1:]
import panel_art as A
from panel import PANEL as P

def kind(p):
    if p.kind != 'window':
        return p.kind
    return 'slider' if p.ref.startswith('RV') else 'screen'

print(json.dumps(dict(module=P.full, w=P.w, h=P.h, screws=[s[:2] for s in A.screws(P)], parts=[
    dict(ref=p.ref, kind=kind(p), name=p.name, x=round(p.x, 3), y=round(p.y, 3), bore=p.bore, centred=p.bipolar, red=p.red, window=p.window, **({'sideways': True} if getattr(p, 'sideways', ()) else {}))
    for p in P.parts])))
'''


def hub():
    return {m['id']: m['commit'] for m in json.loads((ROOT / 'catalog/hub.json').read_text())['modules']}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_module(checkout: Path, commit: str, name: str) -> list[dict]:
    panels = []
    with tempfile.TemporaryDirectory() as tmp:
        archive = subprocess.run(['git', '-C', str(checkout), 'archive', commit, 'hardware'], check=True, capture_output=True).stdout
        tarfile.open(fileobj=io.BytesIO(archive)).extractall(tmp, filter='data')
        hardware = Path(tmp) / 'hardware'
        for source in sorted(hardware.glob('**/panel.py')):
            drawing = next(p for folder in source.parents if (p := folder / 'drawings/panel-front.svg').exists())
            run = subprocess.run([sys.executable, '-B', '-c', READ, str(source.parent), str(hardware / 'shared/gen'), str(hardware / 'shared/panel')],
                                 cwd=source.parent, capture_output=True, text=True)
            if run.returncode:
                raise SystemExit(f'{name}: {source.relative_to(tmp)}\n{run.stderr}')
            panel = json.loads(run.stdout)
            assert panel['module'] == name, panel['module']
            units = 3 if panel['h'] > 100 else 1
            panel = {'id': f'{name}-{units}u', 'module': name, 'units': units, 'hp': round(panel['w'] / 5.08), **panel, 'commit': commit}
            copy = DRAWINGS / f'{panel["id"]}.svg'
            copy.write_bytes(drawing.read_bytes())
            panels.append(panel | {'sha256': sha(copy)})
    if not panels:
        raise SystemExit(f'{name}: no panel.py at {commit}')
    return sorted(panels, key=lambda p: -p['units'])


def write(folder: Path) -> None:
    DRAWINGS.mkdir(parents=True, exist_ok=True)
    for old in DRAWINGS.glob('*.svg'):
        old.unlink()
    panels = [p for name, commit in hub().items() for p in read_module(folder / name, commit, name)]
    DATA.write_text('[\n' + ',\n'.join(json.dumps(p, separators=(',', ':')) for p in panels) + '\n]\n')


def check() -> None:
    panels, modules = json.loads(DATA.read_text()), hub()
    faults = [f'{name}: panel data is not from the commit in hub.json' for name, commit in modules.items()
              if {p['commit'] for p in panels if p['module'] == name} != {commit}]
    faults += [f'{p["id"]}.svg differs from its record' for p in panels
               if not (f := DRAWINGS / f'{p["id"]}.svg').exists() or sha(f) != p['sha256']]
    if extra := {f.stem for f in DRAWINGS.glob('*.svg')} - {p['id'] for p in panels}:
        faults.append(f'no record for {sorted(extra)}')
    if faults:
        raise SystemExit('\n'.join(faults) + '\nRun python3 panels/export.py <folder with the module checkouts>')
    print(f'PASS panel viewer data: {len(panels)} panels of {len(modules)} modules')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    if sys.argv[1] != '--check':
        write(Path(sys.argv[1]).resolve())
    check()
