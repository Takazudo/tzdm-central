"""Regenerate or check the fifteen C11 proposals."""
from collections import Counter
import json
import sys
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from .parts import Contour, API, ROOT, check_passives
from .front import surface
from .engines import transfer, accent, age, breath, dwell
from .studies import FAMILY, CASES

ENGINES={51:transfer,52:accent,53:age,54:breath,55:dwell}


def budget(b,pop):
    count=Counter()
    for line in pop["lines"]:
        count[line["mpn"]]+=line["qty"]
    n=count["PTL30-10R0-103B2"]
    gates=sum(c["recipe"]=="gate" for c in b.plan["calls"])
    toggles=sum(c["id"].startswith("t") for c in b.controls)
    collectors=len(b.jobs["path","cmp"])
    ref=.625*n+.063*count["PTV09A-4025F-B104"]+1.25*count["PTV09A-4225F-B103"]+1.6
    light=n*2.31
    logic=7+3+1.13*gates+.54*(collectors+toggles)
    extra=0
    if b.idx==55 or (b.idx==54 and b.v=="B"):
        # Additional package allowance beyond the original controller screen.
        original={(54,"B"):29,(55,"Core"):17,(55,"A"):21,(55,"B"):17}
        packages=count["SN74HC132PWR"]+count["SN74HC74PWR"]
        extra=.1*max(0,packages-original[b.idx,b.v])
        logic+=extra
        b.number("Controller packages","HC132 plus HC74",packages,"IC",
                 f"{len(b.jobs['time','ff'])} clock pins. Allow another 0.1 mA per package beyond the initial {original[b.idx,b.v]} within this option")
    units={"OPA4197IPWR":6,"OPA4191IPWR":1,"LM13700MX/NOPB":5,"TMUX6112PWR":.05,
           "SSI2164S-TU":8,"AD633ARZ":6}
    dual=sum(count[mpn]*iq for mpn,iq in units.items())
    cmp=count["LM393BIPWR"]
    plus=dual+cmp+light+ref+1.2+logic+6
    minus=dual+8
    if b.idx!=52:
        b.number("Mid-travel envelope current","(5 − 10 × 2.5 / 12) / 100 kΩ",29.16667,"µA",
                 "Zero modulation, ideal emitter transfer and no attack boost")
        b.number("Slowest neutral leg","5 × 1 µF / 8.333 µA",.6,"s",
                 "Full travel 5 V, slope approximation. End curvature and switch loss excluded")
    b.number("Dual supply packages"," + ".join(f"{count[k]} × {u}" for k,u in units.items() if count[k]),dual,"mA",
             "Per rail, in order of populated types from OPA4197, OPA4191, LM13700, TMUX6112, SSI2164, AD633")
    b.number("Track and reference screen",f"{n} × 0.625 + {count['PTV09A-4025F-B104']} × 0.063 + {count['PTV09A-4225F-B103']} × 1.25 + 1.6",ref,"mA",
             "Includes signal dividers as full reference loads and 1.6 mA for bias, detectors and inverter")
    b.number("Red lamps",f"{n} × 2.31",light,"mA","5.01 V on minimum 2.178 kΩ, all tracks high")
    b.number("Logic feed",f"7 + 3 + 1.13 × {gates} + 0.54 × {collectors+toggles}"+(f" + {extra:g}" if extra else ""),logic,"mA",
             "Regulator IQ, HC switching and threshold reserve, gate pulls, detector and toggle pulls")
    b.number("Regulator input","11.3 − 0.101 × feed",11.3-.101*logic,"V","100 Ω +1%, steady state")
    b.number("Driver headroom","11.3 − 5 × (1 + 1.515/100)",6.22425,"V","100 kΩ destination. Check actual swing and stability")
    b.number("Positive rail",f"{dual} + {cmp} + {light:.2f} + {ref:.3f} + 1.2 + {logic:.2f} + 6",plus,"mA",
             "Dual ICs, comparators, lamps, tracks, reference IQ, logic, drive reserve")
    b.number("Negative rail",f"{dual} + 8",minus,"mA","Dual ICs and sink reserve")
    b.number("Continuous margin","96 − higher rail",96-max(plus,minus),"mA","50 °C fuse screen, excludes faults and inrush")
    assert ref<10 and logic<20 and max(plus,minus)<96,(b.ident["key"],ref,logic,plus,minus)


def record(identity):
    key=identity["key"]
    b=Contour(identity)
    surface(b)
    ENGINES[b.idx](b)
    purpose,behavior,topology,timing,simultaneous,clipping,inactive,_=FAMILY[b.idx]
    patch,change,_,risk,test,criterion=CASES[key]
    b.block("path","engine","mixed",purpose,behavior+" "+change,topology)
    b.pack()
    out=API["expand"](b.plan,{a["id"]:a["board"] for a in b.blocks},key+".csv")
    pop=out["population"]
    check_passives(pop["needs"])
    for block in b.blocks:
        block["instances"]=[n["id"] for n in pop["needs"] if n["block"]==block["id"]]
    for c in b.controls:
        c["instance"]=out["front"][c["id"]]
    budget(b,pop)
    reset={51:"Release holds the last split. With the key low the active steering ramps discharge.",
           52:"CLEAR pulls down the bucket and aborts active shots.",
           53:"RESET drains the envelope and all age stores.",
           54:"Release returns the sequencer to attack-ready with a tail toward zero.",
           55:"RESET forces code 00, grounds the slew target, drains the wave store and both timers, and mutes the tips."}
    states=dict(timing=timing,startup="Hold inputs low until both rails settle and RUN rises. STOP clears the stores. Allow 300 ms before playing.",
        reset=reset[b.idx],simultaneous=simultaneous,clipping=clipping,inactive=inactive,failure=risk,
        recovery="Unpatch a fault, mute downstream, remove power and allow complete discharge. Check both rails, RUN and the initial state on restart.",
        impedance="Front buffers all raw wipers and jack inputs. Keep timing capacitors, comparator inputs and virtual grounds local to the rear engine.",
        depth_with_cable="10 mm shoulder and 12 mm posts. About 43.3 mm through the plug, reserve 53…58 mm with bend. Cable and stack tolerance unverified.",
        processing=None)
    row=dict(scope="proposal",version=1,key=key,family=identity["family"],hold=True,tests="NOT RUN",
        delta=identity["delta"],patch=patch,controls=b.controls,supplemental=[],
        diagram=dict(drawing=key+".md",blocks=b.blocks,edges=b.edges),behavior=states,
        experiment=dict(risk=risk,procedure=test,criterion=criterion),population=pop,sources=out["sources"],
        analysis=key+".md",calculations=b.math)
    check_circuit(row,identity)
    API["reconcile"](row,b.plan)
    return row,b.plan


def table(head,rows):
    def line(fields):
        return "| "+" | ".join(str(s).replace("|","&#124;") for s in fields)+" |"
    return "\n".join([line(head),line(["---"]*len(head))]+[line(x) for x in rows])


def counts(row):
    p = row["population"]
    ch = p["channels"]
    gaps = {l["mpn"] for l in p["lines"] if any(g["field"]!="assembly" for g in l["gaps"])}
    fields={"manufacturer evidence","order_code","model","suffix","pinout","key","contacts"}
    identity={l["mpn"] for l in p["lines"] if any(g["field"] in fields for g in l["gaps"])}
    return [len(row["controls"]),p["fitted"],len(ch),sum(len(a["used"]) for a in ch),
            sum(len(a["unused"]) for a in ch),len(p["links"]),len(gaps),len(identity),
            sum(l["qty"] for l in p["lines"] if l["assembly"]=="unresolved"),
            *[round(m["result"],2) for m in row["calculations"][-3:-1]]]


def report(row,title):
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
        "## Signal flow","```text\n"+FAMILY[int(k[1:4])][-1]+"\n"+CASES[k][2]+"\n```","\n".join(flow),
        table(["Block","Purpose","Topology","Count"],[(a["id"],a["purpose"],a["topology"],len(a["instances"])) for a in d["blocks"]]),
        table(["Link","Ends","Contact order"],[(a["id"],a["first"]+" ↔ "+a["second"],", ".join(a["signals"]+["NC"]*(3-len(a["signals"])))) for a in p["links"]]),
        "## Surface and normals","Legends retain their source text. Only centre clicks are signed. Switch legends are ordered open then grounded.",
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
        if i["circuit_group"]!="C11":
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
    save("README.md","""# Contours and motion · five ways to shape a note or phrase

Follow a version to its playing states, signal path, controls, limiting calculations, package table and rejection experiment. Each row describes one instrument. A and B independently change Core. Compact and Play use the same population.

**Physical hold. Hardware tests NOT RUN.** Rail estimates are continuous mA. Open counts distinct MPNs with unresolved questions beyond assembly. Identity counts the subset with manufacturer, order, model, suffix, pin, key or contact evidence gaps. Route counts individual parts awaiting process confirmation. Neither number describes stock.

"""+table(["Study","Name","Front","Fitted","IC","Used","Parked","Pairs","Open","Identity","Route","+12","−12"],summary)+"""

[Engineering notes and reuse limits](engineering.md) · [Interface manifest](interfaces.json) · [Version records](records.json) · [Recipe plans](recipes.json)

Edit labels and electrical assignments in `front.py`. The first letter of the source ID fixes the role. Every CSV row represents one instance. Count the group quantity only once in the grouped list. All figures describe proposals separate from the module catalog.

Run from the repository root. Omit `--check` on the first command to regenerate this directory's reports and data.

```sh
python3 -B -m prototype.C11.build --check
python3 -B -m prototype.C11.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C11
```
""")
    print(len(rows),"versions,",sum(len(r["controls"]) for r in rows),"controls")


if __name__=="__main__":
    main(sys.argv[1:]==["--check"])
