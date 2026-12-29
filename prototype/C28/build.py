"""Deterministic authoring and read-only reconciliation from repository root."""
import argparse
import json
from pathlib import Path
from prototype.shared.contract import catalog, digest
from prototype.shared.circuits import check_circuit
from prototype.C09.build import counts, table
from .hardware import API, assemble, budget
from .studies import CASES, flow, limits

ROOT = Path(__file__).resolve().parent


def record(i):
    k = i["key"]
    b = assemble(i)
    patch, action, risk, procedure, criterion = CASES[k]
    drum = b.idx < 139
    grid = b.idx == 139
    limits(b)
    b.block("path","engine","mixed","Convert and condition the signal and controls",action,
            ("Playback reconstruction and direct control scan" if drum else
             "Selected analog follower, scanned bank, "+("program conversion" if grid else
             "wet conversion, analog reduction, multiplier and master servo")))
    blocks = {x["id"]:x for x in b.blocks}
    blocks["send"]["topology"] = "Local unity feedback and 1.5 kΩ per tip"
    blocks["clock"]["behavior"] = flow(b).replace("\n"," · ")
    data = API["expand"](b.plan,{a["id"]:a["board"] for a in b.blocks},k+".csv")
    pop = data["population"]
    budget(b,pop)
    for a in b.blocks:
        a["instances"] = [n["id"] for n in pop["needs"] if n["block"]==a["id"]]
    for c in b.controls:
        c["instance"] = data["front"][c["id"]]
        if c["role"]=="input":
            assert c["normal"] == data["normals"][c["id"]]
    priority = "Kill above all while high. " if "iCHOKE" in i["controls"] else ""
    if b.idx < 138:
        priority += "CH beats OH within a 250 µs collection window. Retire the previous head."
    elif b.idx == 138:
        priority += "Latch direction before strike, restart through a bounded two-head overlap."
    else:
        priority = "Commit switches together, latch valid clock target, prioritize wet fade over retap. Keep dry running."
    states = dict(
        timing="1 ms minimum pulse. Sample at 8 kHz, accept two highs and rearm on two lows."+
               (" Trigger captures ACC." if drum else " Free 150 BPM, hold last tempo on dropout."),
        startup="Hold codec reset for 50 ms with clocks, wait 100 ms after release, clear event history, arm on low."+
                (" Keep return down. Analog dry live when settled." if b.idx==140 else " Start with zero codes."),
        reset="Discard readers, envelope and volatile history. Restart from cleared state with current panel settings.",
        simultaneous=priority,clipping="Limit normalized digital values to ±1. Reject repeated clamps or analog overload.",
        inactive=("OUT silent without a strike. "+("RAW runs." if k=="P136-A" else "No autonomous hits.")
                  if drum else "Unpatched external key means zero reduction. With excitation removed, allow field to decay."+
                  (" Patched return can still sound." if k=="P140-B" else "")),
        failure=risk,recovery="Zero DAC on loss of sync, reset and rearm. Isolate loads and mute downstream before rail recovery.",
        impedance="Use ≤100 Ω sources and ≥100 kΩ loads. Front tracks buffered. Engine retains high impedance ADC reservoirs.",
        depth_with_cable="Allow 10 mm front shoulder, 12 mm separation and 21.3 mm rear allowance plus 15 mm bend. Verify 58.3 mm and cable sweep.",
        processing="120 MHz RP2354B, 46875 frames/s, stereo 24-bit I²S, 16-frame DMA. Target-level SWD only. No firmware.")
    row=dict(version=1,scope="proposal",key=k,family=i["family"],delta=i["delta"],hold=True,tests="NOT RUN",
             patch=patch,controls=b.controls,supplemental=[],behavior=states,analysis=k+".md",
             diagram=dict(drawing=k+".md",blocks=b.blocks,edges=b.edges),
             experiment=dict(risk=risk,procedure=procedure,criterion=criterion),
             calculations=b.math,population=pop,sources=data["sources"])
    check_circuit(row,i)
    API["reconcile"](row,b.plan)
    return row,b.plan,flow(b)


def report(row,name,path):
    k = row["key"]
    pop,diagram = row["population"],row["diagram"]
    exp = row["experiment"]
    fields = ["id","label","instance","role","function","range","normal","load"]
    gaps = sorted({(l["mpn"],g["field"],g["consequence"],g["resolve"])
                   for l in pop["lines"] for g in l["gaps"] if g["field"]!="assembly"})
    graph = ["```mermaid","flowchart LR"]
    for block in diagram["blocks"]:
        graph.append(f'  {block["id"]}["{block["board"]} · {block["id"]}"]')
    for e in diagram["edges"]:
        graph.append(f'  {e["source"]} -->|"{e["signal"]} · {e["kind"]}"| {e["destination"]}')
    graph.append("```")
    return "\n\n".join([
        f"# {k} · {name}",row["patch"],diagram["blocks"][-1]["behavior"],
        f"**Proposal only · physical hold · hardware and listening NOT RUN.** [Design and bench limits](engineering.md#{k[:4].lower()}) · [Research](traces.md) · [Grouped BOM]({k}-bom.md) · [Instance CSV]({k}.csv)",
        "## Signal and control paths","```text\n"+path+"\n```","\n".join(graph),
        table(["Block","Purpose","Construction","Count"],[(a["id"],a["purpose"],a["topology"],len(a["instances"])) for a in diagram["blocks"]]),
        table(["Mate","Plug","Socket","Contact sequence"],[(a["id"],a["first"],a["second"]," / ".join(a["signals"]+["NC"]*(3-len(a["signals"])))) for a in pop["links"]]),
        "## Playing surface","Switch order is isolated throw then ground. All faders rise electrically upwards.",
        table(fields+["Lamp or throws"],[[c[f] for f in fields]+[c["lamp"] or " → ".join(c["states"]) or "—"] for c in row["controls"]]),
        table(["State","Response"],[(k.replace("_"," ").capitalize(),v) for k,v in row["behavior"].items()]),
        "## Calculated screens",
        table(["Quantity","Expression","Result","Limits"],[(a["subject"],a["formula"],f'{a["result"]} {a["units"]}',a["assumptions"]) for a in row["calculations"]]),
        "## Proposed rejection test",exp["risk"],exp["procedure"],exp["criterion"],
        "## Physical ledger",
        f'{pop["fitted"]} proposed instances for this version alone. All assembly routes open. See the instance CSV for terminal wiring and evidence.',
        table(["Package","Assigned","Parked","Bypass"],[[a["instance"]]+[" · ".join(s["slot"]+" "+s["function"] for s in a[g]) or "—" for g in ("used","unused")]+[", ".join(a["bypass"])] for a in pop["channels"]]),
        table(["MPN","Open field","Consequence","Resolution"],gaps),
        "## Excluded from fitted quantities",
        table(["Kind","Obligation","Qty"],[(x["category"],x["description"],x["qty"]) for x in pop["extras"]])
    ])+"\n"


def generate(check=False):
    def save(name,body):
        data=body.encode("utf-8")
        if check:
            if (ROOT/name).read_bytes()!=data:
                raise ValueError(f"{name} drift")
        else:
            (ROOT/name).write_bytes(data)

    names,ids = catalog()
    rows,plans,interfaces,digests,summary = [],{},{},{},[]
    for k,i in ids.items():
        if i["circuit_group"]!="C28":
            continue
        row,plans[k],flow_text = record(i)
        rows.append(row)
        digests[k]=digest(row)
        parts={c:l for l in row["population"]["lines"] for c in l["controls"]}
        interfaces[k]=[dict(**c,mpn=parts[c["id"]]["mpn"],code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        save(k+".csv",API["expanded_csv"](row))
        save(k+"-bom.md",API["table"](row))
        save(k+".md",report(row,names[k[:4]],flow_text))
        summary.append([f"[{k}]({k}.md)",names[k[:4]]]+counts(row))
    assert len(rows)==15 and sum(len(row["controls"]) for row in rows)==192
    for file,data in [("recipes",plans),("records",rows),("interfaces",interfaces),("digests",digests)]:
        save(file+".json",json.dumps(data,ensure_ascii=False,indent=1)+"\n")
    save("README.md","""# Metallic voices and clocked rumble

**Physical hold. Hardware and listening tests NOT RUN.** Each link is one proposed instrument for either front. A and B each start from Core. Quantities must never be combined. Rails are conditional continuous mA estimates. Open counts MPNs with gaps beyond assembly. Route counts instances awaiting assembly evidence.

"""+table(["Key","Study","Front","Fitted","IC","Used","Parked","Pairs","Open","Route","+12","−12"],summary)+"""

[Trace notes](traces.md) · [Engineering and bench plan](engineering.md) · [Part access receipts](receipts.json) · [Controls](interfaces.json) · [Circuit digests](digests.json) · [Records](records.json) · [Plans](recipes.json)

D28 should keep every ID and use the printed spelling verbatim. Switch positions are POS.1 then POS.3. Up increases every fader. At 0° connect pin 3 high, 1 low. At 180° swap ends. Pin 2 reads travel, B+ E− and L open. Review each parsed digest before binding. No layout or physical clearance is asserted here.

From the repository root, omit `--check` to regenerate. The checks require no network or original media. With the [panel dependencies](../panel-tools/README.md) installed, add `--panel Identity` to the group test to invoke the actual profile and track checks.

```sh
python3 -B -m prototype.C28.build --check
python3 -B -m prototype.C28.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C28
```
""")
    print("C28 · 15 versions · 192 controls", "verified" if check else "generated")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    generate(parser.parse_args().check)
