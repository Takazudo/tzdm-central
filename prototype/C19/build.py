"""Run from repository root with python3 -B -m prototype.C19.build [--check]."""
from collections import Counter
import json
import sys
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from prototype.C09.build import table, counts
from .parts import Instrument, API, ROOT
from .front import surface
from .analog import echo, spring
from .digital import process
from .studies import PATH, CASES


def budget(b,pop):
    qty=Counter()
    for line in pop["lines"]:
        qty[line["mpn"]]+=line["qty"]
    lamps=qty["PTL30-10R0-103B2"]
    knobs=qty["PTV09A-4025F-B104"]
    ref=.63*lamps+.063*knobs+1.3
    b.number("Reference load",f".63 × {lamps} + .063 × {knobs} + 1.3",ref,"mA",
             "Include even signal tracks as a reserve and allow 1.3 for inverter, thresholds, ADC bias and loss subtractors.")
    b.number("Integral lights",f"2.31 × {lamps}",2.31*lamps,"mA","At 5.01 V and 2178 Ω minimum, include time meters at full travel.")
    dual=sum(qty[m]*i for m,i in (("OPA4197IPWR",6),("OPA4191IPWR",1),("LM393BIPWR",1),
            ("SSI2164S-TU",8),("OPA551UA",10),("OPA1652AIDR",5)))
    # Continuous budgets exclude shorts and start-up. Current ceilings are acceptance targets.
    analog={91:62,92:0}.get(b.idx,38)
    core=58 if b.digital else 0
    converted=(5.30*analog+4.75*core)/(.8*11.3)
    b.number("Converted rail input",f"(5.30 × {analog} + 4.75 × {core})/(.80 × 11.3)",converted,"mA",
             "Upper rail ceilings, 80% efficiency assumption. Include control losses in reserve. Check low-load switching and hot protected input.")
    logic=0 if b.digital else 10+1.14*sum(c["recipe"]=="gate" for c in b.plan["calls"])
    load=5+(17 if b.idx==92 else 0)  # 15 mA drive + 2 mA clamp allowance
    plus=dual+2.31*lamps+ref+1.2+converted+logic+load
    minus=dual+load+1
    b.number("Positive rail",f"{dual} + {2.31*lamps:g} + {ref:g} + 1.2 + {converted:.4f} + {logic:g} + {load}",plus,
             "mA","Dual rail packages, lamps, reference load and IQ, both bucks, logic and signal reserve. Check rail minimum and heating.")
    b.number("Negative rail",f"{dual} + {load} + 1",minus,"mA","Dual rail ICs, drive allowance and bias sink.")
    b.number("Hot PTC margin","96 − larger rail",96-max(plus,minus),"mA","50 °C still-air screening assumption. Excludes faults.")
    assert ref<10 and max(plus,minus)<96,(b.ident["key"],plus,minus)


def record(identity):
    key=identity["key"]
    b=Instrument(identity)
    surface(b)
    {91:echo,92:spring}.get(b.idx,process)(b)
    b.pack()
    purpose,action,topology,timing,start,sim,clip,idle=PATH[b.idx]
    patch,change,risk,test,criterion=CASES[key]
    if b.idx==92:
        test+=" With full HIT and FIRE open apply both ±3 V reversals in 50 µs at maximum HPF resistance. Check driver pin 6 and ballast current on 10 Ω and shorted dummies."
        criterion+=" Require |pin 6| ≤3.65 V and |drive| <15 mA including overshoot."
    else:
        test+=" Sweep VA startup and load at rail and temperature extremes, including hot restart."
        criterion+=" Require 20…68 µF effective, settled VA 4.5…5.30 V, no hiccup or growing oscillation and coil ≤2.10 A peak, ≤1.20 A RMS."
    b.block("path","engine","mixed",purpose,action+" "+change,topology)
    out=API["expand"](b.plan,{a["id"]:a["board"] for a in b.blocks},key+".csv")
    pop=out["population"]
    budget(b,pop)
    for a in b.blocks:
        a["instances"]=[n["id"] for n in pop["needs"] if n["block"]==a["id"]]
    for c in b.controls:
        c["instance"]=out["front"][c["id"]]
    high={91:"Keep VCO leads short and test lamp pickup.",92:"Pickup preamp stays at the front. Test OPEN timing lead parasitics."}.get(
        b.idx,"Keep all ADC reservoirs, clocks and codec bias on the engine.")
    states=dict(timing=timing,startup=start,
        reset="Reinitialize volatile state, hold codec reset 50 ms and allow 100 ms after release." if b.digital else
              "Power cycle clears timing. Allow 500 ms to settle with drive down. Wait for residual energy to decay.",
        simultaneous=sim+" "+change,clipping=clip,inactive=idle,failure=risk,
        recovery="Mute downstream, remove fault, discharge, reapply both rails and repeat startup. Reject persistent DC or unexpected retrigger.",
        impedance=high+" Buffered signal returns. See manifest for cable loads.",
        depth_with_cable="10 mm shoulder + 12 mm separation + estimated 21.3 mm board and rear plug allowance. Reserve 53…58 mm including uncertain bend.",
        processing="46.875 kHz stereo, 24-bit I²S on 32-bit slots, 120 MHz system, paired 16-frame DMA. See timing and capacity below." if b.digital else
                   ("Internal clocked echo RAM on each line, no host program." if b.idx==91 else None))
    row=dict(scope="proposal",version=1,key=key,family=identity["family"],hold=True,tests="NOT RUN",
        delta=identity["delta"],patch=patch,controls=b.controls,supplemental=[],
        diagram=dict(drawing=key+".md",blocks=b.blocks,edges=b.edges),behavior=states,
        experiment=dict(risk=risk,procedure=test,criterion=criterion),population=pop,sources=out["sources"],
        analysis=key+".md",calculations=b.math)
    check_circuit(row,identity)
    API["reconcile"](row,b.plan)
    return row,b.plan


def report(row,title):
    # Retain the C09 report format for comparison across families.
    from .studies import path_view
    k=row["key"]
    p=row["population"]
    d=row["diagram"]
    e=row["experiment"]
    flow=["```mermaid","flowchart LR"]
    for a in d["blocks"]:
        flow.append(f'  {a["id"]}["{a["board"]} · {a["id"]} · {a["domain"]}"]')
    for a in d["edges"]:
        flow.append(f'  {a["source"]} -->|"{a["signal"]} · {a["kind"]}"| {a["destination"]}')
    flow.append("```")
    errors=sorted({(l["mpn"],g["field"],g["consequence"],g["resolve"]) for l in p["lines"]
                   for g in l["gaps"] if g["field"]!="assembly"})
    return "\n\n".join([
        "# "+k+" · "+title,row["patch"],
        f"**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#{k[:4].lower()}) · [Grouped population]({k}-bom.md) · [Per-instance CSV]({k}.csv)",
        "## Playing states",d["blocks"][-1]["behavior"],
        table(["Condition","Response"],[(a.replace("_"," ").capitalize(),b) for a,b in row["behavior"].items() if b]),
        "## Signal flow",path_view(k),"\n".join(flow),
        table(["Block","Purpose","Topology","Count"],[(a["id"],a["purpose"],a["topology"],len(a["instances"])) for a in d["blocks"]]),
        table(["Link","Ends","Contact order"],[(a["id"],a["first"]+" ↔ "+a["second"],", ".join(a["signals"]+["NC"]*(3-len(a["signals"])))) for a in p["links"]]),
        "## Surface and normals","Legends retain their source text. All tracks have continuous travel. Switch legends are ordered open then grounded.",
        table(["ID","Legend","Role","Priority","Function","Range","Normal","Load","Lamp or states","Part"],
            [[c[x] for x in ("id","label","role","priority","function","range","normal","load")]+
            [c["lamp"] or " → ".join(c["states"]) or "—",c["instance"]] for c in row["controls"]]),
        "## Transfer and limits",
        table(["Quantity","Expression","Result","Conditions"],[(m["subject"],m["formula"],str(m["result"])+" "+m["units"],m["assumptions"]) for m in row["calculations"]]),
        "## Rejection experiment",e["risk"],e["procedure"],"Proposed pass condition. "+e["criterion"],
        "## Package audit",
        f'{p["fitted"]} proposed fitted instances across {len(p["lines"])} groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.',
        table(["Instance","Used sections","Parked sections","Bypass"],[[a["instance"]]+[" · ".join(s["slot"]+" "+s["function"] for s in a[t]) or "—" for t in ("used","unused")]+[", ".join(a["bypass"])] for a in p["channels"]]),
        "## Open evidence",table(["MPN","Field","Consequence","Next check"],errors),
        "## Outside the fitted total",table(["Category","Item","Qty"],[(a["category"],a["description"],a["qty"]) for a in p["extras"]])
        ])+"\n"


def main(check):
    def save(file,text):
        path=ROOT/file
        if check:
            if path.read_bytes()!=text.encode():
                raise ValueError(file+" drift")
        else:
            path.write_bytes(text.encode())

    rows, plans, manifest, summary = [], {}, {}, []
    names,identities=catalog()
    for key,i in identities.items():
        if i["circuit_group"]!="C19":
            continue
        row,plans[key]=record(i)
        rows.append(row)
        name=names[key[:4]]
        parts={c:l for l in row["population"]["lines"] for c in l["controls"]}
        manifest[key]=[dict(**c,mpn=parts[c["id"]]["mpn"],code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        save(key+".csv",API["expanded_csv"](row))
        save(key+"-bom.md",API["table"](row))
        save(key+".md",report(row,name))
        summary.append([f"[{key}]({key}.md)",name]+counts(row))
    for file,data in [("interfaces",manifest),("records",rows),("recipes",plans)]:
        save(file+".json",json.dumps(data,ensure_ascii=False,indent=1)+"\n")
    save("README.md","""# Delay and ambience · five ways to play a tail

Follow a version to its playing states, signal path, controls, limiting calculations, package table and rejection experiment. Each row describes one instrument. A and B independently change Core. Compact and Play use the same population.

**Physical hold. Hardware tests NOT RUN.** Rail estimates are continuous mA. Open counts distinct MPNs with unresolved questions beyond assembly. Route counts individual parts awaiting process confirmation. Neither number describes stock.

"""+table(["Study","Name","Front","Fitted","IC","Used","Parked","Pairs","Open","Route","+12","−12"],summary)+"""

[Engineering notes and reuse limits](engineering.md) · [Interface manifest](interfaces.json) · [Version records](records.json) · [Recipe plans](recipes.json)

Edit labels and electrical assignments in `front.py`. The first letter of the source ID fixes the role. Every CSV row represents one instance. Count the group quantity only once in the grouped list. All figures describe proposals separate from the module catalog.

Run from the repository root. Omit `--check` on the first command to regenerate this directory's reports and data.

```sh
python3 -B -m prototype.C19.build --check
python3 -B -m prototype.C19.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C19
```
""")
    print(len(rows),"versions,",sum(len(r["controls"]) for r in rows),"controls")


if __name__=="__main__":
    main(sys.argv[1:]==["--check"])
