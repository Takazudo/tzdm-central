"""Write or check every generated file of this group. Run from the repository root."""
import argparse
import json
from pathlib import Path

from prototype.C09.build import counts, table
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog, digest
from .hardware import API, assemble, budget, input_delay
from .studies import CASES, TITLE, numbers, states

ROOT = Path(__file__).resolve().parent
CONTROLS = 126


def record(identity):
    key = identity["key"]
    b = assemble(identity)
    patch, added, risk, procedure, criterion, rejected = CASES[key]
    numbers(b)
    input_delay(b)
    next(x for x in b.blocks if x["id"] == "clock")["behavior"] = added
    data = API["expand"](b.plan, {x["id"]: x["board"] for x in b.blocks}, key + ".csv")
    pop = data["population"]
    budget(b, pop)
    for x in b.blocks:
        x["instances"] = [n["id"] for n in pop["needs"] if n["block"] == x["id"]]
    for c in b.controls:
        c["instance"] = data["front"][c["id"]]
        assert c["role"] != "input" or c["normal"] == data["normals"][c["id"]].replace("GND", "0 V")
    row = dict(version=1, scope="proposal", key=key, family=identity["family"], delta=identity["delta"], hold=True,
               tests="NOT RUN", patch=patch, controls=b.controls, supplemental=[], behavior=states(b), analysis=key + ".md",
               diagram=dict(drawing=key + ".md", blocks=b.blocks, edges=b.edges),
               experiment=dict(risk=risk, procedure=procedure, criterion=criterion), calculations=b.math,
               population=pop, sources=data["sources"])
    check_circuit(row, identity)
    API["reconcile"](row, b.plan)
    return row, b, rejected


def report(row, b, rejected):
    key, pop, diagram = row["key"], row["population"], row["diagram"]
    name, rule = TITLE[b.idx]
    graph = ["```mermaid", "flowchart LR"]
    for x in diagram["blocks"]:
        graph.append(f'  {x["id"]}["{x["board"]}: {x["id"]}<br/>{x["topology"]}"]')
    wires = {}
    for e in diagram["edges"]:
        wires.setdefault((e["source"], e["destination"]), []).append(e["signal"])
    for (a, z), signals in wires.items():
        graph.append(f'  {a} -->|"{", ".join(signals)}"| {z}')
    graph.append("```")
    gaps = sorted({(line["mpn"], g["field"], g["consequence"], g["resolve"])
                   for line in pop["lines"] for g in line["gaps"] if g["field"] != "assembly"})
    exp = row["experiment"]
    return "\n\n".join([
        f"# {key} · {name}",
        "**On paper only. No board, firmware, hardware test or listening test exists.**",
        rule, b.blocks[1]["behavior"],
        "## Try this patch", row["patch"],
        "## Controls", table(["Control", "Does", "Range", "Unpatched or at rest", "Load", "Priority"],
            [(c["id"], c["function"] + (". Positions up and down: " + ", ".join(c["states"]) if c["states"] else ""),
              c["range"], c["normal"], c["load"], c["priority"]) for c in row["controls"]]),
        "## How it behaves", table(["Situation", "Answer"],
            [(k.replace("_", " ").capitalize(), v) for k, v in row["behavior"].items()]),
        f"The rule as pseudocode is in [engineering.md](engineering.md#{key[:4].lower()}).",
        "## Blocks and boards", "\n".join(graph),
        table(["Block", "Board", "Job", "Parts", "Placed"],
              [(x["id"], x["board"], x["purpose"], x["topology"], len(x["instances"])) for x in diagram["blocks"]]),
        "Processor pins: " + ", ".join(b.pins) + ".",
        table(["Connector pair", "Plug", "Socket", "Contacts"], [(x["id"], x["first"], x["second"],
            ", ".join(x["signals"] + ["open"] * (3 - len(x["signals"])))) for x in pop["links"]]),
        "## Numbers", table(["Quantity", "Formula", "Result", "Conditions"],
            [(x["subject"], x["formula"], f'{x["result"]:g} {x["units"]}', x["assumptions"]) for x in row["calculations"]]),
        "## Rejected", rejected,
        "## Test that could prove it wrong", "**Risk.** " + exp["risk"], "**Do.** " + exp["procedure"],
        "**Pass.** " + exp["criterion"], "Status: NOT RUN.",
        "## Parts", f'{pop["fitted"]} parts for this version alone: [every part]({key}.csv), [grouped list]({key}-bom.md).',
        table(["Package", "Used sections", "Parked sections"], [[a["instance"]] +
            [" · ".join(s["slot"] + " " + s["function"] for s in a[g]) or "none" for g in ("used", "unused")]
            for a in pop["channels"]]),
        "Assembly is open for every part. Other open points:",
        table(["Part", "Open point", "Consequence", "How to close it"], gaps)]) + "\n"


def readme(rows, summary):
    return f"""# Timing quantizers, P161 to P165

**On paper only. No board, firmware, hardware test or listening test exists.** Five rules that move time instead of pitch. Core, A and B are separate instruments. A and B each start from Core, so their parts must never be added together.

{table(["Version", "Study", "Front", "Parts", "ICs", "Used", "Parked", "Pairs", "Part types with open points", "Unassigned assembly", "+12 V mA", "−12 V mA"], summary)}

How they differ in the hand:

* **Grid Pull** moves a whole gate and keeps its length. It works on notes.
* **Swung Catch** throws the hit away and fires a new trigger on a swung line. It works on drums.
* **Tight Loop** remembers the hits, so it is the only one that can also play earlier.
* **Ratio Lock** takes no hits. It pulls a free beat into a ratio of the clock.
* **Length Ruler** never touches the start. It rules the end.

[Rules, pseudocode and shared circuit](engineering.md) · [Comparison with real modules](research.md) · [Reference model](rules.py) · [Controls](interfaces.json) · [Circuit digests](digests.json) · [Records](records.json) · [Part plans](recipes.json)

Run from the repository root. Without `--check` the first command writes the files again.

```sh
python3 -B -m prototype.C33.build --check
python3 -B -m prototype.C33.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C33
```
"""


def generate(check=False):
    def save(name, text):
        if not check:
            (ROOT / name).write_text(text, encoding="utf-8")
        elif (ROOT / name).read_text(encoding="utf-8") != text:
            raise ValueError(f"{name} is not what the sources produce")

    names, identities = catalog()
    rows, plans, interfaces, digests, summary = [], {}, {}, {}, []
    for key, identity in identities.items():
        if identity["circuit_group"] != "C33":
            continue
        row, b, rejected = record(identity)
        assert names[key[:4]] == TITLE[b.idx][0]
        rows.append(row)
        plans[key], digests[key] = b.plan, digest(row)
        parts = {c: line for line in row["population"]["lines"] for c in line["controls"]}
        interfaces[key] = [dict(**c, mpn=parts[c["id"]]["mpn"], code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        save(key + ".csv", API["expanded_csv"](row))
        save(key + "-bom.md", API["table"](row))
        save(key + ".md", report(row, b, rejected))
        summary.append([f"[{key}]({key}.md)", names[key[:4]]] + counts(row))
    assert len(rows) == 15 and sum(len(r["controls"]) for r in rows) == CONTROLS
    for name, data in (("recipes", plans), ("records", rows), ("interfaces", interfaces), ("digests", digests)):
        save(name + ".json", json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    save("README.md", readme(rows, summary))
    print(f"C33: 15 versions, {CONTROLS} controls,", "verified" if check else "written")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    generate(parser.parse_args().check)
