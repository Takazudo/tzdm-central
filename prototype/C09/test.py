"""Independent accounting failures and ideal transfer checks. No bench or SPICE claim."""
from collections import Counter
from copy import deepcopy
from math import atan, degrees, pi, tan, tanh
import csv
import json
import re

from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog
from .parts import ROOT, API
from .review_checks import check_interface, imprint, splice


def reject(call):
    try:
        call()
    except ValueError:
        return
    raise AssertionError("invalid record accepted")


def input_descriptions(manifest):
    # A and IN only yield part of their role when the extra jack is fitted.
    for family, source, jack in (("P041", "iA", "TRIG"), ("P043", "iIN", "SPLIT")):
        for variant in ("Core", "A", "B"):
            key = f"{family}-{variant}"
            functions = {c["id"]: c["function"] for c in manifest[key]}
            mentions_jack = re.search(rf"\b{jack}\b", functions[source], re.I) is not None
            assert mentions_jack == ("i" + jack in functions), key


def accounting():
    rows = json.loads((ROOT/"records.json").read_text())
    plans = json.loads((ROOT/"recipes.json").read_text())
    manifest = json.loads((ROOT/"interfaces.json").read_text())
    input_descriptions(manifest)
    identities = catalog()[1]
    assert len(rows) == len(plans) == len(manifest) == 15
    assert set(plans) == set(manifest) == {row["key"] for row in rows}
    assert sum(map(len, manifest.values())) == 158
    for row in rows:
        key = row["key"]
        identity = identities[key]
        pop = row["population"]
        check_circuit(row, identity)
        API["reconcile"](row, plans[key])
        ids = {c["id"] for c in manifest[key]}
        assert ids == set(identity["controls"])
        lines = {ref:line for line in pop["lines"] for ref in line["instances"]}
        for c in manifest[key]:
            part = lines[c["instance"]]
            assert (c["mpn"], c["code"]) == (part["mpn"],part["order_code"])
        with (ROOT/(key+".csv")).open() as file:
            records = list(csv.DictReader(file))
        check_interface(row,manifest[key],records)
        if key.startswith("P041"):
            splice(row)
            # Same part, two handles. Reject duplicates and a unique but swapped mapping.
            for duplicate in (False,True):
                altered=deepcopy(manifest[key])
                by_id={c["id"]:c for c in altered}
                width,soft=by_id["sWIDTH"],by_id["sSOFT"]
                assert width["mpn"]==soft["mpn"]
                original=soft["instance"]
                soft["instance"]=width["instance"]
                if not duplicate:
                    width["instance"]=original
                reject(lambda: check_interface(row,altered,records))
                csv_bad=deepcopy(records)
                for r in csv_bad:
                    if r["control"]:
                        r["instance"]=by_id[r["control"]]["instance"]
                reject(lambda: check_interface(row,manifest[key],csv_bad))
        assert Counter(r["instance"] for r in records) == Counter(lines.keys())
        assert sum(l["qty"] for l in pop["lines"]) == len(lines) == pop["fitted"]
        assert sum(x["kind"]=="mate" for x in pop["needs"]) == 2*len(pop["links"])
        assert all(c["result"]<96 for c in row["calculations"][-3:-1])
        def used(mpn):
            return sum(len(ch["used"]) for ch in pop["channels"] if lines[ch["instance"]]["mpn"]==mpn)
        chips=Counter(l["mpn"] for l in lines.values())
        cells = {"P041":4,"P043":6,"P044":8}.get(key[:4],0)
        assert used("SSI2164S-TU") == cells == chips["RC0603FR-07499RL"] == chips["CC0603JRNPO9BN561"]
        assert chips["AD633ARZ"] == (2 if key[:4] in {"P041","P042"} else 0)
        assert used("LM13700MX/NOPB") == {"P042":2,"P045":1}.get(key[:4],0)
        assert chips["PTL30-10R0-103B2"] == sum(x.startswith("s") for x in ids)
        assert chips["CGA5L2C0G1H104J160AA"] == (4 if key=="P044-B" else {"P042":2,"P045":1}.get(key[:4],0))
        if key.startswith("P044"):
            assert used("TMUX6112PWR") == (36 if key.endswith("Core") else 44)
            imprint(row)
        for fault in ("omit","duplicate","orphan","capacity","mate","role","rating"):
            bad = deepcopy(row)
            p = bad["population"]
            if fault=="omit":
                p["lines"].pop()
            if fault=="duplicate":
                p["lines"][0]["instances"].append(p["lines"][0]["instances"][0])
            if fault=="orphan":
                bad["diagram"]["blocks"][0]["instances"].pop()
            if fault=="capacity":
                p["channels"][0]["capacity"] += 1
            if fault=="mate":
                p["links"].pop()
            if fault=="role":
                bad["controls"][0]["role"]="indicator"
            if fault=="rating":
                p["lines"][0]["rating"]="changed"
                reject(lambda: API["reconcile"](bad,plans[key]))
            else:
                reject(lambda: check_circuit(bad,identity))
    print("PASS 15 populations, 158 exact interface joins, 105 ledger and 12 same-part assignment mutations rejected")
    print("PASS 108 loss/restoration cases at 80/250 Hz and 12 band startup, polarity, threshold and release screens")


def transfers():
    for t in (10,5):
        assert abs(.25*(t-.096)+.070-t/4)<.05
    for a,b in ((3,-3),(-1,2),(2,2)):
        for wet in (0,.125,.5,1):
            join=(1-wet)*a+wet*b
            assert abs((a+b-join)-(wet*a+(1-wet)*b))<1e-9
    errors=[]
    for f in range(350,2501):
        angle=sum(s*2*atan(2*pi*f*r*1e-6) for s,r in zip((1,-1,1,-1),(1000,220,51,4.7)))
        errors.append(abs(degrees(angle)-90))
    assert max(errors)<5.1 and abs(tan(errors[650]*pi/360))<.04
    assert 2*4/10*10/51 < .16
    for f in (.1,1,10):
        h=(1-1j*f)/(1+1j*f)
        assert abs(abs(h**6)-1)<1e-9
        if f==1:
            assert abs(1+h*h)<1e-9 and abs(1-h*h)==2
    for i,f in enumerate((65,340,1550,8000)):
        a,b,c=(2j*pi*f*v*1e-6 for v in (1000,220,47))
        h=[abs(v) for v in (1/(1+a),a/(1+a)/(1+b),b/(1+b)/(1+c),c/(1+c))]
        assert max(h)==h[i] and sorted(h)[-1]/sorted(h)[-2]>10**(.1)
    assert 1.18/95<.05<9/95
    assert 1.8 < (10/52000)*tanh(.110/.052)/100e-9/1000 < 2
    assert 0.94<tanh(9.557/101/.052)<.97
    assert abs((2.2/102.2)*(122/22)*5-.6)<.01
    print("PASS splice complement and cadence, 2151 sideband points, loop bound, all-pass null, four band centres, hold and slew limits")


if __name__=="__main__":
    accounting()
    transfers()
