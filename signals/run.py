#!/usr/bin/env python3
"""Do the tzdm modules work together? Two steps: the jack tables (seconds), then patches in ngspice (minutes). See README.md.

run.py --check                         tables, and that results.json belongs to the present files. No simulator
run.py                                 everything; writes results.json when all of it passes
run.py --module tzdm-vcf               only what touches one module
run.py --with tzdm-vcf=../tzdm-vcf     a folder instead of the commit in catalog/hub.json (implies --module)
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))

import engine  # noqa: E402
import jacks   # noqa: E402

RESULTS = engine.HERE / 'results.json'


def digest() -> str:
    """Of all that decides a result: the commits of the modules and the files here."""
    parts = [f'{module} {row["commit"]}' for module, row in sorted(engine.HUB.items())]
    for path in sorted([*engine.HERE.glob('*.py'), *(engine.HERE / 'jacks').glob('*.json')]):
        parts.append(f'{path.relative_to(engine.HERE)} {hashlib.sha256(path.read_bytes()).hexdigest()}')
    return hashlib.sha256('\n'.join(parts).encode()).hexdigest()


def tables(only: list[str]) -> bool:
    good = True
    for module in only or [None]:
        faults, notes, count = jacks.table(module)
        print(f'{"FAIL" if faults else "PASS"}  jack tables{f" of {module}" if module else ""}: {count} cables compared, {len(faults)} faults, {len(notes)} notes')
        for text in faults:
            print(f'      FAULT {text}')
        if module:
            for text in notes:
                print(f'      note  {text}')
        good &= not faults
    return good


def offline() -> bool:
    good = tables([])
    if not RESULTS.exists():
        print('FAIL  results.json is missing: run signals/run.py')
        return False
    saved = json.loads(RESULTS.read_text())
    if saved['digest'] != digest():
        print('FAIL  results.json is older than the modules or the patches: run signals/run.py')
        good = False
    failed = [f'{part}: {row["check"]}' for part, rows in {**saved['patches'], **saved['modules']}.items() for row in rows if row['status'] != 'PASS']
    print(f'{"FAIL" if failed else "PASS"}  {len(saved["patches"])} simulated patches in results.json', *failed, sep='\n      ')
    return good and not failed


def simulate(only: list[str], jobs: int) -> tuple[bool, dict]:
    from patches import PATCHES
    work = [('patches', name, row['run'], ()) for name, row in PATCHES.items() if not only or set(only) & set(row['modules'])]
    work += [('modules', module, jacks.measure, (module,)) for module in only or engine.HUB if any(j['direction'] != 'link' for j in engine.jacks(module).values())]

    def one(job):
        start = time.time()
        try:
            return job, job[2](*job[3]), None, time.time() - start
        except Exception as error:      # one broken circuit must not hide the results of the others
            return job, [], f'{type(error).__name__}: {error}', time.time() - start

    good, result = True, {'patches': {}, 'modules': {}}
    # The checkouts first, one after another, so that two jobs do not fetch the same module.
    for module in engine.HUB:
        own = engine.checkout(module) / 'circuit/jacks.json'
        if module not in engine.OVERRIDES and own.exists() and json.loads(own.read_text()) != json.loads((engine.HERE / 'jacks' / f'{module}.json').read_text()):
            print(f'FAIL  signals/jacks/{module}.json is not a copy of circuit/jacks.json of the module at the commit in catalog/hub.json')
            good = False
    with ThreadPoolExecutor(jobs) as pool:
        for (part, name, *_), rows, error, seconds in pool.map(one, work):
            fine = not error and all(row['status'] == 'PASS' for row in rows)
            good &= fine
            title = PATCHES[name]['title'] if part == 'patches' else 'the jack table against the circuit'
            print(f'\n{"PASS" if fine else "FAIL"}  {name}: {title} ({seconds:.0f} s)', flush=True)
            if error:
                print('      ' + error.replace('\n', '\n      '))
            for row in rows:
                limits = ' to '.join('' if v is None else f'{v:g}' for v in (row['low'], row['high'])).strip()
                print(f'      {row["status"]}  {row["check"]}: {row["value"]:g} {row["unit"]}   [{limits}]  {row["why"]}')
            result[part][name] = rows
    return good, result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--module', action='append', default=[], choices=engine.HUB)
    parser.add_argument('--with', action='append', default=[], dest='folders', metavar='MODULE=FOLDER')
    parser.add_argument('--tables', action='store_true', help='only the jack tables, no simulator')
    parser.add_argument('--jobs', type=int, default=os.cpu_count() or 2)
    a = parser.parse_args()
    for text in a.folders:
        module, _, folder = text.partition('=')
        if module not in engine.HUB or not Path(folder).is_dir():
            parser.error(f'--with {text}: no such module or folder')
        engine.OVERRIDES[module] = Path(folder).resolve()
    only = sorted({*a.module, *engine.OVERRIDES})
    if a.check:
        return 0 if offline() else 1
    good = tables(only)
    if a.tables:
        return 0 if good else 1
    if not shutil.which('ngspice'):
        print('FAIL  ngspice is not installed')
        return 1
    passed, result = simulate(only, a.jobs)
    good &= passed
    if good and not only:
        version = next(line for line in subprocess.run(['ngspice', '--version'], capture_output=True, text=True).stdout.splitlines() if 'ngspice-' in line)
        RESULTS.write_text(json.dumps({'schema_version': 1, 'digest': digest(), 'ngspice': version.split('ngspice-')[1].split()[0], **result}, indent=1) + '\n')
    print(f'\n{"PASS" if good else "FAIL"}  in simulation. No hardware was measured.')
    return 0 if good else 1


if __name__ == '__main__':
    sys.exit(main())
