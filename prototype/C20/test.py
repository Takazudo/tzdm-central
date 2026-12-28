"""Independent circuit obligations and analytic checks. No hardware or firmware."""
import csv
import json
from copy import deepcopy
from math import atan, hypot, pi
from collections import Counter
from .parts import ROOT, API
from .response import endpoints, supply_check, transient_checks
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit


def read(name):
    return json.loads((ROOT/(name+".json")).read_text())


def require(value, msg):
    if not value:
        raise ValueError(msg)


def audit(row,plan,identity):
    check_circuit(row,identity)
    API["reconcile"](row,plan)
    supply_check(plan)
    p=row["population"]
    key=row["key"]
    s=key[:4]
    n={x["id"]:x for x in p["needs"]}
    channels={x["instance"]:x for x in p["channels"]}
    parts={i:l["mpn"] for l in p["lines"] for i in l["instances"]}
    quantities=Counter(parts.values())
    sensitive={
        "P096":["strike","gainFB","diffminus","eventR","eventC","backlash","cutpair"],
        "P097":["pedProtect","returnCap","wetFB","drybendpair","wetbendpair","cueWetcap","directcap"],
        "P098":["bridge","residFB","setFine","limit","scaleFB"],
        "P099":["clockint","toneint","svfb","listenin","hyst","sense","hold","decay"],
        "P100":["cpu.swd","cpu.clock","cpu.core","STARTup","BACKup","thr3","OPENsettle","MISSidle"]
    }
    require(set(sensitive[s])<=n.keys(),key+" missing functional part")
    for k,obligations in {
        "P096-A":["oBODY.panel","oBODY.limit"],"P096-B":["iMUTE.pull","timeff1"],
        "P097-A":["handsmux1","pathmux1","muteBleed"],"P097-B":["cleanNormal","iCLEAN.load"],
        "P098-A":["lagCap","lagFB"],"P098-B":["memory","attack","standby","peakGain","peakSeries","peakReturn","oPEAK.sense"],
        "P099-A":["normal","iEXT.load"],"P099-B":["listenCVtop","listenCVfoot"],
        "P100-A":["tHOLD.pull","smoothseries","steadyseries","oCV.sense"],"P100-B":["CLEARup","CLEARhyst"]
    }.items():
        if s==k[:4]:
            require(all((x in n)==(key==k) for x in obligations),key+" delta "+k)
    for c in row["controls"]:
        if c["role"]=="output":
            limit="pedProtect" if c["id"]=="oPED" else c["id"]+".limit"
            require(parts[limit]=="RC1206FR-7W1K5L",key+" tip guard")
    if s in ("P097","P099"):
        require(quantities["SSI2164S-TU"]==1 and len(channels["pathquad1"]["used"])==(4 if s=="P097" else 2),key+" VCA use")
        require(quantities["RC0603FR-07499RL"]==quantities["CC0603JRNPO9BN561"]==len(channels["pathquad1"]["used"]),key+" VCA compensation")
    if s=="P099":
        require(n["sense"]["terminals"].startswith("envelope to detect plus"),"SEEN latches")
        require(any("envelope from + activity" in j["function"] for a in channels.values() for j in a["used"]),"missing follower")
    if s=="P100":
        require(len(channels["cpu.processor"]["bypass"])==18 and quantities["RP2354B"]==1,"processor bypass")
        require("3V2" in n["handslow1"]["terminals"],"logic voltage")
    if s=="P096":
        require(all(parts["leak"+str(j)]=="RC0603FR-071ML" for j in range(5)),"pickup load")
    if s=="P098":
        require(parts["bridge"]=="LT5400ACMS8E-1#PBF" and parts["pathdual1"]=="OPA2197IDR","bridge")
    require(max(c["result"] for c in row["calculations"][-2:])<120,key+" hot hold")


def witnesses():
    for source,minimum in ((1,.60),(10,.94)):
        response=source/(source+.2)/hypot(1,1/(2*pi*40*5e-3*(source+.2)))
        require(response>minimum,"pickup bass")
    require(.95<10/10.2*100/101.5<1 and .80*100100*110e-9<.010,"tap and mute")
    def gain(x):
        return 10**(-(.082*x+.82*max(0,x-2.5))/.66)
    require(gain(0)==1 and gain(5)<.001 and .48<gain(2.5)<.50,"throw")
    require(gain(5-5/1.00171)>.99 and 5/1.0015/1.015>4.9,"tail and comparison")
    require(2*.00005*11<.002 and 2*atan(2*pi*1000*1e5*22e-12)>.025,"null")
    centre=1/(2*pi*20000*1e-8)
    loop=(8*1.25/pi**2)/1.015*10/61*9.2/3*3.74
    require(790<centre<800 and loop-.9>.224 and 5*100/1110>.224,"loop detection and reverse bias counterexample")
    require(1/1.015>.98 and 10**(-2.5/.66)<.001,"external and gaps")
    def event(t,clear=False):
        if clear:
            return None
        return "EARLY" if t<10 else "GOOD" if t<=20 else "LATE" if t<=40 else "MISS"
    require([event(t) for t in [0,9,10,20,25,40,41]]==["EARLY","EARLY","GOOD","GOOD","LATE","LATE","MISS"],"window")
    require(event(40,True) is None and abs(3.2*1.5*128/512-1.2)<1e-9,"abort and delay")
    require((2*3.2/pi)*3/(1+(2*pi*93750*.001)**2)<.00002,"ripple")


def rejects(reason, test, *args):
    try:
        test(*args)
    except ValueError as exc:
        require(reason in str(exc), "unexpected rejection "+str(exc))
        return
    raise ValueError("expected rejection "+reason)


def polarity_legends(row, front):
    # NOR keeps the signal on throw 3. INV selects the opposite copy on throw 1.
    switch, function, terminals = {
        "P097": ("tPHASE", "Keep or invert return", "2 wet selected, 3 wet, 1 reverse"),
        "P098": ("tFLIP", "Keep or invert scaled B", "2 signed tap, 3 positive, 1 inverted"),
    }[row["key"][:4]]
    control = next(c for c in row["controls"] if c["id"] == switch)
    interface = next(c for c in front if c["id"] == switch)
    need = next(n for n in row["population"]["needs"] if n["id"] == control["instance"])
    require(control["states"] == interface["states"] == ["NOR", "INV"], "polarity legends")
    require(control["function"] == function and control["normal"] == "As set, throw 3 then 1"
            and need["terminals"] == terminals, "polarity throw order")


def receiver_identity(line, citation):
    repo = ROOT.parents[1]
    owner = repo / ".claude/skills/component-ti-opa2197idr"
    selection = json.loads((repo / "circuit/publication/selection.json").read_text())
    source_id = "src-opa2197idr-jlcpcb"
    source = next(x for x in json.loads((owner/"sources.json").read_text())["sources"]
                  if x["source_id"] == source_id)
    fact = next(x for x in json.loads((owner/"facts.json").read_text())["facts"]
                if x["fact_id"] == "fact-opa2197idr-lcsc-identity")
    require(source_id in selection["sourceIds"] and source_id in selection["linkableSourceIds"]
            and fact["source_id"] == source_id and fact["record_id"] == source["record_id"],
            "receiver source selection")
    require(citation["id"] in line["evidence"] and citation["authority"] == "supplier"
            and citation["url"] == source["authoritative_url"]
            and citation["date"] == source["retrieval_date"]
            and citation["revision"] == source["revision"]
            and citation["locator"] == fact["locator"] and citation["verdict"] == fact["verdict"],
            "receiver public citation")
    value = fact["value"]
    require(line["mpn"] == value["mpn"] and line["manufacturer"] == value["manufacturer"]
            and line["supplier"] == "JLCPCB" and line["order_code"] == value["lcsc"] == source["document_number"]
            and all(k+"="+line[k] in citation["conditions"] for k in ("supplier","order_code","mpn")),
            "receiver supplier identity")


def main():
    rows,plans,interfaces=read("records"),read("recipes"),read("interfaces")
    ids=catalog()[1]
    require(set(plans)==set(interfaces)=={k for k,i in ids.items() if i["circuit_group"]=="C20"},"keys")
    for row in rows:
        k=row["key"]
        audit(row,plans[k],ids[k])
        with (ROOT/(k+".csv")).open(encoding="utf-8") as f:
            lines=list(csv.DictReader(f))
        actual={x["instance"]:x for x in lines}
        require(len(lines)==len(actual)==row["population"]["fitted"],"CSV quantity")
        require([x["id"] for x in interfaces[k]]==ids[k]["controls"],"front keys")
        for c in interfaces[k]:
            item=actual[c["instance"]]
            require((item["mpn"],item["order_code"],item["control"])==(c["mpn"],c["code"],c["id"]),"front identity")
        by_ref = {ref:line for line in row["population"]["lines"] for ref in line["instances"]}
        if k=="P096-B":
            require(len(lines)==128 and actual["timeff15V"]["order_code"]=="C14663","5 V package count")
            bad=deepcopy(plans[k])
            ff=next(x for x in bad["local"] if x["id"]=="timeff1")
            ff["rails"]={"VCC":"timeff1VCC","VEE":"timeff1VEE"}
            rejects("terminal/bypass rails",supply_check,bad)
        if k.startswith(("P097-", "P098-")):
            polarity_legends(row, interfaces[k])
            reversed_front = deepcopy(interfaces[k])
            next(c for c in reversed_front if c["id"] in ("tPHASE", "tFLIP"))["states"].reverse()
            rejects("polarity legends", polarity_legends, row, reversed_front)
        if k.startswith("P098-"):
            citation=next(x for x in row["sources"] if x["id"]=="measure-dual-supplier")
            receiver=by_ref["pathdual1"]
            receiver_identity(receiver,citation)
            rejects("receiver public citation",receiver_identity,receiver,dict(citation,url="https://example.invalid/"))
            rejects("receiver supplier identity",receiver_identity,dict(receiver,supplier="other"),citation)
        if k=="P098-B" or k.startswith("P099-"):
            ref,role=("memory","PEAK") if k=="P098-B" else ("toneint","FREQ")
            gap=next(g for g in by_ref[ref]["gaps"] if g["field"]=="warm insulation")
            require(role in gap["consequence"] and "one-second" not in gap["consequence"],"timing application")
        if k=="P098-B":
            transient_checks(by_ref)
        if k.startswith("P099-"):
            span=next(c["range"] for c in interfaces[k] if c["id"]=="kFREQ")
            require(span==next(c["range"] for c in row["controls"] if c["id"]=="kFREQ"),"FREQ copy")
            tuning=endpoints(by_ref,span)
            print(k,"Hz and clockwise fraction",*(round(x,5) for x in tuning))
            rejects("tone endpoints",endpoints,dict(by_ref,toneint=by_ref["bandint"]),span)
            rejects("detector tuning",endpoints,dict(by_ref,bandint=by_ref["toneint"]),span)
            rejects("FREQ manifest",endpoints,by_ref,"492.6 Hz…33.3 kHz")
    for mutate in (lambda p:p["lines"][0]["instances"].pop(),
                   lambda p:p["needs"].append(p["needs"][0]),
                   lambda p:p["channels"][0]["used"].clear(),
                   lambda p:p["links"][0].update(second=p["links"][0]["first"]),
                   lambda p:next(n for n in p["needs"] if n["kind"]=="front").update(role="other"),
                   lambda p:p["channels"][0].update(capacity=99)):
        row=deepcopy(rows[0])
        mutate(row["population"])
        try:
            check_circuit(row,ids[row["key"]])
        except ValueError:
            continue
        raise ValueError("bad ledger survived")
    witnesses()
    print("PASS 15 physical ledgers, panel identities, variant isolation, six rejection fixtures and analytical witnesses. Hardware NOT RUN.")


if __name__=="__main__":
    main()
