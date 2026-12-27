"""Generate the proposed mixes from functional obligations and the checked recipe API."""
from pathlib import Path
import json
import sys
from collections import Counter
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from prototype.C01.build import table
from prototype.C01.parts import API
from prototype.C01.interface import finish
from .engines import Mixer, ENGINES
from .front import panel

ROOT=Path(__file__).resolve().parent

def plan_for(i):
    key=i["key"]
    s,v=int(key[1:4]),key.split("-")[1]
    ids=i["controls"]
    b=Mixer()
    logic=s!=84 and any(c.startswith("t") for c in ids)
    power=["VCC","VEE","GND","+REF"]+(["5V"] if logic else [])+(["CREF"] if s==85 else [])
    b.block("rack","engine","power","Protect ±12 V, establish reference and local services",
            "Reverse and overcurrent protection, then rail storage","Shrouded entry and filtered reference with inverter"+
            (", local 5 V regulator" if logic else ""))
    b.block("hands","front","mixed","Read "+", ".join(c[1:] for c in ids if c[0]!="o"),
            "Ground unused tips except named switched normals","Local followers, LED feedback and contact filters where fitted")
    b.block("path","engine","analog","Main transfer","Settled transfer","Matched-value summers, current cells and local feedback")
    b.block("send","front","analog","Drive "+", ".join(c[1:] for c in ids if c[0]=="o"),
            "Dedicated isolated outputs","Feedback upstream of 1.5 kΩ")
    for op in (["power","reference"]+(["logic"] if logic else [])+(["threshold"] if s==85 else [])):
        b.call(op,"rack",op)
    b.cross("rack","hands","supply",power)
    b.edge("hands","send","VCC VEE GND","supply")
    b.edge("rack","path","VCC VEE GND +REF -REF"+(" 5V" if s==85 else ""),"supply")
    if logic:
        keys=", ".join(c[1:] for c in ids if c[0]=="t")
        b.block("time","engine","logic","Resolve "+keys,"Schmitt qualification before switching",
                "5 V NAND gates"+(" with clocked snapshot" if s==85 and v=="A" else ""))
        b.edge("rack","time","5V GND","supply")
        b.edge("time","path",{81:"include third",82:"mono and band enables",83:"polarity, fade and send enables",
                              84:"fold enable",85:"winner, idle and speed enables"}[s],"0/5 V logic")
        if s==85:b.edge("path","time","Avalid Bvalid Cvalid slow","pulled up decisions")
    panel(b,s,ids)
    ENGINES[s](b,v)
    b.pack()
    finish(b,ids)
    out=API["expand"](b.plan,{x["id"]:x["board"] for x in b.blocks},key+".csv")
    for block in b.blocks:
        block["instances"]=[n["id"] for n in out["population"]["needs"] if n["block"]==block["id"]]
    for c in b.controls:
        c["instance"]=out["front"][c["id"]]
        if c["role"]=="input":assert c["normal"]==out["normals"][c["id"]]
    return b,out


def budget(row):
    parts=Counter()
    for x in row["population"]["lines"]:parts[x["mpn"]]+=x["qty"]
    front=Counter(c["id"][0] for c in row["controls"])
    keys=sum(c["id"].startswith(("iKEY","iLOCK")) for c in row["controls"])
    def add(subject,formula,result,assumptions,units="mA"):
        row["calculations"].append(dict(subject=subject,formula=formula,result=round(result,4),
                                      units=units,assumptions=assumptions))
    lamps=front["s"]*2.31
    ref=.63*front["s"]+.064*sum(x["id"] in ("kSPLIT","kSEND","kHOLD","kFADE") for x in row["controls"])+1
    add("Lamp drive",f'{front["s"]} × 2.31',lamps,"5.01 V over 2.178 kΩ, rounded up per slider")
    add("Reference output","0.63 per illuminated track + 0.064 per DC dial + 1",ref,
        "Track tolerance −20%, 1 mA reserve for dividers, ladder and inverter, hold charging checked separately")
    assert ref<10
    costs={"OPA4197IPWR":6,"OPA4991IPWR":3,"SSI2164S-TU":8,"TMUX6112PWR":.05}
    dual=sum(parts[m]*a for m,a in costs.items())
    add("Dual supplies"," + ".join(f"{parts[m]} × {a}" for m,a in costs.items() if parts[m]),dual,
        "Each rail, idle allowance in order "+" / ".join(m for m in costs if parts[m]))
    comp=parts["LM393BIPWR"]*.8
    logic=0
    if parts["UA78L05ACDR"]:
        logic=7+2+.54*front["t"]+keys*1.13+(.18+4*.54 if keys else 0)
        add("5 V regulator input",f'7 + 2 + 0.54 × {front["t"]} + 1.13 × {keys} + {2.34 if keys else 0}',logic,
            "Overhead, logic reserve, toggle and gate pulls, threshold and four local pulls if fitted")
        add("Regulator dissipation","11.3 × 7 + 6.3 × (input − 7)",79.1+6.3*(logic-7),
            "Ignoring positive feed drop, verify junction rise and switching load","mW")
        assert logic<20
    plus=dual+comp+lamps+ref+1.2+logic+8
    minus=dual+9
    add("Positive rail","dual + lamps + reference + 1.2 + regulator + "+str(comp)+" + 8",plus,
        "Includes comparator supply and 8 mA combined signal reserve. "+("Exceeds 96 mA design margin, hot operation held." if plus>96 else "Check hot PTC and inrush."))
    add("Negative rail","dual + 9",minus,"8 mA signal reserve and 1 mA for negative reference distribution")
    assert max(plus,minus)<96


def create(identity):
    from .studies import STORY, CASES
    key=identity["key"]
    s=int(key[1:4])
    b,out=plan_for(identity)
    purpose,topology,timing,reset,simultaneous,inactive,clipping,transfer=STORY[s]
    patch,change,risk,test,criterion,subject,formula,result,units,assume=CASES[key]
    path=next(x for x in b.blocks if x["id"]=="path")
    path.update(purpose=purpose,topology=topology,behavior=transfer+" "+change)
    behavior=dict(timing=timing,startup="Apply both rails. Begin with attenuation high and disregard the first two seconds.",
        reset=reset,simultaneous=simultaneous+" "+change,inactive=inactive,clipping=clipping,
        failure=risk+" Treat rail loss, excessive heating and sustained short as invalid output.",
        recovery="Remove the patch fault, turn down the mix, allow reservoirs to discharge and the PTC to cool before restarting.",
        impedance="Keep unbuffered wipers on front, summing and timing nodes on engine except the local wiper glide. Cross buffered signals, supply returns and named switch filters only.",
        depth_with_cable="Front and engine. 10 mm jack shoulder, 12 mm posts, about 43.3 mm plugged or 53 mm with bend. Allow 5 mm uncertainty pending connector, cable and panel tests.",
        processing=None)
    row=dict(scope="proposal",version=1,key=key,family=identity["family"],hold=True,tests="NOT RUN",
        delta=identity["delta"],patch=patch,controls=b.controls,supplemental=[],
        diagram=dict(drawing=key+".md",blocks=b.blocks,edges=b.edges),behavior=behavior,
        experiment=dict(risk=risk,procedure=test,criterion=criterion),population=out["population"],sources=out["sources"],
        analysis=key+".md",calculations=[dict(subject=subject,formula=formula,result=result,units=units,assumptions=assume)])
    budget(row)
    check_circuit(row,identity)
    API["reconcile"](row,b.plan)
    return row,b.plan
def summary(row):
    pop=row["population"]
    channels=pop["channels"]
    gaps=sorted({line["mpn"] for line in pop["lines"] for g in line["gaps"]
                 if g["field"] in ("manufacturer evidence","supplier suffix","suffix")})
    return [len(row["controls"]),pop["fitted"],len(channels),
            sum(len(a["used"]) for a in channels),sum(len(a["unused"]) for a in channels),
            len(pop["links"]),len(pop["lines"]),len(gaps),*(x["result"] for x in row["calculations"][-2:])],gaps


def report(row,title):
    from .studies import chain
    key=row["key"]
    blocks=row["diagram"]["blocks"]
    path=next(x for x in blocks if x["id"]=="path")
    pop=row["population"]
    exp=row["experiment"]
    counts,gaps=summary(row)
    view={}
    for e in row["diagram"]["edges"]:
        view.setdefault((e["source"],e["destination"],e["kind"]),[]).append(e["signal"])
    # Keep crossing labels distinguishable from the local paths.
    diagram=["```mermaid","flowchart LR"]+[
        f'  {x["id"]}["{x["board"]} · {x["id"]} · {x["domain"]}"]' for x in blocks]
    for (a,z,k),signals in view.items():
        diagram.append(f'  {a} -->|"{", ".join(dict.fromkeys(signals))} · {k}"| {z}')
    diagram.append("```")
    text=[f"# {key} · {title}",row["patch"],
          f"**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#{key[:4].lower()}) · [Proposed parts]({key}-bom.md) · [Expanded CSV]({key}.csv)",
          "## Signal flow","\n".join(diagram),
          "### Inside the transfer","\n".join("* "+item for item in chain(key)),
          table(["Block","Purpose","Topology","Parts"],[[b["id"],b["purpose"],b["topology"],len(b["instances"])] for b in blocks]),
          table(["Link","Mates","Contacts"],[[l["id"],l["first"]+" ↔ "+l["second"],", ".join(l["signals"]+["NC"]*(3-len(l["signals"])))] for l in pop["links"]]),
          "## Playing states",path["behavior"],
          table(["Condition","Response"],[[k.replace("_"," ").capitalize(),v] for k,v in row["behavior"].items() if v]),
          "## Panel interface","Original legend retained. Toggle states follow physical order, open first.",
          table(["ID","Legend","Role","Priority","Action","Range","Normal","Load","States or lamp","Instance"],
             [[c[k] for k in ("id","label","role","priority","function","range","normal","load")]+[
                 " → ".join(c["states"]) or c["lamp"] or "—",c["instance"]] for c in row["controls"]]),
          "## Calculated limits",f"[Review calculations and rejection limits](engineering.md#{key[:4].lower()})",
          table(["Quantity","Expression","Result","Assumption"],[[c["subject"],c["formula"],str(c["result"])+" "+c["units"],c["assumptions"]] for c in row["calculations"]]),
          "## Rejection test",exp["risk"],exp["procedure"],"Pass if the following holds. "+exp["criterion"],
          "## Package audit",f"{counts[1]} proposed instances across {counts[6]} groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers "+", ".join(gaps)+". See CSV for the consequence and next check per line.",
          table(["IC","Assigned sections","Parked sections","Bypass"],
                [[x["instance"]]+[" · ".join(q["slot"]+" "+q["function"] for q in x[k]) or "—" for k in ("used","unused")]+[", ".join(x["bypass"])] for x in pop["channels"]])]
    return "\n\n".join(text)+"\n"


def main(check):
    names,identities=catalog()
    rows,plans,totals,manifest=[],{},[],{}
    def save(name,content):
        path=ROOT/name
        if check:
            if content.encode()!=path.read_bytes():
                raise ValueError(name+" differs")
        else:
            path.write_text(content,encoding="utf-8")
    for i in identities.values():
        if i["circuit_group"]!="C17":
            continue
        row,plan=create(i)
        key=row["key"]
        rows.append(row)
        plans[key]=plan
        title=names[key[:4]]
        save(key+".csv",API["expanded_csv"](row))
        save(key+"-bom.md",API["table"](row))
        save(key+".md",report(row,title))
        parts={c:l for l in row["population"]["lines"] for c in l["controls"]}
        manifest[key]=[dict(**c,mpn=parts[c["id"]]["mpn"],code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        totals.append([f"[{key}]({key}.md)",title]+summary(row)[0])
    for name,data in (("records",rows),("recipes",plans),("interfaces",manifest)):
        save(name+".json",json.dumps(data,ensure_ascii=False,indent=1)+"\n")
    save("README.md","""# Mix and space · five listening tests

Cancel a shared voice, steer a stereo image by band, reverse a return, rotate between corners or arbitrate three live tracks. Each row is a separate circuit for either front. Compare A and B against Core independently.

**Physical hold. Hardware tests NOT RUN.** Read the [engineering limits, sources and open decisions](engineering.md) before comparing counts. Fitted means proposed installed instances including sockets and installed devices. Pairs count plug/socket interconnects. Open counts distinct MPNs with missing manufacturer or suffix evidence, including unresolved device and supplier suffixes. Every group still needs assembly confirmation. Rail estimates in mA exclude faults and inrush.

"""+table(["Version","Instrument","Front","Fitted","ICs","Used","Parked","Pairs","Groups","Open","+12","−12"],totals)+"""

See [calculation checks](test.py) for reference replacement, sum and difference, ducking, opposite gains and priority.

The [panel manifest](interfaces.json) retains each editable label, control key, role, order code and physical instance. See [records](records.json) for complete standalone populations and [plans](recipes.json) for their logical inputs. The CSV repeats group counts on each physical instance. Count rows once.

Edit the source tables in `front.py`, `studies.py` and `engines.py`. Run these checks from the root, omitting `--check` to rebuild the local projections.

```sh
python3 -B -m prototype.C17.build --check
python3 -B -m prototype.C17.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C17
```
""")
    print(len(rows),"versions,",sum(len(x["controls"]) for x in rows),"interface mappings")


if __name__=="__main__":
    main(sys.argv[1:]==["--check"])
