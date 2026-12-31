"""Reconcile all fifteen proposals. Read-only comparison with --check."""
import argparse
import json
from pathlib import Path
from prototype.shared.contract import catalog, digest
from prototype.shared.circuits import check_circuit
from prototype.C09.build import counts, table
from prototype.C28.build import report
from .hardware import assemble, budget, API, FS
from .studies import STUDIES
from .variant_checks import check_option

ROOT = Path(__file__).resolve().parent


def record(i, studies=STUDIES):
    k = i["key"]
    spec = studies[int(k[1:4])]
    b = assemble(i, spec)
    task, decision, risk, procedure, criterion = spec.cases[b.v]
    controls = i["controls"]
    def names(ports, prefix):
        return ", ".join(p for p in ports if prefix+p in controls) or "parked"
    ai = names(spec.audio_in, "i")
    ao = names(spec.audio_out, "o")
    analog = [p[1:] for p in controls if p[0] in "ks" or
              p[0]=="i" and p[1:] not in spec.audio_in+spec.events]
    dc = [p[1:] for p in controls if p[0]=="o" and p[1:] not in spec.audio_out+spec.gates]
    route = (f"AC {ai} → 20k/10k and RF shunt → 10µ coupling → VIN → GP3\n"
             f"DC {', '.join(analog)} → buffered 1:2 dividers → GP40 upward\n"
             f"Events and contacts {', '.join(b.bits) or 'none'} → GP6 upward → state latch\n"
             f"GP4 → VOUT+ → 10µ → −22k/10k → {ao}\n"
             f"PWM → two buffered 47µs poles → ×2 → {', '.join(dc) or 'unused'}\n"
             f"GPIO → ×2 → {names(spec.gates,'o')}\n"
             "Active outputs → individual unity drivers → 1.5k → tips")
    # Keep each narrative specific to the registered variant.
    active = [c["id"]+" "+c["function"] for c in b.controls]
    b.block("path","engine","mixed","Condition controls and convert active signals",
            decision, "PCM3060PWR plus direct ADC and dedicated output stages")
    blocks = {x["id"]:x for x in b.blocks}
    blocks["send"]["topology"] = "Local unity feedback and 1.5 kΩ per tip"
    blocks["clock"]["behavior"] = " · ".join(active)
    control_only = not (spec.audio_in or spec.audio_out)
    if control_only:
        route = "\n".join(line for line in route.splitlines() if not line.startswith(("AC ", "GP4 ")))
        blocks["path"]["topology"]="Dedicated DC dividers, protected ADC pins and separate buffered sends"
        blocks["clock"]["purpose"]="Timestamp and commit control events"
    data = API["expand"](b.plan,{a["id"]:a["board"] for a in b.blocks},k+".csv")
    pop = data["population"]
    window, hop, batch, sample, cap, live = spec.work
    blocks_per_hop = hop//16
    portion = (batch+blocks_per_hop-1)//blocks_per_hop
    cycles = 12000+4*(16*sample+portion)
    assert hop%16==0 and cycles<40960 and spec.memory[0]<=160 and spec.memory[1]<=192
    b.number("Scheduling screen",f"12000 + 4 × (16 × {sample} + {portion})",cycles,
             "cycles/block",f"Against 40960 gross. {cap}. {live}. Slice at most {portion} per block. No timing measurement.")
    b.number("Recognition and commit bound",f"1000 × ({window} + 2 × {hop})/46875",
             1000*(window+2*hop)/FS,"ms","One full window after alignment plus worker hop. Add converter traversal and multi-frame persistence.")
    b.number("Signal state",f"{spec.memory[0]} + {spec.memory[1]}",sum(spec.memory),"KiB",
             "First and second stripe reservations respectively. See memory ledger for platform overhead.")
    budget(b,pop)
    for a in b.blocks:
        a["instances"] = [n["id"] for n in pop["needs"] if n["block"]==a["id"]]
    for c in b.controls:
        c["instance"] = data["front"][c["id"]]
    states = dict(
        timing=f"Window {window}, hop {hop} frames. Event samples 8 kHz, two agreeing samples and ≥1 ms high and low. Panel 1 kHz.",
        startup="Zero outputs. Hold codec reset for 50 ms with clocks. Wait 100 ms after release. Arm after qualified low.",
        reset="Clear all volatile data, counters and phases. Reset seeds to one. Repeat reset is idempotent.",
        simultaneous="Reset first. "+spec.priority[b.v],
        clipping="Limit AC words to ±1, DC commands to 0…5 V. Inhibit on nonfinite data or repeated full-scale blocks.",
        inactive=spec.idle[b.v], failure=risk, recovery="Mute on missed DMA or lock loss, discard queued work, reset and require fresh edges.",
        impedance="≤100 Ω sources and ≥100 kΩ loads. Buffered controls. Calibrate at the intended load.",
        depth_with_cable="10 mm shoulder + 12 mm stack + 21.3 mm rear + 15 mm ribbon bend. Verify 58.3 mm and strain relief.",
        processing="RP2354B 120 MHz, 46,875 frames/s, stereo 24-bit I²S, 16-frame DMA, binary32 math and uint32 phases. SWD at target level. No firmware.")
    if control_only:
        states.update(startup="Zero GPIO and duty. Wait 150 ms for power and completed scans. Arm on qualified low.",
            processing="RP2354B 120 MHz. Timer ticks at 46,875 Hz, 16-tick service, 1 kHz ADC and 8 kHz events. Binary32, uint32 phases. No codec or firmware.",
            clipping="Clamp commands to 0…5 V, inhibit on invalid scans, nonfinite state or queue overflow.",
            recovery="Clear queued commands and outputs on missed service. Restart after qualified low and valid scans.")
    row=dict(version=1,scope="proposal",key=k,family=i["family"],delta=i["delta"],hold=True,tests="NOT RUN",
             patch=spec.question+" "+spec.patch+" "+task,controls=b.controls,supplemental=[],behavior=states,analysis=k+".md",
             diagram=dict(drawing=k+".md",blocks=b.blocks,edges=b.edges),
             experiment=dict(risk=risk,procedure=procedure,criterion=criterion),
             calculations=b.math,population=pop,sources=data["sources"])
    check_circuit(row,i)
    API["reconcile"](row,b.plan)
    return row,b.plan,route


def generate(check=False, root=ROOT, studies=STUDIES, expected=116):
    def save(name,body):
        data=body.encode("utf-8")
        if check:
            if (root/name).read_bytes()!=data:
                raise ValueError(f"{name} drift")
        else:
            (root/name).write_bytes(data)

    names,ids = catalog()
    rows,plans,interfaces,digests,summary = [],{},{},{},[]
    for k,i in ids.items():
        if i["circuit_group"]!=root.name:
            continue
        row,plans[k],flow_text = record(i,studies)
        check_option(row,ids)
        rows.append(row)
        digests[k]=digest(row)
        parts={c:l for l in row["population"]["lines"] for c in l["controls"]}
        interfaces[k]=[dict(**c,mpn=parts[c["id"]]["mpn"],code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        save(k+".csv",API["expanded_csv"](row))
        save(k+"-bom.md",API["table"](row))
        save(k+".md",report(row,names[k[:4]],flow_text))
        summary.append([f"[{k}]({k}.md)",names[k[:4]]]+counts(row))
    assert len(rows)==15 and sum(len(row["controls"]) for row in rows)==expected
    for file,data in [("recipes",plans),("records",rows),("interfaces",interfaces),("digests",digests)]:
        save(file+".json",json.dumps(data,ensure_ascii=False,indent=1)+"\n")
    group=root.name
    save("README.md","# "+rows[0]["family"].replace("-"," ").title()+"""

**Proposals only. Physical hold. Hardware, bench and listening NOT RUN.** Read one row per instrument. Both variations start from Core. Open counts identities with gaps beyond assembly. Route counts instances missing process approval. Rails are estimates in mA.

"""+table(["Key","Study","Front","Fitted","IC","Used","Parked","Pairs","Open","Route","+12","−12"],summary)+f"""

[Application receipts](receipts.json) · [Actions and sources](traces.md) · [Calculations](engineering.md) · [Contracts](interfaces.json) · [Digest map](digests.json) · [Records](records.json) · [Recipes](recipes.json) · [Numerical checks](test.py)

Run from root with the pinned interpreter. Use build without the flag only to regenerate.

```sh
python3 -B -m prototype.{group}.build --check
python3 -B -m prototype.{group}.test
python3 prototype/shared/check.py --circuit {group}
```
""")
    sections=[]
    for n,spec in studies.items():
        window,hop,batch,sample,op,live=spec.work
        sections.extend([f"## P{n}",spec.question,spec.algorithm,spec.peer,
            f"Window {window} and hop {hop} frames. At 46,875 frames/s the update rate is {FS/hop:.3f} Hz. "
            f"The worst hop allows {batch} operations ({op}). Add {sample} operations per frame ({live}). "
            f"Reserve {spec.memory[0]} KiB in stripe A and {spec.memory[1]} KiB in stripe B. "
            f"See the option tables for scheduling margin and single-update latency.",
            table(["Choice","Patch change","Curation","Required result"],[[key,case[0],case[1],case[4]] for key,case in spec.cases.items()])])
    save("engineering.md",(root/"platform.md").read_text()+"\n"+"\n\n".join(sections)+"\n")
    print(root.name,"15 real versions", "verified" if check else "generated")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    generate(parser.parse_args().check)
