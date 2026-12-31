"""Write or check every generated file of the group. Run from the repository root."""
import argparse
import json
from pathlib import Path

from prototype.C09.build import counts, table
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog, digest

from . import sums
from prototype.C01.parts import API

from .hardware import budget
from .studies import STUDIES, VERSIONS
from .surface import assemble

ROOT = Path(__file__).resolve().parent


def limits(b):
    """Numbers a reader needs to trust or reject this version."""
    n = b.number
    n("OUT range", "D × (1 + 3.01/2 + 3.01/51) − 5 V × 3.01/51, D = 0…2.5 V", sums.note_out(2.5), "V top",
      f"Bottom −{sums.LIFT:.3f} V. DAC with REF-DIV 1 and BUFF-GAIN 1, full scale 2.5 V")
    n("One DAC step at OUT", "2.5 V × 2.564 / 65536 × 1200 cents/V", 2.5 * sums.GAIN / 65536 * 1200, "cents", "Ideal step")
    n("Pitch error at 5 V", " + ".join(f"{v:.2f}" for _, v in sums.pitch_errors()), sums.pitch_total(), "± cents",
      "All parts at their worst limit at once, ±10 K after calibration at 0 V and 5 V. Terms in engineering.md")
    if b.sar:
        n("One converter step at IN", "5 V / 65536 / 0.2032", sums.sar_step() * 1200, "cents", "100 kΩ from IN, 51 kΩ to +REF, 51 kΩ to ground")
        n("Converter pin at IN = +12 V", "(12/100 + 5/51) / (1/100 + 2/51)", sums.sar_span(12), "V",
          f"Below the 5 V reference. At −12 V the arm asks for −{-sums.sar_span(-12):.2f} V, the 100 Ω then carries under 2 mA")
    else:
        n("Converter noise at IN", "3.208 V / 512 / √12 × 2 × 1200", sums.adc_noise(), "cents RMS",
          "RP2350 table 1685, 9 effective bits at least. One reading, 64 readings per millisecond are averaged")
        n("Room for a wrong reading", "50 − 10 hysteresis", sums.border_margin(), "cents",
          "A chromatic neighbour. ±25 cents are allowed for the uncalibrated curve of the converter, which RP2350 leaves open")
    if b.idx == 146:
        from .notes import SCALES, path
        steps = [len(path(x[1], y[1])) - 1 for x in SCALES for y in SCALES if x is not y]
        n("Steps of BLEND", "Notes that differ between two scales", max(steps), "at most", f"At least {min(steps)}. Steps + 1 zones share the travel")
        n("B-CV pin at −5, 0, +5 V", "(V + 5)/20 / (2/20 + 1/14.7)", sums.signed(0), "V at 0 V",
          f"{sums.signed(-5):.2f} V at −5 V and {sums.signed(5):.3f} V at +5 V")
    if b.idx == 147:
        n("COUNT step", "0.4 V × 12 notes", 4.8, "V", "DAC B × 2, 51 kΩ over 51 kΩ, ±0.1 % each")
        n("Current with both switches closed", "11 V / (2 × 1.1 kΩ)", 5., "mA", "Only if the program closes both. The 1 kΩ arms keep it harmless")
    if b.idx == 148:
        n("Dead zone of a click", "±5 % of the track", 5, "%", "2 % follower and pin loading plus 3 % for the click position, the maker gives no figure")
        if b.v == "A":
            n("A-CV pin at 0 V", "5/20 / (2/20 + 1/14.7)", sums.signed(0), "V", "Zero is read at start-up as a stored constant")
    if b.idx == 149:
        n("Narrowest zone", "1200 × 0.03 / 1.03", 1200 * .03 / 1.03, "cents", "One note at full, one just on")
        if b.v == "B":
            n("NEAR at the middle of a whole-tone zone", "100 cents / 100", 1, "V", "DAC B × 2, 5 V clamp")
        if b.v == "A":
            n("Zone of ONE at 5 V PULL", "300 × 5/6", 250, "cents", "All faders at the top, MAJOR, neighbours 100 and 200 cents away")
    if b.idx == 150:
        n("6 Hz left in the slow part at SPLIT 2 Hz", "1 / (1 + (6/2)²)", sums.fade_corner(2, 6), "of the vibrato", "±30 cents become ±3 cents, far from a border")
        n("Small drift to half, SPLIT 0.5 Hz", "1.678 / (2π × 0.5 Hz)", sums.settle_half(.5), "ms", f"{sums.settle_half(8):.0f} ms at 8 Hz. Steps above 75 cents skip the filter")
        n("Step of 200 cents to OUT", "Two decisions 1 ms apart", sums.keeper_steps(), "ms", "Model in notes.py, plus 0.01 ms output filter")
        if b.v == "A":
            n("K-CV pin at 0 V", "5/20 / (2/20 + 1/14.7)", sums.signed(0), "V", "Zero is read at start-up as a stored constant")


def record(i):
    key = i["key"]
    b = assemble(i)
    study, case = STUDIES[b.idx], VERSIONS[key]
    limits(b)
    blocks = {x["id"]: x for x in b.blocks}
    blocks["path"].update(purpose=study["path"][0], topology=study["path"][1], behavior=case["delta"])
    blocks["brain"]["behavior"] = study["decide"]
    data = API["expand"](b.plan, {a["id"]: a["board"] for a in b.blocks}, key + ".csv")
    pop = data["population"]
    budget(b, pop)
    for a in b.blocks:
        a["instances"] = [n["id"] for n in pop["needs"] if n["block"] == a["id"]]
    for c in b.controls:
        c["instance"] = data["front"][c["id"]]
    behavior = {k: study[k] for k in ("timing", "startup", "reset", "simultaneous", "clipping", "inactive",
                                      "failure", "recovery", "impedance")}
    if b.toggles:
        behavior["timing"] += " A switch counts after 8 equal readings, 8 ms."
    behavior["depth_with_cable"] = "58.3 mm allowed: 10 front, 12 between the boards, 21.3 behind, 15 for the ribbon bend."
    behavior["processing"] = {146: "8 % of one core at 48 MHz, 12 kB RAM", 147: "8 % of one core at 48 MHz, 12 kB RAM",
                              148: "9 % of one core at 48 MHz, 12 kB RAM", 149: "11 % of one core at 48 MHz, 12 kB RAM",
                              150: "31 % of one core at 48 MHz, 14 kB RAM"}[b.idx] + ", estimated from the operation count. No program exists."
    row = dict(version=1, scope="proposal", key=key, family=i["family"], delta=i["delta"], hold=True, tests="NOT RUN",
               patch=case["patch"], controls=b.controls, supplemental=[], behavior=behavior, analysis=key + ".md",
               diagram=dict(drawing=key + ".md", blocks=b.blocks, edges=b.edges),
               experiment=dict(risk=case["risk"], procedure=case["procedure"], criterion=case["criterion"]),
               calculations=b.math, population=pop, sources=data["sources"])
    check_circuit(row, i)
    API["reconcile"](row, b.plan)
    return row, b


def report(row, name, b):
    key, pop, diagram, test = row["key"], row["population"], row["diagram"], row["experiment"]
    study = STUDIES[b.idx]
    graph = ["```mermaid", "flowchart LR"]
    for board in ("front", "engine"):
        graph.append(f"  subgraph {board} board")
        graph += [f'    {x["id"]}["{x["id"]}: {x["purpose"]}"]' for x in diagram["blocks"] if x["board"] == board]
        graph.append("  end")
    grouped = {}
    for e in diagram["edges"]:
        grouped.setdefault((e["source"], e["destination"], e["kind"]), []).append(e["signal"])
    graph += [f'  {a} -->|"{" ".join(s)}"| {z}' for (a, z, _), s in grouped.items()] + ["```"]
    gaps = sorted({(l["mpn"], g["field"], g["consequence"], g["resolve"]) for l in pop["lines"] for g in l["gaps"] if g["field"] != "assembly"})
    used = "Pins: " + ", ".join(f"GP{p} {n}" for n, p in sorted(b.pins.items(), key=lambda x: x[1])) + "."
    return "\n\n".join([
        f"# {key} · {name}", study["idea"] if b.v == "Core" else case_line(key), "**Try it:** " + row["patch"],
        "**Physical hold. Hardware and listening tests NOT RUN.** "
        f"[Design notes](engineering.md#{key[:4].lower()}) · [Other quantizers](research.md) · [Grouped parts]({key}-bom.md) · [Every part]({key}.csv)",
        "## How the note is found", study["decide"] + ("" if b.v == "Core" else " " + VERSIONS[key]["delta"]), "```text\n" + study["flow"] + "\n```",
        "\n".join(graph), used,
        table(["Connector", "Contacts 1 / 2 / 3"], [(a["id"], " / ".join(a["signals"] + ["NC"] * (3 - len(a["signals"])))) for a in pop["links"]]),
        "## Controls and jacks",
        table(["ID", "Printed", "Function", "Range", "Untouched or unpatched", "Load"],
              [(c["id"], c["label"] + (" (" + " / ".join(c["states"]) + ")" if c["states"] else ""), c["function"], c["range"], c["normal"], c["load"]) for c in row["controls"]]),
        table(["Case", "What happens"], [(k.replace("_", " ").capitalize(), v) for k, v in row["behavior"].items()]),
        "## Numbers", table(["Quantity", "Formula", "Result", "Conditions"], [(a["subject"], a["formula"], f'{a["result"]:.4g} {a["units"]}', a["assumptions"]) for a in row["calculations"]]),
        "## Test that could prove it wrong", f"**Risk.** {test['risk']}", f"**Do.** {test['procedure']}", f"**Pass.** {test['criterion']}",
        "## Parts", f"{pop['fitted']} parts for this version alone.",
        table(["Package", "Used", "Parked"], [[a["instance"]] + ["; ".join(s["slot"] + " " + s["function"] for s in a[g]) or "none" for g in ("used", "unused")] for a in pop["channels"]]),
        table(["Part", "Open question", "Why it matters", "How to close it"], gaps),
    ]) + "\n"


def case_line(key):
    return VERSIONS[key]["delta"]


def generate(check=False):
    def save(name, body):
        if check:
            if (ROOT / name).read_text(encoding="utf-8") != body:
                raise ValueError(name + " differs from the build")
        else:
            (ROOT / name).write_text(body, encoding="utf-8")

    names, ids = catalog()
    rows, plans, faces, digests, summary = [], {}, {}, {}, []
    for key, i in ids.items():
        if i["circuit_group"] != "C30":
            continue
        row, b = record(i)
        rows.append(row)
        plans[key], digests[key] = b.plan, digest(row)
        parts = {c: line for line in row["population"]["lines"] for c in line["controls"]}
        faces[key] = [dict(**c, mpn=parts[c["id"]]["mpn"], code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        save(key + ".csv", API["expanded_csv"](row))
        save(key + "-bom.md", API["table"](row))
        save(key + ".md", report(row, names[key[:4]], b))
        summary.append([f"[{key}]({key}.md)", names[key[:4]]] + counts(row))
    if len(rows) != 15 or sum(len(r["controls"]) for r in rows) != 145:
        raise ValueError("group C30 needs 15 versions with 145 controls")
    for name, data in (("records", rows), ("recipes", plans), ("interfaces", faces), ("digests", digests)):
        save(name + ".json", json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    save("README.md", README.replace("{table}", table(["Version", "Study", "Front parts", "All parts", "ICs", "Sections used", "Parked", "Connector pairs", "Part types with open questions", "Parts without assembly source", "+12 V mA", "−12 V mA"], summary)))
    print("C30: 15 versions, 145 controls,", "checked" if check else "written")


README = """# Scale quantizers

Five ways to put a melody on notes. **Physical hold. Hardware and listening tests NOT RUN.**

| Study | What the hand does |
| --- | --- |
| P146 Two Scale Fade | One fader hands the notes of scale A over to scale B, one at a time |
| P147 Heard Scale | A played line teaches the scale, and old notes are forgotten |
| P148 Bent Degrees | Five or seven click knobs bend single degrees, one fader blends the bends in |
| P149 Wide Notes | Five faders set how much of the octave each note catches |
| P150 Vibrato Keeper | The slow melody is corrected, the vibrato rides on top |

Each version is a complete module of its own. A and B both start from Core. Never add their quantities.

{table}

[Design notes](engineering.md) · [Other quantizers](research.md) · [Controls](interfaces.json) · [Digests](digests.json) · [Records](records.json) · [Plans](recipes.json)

The files [notes.py](notes.py) and [sums.py](sums.py) hold the note decisions and the arithmetic as plain Python. They are desk models, not firmware. Run from the repository root:

```sh
python3 -B -m prototype.C30.build --check
python3 -B -m prototype.C30.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C30
```

Leave out `--check` to write the files again.
"""

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    generate(parser.parse_args().check)
