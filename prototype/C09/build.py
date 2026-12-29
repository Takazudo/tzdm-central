"""Run python3 -B -m prototype.C09.build [--check] from the project root."""
from collections import Counter
import json
import sys
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from .parts import Circuit, API, ROOT
from .front import surface
from .engines import splice, pair, ladder, imprint, slope

ENGINES = {41:splice,42:pair,43:ladder,44:imprint,45:slope}


def construct(identity):
    b = Circuit(identity)
    surface(b)
    ENGINES[b.idx](b)
    b.pack()
    key = identity["key"]
    boards = dict(rack="engine", hands="front", send="front", path="engine", time="engine")
    out = API["expand"](b.plan,boards,key+".csv")
    return b,out


def budget(b,pop):
    count = Counter()
    for item in pop["lines"]:
        count[item["mpn"]] += item["qty"]
    n = count["PTL30-10R0-103B2"]
    ref = .625*n + .063*count["PTV09A-4025F-B104"] + 1.25*count["PTV09A-4225F-B103"] + 1.1
    light = n * 2.31 + (.46 if b.idx==45 else 0)
    logic = 0 if not b.logic else 9 + .53*len(b.jobs["path","cmp"]) + 1.13*int(b.idx==44 and b.v=="B")
    dual = sum(count[part]*unit for part,unit in (
        ("OPA4197IPWR",6),("OPA4191IPWR",1),("AD633ARZ",6),("SSI2164S-TU",8),("TMUX6112PWR",.05),("LM13700MX/NOPB",5)))
    cmp = count["LM393BIPWR"]
    lift = 2 if b.idx==44 else 0
    if lift:
        b.number("Comparator dividers","8 × 12 V / 50.949 kΩ",8*12/50.949,"mA",
                 "Round up to 2 mA for eight VCC arms, ignoring the positive sense voltages")
    plus = dual + light + ref + 1.2 + logic + cmp + 6 + lift
    minus = dual + 8
    b.number("Positive reference",f"{n} × .625 + {count['PTV09A-4025F-B104']} × .063 + {count['PTV09A-4225F-B103']} × 1.25 + 1.1",
             ref,"mA","Pessimistic full track loads including signal pots, inverter and 1 mA local allocation")
    b.number("Integral lamps",f"{n} × 2.31"+(" + 0.46" if b.idx==45 else ""),light,"mA","5.01 V on 2.178 kΩ, allow 6 V on RASP")
    b.number("5 V feed",f"9 + {len(b.jobs['path','cmp'])} × .53 + gate allowance" if b.logic else "No regulator",
             logic,"mA","7 mA regulator, 2 mA switching and control reserve, collector loads and optional HOLD gate")
    b.number("Positive rail",f"{dual:g} + {light:g} + {ref:g} + 1.2 + {logic:g} + {cmp} + 6"+(" + 2" if lift else ""),plus,"mA",
             "Dual supply packages, lamps, tracks, reference IQ, logic, comparator packages" + (", drive reserve and sense arms" if lift else " and drive reserve"))
    b.number("Negative rail",f"{dual:g} + 8",minus,"mA","Dual supply packages and sink reserve")
    return plus,minus


def record(identity):
    from .studies import PATH, CASES
    key = identity["key"]
    b,out = construct(identity)
    purpose, behavior, topology, timing, startup, simultaneous, clipping, inactive = PATH[b.idx]
    patch, change, risk, test, criterion = CASES[key]
    if b.idx==41:
        test += (" At 80 and 250 Hz interrupt the timing waveform after a valid edge with WIDTH full, "
                 "W-CV at +5 V and each SOFT extreme. Keep B distinct from the resting A voltage. "
                 "Restore each frequency after 100 ms of silence on the timing input.")
        criterion += (" By 19 ms from the last READ, require WINDOW low and JOIN within 1% of loaded A "
                      "for a 3 V test level. Require no extra EDGE while idle and valid edits on the third restored arrival.")
    if b.idx==44:
        test += (" Repeat on all four bands with negative, zero and positive excursions. Scope both comparator pins, "
                 "STOP, charge enable and the live store from startup through five release constants.")
        criterion += (" Require a minimum 15 ms STOP, less than 0.1% residual initial charge, no attack on "
                      "negative or zero input, reliable opening at 0.30 V above the store and monotone release. "
                      "Keep both sensed pins between ground and VCC minus 2 V on valid rails.")
    b.block("path","engine","mixed" if b.logic else "analog",purpose,behavior+" "+change,topology)
    pop = out["population"]
    for block in b.blocks:
        block["instances"] = [n["id"] for n in pop["needs"] if n["block"]==block["id"]]
    for c in b.controls:
        c["instance"] = out["front"][c["id"]]
    plus,minus = budget(b,pop)
    assert max(plus,minus)<96 and b.math[-5]["result"]<10 and b.math[-3]["result"]<20
    b.number("Hot rail margin","96 − max(positive, negative)",96-max(plus,minus),"mA",
             "Continuous screen only. Recheck hot PTC resistance and combined faults")
    states=dict(timing=timing,startup=startup,reset=("Loss clears the timing registers. STOP clears the stores. " if b.idx==41 else "Power cycle only. ")+change,
        simultaneous=simultaneous, clipping=clipping,inactive=inactive,failure=risk,
        recovery="Remove fault, discharge both reservoirs, reapply both rails and repeat startup with outputs muted. Verify steady state before patching.",
        impedance="Keep timing, storage and summing nodes on the engine. Raw wipers terminate on the front. Only driven signals cross with their listed returns.",
        depth_with_cable="10 mm shoulder, 12 mm stack, estimated 43.3 mm through plug. Reserve 53…58 mm including bend. Engagement and cable unknown.",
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
    return [len(row["controls"]),p["fitted"],len(ch),sum(len(a["used"]) for a in ch),
            sum(len(a["unused"]) for a in ch),len(p["links"]),len(gaps),
            sum(l["qty"] for l in p["lines"] if l["assembly"]=="unresolved"),
            *[round(m["result"],2) for m in row["calculations"][-3:-1]]]


def report(row,title):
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
        if i["circuit_group"]!="C09":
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
    save("README.md","""# Timbre · five ways to reshape a sound

Follow a version to its playing states, signal path, controls, limiting calculations, package table and rejection experiment. Each row describes one instrument. A and B independently change Core. Compact and Play use the same population.

**Physical hold. Hardware tests NOT RUN.** Rail estimates are continuous mA. Open counts distinct MPNs with unresolved questions beyond assembly. Route counts individual parts awaiting process confirmation. Neither number describes stock.

"""+table(["Study","Name","Front","Fitted","IC","Used","Parked","Pairs","Open","Route","+12","−12"],summary)+"""

[Engineering notes and reuse limits](engineering.md) · [Interface manifest](interfaces.json) · [Version records](records.json) · [Recipe plans](recipes.json)

Edit labels and electrical assignments in `front.py`. The first letter of the source ID fixes the role. Every CSV row represents one instance. Count the group quantity only once in the grouped list. All figures describe proposals separate from the module catalog.

Run from the repository root. Omit `--check` on the first command to regenerate this directory's reports and data.

```sh
python3 -B -m prototype.C09.build --check
python3 -B -m prototype.C09.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C09
```
""")
    print(len(rows),"versions,",sum(len(r["controls"]) for r in rows),"controls")


if __name__=="__main__":
    main(sys.argv[1:]==["--check"])
