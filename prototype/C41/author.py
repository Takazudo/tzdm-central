"""Build the per-gesture evidence ledger, using the reviewed shared catalog only."""
import argparse
import json
from pathlib import Path

from prototype.shared.contract import catalog, digest
from prototype.shared.circuits import check_circuit
from prototype.C09.build import counts, table
from prototype.C28.build import report
from .hardware import API, assemble, budget
from .front import CV_OUT


# Mono inserts use DAC L for MIX and DAC R for a parallel tap in A.
TAPS = {
    "WET": "Interpolated read",
    "TAP": "Even line before skip gate",
    "LATE": "Late field after splice weight",
    "WALL": "Blocked high band before diffusion",
    "TOP": "Moving upper band before sum",
    "PRE": "Unbiased gain × .25 before clipping",
    "GRIT": "Sagged residual before clean sum",
    "DIFF": "Scaled fold difference before TONE",
    "BAND": "Gated band before diffusion",
}


def record(i, source):
    k = i["key"]
    n = int(k[1:4])
    b = assemble(i, source.PARAMS[n])
    question, patch, path, peer, test, a, z = source.STUDIES[n]
    if b.v != "Core":
        gesture, extension, check = a if b.v=="A" else z
        patch += " " + gesture
        path += " " + extension
        test += " " + check
    patch = question+" "+patch+" Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs."
    words, target = source.RESOURCES[n]
    b.number("History allocation",f"{words} × 2",words*2,"bytes","Signed 16-bit stores including retap guards.")
    b.number("Free SRAM",f"520 × 1024 − 160 × 1024 − {2*words}",360*1024-words*2,"bytes",
             "Reserve hot code, queues, tables, DMA and stacks even during overlap.")
    b.number("Frame scheduling reserve",f"120000000 / 46875 − 480 − {target}",2080-target,"cycles",
             f"Worst active target {target} with both readers or transitions, plus 480 service and scan. Measure contention.")
    b.block("path","engine","mixed","Convert the live signal and scan controls",path,
            "PCM3060 stereo slave, attenuating inputs, AC recovery and independent control dividers")
    blocks = {x["id"]:x for x in b.blocks}
    blocks["send"]["topology"] = "Local unity feedback and 1.5 kΩ per tip"
    direct = [x["id"][1:] for x in b.controls if x["id"][0]=="o" and x["id"][1:] in CV_OUT]
    split = len(b.returns)==2 and b.returns[0]=="OUT"
    insert = "OUT DAC L → driver" if split else "/".join(b.returns)+" DAC → drivers"
    flow = "\n".join([
        " / ".join(b.audio)+" → pad → ADC → dry alignment ────────────────────┐",
        "                       ↳ send → "+i["family"]+" → wet guard → MIX → "+insert,
        "Detector / event → "+(", ".join(b.bits) or "audio state only"),
        "GP40 onward → "+", ".join(b.scan)+" → smoothed commands",
        ("GP10 → two poles → "+"/".join(direct)+" before MIX" if direct else "No separate control output"),
        "Engine → "+path])
    if n==230:
        flow="\n".join(["INbus → ADC L → dry ──────────→ timed insert MIX → OUT DAC R → driver",
                        "              ↳ ×.25 → SEND DAC L → driver",
                        "RETbus → ADC R → capture guard → 4 beats → release ×limit ↗",
                        *flow.splitlines()[2:]])
    if split:
        tap = b.returns[1]
        flow += f"\n{TAPS[tap]} → {tap} DAC R → driver before MIX"
    if b.auxiliary:
        flow += "\nGP12 → 3 poles → AC recovery → "+b.auxiliary[0]+" before MIX"
    blocks["clock"]["behavior"] = flow.replace("\n"," · ")
    data = API["expand"](b.plan,{a["id"]:a["board"] for a in b.blocks},k+".csv")
    pop = data["population"]
    budget(b,pop)
    for block in b.blocks:
        block["instances"] = [e["id"] for e in pop["needs"] if e["block"]==block["id"]]
    for c in b.controls:
        c["instance"] = data["front"][c["id"]]
        if c["role"]=="input":
            assert c["normal"] == data["normals"][c["id"]]
    states = dict(
        timing="8 kHz two-sample qualification and release. Require 1 ms both levels. 1 kHz control scan, 5 ms slew unless overridden.",
        startup="Clear history. Hold reset under clocks 50 ms, wait 100 ms, ramp from zero. Require low before events.",
        reset="Purge pending actions and all addresses, fade output back from zero when stable.",
        simultaneous="Fault then reset, committed contacts, accepted clock, gate then capture. Read before write. Latest queued retap wins.",
        clipping="Bound input and recovery to ±1. Reject persistent limiting. Saturate writes before storage, never wrap.",
        inactive="Without excitation, finish existing tails. Park unused converters and idle audio at zero. Status taps follow their own state.",
        failure="Loss of sync, overflow or invalid index inhibits writes and zeros DAC and control codes.",
        recovery="Reset and requalify on stable rails. Downstream mute required during loss of power.",
        impedance="Sources ≤100 Ω. Loads ≥100 kΩ and ≤1 nF. No passive bypass. Digital dry shares ADC and DAC.",
        depth_with_cable="10 mm front shoulder + 12 mm separation + 21.3 mm rear + 15 mm bend = 58.3 mm allowance. Verify cable sweep.",
        processing="120 MHz RP2354B, 46875 frames/s, stereo 24-bit I²S, 16-frame DMA. Target-voltage SWD only. No firmware.")
    row=dict(version=1,scope="proposal",key=k,family=i["family"],delta=i["delta"],hold=True,tests="NOT RUN",
             patch=patch,controls=b.controls,supplemental=[],behavior=states,analysis=k+".md",
             diagram=dict(drawing=k+".md",blocks=b.blocks,edges=b.edges),
             experiment=dict(risk=source.RISKS[n],procedure=patch,criterion=test),
             calculations=b.math,population=pop,sources=data["sources"])
    check_circuit(row,i)
    API["reconcile"](row,b.plan)
    return row,b.plan,flow,peer


def generate(root, source, names, ids, check):
    def save(name, body):
        data = body.encode("utf-8")
        if check:
            if (root/name).read_bytes()!=data:
                raise ValueError(f"{name} drift")
        else:
            (root/name).write_bytes(data)
    rows,plans,interfaces,digests,summary = [],{},{},{},[]
    evidence = {}
    for k,i in ids.items():
        if i["circuit_group"]!=root.name:
            continue
        row,plans[k],flow,peer = record(i,source)
        rows.append(row)
        digests[k]=digest(row)
        parts={c:l for l in row["population"]["lines"] for c in l["controls"]}
        interfaces[k]=[dict(**c,mpn=parts[c["id"]]["mpn"],code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        for s in row["sources"]:
            evidence.setdefault(s["url"],{})[s["id"]]=[s["date"],s["revision"],s["locator"],s["verdict"]]
        save(k+".csv",API["expanded_csv"](row))
        save(k+"-bom.md",API["table"](row))
        save(k+".md",report(row,names[k[:4]],flow)+"\n## Curation comparison\n\n"+peer+"\n")
        summary.append([f"[{k}]({k}.md)",names[k[:4]]]+counts(row))
    assert len(rows)==15 and sum(len(row["controls"]) for row in rows)==source.COUNT
    for file,data in [("recipes",plans),("records",rows),("interfaces",interfaces),("digests",digests),("sources",evidence)]:
        save(file+".json",json.dumps(data,ensure_ascii=False,indent=1)+"\n")
    group = root.name
    save("README.md",f"""# {group} · {rows[0]['family']}

**Physical hold. Hardware, bench and listening NOT RUN.** Pick one build and one of its two fronts. A and B each start from Core. Front counts include jacks. Open counts MPNs with gaps beyond assembly. Route counts instances pending process evidence. Rails are continuous estimates in mA.

"""+table(["Key","Study","Front","Fitted","IC","Used","Parked","Pairs","Open","Route","+12","−12"],summary)+f"""

[Gestures and curation](traces.md) · [Engineering limits](engineering.md) · [Application receipts](receipts.json) · [Inherited evidence by URL](sources.json) · [Controls](interfaces.json) · [Digests](digests.json) · [Records](records.json) · [Plans](recipes.json)

Run from root. Omit `--check` to regenerate the proposal files.

```sh
python3 -B -m prototype.{group}.build --check
python3 -B -m prototype.{group}.test
python3 prototype/shared/check.py --circuit {group}
```
""")
    print(group, len(rows), "options,", source.COUNT, "controls,",sum(x["population"]["fitted"] for x in rows),"proposed instances")


def main(file,source):
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    generate(Path(file).resolve().parent,source,*catalog(),parser.parse_args().check)
