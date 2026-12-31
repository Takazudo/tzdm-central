"""Produce per-option ledgers and preserve the C28 expansion and drawing contract."""
from pathlib import Path
import argparse
import json
from hashlib import sha256
from prototype.shared.contract import catalog, digest
from prototype.shared.circuits import check_circuit
from prototype.C09.build import counts, table
from prototype.C28.build import report
from .hardware import API, assemble, budget

VARIANTS = ("Core","A","B")
SIZE = [119,116,125,128,119,125]
LOCK = "f0a258e54f919efeba12146c51d2c242fa5561ff28e19aec2a6ad16b637959f2"
SLICE = "80c7e527af9847b0cfb43ccc5c76bfb5c2188976fefe177b4bf720818358c3a6"


def record(i, case):
    k = i["key"]
    modes,spec,start,body,peers,*options = case
    b = assemble(i,spec,modes)
    gesture,change,criterion,verdict = options[VARIANTS.index(b.v)]
    patch = start+" "+gesture
    path = ["FRONT → numbered contacts → ENGINE → numbered contacts → FRONT"]
    if "iIN" in i["controls"]:
        path.append("IN → 4k7 guard → follower → 20k/10k + 1 nF → 10 µF → VINL → ADC")
    if b.bits:
        path.append("TRIP edges or pull-ups → "+", ".join(f"{n} GP{pin}" for n,pin in b.bits.items()))
    path.extend(["Buffered scans → rail clamps → "+", ".join(f"{n} GP{pin}" for pin,n in enumerate(b.scan,40)),
                 "RP2354B ← ADC GP3 / GP40+ → "+body,change])
    for n,side in zip(b.outputs,"LR"):
        path.append(f"GP4 → VOUT{side}+ → 10 µF → −22k/10k → {n} follower → 1k5 → {n}")
    if "LAP" in b.outputs:
        path.append("GP12 → 100k pull-down → 4k7 / 1 nF → LAP buffer → follower → 1k5 → LAP")
    flow = "\n".join(path)
    b.block("path","engine","mixed","Convert and condition audio and controls",body+" "+change,
            "PCM3060PWR slave with AC coupling and dedicated scan dividers")
    blocks = {x["id"]:x for x in b.blocks}
    blocks["send"]["topology"] = "Independent followers and 1.5 kΩ per tip"
    blocks["clock"]["behavior"] = body+" "+change
    data = API["expand"](b.plan,{a["id"]:a["board"] for a in b.blocks},k+".csv")
    pop = data["population"]
    budget(b,pop)
    for a in b.blocks:
        a["instances"] = [n["id"] for n in pop["needs"] if n["block"]==a["id"]]
    for c in b.controls:
        c["instance"] = data["front"][c["id"]]
    states = dict(
        timing="Sample events at 8 kHz. Two highs accept, two lows rearm. Supply ≥1 ms each at the jack. Shorter intervals can still qualify. Debounce maintained switches for 8 ms.",
        startup="Zero states and DAC words. Hold codec reset 50 ms with clocks and wait 100 ms after release. Arm each edge on low.",
        reset="Drop queued drives, clear memory and delay lines, restart with current settings. No latent strike.",
        simultaneous="Fault and reset win. Sample controls, apply vetoes and releases, then add permitted excitation once. "+change,
        clipping="Limit normalized input and pickup to ±1. Bound internal energy after injection. Mute on nonfinite state.",
        inactive="No motion from zero without excitation. Remove drive for decay. Release retained states or reset for silence.",
        failure=criterion,recovery="Zero DAC on missed DMA or clock loss. Reset, clear, rearm. Mute downstream during supply changes.",
        impedance="Source ≤100 Ω. Loads ≥100 kΩ and ≤1 nF each. Scan after buffering.",
        depth_with_cable="10 mm shoulder + 12 mm stack + 21.3 mm rear + 15 mm bend = 58.3 mm trial. Check enclosure.",
        processing=f"120 MHz RP2354B, 46875 frames/s, stereo 24-bit I²S, 16-frame DMA. Up to {modes} simultaneous branches. No firmware.")
    row=dict(version=1,scope="proposal",key=k,family=i["family"],delta=i["delta"],hold=True,tests="NOT RUN",
             patch=patch,controls=b.controls,supplemental=[],behavior=states,analysis=k+".md",
             diagram=dict(drawing=k+".md",blocks=b.blocks,edges=b.edges),
             experiment=dict(risk="Check the predicted response under changing excitation. "+change+" "+verdict,procedure=patch+" Compare against Core at the same root and level.",criterion=criterion),
             calculations=b.math,population=pop,sources=data["sources"])
    check_circuit(row,i)
    API["reconcile"](row,b.plan)
    return row,b.plan,flow


def write_group(root, studies, check):
    raw = (root.parent/"shared/instruments.jsonl").read_bytes()
    assert len(raw)==57385 and sha256(raw).hexdigest()==LOCK
    assert sha256(raw[38819:44948]).hexdigest()==SLICE
    write_artifacts(root, studies, check, *catalog())


def write_artifacts(root, studies, check, names, ids):
    group = root.name
    h = int(group[1:])

    def save(name,body):
        data=body.encode("utf-8")
        if check:
            if (root/name).read_bytes()!=data:
                raise ValueError(f"{name} drift")
        else:
            (root/name).write_bytes(data)

    rows,plans,interfaces,digests,summary = [],{},{},{},[]
    engineering = [f"# {studies.TITLE} · design screens",studies.SOURCE,
                   (Path(__file__).parent/"platform.md").read_text().strip()]
    for key,case in studies.CASES.items():
        engineering += [f"## P{key}", case[2],case[3],case[4]]
        for v,(touch,result,test,reason) in zip(VARIANTS,case[5:],strict=True):
            engineering += [f"### P{key}-{v}",touch+" "+result,reason+" "+test]
    save("engineering.md","\n\n".join(engineering)+"\n")
    for k,i in ids.items():
        if i["circuit_group"]!=group:
            continue
        case = studies.CASES[int(k[1:4])]
        row,plans[k],flow_text = record(i,case)
        rows.append(row)
        digests[k]=digest(row)
        parts={c:l for l in row["population"]["lines"] for c in l["controls"]}
        interfaces[k]=[dict(**c,mpn=parts[c["id"]]["mpn"],code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        save(k+".csv",API["expanded_csv"](row))
        save(k+"-bom.md",API["table"](row))
        save(k+".md",report(row,names[k[:4]],flow_text)+"\n## Neighbours\n\n"+case[4]+"\n")
        summary.append([f"[{k}]({k}.md)",names[k[:4]]]+counts(row))
    assert len(rows)==15 and sum(len(row["controls"]) for row in rows)==SIZE[h-35]
    receipts = json.loads((root.parent/"C28/receipts.json").read_text())
    receipts = [x for x in receipts if any(t in x["url"] for t in ("raspberrypi","pcm3060","ref50","opa191","PCM3060","OPA4191","39843328"))]
    for x in receipts:
        x["inherited"]="C28"
    receipts.extend(json.loads((Path(__file__).parent/"access.json").read_text()))
    for file,data in [("recipes",plans),("records",rows),("interfaces",interfaces),("digests",digests),("receipts",receipts)]:
        save(file+".json",json.dumps(data,ensure_ascii=False,indent=1)+"\n")
    save("traces.md","# "+studies.TITLE+" · sources\n\n"+studies.SOURCE+"\n\n"+(Path(__file__).parent/"references.md").read_text())
    save("README.md",f"""# {studies.TITLE}

Physical hold. Hardware, bench and listening tests NOT RUN. Each option is independent. Front counts include jacks. Fitted quantities apply to one instrument with either layout. IC sections have explicit assignments. Pairs count inter-board mates. Open counts candidate identities with gaps beyond assembly. Route counts unresolved assembly instances. Rail columns are conditional mA magnitudes.

"""+table(["Key","Study","Front","Fitted","IC","Used","Parked","Pairs","Open","Route","+12","−12"],summary)+f"""

[Source notes](traces.md) · [Design, contrasts and verdicts](engineering.md) · [Receipts](receipts.json) · [Interfaces](interfaces.json) · [Digests](digests.json) · [Proposals](records.json) · [Obligations](recipes.json)

Both layouts use identical upright controls, up first on switches and positive travel toward pin 3 on faders. Run `python3 -B -m prototype.{group}.build --check` and `python3 -B -m prototype.{group}.test` from root. Omit `--check` only to renew the artifacts. Recheck both layouts against every changed digest.
""")
    print(group, len(rows), SIZE[h-35], sum(r["population"]["fitted"] for r in rows), digest(digests))


def main(path, studies):
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    write_group(Path(path).resolve().parent, studies, parser.parse_args().check)
