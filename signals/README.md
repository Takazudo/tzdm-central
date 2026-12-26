# Do the modules work together?

This folder joins the circuits of several modules with patch cables and simulates them. The explanation for readers is on the site: [signals between modules](../doc/src/content/docs/verification/signals.mdx).

**PASS here means PASS in simulation.** No hardware was measured.

| File | Purpose |
| --- | --- |
| `jacks/<module>.json` | What each jack accepts or gives: load, voltage range, gate levels, CV range |
| `jacks.py` | Step 1: compares every output with every input. Also checks the tables against the simulated circuits |
| `patches.py` | Step 2: the patches, their knob positions and their limits |
| `engine.py`, `adapters.py` | Fetch the modules, join their circuits and run ngspice |
| `run.py` | The command |
| `results.json` | The last complete run. Written by `run.py` only |

## Run it

Needs Python 3.12, numpy and ngspice 42 (`apt-get install ngspice python3-numpy` on Ubuntu 24.04).

    python3 signals/run.py --tables                              # step 1, seconds, no ngspice
    python3 signals/run.py --with tzdm-vcf=../tzdm-vcf           # a working copy with the other modules at their merged commits
    python3 signals/run.py                                       # everything, writes results.json
    python3 signals/run.py --check                               # offline: tables, and results.json belongs to these files

`SIGNALS_KEEP=<folder>` keeps the joined netlists.

## After a module changes

1. Set its new commit in `../catalog/hub.json`.
2. If the module has `circuit/jacks.json`, copy it to `jacks/<module>.json`. A difference is a failure.
3. Run `python3 signals/run.py` and commit `results.json`. The other modules only see the new version after this has passed.

## Add a module or a patch

- A module needs a `jacks/<module>.json`, and a function in `adapters.py` that calls the `deck()` of its own `hardware/shared/sim/run.py`.
- A patch is one function in `patches.py`. It returns numbers with limits and a reason for each limit. Do not widen a limit to make a patch pass.

## Fields of a jack

| Field | Meaning |
| --- | --- |
| `direction` | `in`, `out`, or `link` for a passive multiple |
| `kinds` | Uses that make sense: `audio`, `cv`, `pitch`, `gate` |
| `with` | Link: the jack it is joined to by copper |
| `ohm` | Input, or a link with something connected to it: the heaviest load over all knob positions. Output: the highest resistance |
| `safe_v` | Input: voltages that do no harm |
| `volts` | Output: lowest and highest voltage |
| `high_v`, `low_v` | Gate: an output gives at least `high_v` and at most `low_v`; an input is sure to switch at them |
| `full_v` | CV input: voltage that covers the whole range with the depth knob fully turned |
| `clean_v` | Audio input: peak voltage up to which the sound stays clean |
| `follows` | Output that repeats this input |
| `sheet`, `settings` | How the check against the circuit is simulated |

`ohm` and the gate levels are checked against the simulated circuits. The other values come from the modules' own pages.
