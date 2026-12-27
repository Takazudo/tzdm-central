"""Generate all 15 separate proposals. Run from the project root."""
import json
import sys
from collections import Counter
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from prototype.C01.build import table
from .parts import API, ROOT, Study, finish
from .front import panel
from .response import capture, endpoints
from .engines import ENGINES
from .studies import CASES, STORY, DELTA

CPU = ("RP2354B with 12 MHz crystal, 48 MHz target and 1 µs common sampling ticks. "
       "GP4/5 active-low START/BACK. GP40…42 read OPEN, CLOSE, WAIT after 2:1 attenuation at 6 ksamples/s aggregate. "
       "GP8…11 drive EARLY, GOOD, LATE, MISS. Allocate 16 KiB of 520 kB SRAM and 256 KiB of 2 MB flash. "
       "RUN resets, BOOT selects ROM recovery. Use 3.2 V compatible SWD and verify readback. No image or USB supply. ")
OPT = {"A":"GP7 active-low HOLD and GP12 filtered 93.75 kHz PWM.", "B":"GP6 active-low CLEAR."}
TIME = {96:("Reject bounce and gate the impact","Schmitt power-on release, nonretriggerable timer and admission logic where fitted"),
        97:("Decode the maintained TAIL switch","Complementary Schmitt commands to three switches"),
        99:("Separate the listening interval from injection","Schmitt NAND polarity and gap selection")}


def create(i):
    key=i["key"]
    s,v=int(key[1:4]),key.split("-")[1]
    b=Study()
    ids=i["controls"]
    purpose,topology,timing,reset,sim,clip,idle,worked=STORY[s]
    patch,risk,procedure,criterion,subject,formula,result,units,assume=CASES[key]
    delta=DELTA.get(key,"")
    services=["power"]
    rails=["VCC","VEE","GND"]
    if s!=98:
        services.append("reference")
        rails+=["+REF","-REF"]
    logic=s in (96,99) or key=="P097-A"
    if logic:
        services.append("logic")
        rails.append("5V")
    if key=="P096-B":
        services.append("threshold")
        rails.append("CREF")
    b.block("rack","engine","power","Protect the rack and derive "+", ".join(rails),
            "Series rectifiers and resettable fuses before reservoirs","Shrouded entry with "+", ".join(services))
    b.block("hands","front","mixed" if s in (96,99,100) else "analog",
            "Read "+", ".join(c[1:] for c in ids if not c.startswith("o")),
            "Local wiper isolation and switched inputs",{
            96:"FET input, passive pad, variable low pass and subtractive high pass",
            97:"Buffered send, return high pass, polarity and comparison",
            98:"Signed trim, polarity, bridge monitor scaling and residual feedback limiter",
            99:"Two Schmitt integrators, window comparator and independent audio tracks",
            100:"Offset comparators with 3.2 V collectors, Schmitt inverters and buffered tracks"}[s])
    b.block("path","engine","mixed" if s in (96,99,100) else "analog",purpose,(worked+" "+delta).strip(),topology)
    b.block("send","front","analog","Drive "+", ".join(c[1:] for c in ids if c.startswith("o")),
            "No output normals, isolated tips","1.5 kΩ outside fast feedback, tip sensing on slow CV only")
    for r in services:
        b.call(r,"rack",r)
    b.cross("rack","hands","supply",rails)
    b.edge("rack","path",", ".join(rails),"protected supplies")
    b.edge("hands","send","VCC VEE GND","supply")
    if logic:
        b.block("time","engine","logic",TIME[s][0],timing,TIME[s][1])
        b.edge("rack","time","5V GND","supply")
    if s==100:
        b.rear("path","hands","local logic rail",["3V2"])
    panel(b,s,ids)
    ENGINES[s](b,v)
    b.pack()
    finish(b,ids)
    out=API["expand"](b.plan,{p["id"]:p["board"] for p in b.blocks},key+".csv")
    pop=out["population"]
    for block in b.blocks:
        block["instances"]=[n["id"] for n in pop["needs"] if n["block"]==block["id"]]
    for c in b.controls:
        c["instance"]=out["front"][c["id"]]
        if c["role"]=="input":
            assert c["normal"]==out["normals"][c["id"]]
    behavior=dict(timing=timing,startup="Lower levels and ignore output until both rails settle for two seconds, then apply the test signal.",
        reset=reset,simultaneous=(sim+" "+delta).strip(),clipping=clip,inactive=idle,
        failure=risk+" Discard observations made during a short or rail loss.",
        recovery="Remove the fault, discharge, restart and repeat the rejection test with a known source.",
        impedance={
            96:"Front holds the raw piezo, pad and variable pole. Cross buffered treble and GUARD. Return only the timer output to the jack driver.",
            97:"Keep the return capacitor and calibrated faders beside their buffers. Cross audio and position to the VCA receivers. Return both buses at low impedance.",
            98:"Keep FINE and LEVEL on front. Cross matched buffered sources. Preserve short bridge connections on engine and return isolated monitor feeds.",
            99:"Front holds both integrating capacitors. Cross buffered signals and commands. Keep envelope state beside the detector and away from injection.",
            100:"Cross buffered faders into local ADC filters. Carry the 3.2 V Schmitt edges separately from the crystal and output gain stages."}[s],
        depth_with_cable="Two boards. 10 mm front shoulder, 12 mm posts, about 43.3 mm to plug and 53 mm with bend. Allow 5 mm more while cable and mate engagement remain unverified.",
        processing=(CPU+OPT.get(v,"No additional GPIO functions.")) if s==100 else None)
    row=dict(scope="proposal",version=1,key=key,family=i["family"],hold=True,tests="NOT RUN",
        delta=i["delta"],patch=patch,controls=b.controls,supplemental=[],
        diagram=dict(drawing=key+".md",blocks=b.blocks,edges=b.edges),behavior=behavior,
        experiment=dict(risk=risk,procedure=procedure,criterion=criterion),population=pop,sources=out["sources"],
        analysis=key+".md",calculations=[dict(subject=subject,formula=formula,result=result,units=units,assumptions=assume)])
    budget(row,s)
    check_circuit(row,i)
    API["reconcile"](row,b.plan)
    return row,b.plan


def budget(row,s):
    counts=Counter()
    for line in row["population"]["lines"]:
        counts[line["mpn"]]+=line["qty"]

    def calc(subject,formula,result,assumptions,units="mA"):
        row["calculations"].append(dict(subject=subject,formula=formula,result=round(result,4),units=units,assumptions=assumptions))

    parts={ref:line for line in row["population"]["lines"] for ref in line["instances"]}
    if row["key"]=="P098-B":
        values=capture(parts,.0625)
        for label,volts in zip(("First peak","Settled minimum","Settled maximum","100 ms quiet"),values):
            calc(label,"Integrate charge from zero, then exponential release",1000*volts,
                 "100 mV peak at 1 kHz for 1 s, 0.35 V diode example, 10 MHz bandwidth. Model only","mV")
    if s==99:
        span=next(c["range"] for c in row["controls"] if c["id"]=="kFREQ")
        low,high,centre,fraction=endpoints(parts,span)
        calc("Tone low","1 / (2 × 101.5k × 100n)",low,"Ideal ramp at full resistance","Hz")
        calc("Tone high","1 / (2 × 1.5k × 100n)",high,"Ideal ramp at minimum resistance","Hz")
        calc("FREQ at detector centre","100 × (1 − (1/(2 × f × 100n) − 1.5k)/100k)",fraction*100,
             f"Linear nominal travel from low for {centre:.2f} Hz. Confirm with a sweep","%")
    lamps=sum(c["id"].startswith("s") for c in row["controls"])
    light=lamps*2.44
    calc("Lamp allowance",str(lamps)+" × 5.3/2.178",lamps*5.3/2.178,"Peak per positive wiper or clock high. Reserve 2.44 mA per lamp")
    ref={96:2,97:2,98:0,99:2,100:4}[s]
    if ref:
        calc("Reference load limit",str(ref),ref,"Allocation for divider tracks, inverter and bias arms. Verify against 10 mA capability")
    analog={"OPA4197IPWR":6,"OPA2197IDR":3,"OPA1652AIDR":5,"SSI2164S-TU":8,"TMUX6112PWR":.05}
    shared=sum(counts[m]*i for m,i in analog.items())
    calc("Analog packages"," + ".join(f"{counts[m]} × {i:g}" for m,i in analog.items() if counts[m]),
         shared,"Allowance per rail, in order of "+", ".join(m for m in analog if counts[m]))
    logic=0
    if counts["UA78L05ACDR"]:
        logic=7+3+1.2*counts["LM393BIPWR"]
        calc("Logic input","7 + 3 + 1.2 per comparator pair",logic,"Overhead, logic, threshold and pull-ups. Check edges separately")
        calc("Linear heat","11.3 × 7 + 6.3 × (logic input − 7)",11.3*7+6.3*(logic-7),"Filter drop omitted for heat","mW")
    cpu=37 if s==100 else 0
    if cpu:
        calc("Processor rack allocation","4.5 × 50/(10.8 × 0.8) + 10",4.5*50/(10.8*.8)+10,"Round up to 37 mA including 10 mA reserve")
    plus=shared+logic+ref+light+counts["LM393BIPWR"]+cpu+12
    minus=shared+light+12
    calc("Opposed fault","24²/1485",24**2/1485,"Single tip, 1% minimum limit, check duration and temperature","W")
    calc("Positive rail","analog + logic + reference load + lamp reserve + comparator pairs + processor + 12",plus,
         "12 mA for reference IC, signal currents, cables and control networks. Check the sum at full signal")
    calc("Negative rail","analog + lamp reserve + 12",minus,"Includes dark return paths. No positive-only regulator loads")
    assert ref<10 and logic<=20 and max(plus,minus)<120,(row["key"],plus,minus)


def totals(row):
    p=row["population"]
    ch=p["channels"]
    gaps=sorted({l["mpn"] for l in p["lines"] for g in l["gaps"]
                 if g["field"] in ("manufacturer evidence","supplier suffix","suffix")})
    return [len(row["controls"]),p["fitted"],len(ch),sum(len(a["used"]) for a in ch),
            sum(len(a["unused"]) for a in ch),len(p["links"]),len(p["lines"]),len(gaps),
            *(c["result"] for c in row["calculations"][-2:])],gaps


def render(row,title):
    k=row["key"]
    p=row["population"]
    blocks=row["diagram"]["blocks"]
    view={}
    for e in row["diagram"]["edges"]:
        view.setdefault((e["source"],e["destination"],e["kind"]),[]).append(e["signal"])
    drawing=["```mermaid","flowchart LR"]+[f'  {x["id"]}["{x["board"]} · {x["id"]} · {x["domain"]}"]' for x in blocks]
    for (a,z,domain),signals in view.items():
        drawing.append(f'  {a} -->|"{", ".join(dict.fromkeys(signals))} · {domain}"| {z}')
    drawing.append("```")
    exp=row["experiment"]
    count,gaps=totals(row)
    return "\n\n".join([f"# {k} · {title}",row["patch"],
        f"**Physical hold · tests NOT RUN.** [Circuit equations and limits](engineering.md#{k[:4].lower()}) · [BOM]({k}-bom.md) · [Expanded CSV]({k}.csv)",
        next(b["behavior"] for b in blocks if b["id"]=="path"),
        "## Signal path","\n".join(drawing),
        table(["Block","Purpose","Implementation","Instances"],[[b["id"],b["purpose"],b["topology"],len(b["instances"])] for b in blocks]),
        table(["Link","Mates","Contacts"],[[l["id"],l["first"]+" ↔ "+l["second"],", ".join(l["signals"]+["NC"]*(3-len(l["signals"])))] for l in p["links"]]),
        "## Conditions and response",table(["Condition","Response"],[[name.replace("_"," ").capitalize(),detail] for name,detail in row["behavior"].items() if detail]),
        "## Panel interface","Each legend retains the source ID and role. Switch order follows throws 3 then 1. Check physical orientation on a sample.",
        table(["ID","Legend","Role","Priority","Action","Span","Normal","Load","States or lamp","Part"],
              [[c[f] for f in ("id","label","role","priority","function","range","normal","load")]+[" → ".join(c["states"]) or c["lamp"] or "—",c["instance"]] for c in row["controls"]]),
        "## Calculated limits",table(["Quantity","Expression","Result","Conditions"],
              [[c["subject"],c["formula"],str(c["result"])+" "+c["units"],c["assumptions"]] for c in row["calculations"]]),
        "## Rejection test",exp["risk"],exp["procedure"],"Proposed acceptance — "+exp["criterion"],
        "## Package audit",f"{count[1]} proposed instances across {count[6]} assembly-unconfirmed groups. Open manufacturer or suffix evidence covers "+", ".join(gaps)+". See the CSV for consequences, remaining gaps and next checks.",
        table(["Package","Assigned sections","Parked sections","Bypass"],
              [[a["instance"]]+[" · ".join(q["slot"]+" "+q["function"] for q in a[j]) or "—" for j in ("used","unused")]+[", ".join(a["bypass"])] for a in p["channels"]]),
        "## Outside the fitted count",table(["Class","Item","Count"],[[e["category"],e["description"],e["qty"]] for e in p["extras"]])])+"\n"


def main(check):
    names,identities=catalog()
    rows,plans,overview,manifest=[],{},[],{}

    def save(name,content):
        path=ROOT/name
        if check:
            if path.read_bytes()!=content.encode():
                raise ValueError(name+" differs")
        else:
            path.write_text(content,encoding="utf-8")
    for i in identities.values():
        if i["circuit_group"]!="C20":
            continue
        row,plan=create(i)
        key=row["key"]
        rows.append(row)
        plans[key]=plan
        title=names[key[:4]]
        save(key+".csv",API["expanded_csv"](row))
        save(key+"-bom.md",API["table"](row))
        save(key+".md",render(row,title))
        parts={c:l for l in row["population"]["lines"] for c in l["controls"]}
        manifest[key]=[dict(**c,mpn=parts[c["id"]]["mpn"],code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        overview.append([f"[{key}]({key}.md)",title]+totals(row)[0])
    for name,data in (("records",rows),("recipes",plans),("interfaces",manifest)):
        save(name+".json",json.dumps(data,ensure_ascii=False,indent=1)+"\n")
    save("README.md","""# Interfaces and tests

Separate a knock from a scrape, bring a pedal back to rack level, listen to a processing error, follow a test burst or sort responses by delay. Each version below opens its playing instructions, circuit, test and full proposed parts.

**Physical hold · hardware tests NOT RUN.** Each row describes one instrument with either front. Both alternatives start independently from Core. Fitted counts physical items. Used and parked count IC sections. Pairs count complete links. Groups count BOM rows, all awaiting assembly qualification. Open counts distinct MPNs with manufacturer or suffix gaps. Rail allocations are mA before faults or inrush.

"""+table(["Version","Instrument","Front","Fitted","ICs","Used","Parked","Pairs","Groups","Open","+12","−12"],overview)+"""

The [engineering notes](engineering.md) explain gain, timing, fault limits and remaining experiments. The [candidate register](evidence.md) separates identity evidence from proposed use. [Interface manifest](interfaces.json) maps immutable IDs to editable labels and parts. Each [expanded record](records.json) is self-contained with its own sources and obligations from the [independent plans](recipes.json). Count physical CSV rows once, even when the grouped quantity repeats.

Edit the local source modules and run the first command without `--check` to rebuild these projections.

```sh
python3 -B -m prototype.C20.build --check
python3 -B -m prototype.C20.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C20
```
""")
    print(len(rows),"versions,",sum(len(x["controls"]) for x in rows),"interface mappings")


if __name__=="__main__":
    main(sys.argv[1:]==["--check"])
