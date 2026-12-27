"""Generate the stand-alone C02 proposals. Run as a module from the project root."""
import json
import sys
from collections import defaultdict
from pathlib import Path
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from prototype.C01.parts import API, Build
from prototype.C01.build import table
from . import surface, storage, logic, studies, limits

ROOT=Path(__file__).resolve().parent
ENGINES={
    6:(storage.sort,"Rank four held notes","Guarded samples, four scaled ADC branches and one-hot analog replay"),
    7:(storage.peak,"Record the closing interval","Alternating precision peak paths, write bus, four analog stores and buffered gain readback"),
    8:(logic.fork,"Choose the departing route","Parallel level and threshold selectors with a sampled LM393B decision"),
    9:(logic.fingerprint,"Add selected weights","Four independently gated and buffered weights into a resistive mean"),
    10:(logic.grid,"Transpose a column by a row","Protected one-of-three selectors, two followers and a half-sum buffer")
}
CHANGES={
    "P006-A":"Add four independent reverse read switches and OPP follower.",
    "P006-B":"Add eight source switches ahead of storage and four external followers.",
    "P007-A":"Compare ENV to THRESH and reconstruct captured duty through two poles and a gain stage.",
    "P007-B":"Return REPLAY for a front crossfade. Split RAW ahead of the detector.",
    "P008-A":"Offset and attenuate both decision inputs, selecting external or self comparison.",
    "P008-B":"Feed a second edge request to both next-bit masks. Sample the settled zero address on JUDGE. Gate the retained arrival bit with WINDOW for HOME.",
    "P009-A":"Clock the match token and XOR it into DATA ahead of the first D input.",
    "P009-B":"Average agreement voltages, compare with MIN and latch the result.",
    "P010-A":"Distribute a third request to both enable registers and capture MOVE separately.",
    "P010-B":"Sense the unloaded half-sum with a comparator and latch HIGH."
}


def create(identity):
    key=identity["key"]
    s,v=int(key[1:4]),key.split("-")[1]
    ids=identity["controls"]
    engine,purpose,topology=ENGINES[s]
    patch,transition,risk,procedure,criterion,worked=studies.CASES[key]
    if key=="P008-B":
        procedure+=" From V2, V3 and V4 assert RESET early, midway and late in WINDOW. Force address clear ahead of timer clear. Hold CLK high across release."
        criterion+=" No new HOME edge on reset assertion or release. Permit an existing HOME pulse to end early. Require a fresh event before the next report."
    if s==9:
        procedure+=" Set NOW and AGE2 to 5 V and the others to zero. With target 0101, clock 0 into 1010. Scope the CV tip and MATCH simultaneously at 0, 1 and 10 nF. Clear during SETTLE and repeat with clock held high through release."
        criterion+=" For this transition CV must be within 40 mV of zero by the first MATCH rise. Assert once after the settling interval. CLEAR cancels the pending report without replay on release."
    b=Build()
    for name in ("power","logic","threshold"):
        b.call(name,"rack",name)
    if s!=7 or v=="A": b.call("reference","hands","reference")
    pins=engine(b,v)
    surface.surface(b,s,v,ids)
    conditions=limits.behavior(s,v,pins)
    b.block("rack","engine","power","Protect both rails and derive timing supplies",
        "Provide ±11.3 V design headroom, local 5 V and CREF","Shroud, series protection, PTCs, reservoirs, regulator and filtered divider")
    b.block("hands","front","mixed","Read "+", ".join(c[1:] for c in ids if c[0]!="o"),
        "Ground empty tips, sense movements and drive integral lamps","Gate comparators, track followers and isolated LED feedback")
    b.block("time","engine","mixed" if pins else "logic",{6:"Freeze and sort",7:"Separate writes from playback",8:"Commit a branch",9:"Shift and compare",10:"Collect axis edges"}[s],conditions["timing"],
        "Rack controller with local clock, bypass, service and reset" if pins else
        "Schmitt edge conditioning, request registers and delayed strobe. "+{
            8:"Two-bit next-state NAND network",9:"Four history registers, XOR comparison, independent settling shot and rising-edge ready register",10:"Dual modulo-three counters"}[s])
    b.block("path","engine","analog",purpose,transition,(topology+". "+CHANGES.get(key,"")).strip())
    b.block("send","front","analog","Drive "+", ".join(c[1:] for c in ids if c.startswith("o")),
        "Individually isolate the tips from the internal decision paths","One split-feedback amplifier per output")
    b.edge("rack","path","VCC, VEE, GND, 5V","rails")
    b.edge("rack","time","VCC, 5V, GND","power")
    b.pack()
    raw=API["expand"](b.plan,{a["id"]:a["board"] for a in b.blocks},key+".csv")
    pop=raw["population"]
    for a in b.blocks:
        a["instances"]=[n["id"] for n in pop["needs"] if n["block"]==a["id"]]
    for c in b.controls: c["instance"]=raw["front"][c["id"]]
    row=dict(scope="proposal",version=1,key=key,family=identity["family"],hold=True,tests="NOT RUN",
        delta=identity["delta"],patch=patch,controls=b.controls,supplemental=[],
        diagram=dict(drawing=key+".md",blocks=b.blocks,edges=b.edges),behavior=conditions,
        experiment=dict(risk=risk,procedure=procedure,criterion=criterion),population=pop,sources=raw["sources"],
        analysis=key+".md",calculations=[])
    row["calculations"]=limits.calculate(row,s,v,worked)
    check_circuit(row,identity)
    API["reconcile"](row,b.plan)
    return row,b.plan


def totals(r):
    p=r["population"]
    channels=p["channels"]
    missing=sorted({l["mpn"] for l in p["lines"] if any(g["field"]=="manufacturer evidence" for g in l["gaps"])})
    return [len(r["controls"]),p["fitted"],len(p["lines"]),len(channels),
            sum(len(x["used"]) for x in channels),sum(len(x["unused"]) for x in channels),
            len(p["links"]),len(missing),sum(l["qty"] for l in p["lines"] if l["assembly"]=="unresolved"),
            *[q["result"] for q in r["calculations"][-2:]]],missing


def report(r,title):
    k=r["key"]
    p=r["population"]
    exp=r["experiment"]
    flow=r["diagram"]
    links=defaultdict(list)
    for e in flow["edges"]: links[e["source"],e["destination"],e["kind"]].append(e["signal"])
    drawing=["```mermaid","flowchart LR"]
    for a in flow["blocks"]:
        drawing.append(f'  {a["id"]}["{a["board"]} · {a["purpose"]}"]')
    for (src,dest,kind),names in links.items():
        drawing.append(f'  {src} -->|"{kind} · {", ".join(names)}"| {dest}')
    drawing.append("```")
    counts,missing=totals(r)
    delta=", ".join(r["delta"]["add"])
    headings=["ID","Legend","Role","Action","Priority","Range","Normal","Load","Throws or lamp","Part ID"]
    assignments=[[c["id"],c["label"],c["role"],c["function"],c["priority"],c["range"],c["normal"],c["load"],
        " / ".join(c["states"]) or c["lamp"] or "—",c["instance"]] for c in r["controls"]]
    scope="Independent change from Core adding "+delta+"." if delta else "Base instrument."
    sections=[f"# {k} · {title}",r["patch"],scope+" Same population for Compact and Play. Physical hold. Hardware tests NOT RUN.",
        f"[Engineering assumptions and evidence](engineering.md) · [Grouped population]({k}-bom.md) · [One row per part]({k}.csv)",
        "## Event and operating states",next(a["behavior"] for a in flow["blocks"] if a["id"]=="path"),
        table(["Condition","Response"],[(q.replace("_"," ").capitalize(),x) for q,x in r["behavior"].items() if x]),
        "## Signal flow","\n".join(drawing),
        table(["Block","Board","Domain","Purpose","Topology","Parts"],[(a["id"],a["board"],a["domain"],a["purpose"],a["topology"],len(a["instances"])) for a in flow["blocks"]]),
        table(["Link","Mates","Contacts"],[(x["id"],x["first"]+" ↔ "+x["second"],", ".join(x["signals"]+["NC"]*(3-len(x["signals"])))) for x in p["links"]]),
        "## Player interface","Switch meanings follow open then grounded sense. Verify actual lever travel. Continuous knobs have no detent. Printed labels retain their source names.",
        table(headings,assignments),"## Calculated path and limits",
        table(["Quantity","Calculation","Result","Basis"],[(q["subject"],q["formula"],str(q["result"])+" "+q["units"],q["assumptions"]) for q in r["calculations"]]),
        "## Experiment",exp["risk"],exp["procedure"],"Proposed acceptance — "+exp["criterion"],
        "## Physical obligations",
        f"{counts[1]} instances in {counts[2]} groups. {counts[3]} packages with {counts[4]} active and {counts[5]} parked sections. {counts[6]} connector pairs. {counts[8]} instances await assembly confirmation. Open exact manufacturer evidence for "+", ".join(missing)+". See CSV for further role, pin and qualification gaps.",
        table(["Package","Used terminal groups","Unused state","Bypass"],[[x["instance"]]+[" · ".join(z["slot"]+" "+z["function"] for z in x[t]) or "—" for t in ("used","unused")]+[", ".join(x["bypass"])] for x in p["channels"]])]
    return "\n\n".join(sections)+"\n"


def main(check):
    def save(name,data):
        if not isinstance(data,str): data=json.dumps(data,ensure_ascii=False,indent=1)+"\n"
        target=ROOT/name
        if check:
            if target.read_bytes()!=data.encode(): raise ValueError("Regenerate "+name)
        else: target.write_bytes(data.encode())
    names,ids=catalog()
    rows,plans,manifest,summary=[],{},{},[]
    for k,i in ids.items():
        if i["circuit_group"]!="C02": continue
        r,plans[k]=create(i)
        rows.append(r)
        parts={c:l for l in r["population"]["lines"] for c in l["controls"]}
        manifest[k]=[dict(**c,mpn=parts[c["id"]]["mpn"],code=parts[c["id"]]["order_code"]) for c in r["controls"]]
        title=names[k[:4]]
        save(k+".csv",API["expanded_csv"](r))
        save(k+"-bom.md",API["table"](r))
        save(k+".md",report(r,title))
        summary.append([f"[{k}]({k}.md)",title,*totals(r)[0]])
    save("records.json",rows)
    save("recipes.json",plans)
    save("interfaces.json",manifest)
    save("README.md","""# Step memory · chords, accents, routes, patterns and intervals

Each instrument starts with a patch. Follow its link to the state table, signal paths, controls, calculation, experiment, package allocation and quantity-one parts list. A and B each change Core independently. Both proposed fronts share one population per version.

**Physical hold. Hardware tests NOT RUN.** Rail figures are estimated continuous mA. Open counts distinct MPNs with missing manufacturer evidence. Route counts individual parts awaiting assembly acceptance. Other gaps remain in the expanded CSV and [candidate notes](engineering.md).

"""+table(["Version","Instrument","Controls","Parts","Groups","ICs","Used","Parked","Pairs","Open","Route","+12","−12"],summary)+"""

[Interface manifest](interfaces.json) carries the stable IDs, editable legends and proposed parts for both fronts. Edit the assignments in [surface.py](surface.py) before rebuilding. [Functional obligations](recipes.json) expand into [complete version records](records.json). Inspect one CSV per version and count its rows once each, even where the group quantity repeats.

From the repository root run `python3 -B -m prototype.C02.build --check` for byte comparison or omit the flag to rebuild. Run `python3 -B -m prototype.C02.test`, `python3 prototype/circuit-tools/test.py` and `python3 prototype/shared/check.py --circuit C02`. The builder imports the reviewed step-memory package allocator and finishing hardware helper read-only. The logic, analog obligations, operating decisions and experiments here are local.
""")
    print(len(rows),"versions",sum(len(r["controls"]) for r in rows),"controls",sum(r["population"]["fitted"] for r in rows),"individual obligations")


if __name__=="__main__":
    main(sys.argv[1:]==["--check"])
