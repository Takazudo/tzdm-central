"""Regenerate and reconcile the percussion studies from the repository root."""
from collections import Counter
import json
from pathlib import Path
import sys
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from prototype.C01.build import table
from .parts import Drum, API
from .voices import ENGINES
from .cases import CASES

ROOT=Path(__file__).resolve().parent
BEHAVIOR={
76:("Use 20 ms…1.5 s gates, at least 20 ms apart after release. Initial 7 ms brake, 1.54 ms capture and nominal 262 µs excitation pulses.",
    "GATE rise clears secondary and request, brakes the mode and clears the age ramp. LIFT is sampled on the rise. A reply disarms further requests.",
    "Keep the second edge at least 20 ms from either rise. Rise inhibits a request during the brake. Exact coincident edges are outside setup time, discard that pair.",
    "Beyond the ramp limit pitch stops increasing. Excess ACC or mix can clip. Keep THUMP and ACC within 5 V each.",
    "LIFT off leaves the release detector disarmed for sound. Noise runs behind closed switches. Both modes decay through their losses."),
77:("Use clean hits ≥1 ms wide and ≥20 ms apart. Brake 1.54 ms then excite for 0.7 ms. Each accepted crest reopens a 0.7 ms wire window.",
    "Startup grounds the wire stores and brakes the mode. Each hit restarts the shell without clearing the decaying wires.",
    "A crest during a wire pulse does not extend it. BEND changes can alter a ringing mode. Keep the lever stable for 50 ms before comparisons.",
    "Reduce ACC if the SHELL peaks flatten. Below threshold there is no new wire excitation. Close SNAP to isolate leakage.",
    "The shell rings independently while the wire controls decay. A sustained above-threshold level fires once until it falls."),
78:("32 µs frames. Accept HIT high and low each ≥1 ms, ≥10 ms between entries. Hard limit 62,500 frames per handful.",
    "RUN clears all slots, output history and markers. BOOT during reset selects recovery. Watchdog timeout invalidates the entire handful.",
    "New HIT replaces old slots before the due scan. Apply the last complete control scan. Coincident grains sum once and share one marker.",
    "Saturate control fractions to 0…1. Scale eight slots by 1/8 and clamp PWM to 8…248 counts. Drop no single due event.",
    "No active timers means PWM midpoint and GP9 low. SHAKE cannot create energy. During reset external pulls hold both low."),
79:("Use HIT ≥1 ms wide and ≥80 ms apart. 70 µs excitations. Allow 0.7 ms for reset plus the current ramp. Keep controls still for timing comparisons.",
    "Clear pending at startup and after the second stroke. New HIT starts blanking and discharges the ramp. Residual audio is allowed to decay.",
    "A new hit while waiting can overwrite the interval. A crossing exactly at reset may escape. Reject such a cycle and wait 80 ms.",
    "If the two strikes clip PAIR, reduce VEL or shorten TAIL. Check feedback stability at both ends of TUNE.",
    "WOOD and PLACE weight different branches. Zero WOOD suppresses the transient to a residual, never the low resonator. No unmatched delayed trigger at rest."),
80:("HIT ≥1 ms with ≥10 ms between retriggers. Start and tap strobes about 1.54 ms. Clock runs until the fourth crossing.",
    "CUT high or startup clears active, clock, counter and all stores. A fresh start clears previous strokes and restarts at ONE.",
    "CUT has priority. Keep HIT low across CUT release and reset recovery. A new HIT during the start strobe is ignored. Fader movement during a strobe changes its sampled peak.",
    "At short GAP settings the tap peaks can add together. Lower the loudest faders and leave headroom on the receiving mixer.",
    "Q4 inhibits further counting. A muted tap still consumes its interval. The room dies independently after the last attack.")
}
INPUT_LIMITS={
    "iSKIN":"Keep SKIN within ±3 V peak to avoid overdriving the wire detector.",
    "iRETURN":"Keep RETURN within ±3 V peak. If the external stroke clips PAIR, lower the source level.",
    "iFLAM":"Keep FLAM within 0…5 V. Excess voltage can shorten the interval below the recovery time."
}
CPU=("RP2354B, 12 MHz crystal, target 96 MHz system and 48 MHz ADC. GP4 HIT, GP8 PWM, GP9 TICK. "
     "GP40…45 LOAD, EMPTY, GRAIN, TONE, WIDTH, SHAKE. Two conversions per channel per ms, first discarded, "
     "20 ksample/s aggregate, 12 nominal bits with 3.2 V reference and half-scale dividers. "
     "375 kHz eight-bit PWM, twelve carrier cycles per sample. No DAC IC. "
     "Limit RAM to 16 KiB including eight 64-byte states and two 64-sample 16-bit buffers, image to 256 KiB. "
     "Use target-voltage SWD with separate ground. No USB power. Confirm RUN, BOOT and readback before testing. "
     "Missing clock, missed deadline or brownout requires mute and cold recovery. No firmware supplied.")


def budget(b,p):
    parts=Counter()
    for l in p["lines"]:
        parts[l["mpn"]]+=l["qty"]
    n=parts["PTL30-10R0-103B2"]
    gates=sum(c["recipe"]=="gate" for c in b.plan["calls"])
    quads=parts["OPA4197IPWR"]
    buffers=parts["OPA4191IPWR"]
    gains=parts["SSI2164S-TU"]
    mux=parts["TMUX6112PWR"]
    ota=parts["LM13700MX/NOPB"]
    analog=6*quads+buffers+8*gains+.1*mux+5*ota
    cmp=.8*parts["LM393BIPWR"]
    ref=.625*n+.063*parts["PTV09A-4025F-B104"]+1.2
    lamps=2.31*n
    out=1.21+.18+1.13*gates+.53*(len(b.jobs["path","cmp"])+len(b.jobs["hands","cmp"])+int(any(c.startswith("t") for c in b.ids) and not b.digital))+10*parts["NOISE2"]+2.5
    feed=out+9
    cpu=4.5*65/(11.3*.8)+4 if b.digital else 0
    plus=analog+cmp+ref+1.2+lamps+feed+cpu+6
    minus=analog+8
    b.number("Dual supply packages",f"6 × {quads} + {buffers} + 8 × {gains} + .1 × {mux} + 5 × {ota}",
             analog,"mA","Per rail, wideband quads, low-current quads, VCA, switches and OTA respectively")
    b.number("Reference load",f".625 × {n} + .063 × {parts['PTV09A-4025F-B104']} + 1.2",ref,"mA","Include 20% track tolerance and reserve for bias and inverter")
    b.number("Red lamps",f"{n} × 2.31",lamps,"mA","5.01 V over 2.178 kΩ per fully raised lamp")
    b.number("Logic feed",f"{out:.3f} + 9",feed,"mA","5 V loads plus regulator allowance, see engineering notes")
    b.number("Regulator minimum input",f"11.3 − {feed:.3f} × .0505",11.3-feed*.0505,"V","Parallel 100 Ω arms at +1%")
    b.number("Regulator junction screen",f"50 + 115 × .012 × {feed:.3f}",50+115*.012*feed,"°C","Assume full 12 V input dissipated locally. Verify assembly thermal impedance")
    if b.digital:
        b.number("Processor rack allowance","4.5 × 65 / (11.3 × .8) + 4",cpu,"mA","65 mA including I/O and divider at converter output, 80% target efficiency plus reserve")
    b.number("Positive rail",f"{analog:g} + {cmp:g} + {ref:g} + 1.2 + {lamps:g} + {feed:g} + {cpu:.5f} + 6",plus,"mA",
             "Packages, comparators, reference load and IQ, lamps, logic, processor and signal drive. Excludes inrush and faults")
    b.number("Negative rail",f"{analog:g} + 8",minus,"mA","Dual packages and sink reserve")
    b.number("Hot margin",f"96 − {max(plus,minus):.5f}",96-max(plus,minus),"mA","Against provisional hot hold screen. Stop if measured current consumes this reserve")
    assert max(plus,minus)<96 and ref<10 and feed<35,(b.s,b.v,plus,feed)


def create(i):
    key=i["key"]
    b=Drum(i)
    ENGINES[b.s](b)
    b.pack()
    out=API["expand"](b.plan,{a["id"]:a["board"] for a in b.blocks},key+".csv")
    p=out["population"]
    budget(b,p)
    for a in b.blocks:
        a["instances"]=[n["id"] for n in p["needs"] if n["block"]==a["id"]]
    for c in b.controls:
        c["instance"]=out["front"][c["id"]]
        if c["role"]=="input":
            assert c["normal"]==out["normals"][c["id"]]
    patch,delta,risk,test,criterion=CASES[key]
    timing,reset,coincidence,clip,idle=BEHAVIOR[b.s]
    for control in b.ids:
        if control in INPUT_LIMITS:
            clip+=" "+INPUT_LIMITS[control]
    processing=CPU+{"A":" GP5 reads active-low CUP after eight equal 1 ms scans.","B":" GP46 reads SIZE.","Core":" Six ADC inputs only."}[b.v] if b.digital else None
    behavior=dict(timing=timing,reset=reset,startup="Bring up both rails with gates low. Mute externally for one second and confirm idle levels and stable references before playing.",
        simultaneous=coincidence+" "+delta,clipping=clip,inactive=idle,failure=risk,
        recovery="Remove the offending patch and lower levels. After a short or supply loss let both reservoirs discharge, check rails, restart and repeat the experiment.",
        impedance="Wipers, jack clamps and lamp loops stay on front. Timing charge, resonant feedback and virtual grounds stay on engine. Only driven tracks, buffered returns, logic and contact sense cross.",
        depth_with_cable="10 mm shoulder + 3.2 mm boards + 12 mm gap + 18.1 mm plug allowance + 10…15 mm bend gives 53.3…58.3 mm. Check actual key, post and cable.",processing=processing)
    row=dict(version=1,scope="proposal",hold=True,tests="NOT RUN",key=key,family=i["family"],delta=i["delta"],
             patch=patch,controls=b.controls,supplemental=[],diagram=dict(blocks=b.blocks,edges=b.edges,drawing=key+".md"),
             behavior=behavior,calculations=b.math,analysis=key+".md",population=p,sources=out["sources"],
             experiment=dict(risk=risk,procedure=test,criterion=criterion))
    check_circuit(row,i)
    API["reconcile"](row,b.plan)
    return row,b.plan


def render(row,name):
    key=row["key"]
    p=row["population"]
    exp=row["experiment"]
    d=row["diagram"]
    body=["# "+key+" · "+name,row["patch"],"**Physical hold · hardware NOT RUN**",
          f"[Signal calculations and evidence](engineering.md#{key[:4].lower()}) · [Grouped parts]({key}-bom.md) · [Individual parts and terminals]({key}.csv)",
          "## Operating states",CASES[key][1],
          table(["Condition","Response"],[(k.replace("_"," ").capitalize(),v) for k,v in row["behavior"].items() if v])]
    draw=["```mermaid","flowchart LR"]
    for a in d["blocks"]:
        draw.append(f'  {a["id"]}["{a["id"]} · {a["board"]} · {a["domain"]}"]')
    routes={}
    for a in d["edges"]:
        routes.setdefault((a["source"],a["destination"],a["kind"]),[]).append(a["signal"])
    for (src,dest,kind),signals in routes.items():
        draw.append(f'  {src} -->|"{kind} · {", ".join(dict.fromkeys(signals))}"| {dest}')
    draw.append("```")
    body+=["## Signal flow","\n".join(draw),
        table(["Block","Purpose","Topology","Instances"],[(a["id"],a["purpose"],a["topology"],len(a["instances"])) for a in d["blocks"]]),
        table(["Link","Mates","Contacts"],[(a["id"],a["first"]+" ↔ "+a["second"]," · ".join(a["signals"]+["NC"]*(3-len(a["signals"])))) for a in p["links"]]),
        "## Front roles", "Switch order runs from open to grounded. Continuous knobs have no detent. Both fronts use this exact set.",
        table(["Key","Print","Priority","Function","Range","Normal","Load","States or lamp","Instance"],
              [[c[f] for f in ("id","label","priority","function","range","normal","load")]+
               [" → ".join(c["states"]) or c["lamp"] or "—",c["instance"]] for c in row["controls"]]),
        "## Calculated examples",
        table(["Quantity","Expression","Result","Conditions"],[(m["subject"],m["formula"],str(m["result"])+" "+m["units"],m["assumptions"]) for m in row["calculations"]]),
        "## Rejection test",exp["risk"],exp["procedure"],"Proposed pass condition. "+exp["criterion"],
        "## Allocation",f'{p["fitted"]} individual parts, {len(p["lines"])} groups. All assembly routes await confirmation.',
        table(["Package","Active channels","Parked channels","Bypass"],
              [[a["instance"]]+[" · ".join(s["slot"]+" "+s["function"] for s in a[z]) or "—" for z in ("used","unused")]+[", ".join(a["bypass"])] for a in p["channels"]]),
        "## Open fields beyond assembly",
        table(["Candidate","Field","Consequence","Next test"],sorted({(a["mpn"],g["field"],g["consequence"],g["resolve"]) for a in p["lines"] for g in a["gaps"] if g["field"]!="assembly"}))]
    return "\n\n".join(body)+"\n"


def main(check=False):
    def save(name,contents):
        if not isinstance(contents,str):
            contents=json.dumps(contents,ensure_ascii=False,indent=1)+"\n"
        path=ROOT/name
        if check:
            if path.read_bytes()!=contents.encode():
                raise ValueError("stale output "+name)
        else:
            path.write_bytes(contents.encode())
    names,identities=catalog()
    rows,plans,front,summary=[],{},{},[]
    for k,i in identities.items():
        if i["circuit_group"]!="C16":
            continue
        r,plans[k]=create(i)
        rows.append(r)
        p=r["population"]
        name=names[k[:4]]
        save(k+".md",render(r,name))
        save(k+"-bom.md",API["table"](r))
        save(k+".csv",API["expanded_csv"](r))
        index={c:l for l in p["lines"] for c in l["controls"]}
        front[k]=[dict(**c,mpn=index[c["id"]]["mpn"],code=index[c["id"]]["order_code"]) for c in r["controls"]]
        channels=p["channels"]
        gaps={l["mpn"] for l in p["lines"] if any(g["field"]!="assembly" for g in l["gaps"])}
        summary.append([f"[{k}]({k}.md)",name,len(front[k]),p["fitted"],len(p["lines"]),len(channels),
            sum(len(a["used"]) for a in channels),sum(len(a["unused"]) for a in channels),len(p["links"]),
            len(gaps),sum(l["qty"] for l in p["lines"] if l["assembly"]=="unresolved"),
            *[f'{m["result"]:.2f}' for m in r["calculations"][-3:]]])
    save("records.json",rows)
    save("recipes.json",plans)
    save("interfaces.json",front)
    save("README.md","""# Percussion · five gestures from one strike

A release can be a second note, a crest can open a wire, and one edge can start a handful of collisions. Follow a key to the playing states, physical blocks, electrical calculation, experiment, grouped parts and individual CSV rows for one instrument. Core, A and B each stand alone. Compact and Play share the same proposed population.

**Physical hold. Hardware tests NOT RUN.** The last three columns are calculated mA, with negative rail shown as magnitude. Margin uses a provisional 96 mA continuous screen. Open counts distinct candidates with gaps beyond assembly, including qualification gaps. Route counts individual parts with unresolved assembly. Pairs count interconnects. The socket and its removable noise device each count once.

"""+table(["Key","Instrument","Front","Parts","Groups","IC","Used","Parked","Pairs","Open","Route","+12","−12","Margin"],summary)+"""

[Engineering and sourcing decisions](engineering.md) · [Control manifest](interfaces.json) · [Complete version records](records.json) · [Population plans](recipes.json)

Use the control ID as the immutable join. Edit captions and states in `front.py` and compare regenerated roles before changing either front. The plans reuse pilot logic and package allocation, the analog voice helpers and low-current candidates on the reviewed integration branch. All local additions live here. The CSV repeats the group count for context. Count each row once.

From the repository root, omit `--check` on the first command to regenerate.

```sh
python3 -B -m prototype.C16.build --check
python3 -B -m prototype.C16.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C16
```
""")
    print(len(rows),"proposals",sum(map(len,front.values())),"front roles",sum(r["population"]["fitted"] for r in rows),"individual obligations")


if __name__=="__main__":
    main("--check" in sys.argv)
