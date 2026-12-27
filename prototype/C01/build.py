"""Run from repository root with python3 -B -m prototype.C01.build [--check]."""
import json
import sys
from collections import Counter
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from .parts import API, ROOT, Build
from .engines import controller, canon, stair, lands
from .interface import SWITCH, surface, finish
from .studies import story, CASES

CPU = """RP2354B, 12 MHz crystal, proposed 48 MHz system. Limit image to 256 KiB of 2 MB flash and state to 16 KiB of 520 kB SRAM including a 64 × 16 byte event queue. Timestamp to 1 µs and budget 480 cycles per 10 µs service interval. Reject overflow or latency over 10 µs by muting and restarting. Scan switches at 1 kHz, require eight equal reads. ADC when used takes 12 nominal bits, 3.2 V full scale. Use 20 ksamples/s aggregate, discarding first conversion after channel changes. DAC unnecessary, analog switching preserves continuous levels. Rack only. Hold outputs idle through stable power and 200 ms reference soak. RUN button resets, hold BOOT on reset for ROM recovery. Qualify target-voltage SWD readback before operation. No image supplied."""
PIN = {
    1:"GP40…43 LEN1…4. GP4 CLK, GP5 RESET, GP8…11 SEL1…4, GP12 ENTER, GP13 WRAP.",
    2:"GP4 TRIGA, GP5 TRIGB, GP6 RESET. GP8…13 SEL A1…B3, GP14/15 WIN A/B, GP16 STOP, GP17 HIT, GP18 WHO."
}
ADD = {(1,"A"):"GP16…19 TIE1…4.", (1,"B"):"GP6 START, GP16 ONCE, GP14 DONE.",
       (2,"A"):"GP40 LOCK, GP19 LOST.", (2,"B"):"GP20/21 SAVE A/B."}
TIME = {
    1:"Latch sector values and sequence entries",
    2:"Timestamp, arbitrate and advance independent cursors",
    3:"Make disjoint read and transfer windows",
    4:"Phase the accumulator and wrap the decoder",
    5:"Capture an address after a settling interval"
}
LIMIT = {
    1:"LV stays within the reference span. End sectors saturate at one and eight.",
    2:"Output approaches the bounded 0…5 V winner. Slew limits speed. Closely spaced changes may reverse an unfinished ramp.",
    3:"Use 0…5 V. Outside that contract the followers can saturate, and negative taps invalidate lamp metering.",
    4:"Trial overrange can saturate before the comparator. Store only the selected endpoint or in-range value. Allow overload recovery before the next read.",
    5:"X outside the ladder selects the nearest outer band. Excessive drive can violate comparator common mode."
}
DETAIL = {
    1:"A 1 MΩ bleed and a 350 Ω assumed switch lose 1.75 mV at 5 V. Wiper voltages stay live. During a 5 µs break parasitic discharge can notch the contour, so scope the equal-level transition. At 2.5 V ADC maximum each sector spans 400 codes. ±1% divider arms allow ±25 mV full-scale, already eight percent of one sector. Calibrate endpoints before applying 32 codes of one-sided hysteresis. A single fixed threshold could chatter.",
    2:"The winner servo senses MOVE before 2.2 kΩ, with 1 µF after it. At ±10 V steer, the 100 kΩ / 1 kΩ divider applies ±99 mV to the OTA. Use Iabc ≈ (11.3−1.4)/(20k + GLIDE) = 495…82.5 µA. The ideal current ceiling gives CΔV/I ≈ 10.1…60.6 ms for a full swing, plus a 2.2 ms linear tail. A ±20% track expands the slow estimate to 70.7 ms. Bias dependence, X5R derating and saturation recovery make these estimates only. Check stability at both ends. Even the minimum gives a short glide. The low current end of the pot is strapped to avoid an open wiper. WHO reports the winner even while the contour is moving.",
    3:"Each basic 10 nF store is driven through 1 kΩ plus a switch, with the capacitor at D. For R≤1.36 kΩ and C≤10.5 nF, 0.1% acquisition needs 99 µs. Two phases with separate followers prevent charge division. The 7 µs nominal gap must exceed switch turn-off and logic skew. A 1 pC disturbance gives 0.1 mV. A 1 nA example gives 105.3 mV/s at 9.5 nF. Four 50 ms periods can cost 21.1 mV. This example excludes warm bias. Verify hold time again under freeze. Four 100 kΩ 0.1% paths into a follower have equal nominal weight and ≤0.16% relative weight error from resistors alone. LEVEL divides the buffered mean. Each Q drives one 10 kΩ track independently of its jack driver.",
    4:"A virtual-ground summer uses 100 kΩ input legs and 51 kΩ feedback. The next stage multiplies by −100/51. Four independent 0.1% resistors can give (1.001/0.999)²−1 ≈ 0.401% gain error, about 20 mV per pass at 5 V before offsets. Saturation is deliberately tested on the trial store, never integrated into a hidden state. A 10 nF hold at 1 nA drifts 2 mV per 20 ms. Even a 10 mV detent error can accumulate 100 mV over ten updates. Test slow clocks separately. The stretched Q3 reset avoids relying on a short decode glitch. Verify the minimum reset width at 5 V and the first Q0 setup interval.",
    5:"Five 51 kΩ 0.1% sections set 1 V spacing. Follower isolation avoids loading the ladder. SHIFT fraction is taken at the bottom of five 10 kΩ legs, then added using two inversions. With identical 51 kΩ signal and reference arms and a 1 MΩ injection leg, switching feedback from 0 to HYST changes threshold by at most 5.005 × 51.051/990 = 0.259 V. This leaves over 0.73 V even at 0.998 V band spacing, before offsets and noise. X = −1…6 V keeps the biased sense nodes near 1.95…5.5 V. Test the zero-hysteresis end for chatter. The 10 nF output memory bridges blanking with about 27 µV drift over 270 µs at 1 nA. Verify a single STEP even on skipped bands."
}


def create(identity,index):
    key=identity["key"]
    s=int(key[1:4])
    v=key.split("-")[1]
    ids=identity["controls"]
    patch,risk,test,criterion,subject,formula,result,units,assume=CASES[index]
    purpose,topology,timing,startup,reset,simultaneous,transition=story(s,v)
    b=Build()
    b.block("rack","engine","power","Protect rack and establish thresholds",
            "Derive filtered +5 V logic and CREF. "+("Precision reference on front" if s in (1,2,5) else "Provide precision reference on engine"),
            "Shrouded bus, series diodes and PTCs, linear regulator and filter")
    b.block("hands","front","mixed","Read "+", ".join(c[1:] for c in ids if c[0]!="o"),
            "Ground empty tips, buffer wipers and resolve gate levels",
            "Switched jacks, lamp feedback, divider tracks and the listed local exceptions")
    b.block("time","engine","mixed",TIME[s],timing,
            "Rack controller, buck, LDO, local clock and SWD" if s<=2 else "Schmitt gates, dual monostables and registered state where listed")
    b.block("path","engine","analog",purpose,transition,topology)
    b.block("send","front","analog","Drive "+", ".join(c[1:] for c in ids if c[0]=="o"),
            "Drive isolated 100 kΩ loads and recover from a single short","OPA4197 split feedback at each tip")
    for recipe in ("power","logic","threshold","reference"):
        b.call(recipe,"hands" if recipe=="reference" and s in (1,2,5) else "rack",recipe)
    b.edge("rack","path","VCC, VEE, GND, 5V"+(", +REF" if s in (3,4) else ""),"supply")
    b.edge("rack","time","VCC, GND, 5V","supply")
    surface(b,s,v,ids)
    if s<=2:
        controller(b,s,v,ids)
    else:
        {3:canon,4:stair,5:lands}[s](b,v)
    b.pack()
    finish(b,ids)
    boards={x["id"]:x["board"] for x in b.blocks}
    out=API["expand"](b.plan,boards,key+".csv")
    pop=out["population"]
    for block in b.blocks:
        block["instances"]=[n["id"] for n in pop["needs"] if n["block"]==block["id"]]
    for control in b.controls:
        control["instance"]=out["front"][control["id"]]
    behavior=dict(timing=timing,startup=startup,reset=reset,simultaneous=simultaneous,
        clipping=LIMIT[s],inactive="Empty inputs ground through TN. Inactive pulses stay low. "+[
        "Without CLK the selected LV stays live.","Without triggers the selected target remains live.",
        "Without CLK the analog stores drift.","Without CLK the previous sum drifts.",
        "Without a band update the chosen fader remains live."][s-1],
        failure="Discard output during missing rails, reset, invalid timing or short. Watch for this failure. "+risk,
        recovery="Remove fault, power down until reservoirs discharge, reapply both rails and wait ≥0.5 s before the stated reset and test.",
        impedance="Keep raw wipers on front and storage, timing and virtual grounds on engine. Cross only the listed signals. Use short paired returns. Verify the rheostat and filtered switch crossings where fitted.",
        depth_with_cable="Two boards, nominal 10 mm panel offset and 12 mm stack. Allow about 53 mm including cable, reserve another 5 mm pending engagement and bend trials.",
        processing=(CPU+" "+PIN[s]+" "+ADD.get((s,v),"Unused GPIO isolated with pulls.")).strip() if s<=2 else None)
    row=dict(scope="proposal",version=1,key=key,family=identity["family"],hold=True,tests="NOT RUN",
        delta=identity["delta"],patch=patch,controls=b.controls,supplemental=[],
        diagram=dict(drawing=key+".md",blocks=b.blocks,edges=b.edges),behavior=behavior,
        experiment=dict(risk=risk,procedure=test,criterion=criterion),population=pop,sources=out["sources"],
        analysis=key+".md",calculations=[dict(subject=subject,formula=formula,result=result,units=units,assumptions=assume)])
    if s in (3,4):
        behavior["timing"] += " Three rising-edge request registers isolate read, gap and copy from reset release. RUN low or acknowledged copy clears all three."
        row["experiment"]["procedure"] += " Assert reset during each phase, drive CLK low then high under reset and release into high. Repeat with CLK held high from before reset."
        row["experiment"]["criterion"] += " No read, transfer, address change or output pulse until a fresh rising CLK. Then one complete cycle."
    if key in ("P003-B","P002-B"):
        minimum = 19 if s==3 else 95
        if s==3:
            row["calculations"].append(dict(subject="Frozen tap drift",formula="1.18 nA × 1 s / 19 nF",
                result=62.106,units="mV",assumptions="Conditional room screen at minimum C, rounded up"))
        row["calculations"].append(dict(subject="Warm retention hold",formula=f"16.4 nA × 1 s / {minimum} nF",
            result=round(16400/minimum,3),units="mV",assumptions="Fails even assuming room insulation. Actual hot leakage unbounded by cited data"))
    if s==4:
        row["calculations"].append(dict(subject="Trial and reset resistor peak screen",formula="24² / 1485",
            result=0.388,units="W",assumptions="Full rail reversal envelope, zero switch resistance. Pulse qualification open"))
        row["calculations"].append(dict(subject="Trial 0.1% acquisition",formula="ln(1000) × (1515 + 350) × 10.5 nF",
            result=135.3,units="µs",assumptions="Upper RC estimate rounded up before amplifier recovery"))
    if key=="P004-B":
        row["calculations"].append(dict(subject="Reachable trial reversal",formula="(0 + 5 + 2) − (0 − 5 − 2)",
            result=14,units="V",assumptions="Ideal continuous controls, previous trial low and committed CV zero"))
    budget(row,s)
    check_circuit(row,identity)
    API["reconcile"](row,b.plan)
    return row,b.plan


def budget(row,s):
    lines=row["population"]["lines"]
    counts=Counter()
    for l in lines: counts[l["order_code"]]+=l["qty"]
    n=counts["C17590043"]
    gates=sum(1 for l in lines for x in l["instances"] if x.startswith("i") and x.endswith(".pull"))
    ref=(0 if s==3 else n*.625)+(.063*counts["C5830005"])+.1+(1.25 if s==5 else 0)+1
    light=2.31*n
    analog=6*counts["C2057327"]+.05*counts["C2673384"]
    logic=7+1.13*gates+0.54*sum(1 for l in lines if l["description"].startswith("5V to ") and "bypass" not in l["description"])+2
    extra=18 if s<=2 else 0
    ota=5*counts["C174050"]
    cmp=counts["C2869777"]
    plus=analog+light+ref+1.2+logic+extra+ota+cmp+6
    minus=analog+ota+8
    def calc(subject,formula,result,assumptions):
        row["calculations"].append(dict(subject=subject,formula=formula,result=round(result,3),units="mA",assumptions=assumptions))
    calc("Lamp ceiling",f"{n} × 2.31",light,"5.01 V across 2.178 kΩ per LED, rounded up")
    calc("Reference load",f"{0 if s==3 else n} × 0.625 + {counts['C5830005']} × 0.063 + 0.1 + {1.25 if s==5 else 0} + 1",ref,"Worst tracks plus inverter and 1 mA network reserve. Include continuous knobs even if driven elsewhere")
    calc("Regulator feed",f"7 + {gates} × 1.13 + {round(logic-9-1.13*gates,2)} + 2",logic,"Regulator overhead, gate and local pulls, 2 mA for CREF and switching")
    calc("Positive rail",f"{analog:g} + {light:g} + {ref:g} + 1.2 + {logic:g} + {extra} + {ota} + {cmp} + 6",plus,"Amplifiers and switches, lamps, reference load and IQ, logic, CPU input, OTA, comparators, other loads. Continuous design allowances")
    calc("Negative rail",f"{analog:g} + {ota} + 8",minus,"Amplifiers and switches, OTA and return allowance")
    assert logic<20 and ref<10 and max(plus,minus)<96, (row["key"],plus,minus,logic)




def table(headers,rows):
    def line(row):
        return "| "+" | ".join(str(x).replace("|","&#124;") for x in row)+" |"
    return "\n".join([line(headers),line(["---"]*len(headers))]+[line(x) for x in rows])


def numbers(row):
    pop=row["population"]
    ch=pop["channels"]
    lines=pop["lines"]
    missing=sorted({l["mpn"] for l in lines if any(g["field"]=="manufacturer evidence" for g in l["gaps"])})
    return [len(row["controls"]),pop["fitted"],len(ch),sum(len(c["used"]) for c in ch),
            sum(len(c["unused"]) for c in ch),len(pop["links"]),len(lines),len(missing),
            *(c["result"] for c in row["calculations"][-2:])],missing


def state_text(control):
    if not control["states"]:
        return control["lamp"] or "—"
    meanings = SWITCH[control["id"][1:].rstrip("12345")]
    return " → ".join(control["states"]) + " (" + " → ".join(meanings) + ")"


def report(row,title):
    key=row["key"]
    s=int(key[1:4])
    behavior=row["behavior"]
    blocks=row["diagram"]["blocks"]
    edges=row["diagram"]["edges"]
    path=next(x for x in blocks if x["id"]=="path")
    pop=row["population"]
    exp=row["experiment"]
    totals,gaps=numbers(row)
    extra = {
        "P001-A":"Map TIE1…4 to outgoing indices, including 4→1. Four simultaneous closures need 4 × 3.2/10 kΩ = 1.28 mA from the digital budget.",
        "P001-B":"Latch START independently of CLK, clear pending completion and allow the next clock to sound the cue. Ignore repeated CLK after DONE until rearmed.",
        "P002-A":"LOCK uses the 1:2 ADC network. One nominal code corresponds to 500/3200 = 0.156 ms. At the midpoint the divider tolerance alone can shift expiry by 2.5 ms. Calibrate to test the 251 ms case.",
        "P002-B":"Each lane uses one 100 nF CGA5L2C0G1H104J160AA, replacing ten parallel parts. A 1.36 kΩ path and 105 nF maximum require 0.99 ms for 0.1% acquisition. SAVE gives 1.5 ms. The 15 mV/s target is conditional at room temperature and on hold warm. Test the two 5 mA charging peaks together.",
        "P003-A":"Write summer gain uses 51/51 and 51/100, followed by unity inversion. Worst nominal internal sum is 7.55 V, with 3.75 V rail margin before swing and tolerance. Use the window circuit described in the engineering notes.",
        "P003-B":"Q3 and Q4 each use two parallel 10 nF capacitors. Acquisition needs ≤196 µs at 21 nF and 1.351 kΩ. Retaining a 1 s chord within 0.1 V is conditional at room temperature and on hold warm. The memory remains analog even when the clock stops.",
        "P004-A":"The switch selects the replacement source and leaves EDGE decoding independent. Changing REHOME during the copy aperture can mix sources. Set it between phrases.",
        "P004-B":"At +5 V stored, +5 V increment and +2 V external the first sum reaches −6.12 V. The restored +12 V request may saturate. Check that the upper comparator still wins and the reverse step releases.",
        "P005-A":"Read direction only on a real band change. A large descent sets the same flag as a single falling comparator. Band three is invariant under reflection and needs only one path.",
        "P005-B":"Four extra D sections hold the edge snapshot. Live hysteresis continues between clocks. Use a full low-to-high edge after reset, including if CLOCK was already high."
    }
    view={}
    for e in edges:
        view.setdefault((e["source"],e["destination"],e["kind"]),[]).append(e["signal"])
    checks=[]
    if s in (3,4):
        checks.append("[Fresh-edge sequence and recovery](engineering.md#fresh-edge-sequence)")
    if s==4:
        checks.append("[Trial reversal, peak power and pulse limits](engineering.md#trial-stress)")
    if key in ("P002-B","P003-B"):
        checks.append("[Component leakage and warm hold](engineering.md#retention)")
    if key=="P005-A":
        checks.append("[Direction on cancelled crossings](engineering.md#cancelled-crossings)")
    text=[f"# {key} · {title}",row["patch"],
          "**Physical hold · hardware tests NOT RUN.** Calculated proposal for either panel option. [Engineering limits and sources](engineering.md) · [Expanded list](%s.csv) · [Population table](%s-bom.md)"%(key,key),
          "## Playing states",path["behavior"],
          table(["Condition","Response"],[(k.replace("_"," ").capitalize(),v) for k,v in behavior.items() if v]),
          "## Signal flow","\n".join(["```mermaid","flowchart LR"]+
          [f'  {x["id"]}["{x["board"]} · {x["id"]} · {x["domain"]}"]' for x in blocks]+
          [f'  {a} -->|"{", ".join(sigs)} · {kind}"| {dest}' for (a,dest,kind),sigs in view.items()]+["```"]),
          table(["Block","Purpose","Topology","Physical obligations"],[(x["id"],x["purpose"],x["topology"],len(x["instances"])) for x in blocks]),
          table(["Link","Mate ends","Contacts in order"],[(l["id"],l["first"]+" ↔ "+l["second"],", ".join(l["signals"]+["NC"]*(3-len(l["signals"])))) for l in pop["links"]]),
          "## Playing surface", "Keep every printed legend identical to its editable source label. Toggle meanings below run from open sense to grounded sense. Verify lever direction on samples.",
          table(["ID","Legend","Role","Priority","Action","Range","Normal","Load","States or lamp","Instance"],
                [[c["id"],c["label"],c["role"],c["priority"],c["function"],c["range"],c["normal"],c["load"],
                  state_text(c),c["instance"]] for c in row["controls"]]),
          "## Calculated limits",*checks,DETAIL[s],extra.get(key,""),
          table(["Quantity","Expression","Result","Assumption"],[(c["subject"],c["formula"],str(c["result"])+" "+c["units"],c["assumptions"]) for c in row["calculations"]]),
          "## First experiment",exp["risk"],exp["procedure"],"Proposed pass condition. "+exp["criterion"],
          "## Package audit",f"{totals[1]} fitted instances across {totals[6]} groups. Assembly confirmation remains open on every group. Exact primary documentation remains open for "+", ".join(gaps)+". See the CSV for each consequence and test.",
          table(["Package","Used sections","Parked sections","Bypass IDs"],
                [[x["instance"]]+[" · ".join(q["slot"]+" "+q["function"] for q in x[k]) or "—" for k in ("used","unused")]+[", ".join(x["bypass"])] for x in pop["channels"]])]
    return "\n\n".join(t for t in text if t)+"\n"


def main(check):
    names,identities=catalog()
    rows,plans,summary,manifest=[],{},[],{}
    def save(name,content):
        path=ROOT/name
        if check:
            if content.encode()!=path.read_bytes(): raise ValueError(name+" differs")
        else: path.write_text(content,encoding="utf-8")
    def dump(name,obj):
        save(name,json.dumps(obj,ensure_ascii=False,indent=1)+"\n")
    for i in identities.values():
        if i["circuit_group"]!="C01": continue
        row,plan=create(i,len(rows))
        key=row["key"]
        rows.append(row)
        plans[key]=plan
        title=names[key[:4]]
        save(key+".csv",API["expanded_csv"](row))
        save(key+"-bom.md",API["table"](row))
        save(key+".md",report(row,title))
        parts={c:l for l in row["population"]["lines"] for c in l["controls"]}
        manifest[key]=[dict(**c,mpn=parts[c["id"]]["mpn"],code=parts[c["id"]]["order_code"]) for c in row["controls"]]
        summary.append([f"[{key}]({key}.md)",title]+numbers(row)[0])
    dump("records.json",rows)
    dump("recipes.json",plans)
    dump("interfaces.json",manifest)
    save("README.md","""# Step memory · architecture and parts

Start with a playing action. Each row links to the state table, signal diagram, predicted limits, rejection test and quantity-one list for one instrument. A and B independently change the first design. Both panel studies use the same parts.

**Physical hold. Hardware tests NOT RUN.** The [engineering notes](engineering.md) give the assumptions and unresolved evidence. Each group still needs assembly confirmation. “Open” counts distinct part numbers missing exact primary evidence. Current figures are continuous design estimates in mA. Check shorts and start-up separately.

"""+table(["Version","Instrument","Front","Fitted","ICs","Used","Parked","Pairs","Groups","Open","+12","−12"],summary)+"""

[Editable interface assignments](interfaces.json) include the original IDs and proposed parts. Change the control definitions in `interface.py` and rebuild to preserve the join. The [fifteen independent circuit records](records.json) include expanded physical obligations and source locators. [Recipe plans](recipes.json) are evaluated separately. A CSV row represents one instance, even when its group quantity exceeds one.

Run from the project root. Omit `--check` to regenerate the local artifacts.

```sh
python3 -B -m prototype.C01.build --check
python3 -B -m prototype.C01.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C01
```
""")
    print(len(rows),"versions,",sum(len(x["controls"]) for x in rows),"interface mappings")


if __name__=="__main__":
    main(sys.argv[1:]==["--check"])
