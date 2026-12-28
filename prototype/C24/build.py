"""From the repository root run python3 -B -m prototype.C24.build [--check]."""
from collections import Counter
from pathlib import Path
import csv
import io
import json
import sys

from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from .hardware import build, API
from .studies import (NAMES, FRONT, PATCH, TIMING, RESET, INACTIVE, LIMITS, TIES,
                      TESTS, processing, witness, calc)

ROOT = Path(__file__).resolve().parent
TOPOLOGY = {
116:("Through zero or full recharge, each voice retains a separate history","Six switched stores with live bootstrapped decay and a passive mean follower"),
117:("Latch sector levels and prepare one amplitude per event","Five filtered ADC inputs, dual SPI DAC with A at gain two"),
118:("Select target and speed together. BOW keeps following RAW. A separate latch lets NEAR pulse only on the first in-band result per visit","Two four-way switch banks, OTA, steering amplifier and dual threshold detector"),
119:("Sample width without changing the route of a held strike","Five filtered and protected ADC paths, no analog signal routing"),
120:("Read the same address twice with separate acquisition phases","Two four-way banks, independent buffered stores and reset paths")}


REGULATOR_HOLD = (
    "C87360 minimum load HOLD. The 4.75…5.25 V assumption for logic.ic requires evidence of "
    "1…40 mA output at 7…20 V input under TI SLVS010X §6.7. Until then CREF, receiver margins "
    "and all +5 V timing and stress estimates remain conditional.")


def static_load(row,s):
    """Resistive paths with every gate collector released. No claimed load floor."""
    key = row["key"]
    gates = [n["id"].split(".")[0][1:] for n in row["population"]["needs"] if n["role"]=="gate load"]
    divided = len(gates) if s in (117,119) else 0
    state = "Hold "+", ".join(gates)+" high together after startup."
    if key in ("P116-A","P120-A"):
        state += " Leave the +5 V switch contacts open."
    if s==118:
        state += " Reset makes RAW and BOW equal, releasing both window collectors."
    if key=="P120-B":
        state += " Use the fixed DEFER cable with tip high so both flags release."
    formula = "5/(20+10)"
    if divided:
        formula += f" + {divided} × 5/(4.7+10+20)"
    return calc("C87360 static subtotal",formula,5/30+divided*5/34.7,"mA",
                state+" Nominal 5 V, kΩ. Count only the CREF divider"+
                (" and released GPIO divider paths" if divided else "")+
                ". Other DC contributions lack a demonstrated floor. Minimum load HOLD.")


def power(row,s):
    codes = Counter()
    pop = row["population"]
    for line in pop["lines"]:
        codes[line["order_code"]] += line["qty"]
    gates = sum(n["role"]=="gate load" for n in pop["needs"])
    sliders, knobs = codes["C17590043"], codes["C5830005"]
    extra = sum(x["id"].endswith("pull") and x["block"]=="path" for x in pop["needs"])
    switches = 0 if s in (117,119) else codes["C908280"]
    conditioning = row["key"] in ("P118-A","P120-B")
    reserve = 3.1 if conditioning else 3
    logic = 7+gates*1.13+(switches+extra)*.54+reserve
    ref = (0 if s==116 else sliders*.627)+knobs*.063+1.1
    lamp = sliders*2.31
    amps = 6*codes["C2057327"]+.05*codes["C2673384"]+5*codes["C174050"]
    cmp = codes["C2869777"]
    cpu = 20 if s in (117,119) else 0
    plus = amps+cmp+logic+ref+lamp+cpu+1.2+6
    minus = amps+8
    row["calculations"].extend([
        static_load(row,s),
        calc("Lamp ceiling",f"{sliders} × 2.31",lamp,"mA","All red meters, 5.01 V / 2178 Ω rounded up"),
        calc("Reference load",f"{0 if s==116 else sliders} × 0.627 + {knobs} × 0.063 + 1.1",ref,"mA","−20% track tolerance, inverter and other loads. DEC driven by ENV"),
        calc("Logic feed",f"7 + {gates} × 1.13 + {switches+extra} × 0.54 + {reserve}",logic,"mA","Input budget with IQ, sinking pull-ups, threshold and switching reserve. Cannot establish minimum output current"),
        calc("Positive rail",f"{amps:g} + {cmp} + {logic:g} + {ref:g} + {lamp:g} + {cpu} + 1.2 + 6",plus,"mA","Op amps, mux and OTA, comparators, logic, reference load, lamps, processor chain, REF IQ and other loads"),
        calc("Negative rail",f"{amps:g} + 8",minus,"mA","Amplifiers and switch allowance plus sinking reserve. Magnitude")])
    assert logic < 20 and ref < 10 and max(plus,minus)<96, (row["key"],plus,minus,logic)


def create(identity):
    key = identity["key"]
    s,v = int(key[1:4]),key.split("-")[1]
    j = ["Core","A","B"].index(v)
    states, body, calculations = witness(s,v)
    timing = TIMING[s]
    if key=="P120-B":
        timing += " B copy adds 1.4 ms nominal plus selection delay. Hold DEFER high and low ≥1 ms."
    topology = TOPOLOGY[s]
    if key=="P117-A":
        topology = (topology[0],"Six filtered ADC inputs (REP1…5 and LEAN), dual SPI DAC with A at gain two")
    b,out = build(identity,timing,topology)
    risk, procedure, criterion = TESTS[s][j]
    start = "Wait 500 ms for both rails and reference, apply RST ≥10 ms and allow 5 ms low before a fresh clock. "
    start += ("Complete boot and eight stable scans first. Ignore held inputs until low." if b.cpu else
              "RC readiness, reset-dominant request registers and counter at Q0. Keep external gates low during power-up.")
    ties = TIES[s][v] if s==116 else TIES[s]
    if key=="P120-B":
        ties += " DEFER at a simultaneous CLK fall takes the previous completed word. New commit replaces any remaining word. Exclude ±100 µs about actual commit."
    row = dict(scope="proposal",version=1,key=key,family=identity["family"],delta=identity["delta"],
        hold=True,tests="NOT RUN",patch=PATCH[s][j],controls=b.controls,supplemental=[],
        diagram=dict(drawing=key+".md",blocks=b.blocks,edges=b.edges),
        behavior=dict(startup=start,timing=timing,reset=RESET[s],simultaneous=ties,clipping=LIMITS[s],
            inactive=INACTIVE[s],failure=REGULATOR_HOLD+" Ignore outputs on supply loss, overload, invalid timing or missed deadlines. Watch for this failure mode — "+risk.lower()+".",
            recovery="Clear the fault, discharge reservoirs, restart and verify idle levels before the first clock.",
            impedance="Keep raw wipers and tip feedback on front, high impedance stores, timing and converter inputs on engine. Cross via buffers or defined logic levels.",
            depth_with_cable="Two boards. Allow 10 mm front offset and 12 mm posts, approximately 43.3 mm to mated power and 53 mm with bend. Reserve 5 mm extra until tested.",
            processing=processing(s,v)),experiment=dict(risk=risk,procedure=procedure,criterion=criterion),
        calculations=calculations,population=out["population"],sources=out["sources"],analysis=key+".md")
    power(row,s)
    check_circuit(row,identity)
    API["reconcile"](row,b.plan)
    return row,b.plan,states,body


def table(headers,rows):
    def line(items):
        return "| "+" | ".join(str(x).replace("|","&#124;") for x in items)+" |"
    return "\n".join([line(headers),line(["---"]*len(headers))]+[line(r) for r in rows])


def summary(row):
    p = row["population"]
    ch = p["channels"]
    counts = [len(ch)]+[sum(len(x[k]) for x in ch) for k in ("used","unused","bypass")]
    gaps = sorted({x["order_code"] for x in p["lines"] if any(g["field"]!="assembly" for g in x["gaps"])})
    return [len(row["controls"]),p["fitted"],len(p["links"]),"/".join(map(str,counts)),len(p["lines"]),
            " / ".join(str(x["result"]) for x in row["calculations"][-2:]),", ".join(gaps)]


def report(row, states, body):
    key = row["key"]
    n = int(key[1:4])-116
    d = row["diagram"]
    p = row["population"]
    info = row["behavior"]
    edges = {}
    for edge in d["edges"]:
        route = (edge["source"],edge["destination"],edge["kind"])
        edges.setdefault(route,[]).append(edge["signal"])
    graph = ["```mermaid","flowchart LR"]
    for b in d["blocks"]:
        graph.append('    '+b["id"]+'["'+b["board"]+' · '+b["id"]+' · '+b["domain"]+'"]')
    for (src,dst,kind), signals in edges.items():
        graph.append('    '+src+' -->|"'+kind+' · '+', '.join(signals)+'"| '+dst)
    graph.append("```")
    state_table = [("Startup",info["startup"]),("RST high",info["reset"]),*states,("Idle",info["inactive"])]
    control_table = [[c["id"],c["label"],c["function"],c["range"],c["normal"],c["load"],
                      " / ".join(c["states"]) or c["lamp"] or "—"] for c in row["controls"]]
    ids = {i:x["mpn"] for x in p["lines"] for i in x["instances"]}
    channels = [[x["instance"],ids[x["instance"]],*[", ".join(y["slot"]+" · "+y["function"] for y in x[k]) or "—"
                  for k in ("used","unused")],", ".join(x["bypass"])] for x in p["channels"]]
    trace = {e["link"]:e["source"]+" → "+e["destination"] for e in d["edges"]}
    return "\n\n".join([
        "# "+key+" · "+NAMES[n],row["patch"],
        "**Proposed · physical hold · hardware tests NOT RUN.** [Electrical assumptions and sources](evidence.md) · [Expanded CSV]("+key+".csv) · [Panel roles](interfaces.csv)",
        "## Playing states",table(["Event","Response"],state_table),
        info["timing"]+" "+info["simultaneous"], info["clipping"]+" "+info["failure"]+" "+info["recovery"],
        "## Panel contract",FRONT[n],
        table(["Source","Print","Function","Range","Normal","Load","Up/down or lamp"],control_table),
        "## Signal flow","\n".join(graph),
        table(["Block","Purpose","Action","Implementation","Parts"],[[b["id"],b["purpose"],b["behavior"],b["topology"],len(b["instances"])] for b in d["blocks"]]),
        body,*([info["processing"]] if info["processing"] else []),
        "## Calculated checks",table(["Check","Expression","Result","Assumptions"],[
            [x["subject"],x["formula"],str(x["result"])+" "+x["units"],x["assumptions"]] for x in row["calculations"]]),
        "## Rejection test · NOT RUN",row["experiment"]["risk"]+". "+row["experiment"]["procedure"]+" "+row["experiment"]["criterion"],
        "## Board crossings",info["impedance"]+" "+info["depth_with_cable"],
        table(["Direction","Plug","Socket","Pins 1–3, trailing unused open"],[
            [trace[x["id"]],x["first"],x["second"],", ".join(x["signals"])] for x in p["links"]]),
        "## Package assignments",table(["Instance","Part","Used","Parked","Bypass"],channels),
        API["table"](row).rstrip()])+"\n"


def files():
    records,plans,summary_rows = [],{},[]
    buf = io.StringIO(newline="")
    cols = ["key","id","label","reason","role","priority","function","normal","range","load","states","lamp","centre_zero","block","instance","manufacturer","mpn","order_code"]
    writer = csv.DictWriter(buf,cols,lineterminator="\n",extrasaction="ignore")
    writer.writeheader()
    for key,identity in catalog()[1].items():
        if identity["circuit_group"]!="C24":
            continue
        row,plan,states,body = create(identity)
        lines = row["population"]["lines"]
        for c in row["controls"]:
            line, = [x for x in lines if c["id"] in x["controls"]]
            writer.writerow({**line,**c,"key":key,"states":" / ".join(c["states"])})
        records.append(row)
        plans[key] = plan
        summary_rows.append(["["+key+"]("+key+".md)",*summary(row)])
        yield key+".md",report(row,states,body)
        yield key+".csv",API["expanded_csv"](row)
    yield "interfaces.csv",buf.getvalue()
    for name,data in (("records",records),("recipes",plans)):
        yield name+".json",json.dumps(data,ensure_ascii=False,indent=1)+"\n"
    yield "README.md", """# Articulation · fifteen instruments

**Proposed only. Physical hold. Hardware tests NOT RUN.** Each option is one complete population for either front. Select a row for the playing states, diagram, analog or scheduling assumptions, pressure test, connector order, channel assignments and BOM. All grouped lines have an open assembly route. The final column flags other open fields including contact, programming, lamp and identity evidence. Each expanded CSV row is one proposed part. Never sum its repeated group quantity.

"""+table(["Option","Front","Fitted","Pairs","IC/used/parked/bypass","Open lines","+ / − mA","Other gaps by code"],summary_rows)+"""

**[C87360 minimum load HOLD](evidence.md#logic-regulator-minimum-load) applies to all fifteen options.** The current columns budget rack demand. The last column tracks grouped part evidence. The separate operating-condition hold is recorded in each study under C87360 static subtotal and in its failure conditions. No additional load has been selected.

[Engineering and sourcing](evidence.md) · [Circuit records](records.json) · [Independent recipe obligations](recipes.json) · [Panel handoff](interfaces.csv)

Both arrangements keep the full control set. Preserve the first letter of the source key as its role and use the label field separately. W1 through W5 shorten WIDTH to protect the digit. Switch captions read up then down. No centre clicks. Reverse the track terminals when rotating a slider to keep upward travel positive. Front parts include integral lamps. No separate lamp rods, DNP, sockets or alternates. Knobs, fasteners, nut and washer sets, spacers, panel and removable leads are counted separately in each report.

Run at repository root using Python 3.10 or later. Omit --check to regenerate this directory. The authoring helpers import the reviewed step-memory allocator and finishing schedule and call the common circuit recipe API. The shared validator only needs the emitted records and plans.

```sh
python3 -B -m prototype.C24.build --check
python3 -B -m prototype.C24.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C24
```
"""


if __name__=="__main__":
    for name,text in files():
        path = ROOT/name
        if sys.argv[1:]==["--check"]:
            if path.read_bytes()!=text.encode():
                raise SystemExit("stale "+name)
        else:
            path.write_bytes(text.encode())
    print("15 variant reports, CSVs, records, obligations and panel handoff verified")
