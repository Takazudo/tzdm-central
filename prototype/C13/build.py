"""Regenerate the C13 projections with python3 -B -m prototype.C13.build."""
import json
import sys
from collections import Counter
from pathlib import Path
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from prototype.C01.parts import API
from prototype.C01.interface import finish
from prototype.C01.build import table
from .circuits import Gesture, ENGINES
from .interface import panel
from .studies import STORY, TESTS

ROOT=Path(__file__).resolve().parent


def create(identity):
    key=identity["key"]
    s,v=int(key[1:4]),key.split("-")[1]
    ids=identity["controls"]
    patch,change,risk,procedure,criterion,subject,formula,result,units=TESTS[key]
    purpose,topology,detail,timing,simultaneous,clipping,inactive=STORY[s]
    if s==61 and v!="Core":
        topology+=", independent full-wave slope detector and "+("gated peak store" if v=="A" else "rest ramp")
        timing+=" Detect both full throws within 60 ms of starting. Allow 100 ms after stopping for the speed decision to fall."
        inactive+=" Below about 2.03 V/s sustained, the detector releases. Subthreshold creep can look stationary."
    triggered=key in ("P061-A","P065-A")
    timed=triggered or key=="P061-B"
    logic=timed or s==62
    b=Gesture()
    rails=["VCC","VEE","GND","+REF","-REF"]
    if logic:
        rails.append("5V")
    if triggered:
        rails.append("CREF")
    b.block("rack","engine","power","Protect the bus and generate "+", ".join(rails),
            "Reverse isolation and separate current protection",
            "Keyed entry, reservoirs, precision 5 V and inverter"+(", filtered regulator" if logic else ""))
    b.block("hands","front","mixed","Condition "+", ".join(c[1:] for c in ids if c[0]!="o"),
            "Follow local wipers and read grounded input normals",
            "Track buffers, lamp servos, analog switches where specified")
    b.block("path","engine","mixed" if logic else "analog",purpose,detail+" "+change,topology)
    b.block("send","front","analog","Drive "+", ".join(c[1:] for c in ids if c[0]=="o"),
            "Sense the actual tip at low frequency","Split feedback and individual 1.5 kΩ limits")
    for recipe in ["power","reference"]+(["logic"] if logic else [])+(["threshold"] if triggered else []):
        b.call(recipe,"rack",recipe)
    b.cross("rack","hands","supply",[r for r in rails if triggered or r!="5V"])
    b.edge("hands","send","VCC, VEE, GND","supply")
    b.edge("rack","path",", ".join(rails),"supply and reference")
    if timed:
        b.block("time","engine","logic","Qualify reset and "+
                {"P061-A":"copy before erase","P061-B":"inhibit during motion","P065-A":"open a sampling aperture"}[key],
                change,"Schmitt NAND power-on delay"+(" and non-retriggering monostable" if triggered else ""))
        b.edge("rack","time","5V, GND","logic supply")
    panel(b,s,v,ids)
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
    behavior=dict(timing=timing,startup="Bring rails up together. Keep event jacks low, wait one second and confirm references and an idle state before playing.",
        reset=("STOP while power-on RC is low. "+change if timed else "No digital reset. Allow filters to settle and establish a known setting after power returns."),
        simultaneous=simultaneous+" "+change,clipping=clipping,inactive=inactive,
        failure=risk+" Discard outputs after rail loss or during a short.",
        recovery="Remove abnormal drive, establish quiet inputs and recheck the stated test. Fully discharge and restart after a supply fault.",
        impedance="Keep switch commons, wipers and input sense on front. Virtual grounds and charge storage stay on engine. Only buffered signals and supply services cross.",
        depth_with_cable="10 mm shoulder and 12 mm posts. Allow about 53 mm including plugged cable by precedent plus 5 mm bend uncertainty. Engagement unverified.",
        processing=None)
    row=dict(scope="proposal",version=1,key=key,family=identity["family"],hold=True,tests="NOT RUN",
        delta=identity["delta"],patch=patch,controls=b.controls,supplemental=[],
        diagram=dict(drawing=key+".md",blocks=b.blocks,edges=b.edges),behavior=behavior,
        experiment=dict(risk=risk,procedure=procedure,criterion=criterion),population=pop,sources=out["sources"],
        analysis=key+".md",calculations=[dict(subject=subject,formula=formula,result=result,units=units,
        assumptions="Ideal at the stated settings. See operating notes for tolerances and load limits.")])
    budget(row)
    check_circuit(row,identity)
    API["reconcile"](row,b.plan)
    return row,b.plan


def budget(row):
    count=Counter()
    for line in row["population"]["lines"]:
        count[line["mpn"]]+=line["qty"]
    def add(subject,formula,val,assume,unit="mA"):
        row["calculations"].append(dict(subject=subject,formula=formula,result=round(val,4),units=unit,assumptions=assume))
    if row["key"] in ("P061-A","P061-B"):
        add("Motion onset","(2.01 × 5/22) / 0.2",2.01*5/22/.2,"Raw speed, collector low, independent of SENSE and BIAS","V/s")
        add("Motion release","(2.01 × 5/22 − 0.05) / 0.2",(2.01*5/22-.05)/.2,"Collector high at 5 V","V/s")
        add("Slow throw margin","0.2 × 5 − 2.01 × 5/22",1-2.01*5/22,"Nominal plateau after quiet, either sign","V")
        add("Fast throw margin","0.2 × 20 − 2.01 × 5/22",4-2.01*5/22,"Nominal plateau before end of 250 ms travel","V")
    controls=Counter(c["id"][0] for c in row["controls"])
    lights=controls["s"]*2.31
    tracks=controls["s"] - (4 if row["key"]=="P063-B" else 0)
    ref=.63*tracks+.064*controls["k"]+1.26*controls["b"]+1.2
    add("Lamp allowance",f'{controls["s"]} × 2.31',lights,"5.02 V / 2.178 kΩ ceiling in normal operation, including negative return magnitude")
    add("Reference screen","0.63s + 0.064k + 1.26b + 1.2",ref,"Track counts at −20%, excluding LA…LD driven by zone amplifiers. Additional 1.2 mA for bias networks")
    dual=6*count["OPA4197IPWR"]+6*count["AD633ARZ-R7"]+.1*count["TMUX6112PWR"]
    add("Dual rail standing load","6 per quad + 6 per multiplier + 0.1 per switch IC",dual,"Standing current allowance including parked sections")
    comp=count["LM393BIPWR"]
    reg=7+3+1.2*comp if count["UA78L05ACDR"] else 0
    if reg:
        add("Regulator feed","7 + 3 + 1.2 per comparator IC",reg,"Includes logic, divider and collector loads. Measure switching spikes")
        add("Regulator heat","6.3 × (feed − 7) + 11.3 × 7",6.3*(reg-7)+11.3*7,"Ignore feed drop for dissipation","mW")
    pos=dual+reg+lights+ref+1.2+comp+8
    neg=dual+lights+1.26*controls["b"]+9
    add("Positive rail","standing + regulator + lamps + reference + 1.2 + comparator count + 8",pos,
        "1.2 mA reference overhead, 1 mA per comparator pair, 8 mA signal and cable reserve")
    add("Negative rail","standing + lamps + 1.26b + 9",neg,"Count lamp returns conservatively, 9 mA signal and inverter reserve")
    assert ref<10 and reg<20 and max(pos,neg)<96,(row["key"],pos,neg)


def totals(row):
    pop=row["population"]
    ch=pop["channels"]
    gaps=sorted({l["mpn"] for l in pop["lines"] for g in l["gaps"]
                 if g["field"] in ("manufacturer evidence","suffix","pinout","model","key","contacts")})
    return [len(row["controls"]),pop["fitted"],len(ch),sum(len(x["used"]) for x in ch),
        sum(len(x["unused"]) for x in ch),len(pop["links"]),len(pop["lines"]),len(gaps),
        *(x["result"] for x in row["calculations"][-2:])],gaps


def report(row,title):
    key=row["key"]
    blocks=row["diagram"]["blocks"]
    pop=row["population"]
    test=row["experiment"]
    values,gaps=totals(row)
    view={}
    for edge in row["diagram"]["edges"]:
        view.setdefault((edge["source"],edge["destination"],edge["kind"]),[]).append(edge["signal"])
    diagram=["```mermaid","flowchart LR"]+[
        f'  {x["id"]}["{x["board"]} · {x["id"]} · {x["domain"]}"]' for x in blocks]
    for (a,z,k),signals in view.items():
        diagram.append(f'  {a} -->|"{", ".join(dict.fromkeys(signals))} · {k}"| {z}')
    text=[f"# {key} · {title}",row["patch"],
          f"**Physical hold · tests NOT RUN.** One instrument with either front. [Operating limits](engineering.md#{key[:4].lower()}) · [Proposed parts]({key}-bom.md) · [Expanded CSV]({key}.csv)",
          "## Signal flow","\n".join(diagram+["```"]),
          table(["Block","Purpose","Topology","Parts"],[[b["id"],b["purpose"],b["topology"],len(b["instances"])] for b in blocks]),
          table(["Link","Mates","Contacts"],[[l["id"],l["first"]+" ↔ "+l["second"],", ".join(l["signals"]+["NC"]*(3-len(l["signals"])))] for l in pop["links"]]),
          "## Playing states",next(b["behavior"] for b in blocks if b["id"]=="path"),
          table(["Condition","Response"],[[k.replace("_"," ").capitalize(),v] for k,v in row["behavior"].items() if v]),
          "## Panel interface","Source labels retained. Switch choices run from terminal 1 to 3. Confirm lever direction on samples.",
          table(["ID","Legend","Role","Priority","Action","Range","Normal","Load","States or lamp","Instance"],
             [[c[k] for k in ("id","label","role","priority","function","range","normal","load")]+[
                 " → ".join(c["states"]) or c["lamp"] or "—",c["instance"]] for c in row["controls"]]),
          "## Calculated limits",
          table(["Quantity","Expression","Result","Assumption"],[[c["subject"],c["formula"],str(c["result"])+" "+c["units"],c["assumptions"]] for c in row["calculations"]]),
          "## Rejection test",test["risk"],test["procedure"],"Pass condition — "+test["criterion"],
          "## Package audit",f"{values[1]} proposed installations in {values[6]} lines. Every line awaits assembly confirmation. Open identity, primary source or terminal checks include "+", ".join(gaps)+". See CSV for each resolution.",
          table(["IC","Assigned sections","Parked sections","Bypass"],
                [[x["instance"]]+[" · ".join(q["slot"]+" "+q["function"] for q in x[k]) or "—" for k in ("used","unused")]+[", ".join(x["bypass"])] for x in pop["channels"]])]
    return "\n\n".join(text)+"\n"


def main(check):
    names,identities=catalog()
    rows,plans,summary,manifest=[],{},[],{}
    def save(name,content):
        path=ROOT/name
        if check:
            if content.encode()!=path.read_bytes():
                raise ValueError(name+" differs")
        else:
            path.write_text(content,encoding="utf-8")
    for i in identities.values():
        if i["circuit_group"]!="C13":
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
        summary.append([f"[{key}]({key}.md)",title]+totals(row)[0])
    for name,data in (("records",rows),("recipes",plans),("interfaces",manifest)):
        save(name+".json",json.dumps(data,ensure_ascii=False,indent=1)+"\n")
    save("README.md","""# Gestures and pitch

Play a speed accent, split two voices, scan a chord, erase a modulation or turn a melody around. Each link compares the response, state, circuit and parts for one instrument. A and B each start from Core. Compact and Play share one population.

**Physical hold · tests NOT RUN.** [Engineering decisions and candidate evidence](engineering.md) apply to every version. Each row counts a single proposed assembly. Pairs count two-ended links. Open counts distinct MPNs with unresolved primary evidence, suffix or terminal checks. Every group needs process confirmation. Rail allowances in mA exclude faults and inrush.

"""+table(["Version","Instrument","Front","Fitted","ICs","Used","Parked","Pairs","Groups","Open","+12","−12"],summary)+"""

The [panel manifest](interfaces.json) keeps each editable label, action, signal range, normal, priority and order code. The [plans](recipes.json) assign individual obligations before the [JSON rollup](records.json). In the expanded CSV each row represents one instance. Group totals repeat.

From the repository root, omit `--check` on the first command to regenerate the C13 files.

```sh
python3 -B -m prototype.C13.build --check
python3 -B -m prototype.C13.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C13
```
""")
    print(len(rows),"versions,",sum(len(x["controls"]) for x in rows),"interface mappings")


if __name__=="__main__":
    main(sys.argv[1:]==["--check"])
