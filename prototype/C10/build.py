"""From the repository root run python3 -B -m prototype.C10.build [--check]."""
import json
import sys
from collections import Counter
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from .parts import Plan, API, ROOT
from .front import front, LINE_MA
from .engines import ENGINES
from .studies import INTERLOCK, CASES, DETAIL, EXTRA, PATHS, numbers


def budget(row):
    pop=row["population"]
    count=Counter()
    for line in pop["lines"]:
        count[line["mpn"]]+=line["qty"]
    def calc(name,formula,value,assumptions,unit="mA"):
        row["calculations"].append(dict(subject=name,formula=formula,result=round(value,4),
                                        units=unit,assumptions=assumptions))
    lights=count["PTL30-10R0-103B2"]
    led=lights*2.31
    ref=lights*.625+count["PTV09A-4225F-B103"]*1.25+count["PTV09A-4025F-B104"]*.063+.1+1
    calc("LED bank",f"{lights} × 2.31",led,"5.01 V across 2.178 kΩ, rounded up")
    calc("Reference source",f"{lights} × 0.625 + signed and plain tracks + 1.1",ref,
         "−20% tracks, inversion and 1 mA auxiliary reserve, verify source and sink")
    fixed=0
    if count["UA78L05ACDR"]:
        pull=sum(len(x["used"]) for x in pop["channels"]
                 if x["instance"].find("cmp")>=0 or "C2869777" in x["instance"])
        fixed=(6.5+1.13*pull+count["CD74HC221M96"]+count["NOISE2"]*5+
               6*count["V3207D"]+count["2MS1T1B1M2QES-5"]*.5+.5*count["SN74HC132PWR"])
        if count["V3207D"]:
            if round(fixed,6)!=LINE_MA[row["key"].split("-")[1]]:
                raise ValueError("Reconcile delay supply allocation with logicFilter")
            calc("Regulator feed drop","I/1000 × 101",fixed*.101,
                 "At +1% R. Separate instance stress uses this drop with 99 Ω for a conservative power check","V")
            calc("Regulator input margin","11.3 − I/1000 × 101 − 7",4.3-fixed*.101,
                 "Check remaining headroom against rail sag, hot protection and dropout","V")
        calc("Regulator input",f"6.5 + {pull} × 1.13 + timed and socket loads",fixed,
             "Includes 6.5 mA regulator and divider reserve. Noise 5, delay and clock group 6, monostables 1 each and switch 0.5 are allocations"+(". Add 0.5 mA for the latch and RC switching" if count["SN74HC132PWR"] else ""))
        calc("Regulator rise ceiling","12 × regulator input in A × 115",12*fixed*.001*115,
             "Overestimate using full rail input and provisional 115 °C/W","°C")
        calc("Regulator feed loss","(I/1000)² × 101 × 1000",fixed**2*.101,
             "100 Ω +1%, screen against 80 mW","mW")
    a,b,c,m=[count[x] for x in ("OPA4197IPWR","OPA4991IPWR","SSI2164S-TU","TMUX6112PWR")]
    both=6*a+3*b+8*c+.05*m
    calc("Analog IC allocation",f"6 × {a} + 3 × {b} + 8 × {c} + 0.05 × {m}",both,
         "Per rail, counting parked channels. Control current and output loads separate")
    plus=both+count["LM393BIPWR"]+fixed+led+ref+1.2+8
    minus=both+10
    calc("Positive rail","Analog + 1 per comparator package + regulator + lamps + REF load + 1.2 + 8",
         plus,"8 mA for EC, tail, signal networks and nominal loads, verify at extremes")
    calc("Negative rail","Analog + 10",minus,"10 mA for inversion, signed tracks, tail and signal currents")
    calc("Hot hold margin","96 − max(rail estimates)",96-max(plus,minus),
         "Negative means fail at the 80% screen. Even positive margins need hot-load qualification")
    calc("Rack heat allocation","12 × (I+ + |I−|)/1000",12*(plus+minus)/1000,
         "Rail input including protection. Excludes shorts and inrush","W")


def create(record):
    key=record["key"]
    n,v=int(key[1:4]),key.split("-")[1]
    patch,risk,procedure,criterion,transition,simultaneous=CASES[str(n)+v]
    _,exc,source,body,topology,path,timing,startup,reset=DETAIL[n]
    if key=="P046-A":
        source+=". Dual one-shot with Schmitt NAND interlock on brake clear"
        startup+=" Hold both inputs low for at least 1 ms to establish LOCK low."
        reset+=" Return both gates low before testing a new brake after power interruption."
    p=Plan()
    front(p,n,v,record["controls"])
    p.block("excite","engine","analog" if n==49 and v=="Core" else "mixed",exc,
            simultaneous,source)
    p.block("body","engine","mixed" if n!=49 else "analog",body,transition,topology)
    p.edge("excite","body",path,"audio and gain commands")
    if n==46 and v!="Core":
        p.edge("excite","body","BRAKE" if v=="A" else "lowMark and highMark",
               "logic" if v=="A" else "DC reference")
    if n==49:
        p.edge("body","excite","bowV","velocity feedback")
    ENGINES[n](p,v)
    p.pack()
    out=API["expand"](p.plan,{b["id"]:b["board"] for b in p.blocks},key+".csv")
    pop=out["population"]
    for b in p.blocks:
        b["instances"]=[x["id"] for x in pop["needs"] if x["block"]==b["id"]]
    for c in p.controls:
        c["instance"]=out["front"][c["id"]]
    behavior=dict(timing=timing,startup=startup+" Wait ≥0.5 s after both rails settle. No automatic start mute.",
        reset=reset,simultaneous=simultaneous,
        clipping=("Delay clips at the bias-dependent transfer limit. Reduce PICK and EXC first." if n==47 else
                  "Antiparallel diodes compress X and V around a junction drop. Sums can saturate before the output. Reduce drive."),
        inactive=transition+" Empty tips switch to ground. Outputs remain driven.",
        failure=risk+" Disregard output on lost rail, overload or invalid logic.",
        recovery="Remove excess input and shorts. If stuck, power down through discharge, reapply both rails and repeat the start test.",
        impedance="Keep wipers on front and virtual earths, timing and high impedance state nodes on engine. Only conditioned signals and supply references cross.",
        depth_with_cable="Two board roles. 10 mm shoulder, 12 mm nominal stack, allow about 43 mm through mated power and 10 mm bend plus 5 mm uncertainty. Check connector engagement, populated space and cable.",
        processing=("Factory NOISE2 stream near 100 kHz. No host clock, memory, update connector, user processor or ADC/DAC scheduling. Pin 7 internal pink output unused. Verify restart by cycling local 5 V."
                    if n in (47,50) or (n==49 and v=="B") else None))
    row=dict(scope="proposal",version=1,key=key,family=record["family"],hold=True,tests="NOT RUN",
        delta=record["delta"],patch=patch,controls=p.controls,supplemental=[],
        diagram=dict(drawing=key+".md",blocks=p.blocks,edges=p.edges),behavior=behavior,
        experiment=dict(risk=risk,procedure=procedure,criterion=criterion),population=pop,sources=out["sources"],
        analysis=key+".md",calculations=numbers(n,v))
    budget(row)
    check_circuit(row,record)
    API["reconcile"](row,p.plan)
    return row,p.plan


def table(columns,rows):
    def line(cells):
        return "| "+" | ".join(str(c).replace("|","&#124;") for c in cells)+" |"
    return "\n".join([line(columns),"|"+"---|"*len(columns)]+[line(r) for r in rows])


def totals(row):
    pop=row["population"]
    channels=pop["channels"]
    unresolved={l["mpn"] for l in pop["lines"] if any(g["field"]!="assembly" for g in l["gaps"])}
    route=Counter()
    for line in pop["lines"]:
        route[line["assembly"]]+=line["qty"]
    return [len(row["controls"]),pop["fitted"],len(channels),
            sum(len(x["used"]) for x in channels),sum(len(x["unused"]) for x in channels),
            len(pop["links"]),len(unresolved),route["unresolved"],route["hand"],
            *[x["result"] for x in row["calculations"] if x["subject"] in ("Positive rail","Negative rail","Hot hold margin")]]


HEAD=["Front","Fitted","IC","Used","Parked","Pairs","Gaps","Route open","Insert","mA +","mA −","Hot margin"]


def report(row,title):
    k=row["key"]
    n=int(k[1:4])
    main=DETAIL[n][0]
    path=PATHS[n]+"\n"+EXTRA.get(k[2:4]+k.split("-")[1],"")
    diagram=row["diagram"]
    pop=row["population"]
    test=row["experiment"]
    calc={c["subject"]:c["result"] for c in row["calculations"]}
    data=totals(row)
    front=[[c["id"],c["label"],c["function"],c["range"],c["normal"],c["load"],c["lamp"] or " / ".join(c["states"]) or "—"]
           for c in row["controls"]]
    out=[f"# {title} · {k}",row["patch"],"**Physical hold · hardware tests NOT RUN.** "+
         f"[Operating limits](engineering.md) · [Proposed parts]({k}-bom.md) · [Expanded CSV]({k}.csv) · [Index](README.md)",
         table(HEAD,[data]),
         ("**Hot current screen fails.** Revisit protection and load before any physical evaluation." if data[-1]<0 else
          "Current estimate passes the provisional continuous screen only. Verify surge, idle, full drive and temperature."),
         "## Playing surface",table(["Source","Legend","Role in the patch","Span","Default","Loading","Lamp or up / down"],front),
         "## Signal flow","```text\n"+path.rstrip()+"\n```","\n".join(["```mermaid","flowchart LR"]+
            [f'  {b["id"]}["{b["purpose"]}<br/>{b["board"]} · {b["domain"]}"]' for b in diagram["blocks"]]+
            [f'  {e["source"]} -->|"{e["signal"]}"| {e["destination"]}' for e in diagram["edges"]]+["```"]),
         table(["Block","Purpose","Behavior","Implementation"],[[b["id"],b["purpose"],b["behavior"],b["topology"]] for b in diagram["blocks"]]),
         table(["From","To","Signal type","Connector"],[[e["output"],e["input"],e["kind"],e["link"] or "on board"] for e in diagram["edges"]]),
         table(["Link","First","Second","In contact order"],[[l["id"],l["first"],l["second"],", ".join(l["signals"])] for l in pop["links"]]),
         "## State and recovery",table(["Condition","Response"],[[a.replace("_"," ").capitalize(),b] for a,b in row["behavior"].items() if b]),
         "## Worked path",main,
         *([INTERLOCK] if k=="P046-A" else []),
         "Use [the state equations, rail limits and evidence](engineering.md) with the following calculations.",
         table(["Quantity","Calculation","Estimate","Assumption"],[[c["subject"],c["formula"],str(c["result"])+" "+c["units"],c["assumptions"]] for c in row["calculations"]]),
         "## Rejection test","**Risk to rule out.** "+test["risk"],test["procedure"],"**Pass condition.** "+test["criterion"],
         "## Package allocation"]
    rows=[]
    mapping={i:l for l in pop["lines"] for i in l["instances"]}
    for a in pop["channels"]:
        desc=[]
        for group in ("used","unused"):
            desc.extend(ch["slot"]+" "+("parked " if group=="unused" else "")+ch["function"] for ch in a[group])
        rows.append([a["instance"],mapping[a["instance"]]["mpn"],"<br/>".join(desc),", ".join(a["bypass"])])
    out.append(table(["Package","MPN","Channel and function","Bypass"],rows))
    out.extend(["## Sourcing limits","Each route needs process review except the separately counted post-check insertion where listed. Gaps below exclude general assembly. Full source and stress fields accompany every CSV instance."])
    gaps=sorted({(l["mpn"],g["field"],g["consequence"],g["resolve"]) for l in pop["lines"] for g in l["gaps"] if g["field"]!="assembly"})
    out.append(table(["Part","Open field","Risk","Next check"],gaps))
    return "\n\n".join(out)+"\n"


def build(check=False):
    names,catalogue=catalog()
    rows,plans,panel,index=[],{},{},[]
    def save(name,text):
        file=ROOT/name
        if check:
            if file.read_text()!=text:
                raise ValueError("Stale "+name)
        else:
            file.write_text(text)
    for key,identity in catalogue.items():
        if identity["circuit_group"]!="C10":
            continue
        title=names[key[:4]]
        row,plans[key]=create(identity)
        rows.append(row)
        save(key+".md",report(row,title))
        save(key+".csv",API["expanded_csv"](row))
        save(key+"-bom.md",API["table"](row))
        panel[key]=[]
        for c in row["controls"]:
            part,=[l for l in row["population"]["lines"] if c["instance"] in l["instances"]]
            panel[key].append(dict(c,mpn=part["mpn"],order_code=part["order_code"],
                                  proposed_legend=c["label"],source_key=c["id"],source_label=c["id"][1:]))
        index.append([f"[{key}]({key}.md)",title,*totals(row)])
    for name,content in [("records",rows),("recipes",plans),("interfaces",panel)]:
        save(name+".json",json.dumps(content,ensure_ascii=False,indent=2 if name=="interfaces" else None,separators=(",",":"))+"\n")
    save("README.md","""# Resonance · five ways to play a ringing body

Choose a patch to see its signal path, playing states, calculated limits, test and parts. Each row stands alone. A and B each change Core independently. Compact and Play use the same electrical population.

**Physical hold. Hardware tests NOT RUN.** These are proposals for one instrument. A negative hot margin fails the provisional current screen. All positive margins still depend on unqualified loads, supply protection and temperature.

"""+table(["Option","Instrument",*HEAD],index)+"""

Front counts include all jacks. Used and parked count IC sections. Pairs count three-contact inter-board connections. Gaps count unique part numbers with evidence or role questions beyond assembly. Route open and Insert count individual parts. Rail figures are positive magnitudes in mA and hot margin is relative to 96 mA.

* [Engineering assumptions and candidate review](engineering.md) cover the recurring circuit, component decisions and next checks.
* [Interface manifest](interfaces.json) maps every source key to a proposed legend and part. Switch states are up then down. No extra controls, rods or programming interface.
* [Plans](recipes.json) list obligations before expansion. [Records](records.json) hold independent version objects including full proposed populations. Each version CSV has one row per physical item. Never multiply by the repeated group quantity.
* From the project root run `python3 -B -m prototype.C10.build` to regenerate and `python3 -B -m prototype.C10.test` to check locally. Run the shared circuit checks separately.
""")
    print("Checked" if check else "Wrote",len(rows),"versions,",sum(x["population"]["fitted"] for x in rows),"individual obligations")


if __name__=="__main__":
    build("--check" in sys.argv)
