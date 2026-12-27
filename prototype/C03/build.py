"""Generate only this group's proposals. Run as python3 -B -m prototype.C03.build."""
import argparse
from collections import Counter
import json
from pathlib import Path
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from prototype.C01.interface import finish
from prototype.C01.parts import API
from .interface import surface
from .cells import Clock
from .engines import ENGINES
from .studies import CASES, story

ROOT = Path(__file__).resolve().parent
TIME = {
    11:"Start one erase aperture per beat and allow only one displaced hit",
    12:"Compare rising edges and divide the oscillator",
    13:"Remember each voice and reduce all four flags to one cue",
    14:"Separate measurement, loading and expiry",
    15:"Count residues and arbitrate decisions"
}
TECH = {
    11:"Rising current ramp, sampled target and three bounded crossing tests",
    12:"Switched loop memory, follower and differential error buffer",
    13:"Inverted rate control, charging capacitor and biased delay comparators",
    14:"Independent recording and playback capacitors, buffered sampled duration and limit comparators",
    15:"SPST voltage gates, virtual-earth mean, unity inverter and biased threshold detector"
}
CPU = ("RP2354B on rack-derived 3.2 V. 12 MHz crystal, target 48 MHz system. Reserve 128 KiB of 2 MB flash and "
       "8 KiB of 520 kB SRAM including a 32 × 16 byte event queue. Timestamp to 1 µs, allow 480 cycles per "
       "10 µs tick. Overflow or missed decision mutes, flushes and requires reset. No ADC or DAC, conversion "
       "stays analog. Keep unused inputs pulled. GP4 CLK, GP5 RESET, GP8…11 SEL2/3/5/7, GP12 THRESHOK, "
       "GP14 BASE, GP15 HIT. Allow 0.5 s at boot. Use target-level SWD readback, RUN for reset, BOOT held "
       "through reset for recovery. No firmware supplied. ")


def calc(row, title, formula, result, units, assumption):
    row["calculations"].append(dict(subject=title,formula=formula,result=round(result,5),
                                    units=units,assumptions=assumption))


def budget(row,s):
    counts = Counter()
    for line in row["population"]["lines"]:
        counts[line["order_code"]] += line["qty"]
    inputs = sum(c["role"]=="input" and c["id"]!="iMOVE" for c in row["controls"])
    lamps = counts["C17590043"]
    pulls = counts["C908280"] + sum(n["id"].endswith("pull") and "5V to " in n["terminals"]
                                   and "contact" not in n["terminals"] for n in row["population"]["needs"])
    light = 2.42*lamps
    ref = .625*lamps + .063*counts["C5830005"] + 1.1
    analog = 6*counts["C2057327"] + .05*counts["C2673384"] + 12*counts["584-AD734ANZ"]
    logic = 7 + 1.13*inputs + .54*pulls + (4 if s==12 else 2)
    compare = counts["C2869777"]
    cpu = 18 if s==15 else 0
    plus = analog + compare + logic + ref + light + cpu + 1.2 + 6
    minus = analog + 8
    if s==15:
        calc(row,"Converter boot stress",f"{plus:g} − 18 + 60",plus+42,"mA",
             "100 mA after conversion and 10 mA reserve at the rack. Above 96 mA and excludes capacitor charging")
    calc(row,"Lamp allowance",f"{lamps} × 2.42",light,"mA","5.25 V / 2.178 kΩ rounded up, includes tracking indicator")
    calc(row,"Reference load",f"{lamps} × 0.625 + {counts['C5830005']} × 0.063 + 1.1",ref,"mA",
         "All tracks included even when driven by followers, plus inverter and bias reserve")
    calc(row,"Logic feed",f"7 + {inputs} × 1.13 + {pulls} × 0.54 + {4 if s==12 else 2}",logic,"mA",
         "Regulator overhead, input collectors, local collector and contact pulls, divider and switching allowance")
    calc(row,"Positive rail",f"{analog:g} + {compare} + {logic:g} + {ref:g} + {light:g} + {cpu} + 1.2 + 6",
         plus,"mA","Dual-rail ICs including any divider, comparator packages, logic, reference load, lamps, processor input, reference IQ and remaining signal loads")
    calc(row,"Negative rail",f"{analog:g} + 8",minus,"mA","Dual-supply packages plus inversion and sinking allowance")


def build(identity):
    key = identity["key"]
    s,v = int(key[1:4]),key.split("-")[1]
    purpose, topology, timing, startup, reset, simultaneous, clipping, idle = story(key)
    patch,risk,procedure,criterion,*worked = CASES[key]
    b = Clock()
    b.block("rack","engine","power","Protect and distribute rack power",
            "Generate logic and bipolar references","Shrouded header, diodes, fuses, filtering, regulator and precision reference")
    b.block("hands","front","mixed","Read "+", ".join(c[1:] for c in identity["controls"] if c[0]!="o"),
            "Condition patch inputs and isolate wipers","Track followers, red level lamps and hysteretic receivers")
    b.block("time","engine","mixed",TIME[s],timing,
            {12:"Phase II detector, VCO and toggle chain",15:"Clocked controller and protected receivers"}.get(
                s,"Schmitt qualification, triggered windows and resettable registers"))
    b.block("path","engine","analog",purpose,topology,TECH[s])
    b.block("send","front","analog","Drive "+", ".join(c[1:] for c in identity["controls"] if c[0]=="o"),
            "Isolate each patch load","Dual feedback for CV, local unity feedback for pulses, independent tip limits")
    for r in ("power","logic","threshold","reference"):
        b.call(r,"rack",r)
    b.edge("rack","path","VCC, VEE, 5V, GND, +REF, −REF","supply")
    b.edge("rack","time","VCC, GND, 5V","supply")
    surface(b,s,v,identity["controls"])
    ENGINES[s](b,v)
    b.pack()
    finish(b,identity["controls"])
    out = API["expand"](b.plan,{x["id"]:x["board"] for x in b.blocks},key+".csv")
    for block in b.blocks:
        block["instances"] = [n["id"] for n in out["population"]["needs"] if n["block"]==block["id"]]
    for c in b.controls:
        c["instance"] = out["front"][c["id"]]
    behavior = dict(timing=timing,startup=startup,reset=reset,simultaneous=simultaneous,
                    clipping=clipping,inactive=idle,failure=risk+" Ignore signals under rail loss or overdrive.",
                    recovery="Remove the fault, discharge both supplies, restore both rails and wait 1 s. Repeat reset and the first experiment.",
                    impedance="Keep wipers on front and timing, summing and storage nodes on engine. Check return currents and crossing capacitance.",
                    depth_with_cable="10 mm front offset and 12 mm posts. Estimate 53 mm behind panel with bend. Reserve 5 mm extra pending cable and mate trials.",
                    processing=(CPU+{"A":"GP6 SHIFT.","B":"GP13 LOWOK and GP16 SOFT."}.get(v,"")).strip() if s==15 else None)
    row = dict(scope="proposal",version=1,key=key,family=identity["family"],hold=True,tests="NOT RUN",
               delta=identity["delta"],patch=patch,controls=b.controls,supplemental=[],
               diagram=dict(drawing=key+".md",blocks=b.blocks,edges=b.edges),behavior=behavior,
               experiment=dict(risk=risk,procedure=procedure,criterion=criterion),
               population=out["population"],sources=out["sources"],analysis=key+".md",calculations=[])
    calc(row,*worked)
    budget(row,s)
    check_circuit(row,identity)
    API["reconcile"](row,b.plan)
    return row,b.plan


def group():
    return [build(i) for i in catalog()[1].values() if i["circuit_group"]=="C03"]


def table(titles,rows):
    def line(values):
        return "| "+" | ".join(str(v).replace("|","&#124;") for v in values)+" |"
    return "\n".join([line(titles),line(["---"]*len(titles)),*map(line,rows)])


def summary(row):
    pop = row["population"]
    slots = pop["channels"]
    gaps = sorted({l["order_code"] for l in pop["lines"]
                   if any(g["field"] !="assembly" for g in l["gaps"])})
    holds = sorted({g["field"] for l in pop["lines"] for g in l["gaps"]
                    if g["field"] in ("warm insulation","capture","divider accuracy","current supply route")})
    if row["key"].startswith("P015"): holds.append("boot current")
    if row["key"]=="P013-A": holds.append("near ties")
    if row["key"]=="P011-B": holds.append("charging peaks")
    return [len(row["controls"]),pop["fitted"],len(pop["lines"]),len(pop["links"]),len(slots),
            *[sum(len(d[field]) for d in slots) for field in ("used","unused","bypass")],
            *[c["result"] for c in row["calculations"][-2:]],", ".join(gaps+holds) or "—"]


def report(row,title):
    from .studies import DETAIL, LIMITS
    key = row["key"]
    study = int(key[1:4])
    diagram,pop,exp = row["diagram"],row["population"],row["experiment"]
    flow = ["```mermaid","flowchart LR"]
    for b in diagram["blocks"]:
        flow.append(f'  {b["id"]}["{b["board"]} · {b["id"]} · {b["domain"]}"]')
    paths = {}
    for e in diagram["edges"]:
        paths.setdefault((e["source"],e["destination"],e["kind"]),[]).append(e["signal"])
    for (a,b,k),labels in paths.items():
        flow.append(f'  {a} -->|"{", ".join(labels)} · {k}"| {b}')
    flow.append("```")
    stats = summary(row)
    return "\n\n".join([
        f"# {key} · {title}",row["patch"],
        f"**Physical hold · hardware tests NOT RUN.** [Electrical assumptions and source review](evidence.md) · [Grouped parts]({key}-bom.md) · [Expanded CSV]({key}.csv)",
        "## Playing states",
        "Independent change from Core · "+(", ".join(row["delta"]["add"]) or "original control set"),
        table(["Condition","Response"],[(k.replace("_"," ").capitalize(),x) for k,x in row["behavior"].items() if x]),
        "## Signal flow","\n".join(flow),
        table(["Block","Purpose","Behavior","Topology","Parts"],[[b[k] for k in ("id","purpose","behavior","topology")]+[len(b["instances"])] for b in diagram["blocks"]]),
        table(["Crossing","Plug and socket","Contacts in order"],[(x["id"],x["first"]+" ↔ "+x["second"],", ".join(x["signals"]+["NC"]*(3-len(x["signals"])))) for x in pop["links"]]),
        "## Controls and ports","Switch legends run from open to grounded sense. Test lever direction before committing artwork.",
        table(["Source","Legend","Role","Priority","Action","Range","Normal","Load","Lamp or throws","Part"],
              [[c[k] for k in ("id","label","role","priority","function","range","normal","load")]+
               [c["lamp"] or " / ".join(c["states"]) or "—",c["instance"]] for c in row["controls"]]),
        "## Signal path and limiting case",DETAIL[study],LIMITS[key],
        table(["Quantity","Expression","Result","Conditions"],
              [(c["subject"],c["formula"],str(c["result"])+" "+c["units"],c["assumptions"]) for c in row["calculations"]]),
        "## Rejection experiment",exp["risk"],exp["procedure"],"Proposed pass condition · "+exp["criterion"],
        "## Physical package ledger",
        f"{stats[1]} proposed parts, {stats[2]} groups with open assembly, {stats[3]} mate pairs. Revisit these codes and open qualification items · {stats[-1]}. See CSV for exact fields and resolutions.",
        table(["Instance","Allocated sections","Parked sections","Bypass"],
              [[x["instance"]]+[" · ".join(q["slot"]+" "+q["function"] for q in x[k]) or "—" for k in ("used","unused")]+
               [", ".join(x["bypass"])] for x in pop["channels"]])])+"\n"


def generate(check):
    def write(name,text):
        path = ROOT/name
        if check:
            if path.read_bytes()!=text.encode():
                raise ValueError("Regenerate "+name)
        else:
            path.write_bytes(text.encode())

    names = catalog()[0]
    records,plans,interfaces,index = [],{},{},[]
    for row,plan in group():
        key = row["key"]
        records.append(row)
        plans[key] = plan
        write(key+".csv",API["expanded_csv"](row))
        write(key+"-bom.md",API["table"](row))
        write(key+".md",report(row,names[key[:4]]))
        parts = {c:l for l in row["population"]["lines"] for c in l["controls"]}
        interfaces[key] = [dict(**c,mpn=parts[c["id"]]["mpn"],code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        index.append([f"[{key}]({key}.md)",names[key[:4]]]+summary(row))
    for name,data in (("records",records),("recipes",plans),("interfaces",interfaces)):
        write(name+".json",json.dumps(data,indent=1,ensure_ascii=False)+"\n")
    write("README.md","""# Five ways to play time

**Physical hold. All hardware tests NOT RUN.** Choose a version for its patch, timing, controls, signal flow, calculations and quantity-one population. A and B are separate variations. Compact and Play use exactly the same parts for that version. Power figures are continuous estimates in mA. Every group still needs assembly confirmation.

"""+table(["Version","Instrument","Front","Fitted","Groups","Pairs","ICs","Used","Parked","Bypass","+12","−12","Source gaps and holds"],index)+"""

[Engineering and component evidence](evidence.md) · [Full records](records.json) · [Physical obligations](recipes.json) · [Panel handoff](interfaces.json)

The local test includes [timing regressions](review.py) for phase normalization, damped capture, event priority and erase margins. It checks that the known physical counterexamples remain disclosed.

Edit legends and roles in `interface.py` and regenerate the handoff. Keep source keys and direction. Toggle order is open then grounded sense, proposed up then down. Reverse fader track ends on inverted parts. Keep all controls and their lamp functions in each arrangement. No supplemental front devices, socketed devices, alternate populations or DNP parts. Finishing items and leads appear below each parts table.

Run from the repository root. Omit `--check` to regenerate this group.

```sh
python3 -B -m prototype.C03.build --check
python3 -B -m prototype.C03.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C03
```
""")
    print(len(records),"versions,",sum(map(len,interfaces.values())),"controls")


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    generate(parser.parse_args().check)
