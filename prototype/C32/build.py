"""Write or check every generated file of C32, from the repository root."""
import argparse
import json
from pathlib import Path

from prototype.C09.build import counts, table
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog, digest

from .hardware import API, assemble, budget
from .studies import CASES, EXTRA, FAILURE, STATES, TIME, flow

ROOT = Path(__file__).resolve().parent


def behave(key):
    study = key[:4]
    states = {k: v+EXTRA.get(key, {}).get(k, "") for k, v in STATES[study].items()}
    what, cycles, memory = TIME[study]
    return dict(
        states, failure=FAILURE,
        impedance="Drive inputs from ≤1 kΩ. Load OUT with ≥100 kΩ and ≤10 nF. A shorted output carries at most 8 mA and may stay shorted.",
        depth_with_cable="Front parts 10 mm, stack gap 12 mm, rear parts 21.3 mm, ribbon bend 15 mm. 58.3 mm with cable, to be measured.",
        processing=f"48 MHz, one 4 kHz tick of 12000 cycles. Longest tick {what}, estimated {cycles} cycles. "
                   f"State {memory} bytes, tables 28 bytes. Estimates, no firmware exists.")


def record(identity):
    key = identity["key"]
    b = assemble(identity)
    patch, action, risk, procedure, criterion = CASES[key]
    blocks = {x["id"]: x for x in b.blocks}
    blocks["brain"]["behavior"] = action
    data = API["expand"](b.plan, {x["id"]: x["board"] for x in b.blocks}, key+".csv")
    pop = data["population"]
    budget(b, pop)
    for block in b.blocks:
        block["instances"] = [n["id"] for n in pop["needs"] if n["block"] == block["id"]]
    for c in b.controls:
        c["instance"] = data["front"][c["id"]]
        if c["role"] == "input":
            assert c["normal"] == data["normals"][c["id"]], (key, c["id"])
    row = dict(version=1, scope="proposal", key=key, family=identity["family"], delta=identity["delta"], hold=True,
               tests="NOT RUN", patch=patch, controls=b.controls, supplemental=[], behavior=behave(key),
               analysis=key+".md", diagram=dict(drawing=key+".md", blocks=b.blocks, edges=b.edges),
               experiment=dict(risk=risk, procedure=procedure, criterion=criterion),
               calculations=b.math, population=pop, sources=data["sources"])
    check_circuit(row, identity)
    API["reconcile"](row, b.plan)
    return row, b


def report(row, b, name):
    key, pop, blocks = row["key"], row["population"], row["diagram"]["blocks"]
    test = row["experiment"]
    graph = ["```mermaid", "flowchart LR"]
    graph += [f'  {x["id"]}["{x["board"]} · {x["id"]}"]' for x in blocks]
    bundles = {}
    for e in row["diagram"]["edges"]:
        bundles.setdefault((e["source"], e["destination"], e["kind"]), []).append(e["signal"])
    graph += [f'  {s} -->|"{kind}: {" ".join(names)}"| {d}' for (s, d, kind), names in bundles.items()]
    graph.append("```")
    gaps = sorted({(x["mpn"], g["field"], g["consequence"], g["resolve"])
                   for x in pop["lines"] for g in x["gaps"] if g["field"] != "assembly"})
    fields = ["id", "label", "function", "range", "normal", "load", "priority"]
    return "\n\n".join([
        f"# {key} · {name}", row["patch"],
        f"**Proposal on physical hold. Hardware and listening tests NOT RUN.** [Shared circuit and error budget](engineering.md) · "
        f"[Comparison with real quantizers](research.md) · [Grouped BOM]({key}-bom.md) · [Instance CSV]({key}.csv)",
        "## From gesture to note", next(x["behavior"] for x in blocks if x["id"] == "brain"),
        "```text\n"+flow(key)+"\n```", "## Controls",
        table(fields+["States or lamp"], [[c[f] for f in fields]+[" / ".join(c["states"]) or c["lamp"] or "—"]
                                          for c in row["controls"]]),
        "## Behaviour", table(["Case", "What happens"], [(k.replace("_", " ").capitalize(), v) for k, v in row["behavior"].items()]),
        "## Boards", "\n".join(graph),
        table(["Block", "Board", "Purpose", "Construction", "Parts"],
              [(x["id"], x["board"], x["purpose"], x["topology"], len(x["instances"])) for x in blocks]),
        table(["Connector", "Plug", "Socket", "Pins 1 / 2 / 3"],
              [(x["id"], x["first"], x["second"], " / ".join(x["signals"]+["NC"]*(3-len(x["signals"])))) for x in pop["links"]]),
        "Processor pins: "+", ".join(f"{pad} {net}" for pad, net in b.pins.items())+", GP9 SYNC, GP10 DCLK, GP11 TX.",
        "## Calculations",
        table(["Quantity", "Expression", "Result", "Conditions"],
              [(m["subject"], m["formula"], f'{m["result"]:.5g} {m["units"]}', m["assumptions"]) for m in row["calculations"]]),
        "## A test that could reject this", "**Risk.** "+test["risk"], "**Do.** "+test["procedure"], "**Pass.** "+test["criterion"],
        f"## Parts: {pop['fitted']} fitted, assembly route open for all",
        table(["Package", "Used sections", "Parked", "Bypass"],
              [[a["instance"]]+[" · ".join(s["slot"]+" "+s["function"] for s in a[g]) or "—" for g in ("used", "unused")]
               +[", ".join(a["bypass"])] for a in pop["channels"]]),
        table(["MPN", "Open", "Consequence", "How to close"], gaps),
        table(["Not in the fitted count", "Item", "Qty"], [(x["category"], x["description"], x["qty"]) for x in pop["extras"]]),
    ])+"\n"


def generate(check=False):
    def save(name, body):
        data = body.encode()
        if not check:
            (ROOT/name).write_bytes(data)
        elif (ROOT/name).read_bytes() != data:
            raise ValueError(name+" drift")

    names, ids = catalog()
    rows, plans, interfaces, digests, summary = [], {}, {}, {}, []
    for key, identity in ids.items():
        if identity["circuit_group"] != "C32":
            continue
        row, b = record(identity)
        rows.append(row)
        plans[key], digests[key] = b.plan, digest(row)
        parts = {c: line for line in row["population"]["lines"] for c in line["controls"]}
        interfaces[key] = [dict(**c, mpn=parts[c["id"]]["mpn"], code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        save(key+".csv", API["expanded_csv"](row))
        save(key+"-bom.md", API["table"](row))
        save(key+".md", report(row, b, names[key[:4]]))
        cents = next(m["result"] for m in row["calculations"] if m["subject"] == "Pitch error in cents")
        summary.append([f"[{key}]({key}.md)", names[key[:4]], f"{cents:.2f}"]+counts(row))
    assert len(rows) == 15 and sum(len(r["controls"]) for r in rows) == 147
    for file, data in dict(recipes=plans, records=rows, interfaces=interfaces, digests=digests).items():
        save(file+".json", json.dumps(data, ensure_ascii=False, indent=1)+"\n")
    save("README.md", """# Melody quantizers

**Five studies on physical hold. Hardware and listening tests NOT RUN.**

- **Slope Runner:** a slow voltage draws a run, every scale note is played in turn.
- **Degree Walk:** a clocked random step through the scale, on a leash to the root.
- **Phrase Stamp:** up to eight notes kept as degrees, so key and lift change afterwards.
- **Ornament:** mordents and trills around one note.
- **Stair Echo:** repeats that climb or fall through the scale.

A and B are separate instruments, each built from Core. Never add their part counts together.

"""+table(["Key", "Study", "Pitch sum, cents", "Front", "Fitted", "IC", "Used", "Parked", "Pairs", "Open", "Route", "+12 mA", "−12 mA"], summary)+"""

Pitch sum: worst case within ±10 °C of a two-point calibration, before ageing. Open counts part numbers with gaps beyond assembly. Route counts parts that wait for an assembly route. Currents are calculated.

[Shared circuit, error budget and pseudocode](engineering.md) · [Real quantizers compared](research.md) · [Controls](interfaces.json) · [Circuit digests](digests.json) · [Records](records.json) · [Recipes](recipes.json)

## Checks need no network

Leave out `--check` to write the files again.

```sh
python3 -B -m prototype.C32.build --check
python3 -B -m prototype.C32.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C32
```
""")
    print("C32 · 15 versions · 147 controls", "verified" if check else "generated")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    generate(parser.parse_args().check)
