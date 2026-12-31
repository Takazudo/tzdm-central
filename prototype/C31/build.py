"""Regenerate or check C31: python3 -B -m prototype.C31.build [--check] from the repository root."""

import json
import sys
from pathlib import Path

from prototype.C01.parts import API
from prototype.C09.build import counts, table
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog, digest

from .figures import pitch, rails, special
from .hardware import BOARDS, Quantizer
from .studies import CASES, NAMES, PATH

ROOT = Path(__file__).parent


def record(identity):
    key = identity["key"]
    b = Quantizer(identity)
    b.build()
    out = API["expand"](b.plan, BOARDS, key + ".csv")
    population = out["population"]
    path = dict(PATH[b.study])
    patch, change, risk, procedure, criterion, rows = CASES[key]
    topology = path["topology"].format(voices=", ".join(b.pitches))
    b.block("path", "engine", "mixed", path["purpose"], path["behavior"] + " " + change, topology)
    path.update(rows)
    for block in b.blocks:
        block["instances"] = [n["id"] for n in population["needs"] if n["block"] == block["id"]]
    for control in b.controls:
        control["instance"] = out["front"][control["id"]]
    pitch(b)
    special(b)
    rails(b, population)
    behavior = {k: path[k] for k in ("timing", "startup", "reset", "simultaneous", "clipping", "inactive", "recovery", "processing")}
    behavior["failure"] = (
        risk + " If the reference reading leaves 2.4…2.6 V or a register reads back wrong, the voices keep their last "
        "voltage and no new choice is made. A dead processor also leaves the last voltages standing.")
    behavior["impedance"] = ("Jacks, wipers and tip feedback stay on the front board. Only follower outputs, driver inputs, "
                             "references and logic cross between the boards.")
    behavior["depth_with_cable"] = "Two boards with 12 mm posts, planned 53…58 mm with the bent rack cable. Not fitted."
    row = dict(
        scope="proposal", version=1, key=key, family=identity["family"], hold=True, tests="NOT RUN",
        delta=identity["delta"], patch=patch, controls=b.controls, supplemental=[],
        diagram=dict(drawing=key + ".md", blocks=b.blocks, edges=b.edges), behavior=behavior,
        experiment=dict(risk=risk, procedure=procedure, criterion=criterion), population=population,
        sources=out["sources"], analysis=key + ".md", calculations=b.math)
    check_circuit(row, identity)
    API["reconcile"](row, b.plan)
    return row, b.plan


def report(row, name):
    key, pop, diagram, test = (row[k] for k in ("key", "population", "diagram", "experiment"))
    flow = ["```mermaid", "flowchart LR"]
    flow += [f'  {b["id"]}["{b["board"]} · {b["id"]} · {b["domain"]}"]' for b in diagram["blocks"]]
    flow += [f'  {e["source"]} -->|"{e["signal"]} · {e["kind"]}"| {e["destination"]}' for e in diagram["edges"]]
    flow.append("```")
    gaps = sorted({(l["mpn"], g["field"], g["consequence"], g["resolve"]) for l in pop["lines"] for g in l["gaps"]
                   if g["field"] != "assembly"})
    engine = diagram["blocks"][-1]
    sections = [
        f"# {key} · {name}",
        "**Proposal on physical hold. Hardware tests NOT RUN.** "
        f"[Engineering notes](engineering.md#{key[:4].lower()}) · [BOM]({key}-bom.md) · [Every part]({key}.csv)",
        "## Try this patch", row["patch"],
        "## What the instrument decides", engine["behavior"],
        table(["Case", "Behaviour"], [(k.replace("_", " ").capitalize(), v) for k, v in row["behavior"].items() if v]),
        "## Controls and jacks",
        table(["ID", "Role", "Use", "Function", "Range", "Unplugged or at rest", "Load", "Switch or lamp", "Part"],
              [[c[x] for x in ("id", "role", "priority", "function", "range", "normal", "load")] +
               [c["lamp"] or " / ".join(c["states"]) or "—", c["instance"]] for c in row["controls"]]),
        "## Signal flow", engine["topology"], "\n".join(flow),
        table(["Block", "Board", "Purpose", "Topology", "Parts"],
              [(b["id"], b["board"], b["purpose"], b["topology"], len(b["instances"])) for b in diagram["blocks"]]),
        table(["Connector", "Plug and socket", "Pins 1 to 3"],
              [(l["id"], l["first"] + " ↔ " + l["second"], ", ".join(l["signals"] + ["NC"] * (3 - len(l["signals"]))))
               for l in pop["links"]]),
        "## Numbers",
        table(["Quantity", "Calculation", "Result", "Conditions"],
              [(m["subject"], m["formula"], f'{m["result"]:.4g} {m["units"]}', m["assumptions"]) for m in row["calculations"]]),
        "## Test that can reject it", "**Risk.** " + test["risk"], "**Procedure.** " + test["procedure"],
        "**Pass.** " + test["criterion"],
        "## Sections of every IC",
        f"{pop['fitted']} fitted parts on {len(pop['lines'])} BOM lines, the same for both fronts.",
        table(["IC", "Used", "Parked", "Bypass"],
              [[a["instance"]] + [" · ".join(s["slot"] + " " + s["function"] for s in a[t]) or "—" for t in ("used", "unused")] +
               [", ".join(a["bypass"])] for a in pop["channels"]]),
        "## Open evidence", table(["Part", "Field", "Consequence", "Next check"], gaps),
        "## Not counted as fitted", table(["Category", "Item", "Quantity"], [(x["category"], x["description"], x["qty"]) for x in pop["extras"]]),
    ]
    return "\n\n".join(sections) + "\n"


def main(check):
    def save(file, text):
        path = ROOT / file
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                raise SystemExit(f"{file} differs from its source, run the build without --check")
        else:
            path.write_text(text, encoding="utf-8")

    rows, plans, interfaces, digests, summary = [], {}, {}, {}, []
    for key, identity in catalog()[1].items():
        if identity["circuit_group"] != "C31":
            continue
        row, plans[key] = record(identity)
        rows.append(row)
        name = NAMES[key[:4]]
        parts = {c: l for l in row["population"]["lines"] for c in l["controls"]}
        interfaces[key] = [dict(**c, mpn=parts[c["id"]]["mpn"], code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        digests[key] = digest(row)
        save(key + ".csv", API["expanded_csv"](row))
        save(key + "-bom.md", API["table"](row))
        save(key + ".md", report(row, name))
        summary.append([f"[{key}]({key}.md)", name] + counts(row))
    for file, data in (("records", rows), ("recipes", plans), ("interfaces", interfaces), ("digests", digests)):
        save(file + ".json", json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    save("README.md", README.replace("TABLE", table(
        ["Version", "Name", "Front", "Fitted", "ICs", "Used", "Parked", "Pairs", "Open", "Route", "+12 V", "−12 V"], summary)))
    print(len(rows), "versions,", sum(len(r["controls"]) for r in rows), "controls", "checked" if check else "written")


README = """# Five chord quantizers

Five ways to make notes belong together. All of them take 1 V/oct and give 1 V/oct, and all have ROOT and a MINOR/MAJOR switch. They differ in what the hand does:

| Study | One sentence |
| --- | --- |
| P151 Open Triad | One note becomes a chord, and the fader opens it octave by octave |
| P152 Chord Magnet | A free melody is pulled towards a chord, as strictly as the fader says |
| P153 Short Steps | Chords change with the smallest movement of each voice |
| P154 Parallel Degrees | One melody moves three voices, each at its own scale distance |
| P155 Sweet Second | Two free melodies meet only at intervals that the fader allows |

Core, A and B are three separate instruments. A and B are both built from Core. Compact and Play fronts use the same parts.

**Physical hold. Hardware tests NOT RUN.** The two rail columns are estimates in mA. "Open" counts parts with an open question beyond assembly, "Route" counts parts without a confirmed assembly route.

TABLE

[Engineering notes](engineering.md) · [Real quantizers compared](research.md) · [Controls](interfaces.json) · [Records](records.json) · [Recipe plans](recipes.json) · [Digests](digests.json)

[notes.py](notes.py) is the note choice, [frames.py](frames.py) its timing. Both are reference models for later firmware, which does not exist. [test.py](test.py) runs them against the cases in the version pages. [figures.py](figures.py) calculates the numbers from the same model.

```sh
python3 -B -m prototype.C31.build --check
python3 -B -m prototype.C31.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C31
```

Run the first command without `--check` to write the files again.
"""

if __name__ == "__main__":
    main(sys.argv[1:] == ["--check"])
