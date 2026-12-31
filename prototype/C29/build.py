"""Write or check every generated file of C29. Run from the repository root."""
import json
import sys
from pathlib import Path

from prototype.C01.parts import API
from prototype.C09.build import counts, table
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog, digest

from .hardware import assemble, cents, common_numbers, current, in_budget, total
from .studies import CASES, DECIDE, FAILURE, ON_TIE, START, TIMING

ROOT = Path(__file__).resolve().parent
RESET = ("RUN low restarts the processor. OUT falls to the start value within 1 ms if the DAC is reset too, otherwise "
         "it keeps the last note until the program writes again. Levers, faders and dials are read again. "
         "No pulse on the first note.")
RECOVERY = ("Remove the wrong cable or supply. After 0.5 s with stable rails read back the DAC setting, "
            "check a known 0 V and 5 V input, then unmute.")


def study_numbers(b):
    n = b.number
    worst = cents(total(in_budget(5)))
    if b.idx != 143:
        n("Band past the line", "8 − decision error", 8 - worst, "cents",
          "Reserve of the 8 cent band against the worst case reading error at 5 V")
    if b.idx == 141:
        n("Lever current", "12 × 3.208 / 10", 12 * 3.208 / 10, "mA", "All twelve OFF, 10 kΩ each")
        n("Lever to note", "2 × 1 + 0.5 + 0.125", 2.625, "ms", "Two equal readings, then the ordinary decision")
        if b.v == "B":
            n("ROOT reserve", "50 − 15 − 25", 10, "cents", "Half a semitone less the band less the allowed reading error")
    if b.idx == 142:
        n("SPARSE zone", "30 mm / 6", 5, "mm", "Travel per zone. A zone is left after 0.75 mm more")
        if b.v == "B":
            n("ERROR at 6 V", "6 V × 2 × 0.05 %", 6, "mV", "Opposed limits of four matched elements before drift")
    if b.idx in (142, 143, 144):
        n("ROOT zone", "280° / 12", 280 / 12, "degrees", "Nominal travel. A zone is left after 3.5° more")
    if b.idx == 143:
        n("Closest band to a note", "100 × (0.22 − 0.16)", 6, "cents", "Semitone, LEAN at an end, HYST at maximum")
        n("Reserve at that end", "6 − decision error", 6 - worst, "cents", "IN on the exact note at 5 V, worst case")
        if b.v == "B":
            n("Longest glide", "800 × 8", 6400, "scans", "Straight line in cents, last scan writes the exact code")
    if b.idx == 144:
        n("Longest wait", "500 × 8", 4000, "scans", "Counter of 16 bits is enough")
        n("Smallest catch zone", "0.15 × 50", 7.5, "cents", "WIDTH at the bottom, semitone neighbours, each way")
    if b.idx == 145:
        n("Smallest tile", "1200 / 24", 50, "cents", "Half a tile is 25 cents, the band uses 8")
        n("DIV zone", "280° / 20", 14, "degrees", "Nominal travel. A zone is left after 2.1° more")
        n("Rounding of a tile", "0.5 / 100", .005, "cents", "Positions are kept in hundredths of a cent")
        if b.v == "B":
            n("INDEX at step 24", "23 × 0.2", 4.6, "V", "Pulse width 0.934 of 4.92 V full scale")
            n("INDEX drift", "4.6 × 1 %", 46, "mV", "Allowance for the 3V2 supply between 20 and 45 °C. Half a step is 100 mV")


def record(i):
    k = i["key"]
    b = assemble(i)
    purpose, choice, start, together, silent = DECIDE[b.idx]
    patch, change, risk, procedure, criterion = CASES[k]
    pins = " · ".join(f"GP{p} {net}" for net, p in sorted(b.gpio.items(), key=lambda x: x[1]))
    b.block("mind", "engine", "logic", purpose, choice + " " + change,
            "RP2354B, 48 MHz, serial ports at 6 MHz. " + pins)
    out = API["expand"](b.plan, {a["id"]: a["board"] for a in b.blocks}, k + ".csv")
    pop = out["population"]
    for a in b.blocks:
        a["instances"] = [n["id"] for n in pop["needs"] if n["block"] == a["id"]]
    for c in b.controls:
        c["instance"] = out["front"][c["id"]]
    common_numbers(b)
    study_numbers(b)
    current(b, pop)
    glide = " GLIDE is the exception: the pulse marks the start of the move." if k == "P143-B" else ""
    dwell = " DWELL comes on top." if b.idx == 144 else ""
    states = dict(
        timing=TIMING + dwell + glide, startup=START + " " + start, reset=RESET, simultaneous=together + ON_TIE,
        clipping="Notes stop at −2 V and +6 V. IN reads true to ±10 V. From ±10 V to ±12 V it stays at the end of "
                 "the range, and at most 5.2 mA can flow into the converter.",
        inactive=silent + " With no cable IN reads 0 V, which is C.",
        failure=FAILURE[b.idx] + " Without −12 V or with a failed DAC start OUT is not valid, so mute first.",
        recovery=RECOVERY,
        impedance="Tips, wipers and tip sensing stay on the front. The matched arrays, their sum nodes and both "
                  "converters stay together on the engine board. Only buffered signals and logic cross.",
        depth_with_cable="10 mm to the front board, 12 mm between the boards, 21.3 mm for the bus plug, then 15 mm "
                         "for the ribbon bend. 58.3 mm in sum, not measured.",
        processing="8000 decisions per second in at most 1500 of the 6000 cycles between two scans, by estimate. "
                   "Less than 4 kB of RAM and 32 kB of flash. Two calibration points and the board number are "
                   "kept in flash. No firmware exists.")
    row = dict(version=1, scope="proposal", key=k, family=i["family"], delta=i["delta"], hold=True, tests="NOT RUN",
               patch=patch, controls=b.controls, supplemental=[], behavior=states, analysis=k + ".md",
               diagram=dict(drawing=k + ".md", blocks=b.blocks, edges=b.edges),
               experiment=dict(risk=risk, procedure=procedure, criterion=criterion),
               calculations=b.math, population=pop, sources=out["sources"])
    check_circuit(row, i)
    API["reconcile"](row, b.plan)
    return row, b.plan


def report(row, name):
    k, pop, d, e = row["key"], row["population"], row["diagram"], row["experiment"]
    mind = next(b for b in d["blocks"] if b["id"] == "mind")
    flow = ["```mermaid", "flowchart LR"]
    flow += [f'  {b["id"]}["{b["board"]} · {b["id"]}<br/>{b["purpose"]}"]' for b in d["blocks"]]
    joined = {}
    for x in d["edges"]:
        joined.setdefault((x["source"], x["destination"], x["kind"]), []).append(x["signal"])
    flow += [f'  {a} -->|"{kind}: {" ".join(s)}"| {z}' for (a, z, kind), s in joined.items()] + ["```"]
    gaps = sorted({(l["mpn"], g["field"], g["consequence"], g["resolve"])
                   for l in pop["lines"] for g in l["gaps"] if g["field"] != "assembly"})
    return "\n\n".join([
        f"# {k} · {name}", row["patch"], mind["behavior"],
        f"**Proposal, physical work on hold. Hardware tests NOT RUN.** [Engineering notes](engineering.md#{k[:4].lower()}) "
        f"· [Real quantizers](research.md) · [Grouped parts]({k}-bom.md) · [One row per part]({k}.csv)",
        "## Controls",
        table(["ID", "Print", "Function", "Range", "Rest or direction", "Load", "Use", "States or lamp"],
              [[c[x] for x in ("id", "label", "function", "range", "normal", "load", "priority")]
               + [" / ".join(c["states"]) or c["lamp"] or "—"] for c in row["controls"]]),
        "## Behaviour",
        table(["Case", "What happens"], [(a.replace("_", " ").capitalize(), t) for a, t in row["behavior"].items()]),
        "## Blocks and boards", "\n".join(flow),
        table(["Block", "Board", "Built from", "Parts"],
              [(b["id"], b["board"], b["topology"], len(b["instances"])) for b in d["blocks"]]),
        table(["Connector pair", "Plug", "Socket", "Contacts"],
              [(x["id"], x["first"], x["second"], " / ".join(x["signals"] + ["NC"] * (3 - len(x["signals"]))))
               for x in pop["links"]]),
        "## Numbers",
        table(["Quantity", "Formula", "Result", "Condition"],
              [(c["subject"], c["formula"], f'{c["result"]:g} {c["units"]}', c["assumptions"])
               for c in row["calculations"]]),
        "## Test that would reject it", "**Risk.** " + e["risk"], "**Do.** " + e["procedure"],
        "**Pass.** " + e["criterion"],
        "## Parts",
        f"{pop['fitted']} fitted parts on {len(pop['lines'])} lines, for one instrument with either front. "
        "No assembly route is agreed yet.",
        table(["Package", "Used sections", "Parked sections", "Bypass"],
              [[a["instance"]] + ["<br/>".join(s["slot"] + ": " + s["function"] for s in a[g]) or "—"
                                  for g in ("used", "unused")] + [", ".join(a["bypass"])] for a in pop["channels"]]),
        table(["Part", "Open point", "Effect", "How to close it"], gaps),
        "## Not counted as fitted",
        table(["Kind", "Item", "Quantity"], [(x["category"], x["description"], x["qty"]) for x in pop["extras"]]),
    ]) + "\n"


README = """# Pitch quantizers P141 to P145

Five ways to choose a note. Each version is one instrument, for either of its two fronts. A and B each start from Core.

**Proposals only. Physical work is on hold and hardware tests are NOT RUN.**

{table}

Fitted, IC, Used, Parked and Pairs count parts, packages, IC sections and connector pairs. Open counts part numbers with an open question besides assembly. Route counts parts without an assembly route. +12 and −12 are estimates in mA.

| Read | For |
| --- | --- |
| [Engineering notes](engineering.md) | The common pitch path, both error budgets, the five decisions as pseudocode, calibration, rejected ideas |
| [Research](research.md) | Five real quantizers from their makers' pages, and what differs here |
| [decide.py](decide.py) | The note decisions as a small offline model |
| [studies.py](studies.py) · [hardware.py](hardware.py) | Texts and circuit that everything else is made from |
| [records.json](records.json) · [recipes.json](recipes.json) · [interfaces.json](interfaces.json) · [digests.json](digests.json) | Generated data |

Do not edit the generated files. Change the Python files, then run from the repository root:

```sh
python3 -B -m prototype.C29.build
python3 -B -m prototype.C29.build --check
python3 -B -m prototype.C29.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C29
```
"""


def records():
    names, identities = catalog()
    for k, i in identities.items():
        if i["circuit_group"] == "C29":
            yield (*record(i), names[k[:4]])


def main(check):
    def save(file, text):
        if not check:
            (ROOT / file).write_text(text, encoding="utf-8", newline="")
        elif (ROOT / file).read_bytes() != text.encode():
            raise ValueError(file + " differs from its source, build again")

    rows, plans, faces, digests, summary = [], {}, {}, {}, []
    for row, plan, name in records():
        k = row["key"]
        rows.append(row)
        plans[k], digests[k] = plan, digest(row)
        parts = {c: line for line in row["population"]["lines"] for c in line["controls"]}
        faces[k] = [dict(c, mpn=parts[c["id"]]["mpn"], code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        save(k + ".csv", API["expanded_csv"](row))
        save(k + "-bom.md", API["table"](row))
        save(k + ".md", report(row, name))
        summary.append([f"[{k}]({k}.md)", name] + counts(row))
    for file, data in (("records", rows), ("recipes", plans), ("interfaces", faces), ("digests", digests)):
        save(file + ".json", json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    save("README.md", README.format(table=table(
        ["Version", "Study", "Front", "Fitted", "IC", "Used", "Parked", "Pairs", "Open", "Route", "+12", "−12"], summary)))
    controls = sum(len(r["controls"]) for r in rows)
    assert (len(rows), controls) == (15, 142)
    print(f"C29: {len(rows)} versions, {controls} controls", "checked" if check else "written")


if __name__ == "__main__":
    main(sys.argv[1:] == ["--check"])
