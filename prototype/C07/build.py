"""Build the public circuit records and their human-readable projections."""
import json
from hashlib import sha256
from math import ceil
import sys
from collections import Counter
from prototype.shared.contract import catalog, decode, require
from prototype.shared.circuits import check_circuit
from prototype.C01.build import table
from .parts import API, ROOT, Voice, finish
from .engines import ENGINES
from .front import panel
from .studies import CASES, STORY

CHANGES={
    "P031-A":"START wins over EXT and leaves the undivided voice running throughout clear.",
    "P031-B":"During DIV2 low, cut ≈ CHOP + CV. The subtractive product leaves a factor 1 − cut/10. During high the cut pull returns to zero.",
    "P032-A":"Invert both basis voltages together upstream of the moving blend. Hold the switch steady for 40 ms. A polarity change can click.",
    "P032-B":"FOLLOW affects only PROD. At the grounded normal the ideal product is zero. TURN remains free-running.",
    "P033-A":"SOURCE takes over the detector only. A sustained high triggers once and must fall before rearming.",
    "P033-B":"First falling edge starts the 10 ms RC gap. Gap falling starts a second independent window. Only its falling edge starts quiet. PAIR spans about 1.54…19.46 ms.",
    "P034-A":"ALT opens the right normal. The right core continues internally. GAP, TRIM and G-CV become inaudible until unplugged. The input follower feeds the right DC block for both drive and spill, including when normalled.",
    "P034-B":"Take SUM directly from RAW through two buffered 10 nF series, 4.7 kΩ shunt poles. LEAK does not reach this branch.",
    "P035-A":"BAL adds REV × BAL / 10 V before depth. Set BAL to centre before startup. The loop is open in forward travel except for residual feedthrough.",
    "P035-B":"STOP clears the guarded store even with FREEZE high. Freeze captures the post-AC value, leaving INDEX, BIAS and pitch live. Releasing reacquires the present input."
}
TIME={
31:("Wrap counters at the selected terminal word","EXT, START when fitted","D2A D3A D5B D7C dryClock"),
32:("Select the active quadrant","under, over","endpoint enables, HALF pair when fitted"),
33:("Accept one complete burst group","event, restLevel","mute"),
35:("Qualify polarity and startup","directionOC","forward, SIGN, STOP, AC pair and track when fitted")
}

# Only C07's five supplier citations use these reviewed listing extracts.
# Keep shared Voice users and the original proposal identities independent.
RESISTORS = "component-yageo-rc-l-resistors"
LISTINGS = {
    "voice-R499korder": (RESISTORS, "RC0603FR-07499KL",
                         "11df8b5658ab1e621edf98046913686875c7c946418bee53295afba171edc957"),
    "voice-R499order": (RESISTORS, "RC0603FR-07499RL",
                        "bbc17091ce67ac01719f257a36987ed5cb58724d07b864575270804918e9e670"),
    "voice-R470order": (RESISTORS, "RC0603FR-07470RL",
                        "3429265f1ce1bac24466d66cf17760ca4a6641802f02166796243f3092281892"),
    "voice-C560order": ("component-yageo-cc0603-capacitors", "CC0603JRNPO9BN561",
                        "2be7c8dc55feb53eeb1c3f03562024413518d4f34e77eabd9d6dc2d759ee3817"),
    "voice-T10order": ("component-bourns-tc33x-trimmers", "TC33X-2-103E",
                       "9804ad158fa138264a172a29839a8582c757db6b8f0de305ee43bc300fe6c22b"),
}


def supplier_citations(plan):
    root = ROOT.parents[1]
    policy = decode((root / "circuit/publication/selection.json").read_text())
    for part in plan["local"]:
        item = part["selection"]
        matches = [s for s in part["sources"] if s["id"] in LISTINGS]
        if not matches and item["mpn"] not in {v[1] for v in LISTINGS.values()}:
            continue
        citation, = matches
        folder, mpn, pin = LISTINGS[citation["id"]]
        owner = root / ".claude/skills" / folder
        record = "rec-" + mpn.lower()
        fid = "fact-" + mpn.lower() + "-lcsc-identity"
        sid = "src-" + mpn.lower() + "-jlcpcb"
        fact, = (f for f in decode((owner / "facts.json").read_text())["facts"]
                 if f["fact_id"] == fid)
        src, = (s for s in decode((owner / "sources.json").read_text())["sources"]
                if s["source_id"] == sid)
        require(record == fact["record_id"] == src["record_id"] and record in policy["recordIds"]
                and sid == fact["source_id"] and sid in policy["sourceIds"]
                and sid in policy["linkableSourceIds"] and src["availability"] == "AVAILABLE"
                and src["authority_class"] == "DISTRIBUTOR_IDENTITY"
                and citation["authority"] == "supplier"
                and citation["verdict"] == fact["verdict"] == "CONFIRMED - distributor identity only",
                mpn + " requires an approved distributor listing")
        extract = src["evidence_extract"]
        require(sha256(extract.encode()).hexdigest() == src["sha256"] == pin,
                mpn + " listing extract changed")
        fields = decode(extract)
        identity = fact["value"]
        code = item["order_code"]
        packages = {"0603": "0603", "SMD-3 3.8×3.6 mm": "SMD-3P,3.8x3.6mm"}
        require(item["supplier"] == "LCSC"
                and code == identity["lcsc"] == src["document_number"] == fields["componentCode"]
                and mpn == item["mpn"] == identity["mpn"] == fields["componentModelEn"]
                and item["manufacturer"] == identity["manufacturer"]
                and item["manufacturer"].upper() == fields["componentBrandEn"]
                and packages[item["package"]] == fields["componentSpecificationEn"]
                and src["authoritative_url"] == "https://jlcpcb.com/partdetail/" + code,
                mpn + " distributor identity mismatch")
        citation.update(url=src["authoritative_url"], revision=src["revision"],
                        date=src["retrieval_date"], locator=f"{src['document_title']} · {fid} · {sid}")


def create(identity):
    key=identity["key"]
    s=int(key[1:4])
    v=key.split("-")[1]
    ids=identity["controls"]
    patch,risk,test,criterion,subject,formula,result,units,assume=CASES[key]
    purpose,topology,timing,reset,simultaneous,inactive,detail=STORY[s]
    change=CHANGES.get(key,"")
    b=Voice()
    gates=any(c in ids for c in ("iEXT","iFREEZE"))
    power=["VCC","VEE","GND","+REF","-REF"]
    if s!=34:
        power.append("5V")
    if gates:
        power.append("CREF")
    b.block("rack","engine","power","Protect the bus and furnish "+", ".join(power),
            "Reverse diodes and separate PTCs before reservoirs","Shrouded entry, filtered precision reference and inverter"+
            (", filtered local regulator" if s!=34 else ""))
    b.block("hands","front","mixed","Read "+", ".join(c[1:] for c in ids if c[0]!="o"),
            "Switched normals and isolated wipers","Input followers, lamp feedback and debounced toggles where fitted")
    b.block("path","engine","mixed" if s!=34 else "analog",purpose,(detail+" "+change).strip(),topology)
    b.block("send","front","analog","Drive "+", ".join(c[1:] for c in ids if c[0]=="o"),
            "One driver per tip, no cross-normal","Local unity feedback before series isolation")
    for recipe in ["power","reference"]+(["logic"] if s!=34 else [])+(["threshold"] if gates else []):
        b.call(recipe,"rack",recipe)
    b.cross("rack","hands","supply",power)
    b.edge("hands","send","VCC VEE GND","supply")
    b.edge("rack","path",", ".join(power),"supply")
    if s in TIME:
        name,event,actions=TIME[s]
        b.block("time","engine","mixed",name,timing,"Schmitt NAND control and "+{
            31:"synchronous counters",32:"polarity complements",33:"registers, ramp comparison and clear one-shots",
            35:"reset and direction logic"}[s])
        b.edge("rack","time",", ".join(power),"supply")
        if s!=31:
            b.edge("path","time",event,"analog and comparator decisions")
        b.edge("time","path",actions,"logic 0/5 V")
    panel(b,s,ids)
    ENGINES[s](b,v)
    b.pack()
    finish(b,ids)
    supplier_citations(b.plan)
    out=API["expand"](b.plan,{x["id"]:x["board"] for x in b.blocks},key+".csv")
    pop=out["population"]
    for block in b.blocks:
        block["instances"]=[n["id"] for n in pop["needs"] if n["block"]==block["id"]]
    for c in b.controls:
        c["instance"]=out["front"][c["id"]]
        if c["role"]=="input":
            assert c["normal"]==out["normals"][c["id"]]
    behavior=dict(timing=timing,startup="Bring up both rails together. Discard the first second and wait for stable outputs.",
        reset=reset,simultaneous=(simultaneous+" "+change).strip(),
        clipping={31:"Above clock limits expect missed edges. Excess mix clips at driver swing.",
                  32:"Angle clips at the quadrant limits. Excess pitch can collapse or distort the loop.",
                  33:"Out-of-range timing CV can prevent timeout. Remove it and reset.",
                  34:"Excessive difference rolls off. Excess input or leakage can clip the product path.",
                  35:"Excess feedback or depth can overdrive the rectifier. Reduce depth before recovery."}[s],
        inactive=inactive,failure=risk+" Discard output on rail loss or a sustained short.",
        recovery="Remove the offending patch and reduce levels. If state persists, discharge both rails and restart, then repeat the witness.",
        impedance="Keep raw wipers on front. Keep timing capacitors, virtual grounds and any stored charge on engine. Cross only buffered signals, logic and the listed contact filters.",
        depth_with_cable="Front and engine, 10 mm shoulder, 12 mm stack. About 53 mm including rear plug and cable by two-board precedent, allow 5 mm extra pending bend and engagement tests.",
        processing=None)
    row=dict(scope="proposal",version=1,key=key,family=identity["family"],hold=True,tests="NOT RUN",
        delta=identity["delta"],patch=patch,controls=b.controls,supplemental=[],
        diagram=dict(drawing=key+".md",blocks=b.blocks,edges=b.edges),behavior=behavior,
        experiment=dict(risk=risk,procedure=test,criterion=criterion),population=pop,sources=out["sources"],
        analysis=key+".md",calculations=[dict(subject=subject,formula=formula,result=result,units=units,assumptions=assume)])
    budget(row)
    check_circuit(row,identity)
    API["reconcile"](row,b.plan)
    return row,b.plan


def budget(row):
    counts=Counter()
    for line in row["population"]["lines"]:
        counts[line["mpn"]]+=line["qty"]
    def calc(subject,formula,result,assumptions,units="mA"):
        row["calculations"].append(dict(subject=subject,formula=formula,result=round(result,3),units=units,assumptions=assumptions))
    hands=Counter(c["id"][0] for c in row["controls"])
    light=2.31*hands["s"]
    trim_load=counts["TC33X-2-203E"]*.67 if row["key"].startswith("P034") else 0
    ref=trim_load+.625*hands["s"]+.063*hands["k"]+1.25*hands["b"]+1
    calc("Lamp ceiling",str(hands["s"])+" × 2.31",light,"5.01 V on 2.178 kΩ, rounded up")
    calc("Reference load","0.625s + 0.063k + 1.25b + 1 + "+str(trim_load),ref,"s, k, b are track counts at −20%, 1 mA for networks plus 0.67 per bipolar offset trim")
    analog={"OPA4197IPWR":6,"SSI2164S-TU":8,"LM13700MX/NOPB":5,"AD633ARZ-R7":6,
            "TMUX6112PWR":.05,"AS3340AD":12}
    shared=sum(counts[m]*i for m,i in analog.items())
    calc("Dual rail allowance"," + ".join(f"{counts[m]} × {i:g}" for m,i in analog.items() if counts[m]),shared,
         "In order of fitted types only. "+", ".join(m for m in analog if counts[m]))
    if counts["LM13700MX/NOPB"]:
        # Reserve both sides for bias supplied through the drive amplifiers.
        calc("Loaded carrier feed","40 nA × 51.051 kΩ + 0.25 mV + 55 µA × 10 Ω + 0.005 mV",
             ceil(1000*(40e-6*51051+.25+.55+.005))/1000,"Rounded-up conditional limit after 100 ms. Verify each feed ≤10 mV with loads attached","mV")
        calc("OTA bias reserve","4 × 1.1",4.4,"Four bias arms, each below 1.1 mA at the proposed drive limit")
        shared+=4.4
    logic=0
    if counts["UA78L05ACDR"]:
        logic=7+3+1.2*counts["LM393BIPWR"]+hands["t"]*.54+counts["NOISE2"]*5+counts["SSI2130Q-RT"]*5
        calc("Regulator input","7 + 3 + 1.2 per comparator pair + 0.54 per toggle + 5 per source IC on 5V",logic,
             "Quiescent allowance, logic, CREF, collector pulls, contacts and source. Verify transient loads")
        calc("Regulator heat","6.3 × (input − 7) + 11.3 × 7",6.3*(logic-7)+11.3*7,"Ignore filter drop for heat estimate","mW")
    plus=shared+logic+light+ref+1.2+counts["LM393BIPWR"]+8
    minus=trim_load+shared+counts["MC79L05ACDR"]*7+counts["SSI2130Q-RT"]*5+10
    dual="dual + OTA bias reserve" if counts["LM13700MX/NOPB"] else "dual"
    calc("Positive rail",dual+" + regulator + lamps + reference load + 1.2 + comparator packages + 8",plus,
         "Continuous proposal including 8 mA signal and output allowance")
    calc("Negative rail",dual+" + 7 per negative regulator + 5 per SSI2130 + 10 + "+str(trim_load),minus,
         "Includes inverted reference loads and signal returns")
    assert ref<10 and logic<20 and max(plus,minus)<120,(row["key"],plus,minus,logic,ref)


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
          "## Panel interface","Original legend retained for each ID. Toggle order is open then grounded.",
          table(["ID","Legend","Role","Priority","Action","Range","Normal","Load","States or lamp","Instance"],
             [[c[k] for k in ("id","label","role","priority","function","range","normal","load")]+[
                 " → ".join(c["states"]) or c["lamp"] or "—",c["instance"]] for c in row["controls"]]),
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
        if i["circuit_group"]!="C07":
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
    save("README.md","""# Tone sources · five ways to move a note

Hold a top note and draw lower voices beneath it, turn a sine around a circle, separate bursts of noise, play the difference between two pitches or stop and reverse a triangle. Each link follows one gesture through its own circuit, controls, experiment and quantity-one parts list. A and B independently change Core. Compact and Play share the same electrical population.

**Physical hold. Hardware tests NOT RUN.** Read the [engineering limits, sources and open decisions](engineering.md) before comparing counts. Fitted means proposed installed instances including sockets and installed devices. Pairs count plug/socket interconnects. Open counts distinct MPNs with missing manufacturer or suffix evidence, including unresolved device and supplier suffixes. Every group still needs assembly confirmation. Rail estimates in mA exclude faults and inrush.

"""+table(["Version","Instrument","Front","Fitted","ICs","Used","Parked","Pairs","Groups","Open","+12","−12"],totals)+"""

See the [sensitivity calculations and regression results](review.md) for clock fan-out, low-pitch distortion, event density, carrier offsets and reverse gain.

The [panel manifest](interfaces.json) retains each editable label, control key, role, order code and physical instance. See [records](records.json) for complete standalone populations and [plans](recipes.json) for their logical inputs. The CSV repeats group counts on each physical instance. Count rows once.

Edit the source tables in `front.py`, `studies.py` and `engines.py`. Run these checks from the root, omitting `--check` to rebuild the local projections.

```sh
python3 -B -m prototype.C07.build --check
python3 -B -m prototype.C07.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C07
```
""")
    print(len(rows),"versions,",sum(len(x["controls"]) for x in rows),"interface mappings")


if __name__=="__main__":
    main(sys.argv[1:]==["--check"])
