"""Generate the fifteen quantity-one records and their human-readable projections."""
import json
import sys
from pathlib import Path
from collections import Counter, defaultdict

from prototype.C01.parts import API, Build
from prototype.C01.build import table
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from .surface import panel
from .digital import controller
from .analog import beats, punctuation

ROOT=Path(__file__).resolve().parent
TASKS={
    16:("Count a finite bounce train","Attenuate a buffered sample in two phases","Master and output stores, cutoff comparator, control ADC dividers"),
    17:("Book one of four absolute deadlines","Read recovery and gate length","Five independent filtered and clamped ADC inputs"),
    18:("Admit edge packets outside reset","Sum signed currents and bleed stored charge","OTA pair with dump switches, virtual ground store and threshold detection"),
    19:("Store quiet until the next hit","Measure silence and shape each reply","Mirror-biased OTA ramp, window comparators and reset switches"),
    20:("Exchange playback and recording at BAR","Read the reply window and shape","Filtered ADC dividers with rail clamps")
}


def assemble(identity):
    key=identity["key"]
    s,v=int(key[1:4]),key.split("-")[1]
    cpu=s in (16,17,20)
    schedule,purpose,topology=TASKS[s]
    ids=identity["controls"]
    b=Build()
    b.block("rack","engine","power","Derive protected rails","Feed both boards and threshold network",
            "Shrouded input, two diode/PTC paths, logic regulator and precision reference")
    b.block("hands","front","mixed","Read "+", ".join(c[1:] for c in ids if c[0]!="o"),
            "Translate hand position and patch voltage","Ground normals, buffered tracks, lamp servos and hysteretic edge receivers")
    b.block("path","engine","analog",purpose,"See calculated transfer and limits",topology)
    b.block("time","engine","mixed",schedule,"See playing states",
            "RP2354B, local converters, reference clock and service" if cpu else "Schmitt gates, positive-edge registers and non-retriggerable dual timers")
    b.block("send","front","analog","Drive "+", ".join(c[1:] for c in ids if c[0]=="o"),
            "Keep tip faults behind 1.5 kΩ","Unity gate buffers"+(" and split feedback DC driver" if s in (16,18) else ""))
    for recipe in ("power","logic","threshold","reference"):
        b.call(recipe,"rack",recipe)
    if cpu:b.call("processor","time","cpu")
    b.edge("rack","time","VCC, GND, 5V","power")
    b.edge("rack","path","VCC, VEE, GND, 5V, +REF, CREF","supply and bias")
    io=panel(b,s,v,ids)
    processing=None
    if cpu:processing=controller(b,s,v,io)
    elif s==18:beats(b,v)
    else:punctuation(b,v)
    b.pack()
    out=API["expand"](b.plan,{x["id"]:x["board"] for x in b.blocks},key+".csv")
    for block in b.blocks:
        block["instances"]=[n["id"] for n in out["population"]["needs"] if n["block"]==block["id"]]
    for c in b.controls:
        c["instance"]=out["front"][c["id"]]
    return b,out,processing


def budget(row):
    count=Counter()
    for l in row["population"]["lines"]:count[l["order_code"]]+=l["qty"]
    n=count["C17590043"]
    gates=sum(c["id"].startswith("i") and "100 kΩ" in c["load"] for c in row["controls"])
    pulls=sum(n["terminals"].startswith("5V to ") for n in row["population"]["needs"] if n["kind"]=="passive" and "bypass" not in n["terminals"])
    ref=.626*n+.063*count["C5830005"]+1.3
    lamp=2.31*n
    logic=7+gates*1.13+pulls*.54+2
    analog=count["C2057327"]*6+count["C2673384"]*.05+count["C174050"]*5
    digital=18*count["C39843328"]
    cmp=count["C2869777"]
    def add(name,f,val,notes):
        row["calculations"].append(dict(subject=name,formula=f,result=round(val,3),units="mA",assumptions=notes))
    add("Lamp ceiling",f"{n} × 2.31",lamp,"All faders at full voltage")
    add("Reference output",f"{n} × 0.626 + {count['C5830005']} × 0.063 + 1.3",ref,"Allow all tracks, inverter and auxiliary loads even if a follower supplies a track")
    add("Logic feed",f"7 + {gates} × 1.13 + {pulls} × 0.54 + 2",logic,"Regulator overhead, gate and other pull-ups, divider and switching reserve")
    add("Bipolar devices",f"{count['C2057327']} × 6 + {count['C2673384']} × 0.05 + {count['C174050']} × 5",analog,"Per rail for quad amplifiers, switches and dual OTAs")
    plus=analog+cmp+ref+1.2+lamp+logic+digital+6
    minus=analog+8
    add("Positive rail",f"{analog:g} + {cmp} + {ref:g} + 1.2 + {lamp:g} + {logic:g} + {digital} + 6",plus,"Bipolar devices, comparators, reference load and overhead, lamps, logic, processor input and signal reserve")
    add("Negative rail magnitude",f"{analog:g} + 8",minus,"Bipolar devices plus return reserve")
    assert max(plus,minus)<96 and logic<20 and ref<10,(row["key"],plus,minus,logic)


def create(identity):
    from .study import STUDIES, CASES
    b,out,processing=assemble(identity)
    key=identity["key"]
    s=int(key[1:4])
    patch,action,risk,procedure,criterion,witness=CASES[key]
    timing,startup,reset,tie,clip,idle=STUDIES[s]
    if s==18:
        procedure+=" With LEAK off, LINE at 2.5 V and LEVEL at 2.45 V, apply 0.5 ms RESET. After release and rearm send two 1.225 V A packets 20 ms apart. Repeat RESET during recovery and hold A high through release."
        criterion+=" Require 5…8 ms of discharge after the last falling RESET, LEVEL within 10 mV of zero before rearm, no FIRE on the two steps and no held-high count."
    if s==20:
        procedure+=" In unity reverse mode record only 250.010 ms in a 1 s bar. Force BAR at 750 ms, then repeat at 749.990 ms. Also put input 65 one bin before BAR. Load each tip with 100 kΩ and 10 nF."
        criterion+=" At 750 ms both REPLY and FIRST launched at 749.990 ms stay driven to 750.990 ms and cross 2.2 V. At the same-bin boundary neither launches. FULL lasts at least 1 ms on overflow with the new count clear. Check each loaded return below 0.8 V."
    for block in b.blocks:
        if block["id"]=="path":block["behavior"]=action
        if block["id"]=="time":block["behavior"]=timing
    behavior=dict(timing=timing+" "+action,startup=startup+" Ignore initial outputs for at least 500 ms.",
        reset=reset,simultaneous=tie,clipping=clip,inactive=idle,
        failure=risk+" Disregard output on rail loss, overload or timing violation.",
        recovery="Remove the fault, discharge supplies, restore both rails and verify idle and the first new transition before repatching.",
        impedance="Wipers and input protection stay on front. Sensitive timing nodes and summing junctions stay on engine. Cross buffered controls and logic. Check common return at peak lamp current.",
        depth_with_cable="Two boards. 10 mm front offset and 12 mm stack. Estimate 43.3 mm plugged, about 53 mm including bend. Allow 5 mm more pending cable and engagement checks.",
        processing=processing)
    row=dict(scope="proposal",version=1,key=key,family=identity["family"],hold=True,tests="NOT RUN",
        delta=identity["delta"],patch=patch,controls=b.controls,supplemental=[],
        diagram=dict(drawing=key+".md",blocks=b.blocks,edges=b.edges),behavior=behavior,
        experiment=dict(risk=risk,procedure=procedure,criterion=criterion),population=out["population"],sources=out["sources"],
        analysis=key+".md",calculations=[dict(zip(("subject","formula","result","units","assumptions"),witness))])
    budget(row)
    check_circuit(row,identity)
    API["reconcile"](row,b.plan)
    return row,b.plan


def summary(row):
    p=row["population"]
    ic=p["channels"]
    lines=p["lines"]
    codes=sorted({l["order_code"] for l in lines if any(g["field"]!="assembly" for g in l["gaps"])})
    return [len(row["controls"]),p["fitted"],len(lines),len(p["links"]),len(ic),
            sum(len(c["used"]) for c in ic),sum(len(c["unused"]) for c in ic),
            sum(len(c["bypass"]) for c in ic),", ".join(codes),
            " / ".join(str(c["result"]) for c in row["calculations"][-2:])]


def report(row,title):
    key=row["key"]
    p=row["population"]
    d=row["diagram"]
    e=row["experiment"]
    grouped=defaultdict(list)
    for x in d["edges"]:grouped[x["source"],x["destination"],x["kind"]].append(x["signal"])
    view=["```mermaid","flowchart LR"]+[f'  {b["id"]}["{b["board"]} · {b["domain"]} · {b["id"]}"]' for b in d["blocks"]]
    view.extend(f'  {a} -->|"{", ".join(labels)} · {kind}"| {z}' for (a,z,kind),labels in grouped.items())
    view.append("```")
    parts={i:l for l in p["lines"] for i in l["instances"]}
    pages=[f"# {key} · {title}", row["patch"], "**Physical hold. Hardware tests NOT RUN.** "
           f"[Transfer, timing and evidence](engineering.md#{key[:4].lower()}) · [Grouped parts]({key}-bom.md) · [Single-instance ledger]({key}.csv)",
           "## Playing states",table(["Condition","Behavior"],[(k.replace("_"," ").capitalize(),v.replace("\n"," ")) for k,v in row["behavior"].items() if v]),
           "## Playing surface","Legends preserve the source labels. Toggle captions run from open to grounded sense. Verify lever orientation before printing.",
           table(["Source","Legend","Role","Priority","Action","Span","Normal","Load","Lamp or throws","Part","Instance"],
                [[c["id"],c["label"],c["role"],c["priority"],c["function"],c["range"],c["normal"],c["load"],c["lamp"] or " / ".join(c["states"]) or "—",parts[c["instance"]]["mpn"],c["instance"]] for c in row["controls"]]),
           "## Signal flow","\n".join(view),
           table(["Block","Responsibility","Implementation","Parts"],[[b["id"],b["purpose"],b["topology"],len(b["instances"])] for b in d["blocks"]]),
           table(["Pair","Ends","Contacts"],[[l["id"],l["first"]+" ↔ "+l["second"],", ".join(l["signals"]+["NC"]*(3-len(l["signals"])))] for l in p["links"]]),
           "## Calculated limits",
           table(["Quantity","Calculation","Prediction","Assumptions"],[[c["subject"],c["formula"],str(c["result"])+" "+c["units"],c["assumptions"]] for c in row["calculations"]]),
           "## Rejection experiment",e["risk"],e["procedure"],"Pass condition. "+e["criterion"],
           "## Channel allocation",f'{p["fitted"]} proposed fitted parts. Assembly route unresolved on all {len(p["lines"])} groups. Further sourcing or qualification gaps on {summary(row)[8]}. See ledger for specific limits and resolution.',
           table(["Package","MPN","Allocated pin groups","Parked pin groups","Bypass"],
                [[x["instance"],parts[x["instance"]]["mpn"]]+[" · ".join(q["slot"]+" "+q["function"] for q in x[k]) or "—" for k in ("used","unused")]+[", ".join(x["bypass"])] for x in p["channels"]]),
           "## Separate finishing obligations",
           table(["Category","Item","Quantity","Controls"],[[x["category"],x["description"],x["qty"],", ".join(x["controls"]) or "—"] for x in p["extras"]])]
    return "\n\n".join(pages)+"\n"


def main(check):
    def save(name,text):
        path=ROOT/name
        if check:
            if path.read_bytes()!=text.encode():raise ValueError("stale "+name)
        else:path.write_bytes(text.encode())
    names,ids=catalog()
    rows,plans,manifest,index=[],{},{},[]
    for key,identity in ids.items():
        if identity["circuit_group"]!="C04":continue
        row,plan=create(identity)
        plans[key]=plan
        rows.append(row)
        title=names[key[:4]]
        parts={c:l for l in row["population"]["lines"] for c in l["controls"]}
        manifest[key]=[dict(**c,mpn=parts[c["id"]]["mpn"],order_code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        save(key+".md",report(row,title))
        save(key+"-bom.md",API["table"](row))
        save(key+".csv",API["expanded_csv"](row))
        index.append([f"[{key}]({key}.md)",title]+summary(row))
    for f,obj in [("records",rows),("recipes",plans),("interfaces",manifest)]:
        save(f+".json",json.dumps(obj,ensure_ascii=False,indent=1)+"\n")
    save("README.md","""# Rhythmic responses · architecture and parts

Play a strike, hold back a drum, or answer a bar. Each link opens the playing states, signal path, panel assignments, package allocation, parts table and a proposed test for that instrument.

**Physical hold. Hardware tests NOT RUN.** One complete option per row, shared by Compact and Play. A and B separately modify Core. Every group has an unresolved assembly route. Additional gaps include primary evidence, pin qualification and operating limits. Rail magnitudes are calculated operating allowances in mA before fault and startup checks.

"""+table(["Version","Instrument","Front","Fitted","Groups","Pairs","ICs","Used","Parked","Bypasses","Further gaps by code","+ / −"],index)+"""

[Engineering decisions and evidence](engineering.md) · [Editable control definitions](surface.py) · [Panel manifest](interfaces.json) · [Circuit records](records.json) · [Recipe plans](recipes.json)

Keep the source key when editing a legend. The manifest joins each function to its front instance, part and supplier code. Swapping a toggle caption also requires checking contact polarity. The two panels use identical populated roles. There are no additional discrete lamps, rods, socketed items, DNP parts or alternates.

Run from the repository root. Omit `--check` to rebuild this directory. The generator imports the reviewed package and finish helpers from the first circuit group and calls the shared expansion and reconciliation API.

```sh
python3 -B -m prototype.C04.build --check
python3 -B -m prototype.C04.test
python3 -B -m prototype.C04.boundaries
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C04
```
""")
    print(len(rows),"versions",sum(len(r["controls"]) for r in rows),"controls",sum(r["population"]["fitted"] for r in rows),"individual obligations across alternatives")


if __name__=="__main__":
    main("--check" in sys.argv)
