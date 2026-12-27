"""Emit the v1 circuit records, reader views, per-instance ledgers and panel bindings."""
import json
import sys
from collections import Counter
from pathlib import Path
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from prototype.C01.build import table
from prototype.C01.parts import API
from prototype.C01.interface import finish
from .front import panel
from .cells import Motion
from .engines import ellipse, spring, relay, vibrato, contour
from .studies import NOTES, TRIALS

ROOT=Path(__file__).resolve().parent
ENGINES={56:ellipse,57:spring,58:relay,59:vibrato,60:contour}

def create(identity):
    key=identity["key"]
    s=int(key[1:4])
    v=key.split("-")[1]
    ids=identity["controls"]
    patch,risk,test,criterion,subject,formula,result,units,assume,change=TRIALS[key]
    purpose,topology,timing,reset,simultaneous,inactive,clip,detail,decisions,actions=NOTES[s]
    if key=="P059-A":
        decisions+=", fade completion"
        actions+=", release qualification and expiry"
    b=Motion(s)
    rails=["VCC","VEE","GND","5V","CREF","+REF","-REF"]
    b.block("rack","engine","power","Furnish protected rails, local logic and references",
            "Check both rails before accepting events","Shrouded header, diodes, PTCs, reservoirs, 5 V regulator and buffered reference pair")
    b.block("hands","front","mixed","Condition "+", ".join(c[1:] for c in ids if c[0]!="o"),
            "Switched zero normals and isolated sensing","Wiper followers, red current meters, gate threshold and contact filters where fitted")
    b.block("path","engine","mixed",purpose,detail+" "+change,topology)
    b.block("time","engine","logic","Qualify "+actions,timing,"Power-on RC and Schmitt logic"+{
        56:" with level reset",57:" and monostable impulse",58:", direction and owner latches, two edge timers",
        59:" and direction latch",60:" and endpoint interlocks"}[s])
    b.block("send","front","analog","Drive "+", ".join(c[1:] for c in ids if c[0]=="o"),
            "No output normals","Tip feedback for DC, local feedback for pulses and levels")
    for recipe in ("power","logic","reference","threshold"):
        b.call(recipe,"rack",recipe)
    b.cross("rack","hands","supply",rails)
    b.edge("hands","send","VCC VEE GND","supply")
    b.edge("rack","path","VCC VEE GND 5V +REF -REF","supply")
    b.edge("rack","time","5V GND","supply")
    if decisions or (s==57 and v=="B"):
        b.edge("path","time",decisions or "collision, inbound","0/5 V thresholds")
    b.edge("time","path",actions+{
        "P056-A":", REV","P057-A":", brake override","P057-B":", HIT","P058-B":", OPPOSE",
        "P059-A":", fade enable","P060-A":", returning","P060-B":", automatic reversal"
    }.get(key,""),"logic enable")
    panel(b,s,ids)
    b.amp("hi","+REF")
    b.amp("lo","−REF")
    ENGINES[s](b,v)
    b.pack()
    finish(b,ids)
    out=API["expand"](b.plan,{x["id"]:x["board"] for x in b.blocks},key+".csv")
    pop=out["population"]
    for block in b.blocks:
        block["instances"]=[n["id"] for n in pop["needs"] if n["block"]==block["id"]]
    for c in b.controls:
        c["instance"]=out["front"][c["id"]]
        if c["role"]=="input":
            assert c["normal"]==out["normals"][c["id"]]
    behavior=dict(timing=timing,startup="Ramp both rails together. Hold controls steady through the 100 ms RC start. Allow one second before the first event.",
        reset=reset,simultaneous=simultaneous+" "+change,
        clipping=clip,inactive=inactive,failure=risk+" Discard output on rail loss.",
        recovery="Remove external drive or short. Reapply reset where present, otherwise discharge rails and restart. Repeat the rejection test.",
        impedance="Wipers and contact filters stay on front. Guard memory and virtual grounds locally on engine. Cross buffered signals and gate levels only.",
        depth_with_cable="Two boards, 10 mm shoulder and 12 mm posts. Estimate 53 mm including plug and bend by analogy. Reserve another 5 mm pending mated cable tests.",
        processing=None)
    row=dict(scope="proposal",version=1,key=key,family=identity["family"],hold=True,tests="NOT RUN",
        delta=identity["delta"],patch=patch,controls=b.controls,supplemental=[],
        diagram=dict(drawing=key+".md",blocks=b.blocks,edges=b.edges),behavior=behavior,
        experiment=dict(risk=risk,procedure=test,criterion=criterion),population=pop,sources=out["sources"],
        analysis=key+".md",calculations=[dict(subject=subject,formula=formula,result=result,units=units,assumptions=assume)])
    budget(row,b.plan)
    check_circuit(row,identity)
    API["reconcile"](row,b.plan)
    return row,b.plan


def budget(row,plan):
    counts=Counter()
    for line in row["population"]["lines"]:
        counts[line["mpn"]]+=line["qty"]
    def calc(subject,formula,result,assumptions,units="mA"):
        row["calculations"].append(dict(subject=subject,formula=formula,result=round(result,4),units=units,assumptions=assumptions))
    hands=Counter(c["id"][0] for c in row["controls"])
    light=2.31*hands["s"]
    ref=.63*hands["s"]+.064*hands["k"]+1.26*hands["b"]+.2
    calc("Lamp ceiling",str(hands["s"])+" × 2.31",light,"5.01 V across 2.178 kΩ, rounded up")
    calc("Reference load","0.63s + 0.064k + 1.26b + 0.2",ref,"−20% track screen, inverter and two local followers. Trim tracks load hi and lo")
    analog={"OPA4197IPWR":6,"OPA4196ID":1,"SSI2164S-TU":8,"LM13700MX/NOPB":5,"AD633ARZ-R7":6,"TMUX6112PWR":.05}
    shared=sum(counts[m]*i for m,i in analog.items())
    calc("Dual rail allowance"," + ".join(f"{counts[m]} × {i:g}" for m,i in analog.items() if counts[m]),shared,
         "Per package, in order. "+", ".join(m for m in analog if counts[m]))
    gates=sum(c["recipe"]=="gate" for c in plan["calls"])
    local=sum(n["id"].endswith("pull") and n["block"]=="path" for n in row["population"]["needs"])
    logic=7+3+1.13*gates+.54*(local+hands["t"])
    calc("Regulator input",f"7 + 3 + 1.13 × {gates} + 0.54 × {local+hands['t']}",logic,
         "Quiescent, logic plus threshold divider, 4.7 kΩ gates, 10 kΩ collector pulls and contacts")
    heat=6.3*(logic-7)+11.3*7
    calc("Regulator heat","6.3 × (input − 7) + 11.3 × 7",heat,"Ignoring filter drop for heat estimate","mW")
    plus=shared+logic+light+ref+1.2+counts["LM393BIPWR"]+10
    minus=shared+12
    calc("Positive rail","dual + regulator + lamps + reference + 1.2 + comparator packages + 10",plus,
         "1 mA per comparator pair, reference idle and 10 mA signal reserve including trims, bias, loads")
    calc("Negative rail","dual + 12",minus,"Signal reserve and inverted reference. Fault currents separate")


def summary(row):
    pop=row["population"]
    channels=pop["channels"]
    gaps=sorted({line["mpn"] for line in pop["lines"] for g in line["gaps"]
                 if g["field"] in ("manufacturer evidence","supplier suffix","suffix")})
    return [len(row["controls"]),pop["fitted"],len(channels),
            sum(len(a["used"]) for a in channels),sum(len(a["unused"]) for a in channels),
            len(pop["links"]),len(pop["lines"]),len(gaps),*(x["result"] for x in row["calculations"][-2:])],gaps


def report(row,title):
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
          table(["Block","Purpose","Topology","Parts"],[[b["id"],b["purpose"],b["topology"],len(b["instances"])] for b in blocks]),
          table(["Link","Mates","Contacts"],[[l["id"],l["first"]+" ↔ "+l["second"],", ".join(l["signals"]+["NC"]*(3-len(l["signals"])))] for l in pop["links"]]),
          "## Playing states",path["behavior"],
          table(["Condition","Response"],[[k.replace("_"," ").capitalize(),v] for k,v in row["behavior"].items() if v]),
          "## Panel interface","The printed legend is the ID without its role prefix. Toggle order is open then grounded. Swap track ends for inverted faders and retain B positive, E negative, L isolated.",
          table(["ID","Legend","Role","Priority","Action","Range","Normal","Load","States or lamp","Instance"],
             [[c[k] for k in ("id","label","role","priority","function","range","normal","load")]+[
                 " → ".join(c["states"]) or c["lamp"] or "—",c["instance"]] for c in row["controls"]]),
          "## Separate finishing items",
          table(["Item","Count","Associated keys"],[[e["description"],e["qty"],", ".join(e["controls"]) or "Whole instrument"]
                                                 for e in pop["extras"]]),
          "## Calculated limits",f"[Review calculations and rejection limits](review.md#{key[:4].lower()})",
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
        if i["circuit_group"]!="C12":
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
    save("README.md","""# Five studies in continuous motion

Flatten an orbit, bend a note, hand two waves back and forth, let vibrato bloom or reverse along a shoulder. Each link follows one gesture through its own circuit, controls, experiment and quantity-one parts list. A and B independently change Core. Compact and Play share the same electrical population.

**Physical hold. Hardware tests NOT RUN.** Read the [electrical design](engineering.md) and [candidate review](review.md) before comparing counts. Fitted means proposed installed instances including sockets and installed devices. Pairs count plug/socket interconnects. Open counts distinct MPNs with missing manufacturer or suffix evidence. The separate pin, warm leakage, fit and lamp gaps remain visible on each parts page. Every group still needs assembly confirmation. Rail estimates in mA exclude faults and inrush.

"""+table(["Version","Instrument","Front","Fitted","ICs","Used","Parked","Pairs","Groups","Open","+12","−12"],totals)+"""

See the [sensitivity calculations and regression results](review.md) for radius, damping, overlap, envelope timing and reversal.

All versions use the [reviewed recipe API](../circuit-tools/README.md), the [step-memory allocation helpers](../C01/parts.py) and the [analog channel helpers](../C07/parts.py). Local low-current choices, signal functions, gap handling and design checks are confined to this group.

The [panel manifest](interfaces.json) retains each editable label, control key, role, order code and physical instance. See [records](records.json) for complete standalone populations and [plans](recipes.json) for their logical inputs. The CSV repeats group counts on each physical instance. Count rows once.

Edit the source tables in `front.py`, `studies.py`, `cells.py` and `engines.py`. The interface test uses the [panel workflow dependencies](../panel-tools/README.md#first-run). Run these checks from the root, omitting `--check` to rebuild the local projections.

```sh
python3 -B -m prototype.C12.build --check
python3 -B -m prototype.C12.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C12
```
""")
    print(len(rows),"versions,",sum(len(x["controls"]) for x in rows),"interface mappings")


if __name__=="__main__":
    main(sys.argv[1:]==["--check"])
