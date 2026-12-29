"""Expand independent plans, calculate loads, then emit review records."""
from collections import Counter
import json
import sys
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from prototype.C09.build import table, counts
from .parts import Circuit, API, ROOT
from .front import surface
from .engines import ghost, share, tide, balance, cycle

ENGINES = {86:ghost,87:share,88:tide,89:balance,90:cycle}


def construct(identity):
    b = Circuit(identity)
    surface(b)
    ENGINES[b.idx](b)
    b.pack()
    boards = dict(rack="engine", hands="front", send="front", path="engine", time="engine")
    return b, API["expand"](b.plan,boards,identity["key"]+".csv")


def budget(b,pop):
    count = Counter()
    for line in pop["lines"]:
        count[line["mpn"]] += line["qty"]
    n = count["PTL30-10R0-103B2"]
    signed = count["PTV09A-4225F-B103"]
    overhead = 1.1 + (.12 if b.idx==87 else .03 if b.idx==88 and b.v=="B" else 0)
    ref = .625*n + .063*count["PTV09A-4025F-B104"] + 1.25*signed + overhead
    light = n*2.45
    logic = 0 if not b.logic else 9 + .54*len(b.jobs["path","cmp"]) + 1.35*b.gated
    loads = [count[x] for x in ("OPA4197IPWR","OPA4191IPWR","SSI2164S-TU","TMUX6112PWR")]
    dual = sum(n*i for n,i in zip(loads,[6,1,8,.05]))
    cmp = count["LM393BIPWR"]
    # Cover detector pull-downs, comparator level translation, dividers, VCA drive and cable loads.
    drive = {86:13,87:9,88:11,89:14,90:11}[b.idx]
    if b.idx==87:
        # Sink the TIA feedback and return currents, servo excess and VC load.
        drive += 1.4
    if b.idx==88 and b.v=="B":
        drive += 1
    plus = dual + light + ref + 1.2 + logic + cmp + drive
    minus = dual + drive + 1.25*signed + light
    b.number("Cable divider","100 / (100 + 1.5)",100/101.5,"ratio","100 kΩ receiver. Capacitive pole at 1 nF is above 106 kHz. DC contour outputs sense the tip")
    b.number("Opposed fault","24²/1485",576/1485,"W","1% low 1206 limit. Single 12 V ground short draws ≤8.09 mA in this model")
    b.number("Dual rail packages"," + ".join(f"{n} × {i}" for n,i in zip(loads,[6,1,8,.05])),dual,"mA per rail",
             "OPA4197, OPA4191, SSI2164, TMUX6112 package allowances in order. No signal current included")
    b.number("Reference upper estimate",f"{n} × 0.625 + {count['PTV09A-4025F-B104']} × .063 + {signed} × 1.25 + {overhead:g}",ref,
             "mA","Count every pot as a load even on audio, add inverter and 1 mA reserve. Target <10 mA")
    b.number("Lamp allowance",f"{n} × 2.45",light,"mA","5.3 V / 2.178 kΩ rounded up. Reserve reverse current too")
    b.number("Logic feed",f"9 + {len(b.jobs['path','cmp'])} × .54 + {int(b.gated)} × 1.35" if b.logic else "No 5 V logic",logic,"mA",
             "7 regulator, 2 switching reserve, collectors, external gate and threshold. Screen below 20 mA")
    b.number("Positive rail",f"{dual} + {light:g} + {ref:.3f} + 1.2 + {logic:g} + {cmp} + {drive}",plus,"mA",
             "Dual packages, lamps, tracks, reference quiescent, logic, comparator packages and drive reserve")
    b.number("Negative rail",f"{dual} + {drive} + 1.25 × {signed} + {light:g}",minus,"mA",
             "Dual packages, sink reserve, signed track and lamps")
    b.number("Hot rail margin","96 − max(positive, negative)",96-max(plus,minus),"mA",
             "80% of 120 mA hold at 50 °C. Excludes faults, inrush and hot-spot coupling")
    assert ref < 10 and logic < 20 and max(plus,minus)<96, (b.ident["key"],plus,minus)


def record(identity):
    from .studies import PATH, CASES
    key = identity["key"]
    b,out = construct(identity)
    purpose, behavior, topology, timing, startup, simultaneous, clipping, inactive = PATH[b.idx]
    patch, change, risk, test, criterion = CASES[key]
    if key=="P086-A":
        inactive=("With valid width, BAND mutes outside the interval and OUT mutes inside it. "
                  "OUT admits a quiet key including zero. Invalid or crossed width mutes both modes after the release tail. "
                  "Unplugged IN supplies no program audio.")
    if key=="P088-B":
        clipping+=" The common winner is limited to 2.924 V nominal before SQUASH. FAST and SLOW can exceed this level internally."
    if b.idx==87:
        test+=(" Also test 2 V detector steps and a sustained 3.5 V command for 10 ms followed by zero. "
               "Measure refNull, drive, VC and the two audio paths. For reconstruction divide each measured TIP, REST and SUM spectrum separately by H(f) = 1/(1 + Rs/RL + j2πf Rs C) before summing or comparing with buffered IN. Use measured Rs, 100 kΩ load and 0 then 1 nF including probe, with a common 0…5 kHz passband.")
        criterion+=(" Keep |refNull| below 100 mV throughout and require gain below 1% within 1 ms after command removal. "
                    "At full trims require the corrected peak residual below 2% of IN peak for both TIP + REST and SUM.")
    b.block("path","engine","mixed" if b.logic else "analog",purpose,behavior+" "+change,topology)
    pop = out["population"]
    for block in b.blocks:
        block["instances"] = [n["id"] for n in pop["needs"] if n["block"]==block["id"]]
    for c in b.controls:
        c["instance"] = out["front"][c["id"]]
    budget(b,pop)
    states=dict(timing=timing,startup=startup,reset={86:"STOP suppresses admission until RUN returns.",87:"Passive decay restores both contours. No reset jack.",
        88:"CLEAR resets only SLOW." if b.v=="A" else "Both memories discharge through their timing controls.",
        89:"Startup forces track before external hold." if b.v=="B" else "RUN low overrides both decision states.",
        90:"STOP clears the event registers and both pulse timers."}[b.idx]+" Full reset requires both rails off and capacitors discharged.",
        simultaneous=simultaneous, clipping=clipping,inactive=inactive,failure=risk,
        recovery="Remove fault and mute the downstream patch. Verify both rails, then repeat startup and the rejection test before use.",
        impedance="Raw track ends and knob timing capacitors stay on the front. Summing, gain and sample nodes stay on their own board. Only buffered signals, logic and rails cross.",
        depth_with_cable="10 mm shoulder + two 1.6 mm boards + 12 mm spacer + assumed 18 mm plug = 43.2 mm behind plate. Allow 10…15 mm extra bend pending cable measurement.",
        processing=None)
    row=dict(scope="proposal",version=1,key=key,family=identity["family"],hold=True,tests="NOT RUN",
        delta=identity["delta"],patch=patch,controls=b.controls,supplemental=[],
        diagram=dict(drawing=key+".md",blocks=b.blocks,edges=b.edges),behavior=states,
        experiment=dict(risk=risk,procedure=test,criterion=criterion),population=pop,sources=out["sources"],
        analysis=key+".md",calculations=b.math)
    check_circuit(row,identity)
    API["reconcile"](row,b.plan)
    return row,b.plan
def report(row,title):
    from .studies import path_view, transitions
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
        table(["Prior condition","Event","Proposed response"],transitions(k)),
        "## Signal flow",path_view(k),"\n".join(flow),
        table(["Block","Purpose","Topology","Count"],[(a["id"],a["purpose"],a["topology"],len(a["instances"])) for a in d["blocks"]]),
        table(["Link","Ends","Contact order"],[(a["id"],a["first"]+" ↔ "+a["second"],", ".join(a["signals"]+["NC"]*(3-len(a["signals"])))) for a in p["links"]]),
        "## Surface and normals","Source IDs retain their kind and label. Only centre clicks are signed. Switch legends follow contact 1 then contact 3.",
        table(["ID","Legend","Role","Priority","Function","Range","Normal","Load","Lamp or states","Part"],
            [[c[x] for x in ("id","label","role","priority","function","range","normal","load")]+
            [c["lamp"] or " → ".join(c["states"]) or "—",c["instance"]] for c in row["controls"]]),
        "## Transfer and limits",
        table(["Quantity","Expression","Result","Conditions"],[(m["subject"],m["formula"],str(m["result"])+" "+m["units"],m["assumptions"]) for m in row["calculations"]]),
        *(["### Reconstruction reference",
           "Measure IN at its buffered node. Load TIP, REST and SUM separately with 100 kΩ and 0…1 nF including probe. "
           "For each channel use measured Rs, RL and C to compute H(f) = 1/(1 + Rs/RL + j2πf Rs C). "
           "Divide each complex spectrum by its own H before addition or comparison. Use simultaneous samples, "
           "the same 0…5 kHz passband and inverse transform for every waveform. Subtract IN without aligning away internal delay. "
           "Repeat at 0 and 1 nF with 2 V band-limited impulses and 100 Hz, 1 kHz and 5 kHz tones."] if k.startswith("P087-") else []),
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
        if i["circuit_group"]!="C18":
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
    save("README.md","""# Dynamics and analysis · five ways to read a note

Follow a version to its playing states, signal path, controls, limiting calculations, package table and rejection experiment. Each row describes one instrument. A and B independently change Core. Compact and Play use the same population.

**Physical hold. Hardware tests NOT RUN.** Rail estimates are continuous mA. Open counts distinct MPNs with unresolved questions beyond assembly. Route counts individual parts awaiting process confirmation. Neither number describes stock.

"""+table(["Study","Name","Front","Fitted","IC","Used","Parked","Pairs","Open","Route","+12","−12"],summary)+"""

[Engineering notes and reuse limits](engineering.md) · [Interface manifest](interfaces.json) · [Version records](records.json) · [Recipe plans](recipes.json)

Edit labels and electrical assignments in `front.py`. The first letter of the source ID fixes the role. Every CSV row represents one instance. Count the group quantity only once in the grouped list. All figures describe proposals separate from the module catalog.

Run from the repository root. Omit `--check` on the first command to regenerate this directory's reports and data.

```sh
python3 -B -m prototype.C18.build --check
python3 -B -m prototype.C18.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C18
```
""")
    print(len(rows),"versions,",sum(len(r["controls"]) for r in rows),"controls")


if __name__=="__main__":
    main(sys.argv[1:]==["--check"])
