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
    light = n * 2.31
    logic = 0 if not b.logic else 9 + .53*len(b.jobs["path","cmp"]) + 1.13*int(b.idx==44 and b.v=="B")
    dual = sum(count[part]*unit for part,unit in (
        ("OPA4197IPWR",6),("OPA4191IPWR",1),("AD633ARZ",6),("SSI2164S-TU",8),("TMUX6112PWR",.05),("LM13700MX/NOPB",5)))
    cmp = count["LM393BIPWR"]
    plus = dual + light + ref + 1.2 + logic + cmp + 6
    minus = dual + 8
    b.number("Positive reference",f"{n} × .625 + {count['PTV09A-4025F-B104']} × .063 + {count['PTV09A-4225F-B103']} × 1.25 + 1.1",
             ref,"mA","Pessimistic full track loads including signal pots, inverter and 1 mA local allocation")
    b.number("Integral lamps",f"{n} × 2.31",light,"mA","Wiper at most 5.01 V on 2.178 kΩ")
    b.number("5 V feed",f"9 + {len(b.jobs['path','cmp'])} × .53 + gate allowance" if b.logic else "No regulator",
             logic,"mA","7 mA regulator, 2 mA switching and control reserve, collector loads and optional HOLD gate")
    b.number("Positive rail",f"{dual:g} + {light:g} + {ref:g} + 1.2 + {logic:g} + {cmp} + 6",plus,"mA",
             "Dual supply packages, lamps, tracks, reference IQ, logic, comparator packages and drive reserve")
    b.number("Negative rail",f"{dual:g} + 8",minus,"mA","Dual supply packages and sink reserve")
    return plus,minus


if __name__=="__main__":
    for i in catalog()[1].values():
        if i["circuit_group"]=="C09":
            b,out=construct(i)
            print(i["key"],budget(b,out["population"]),out["population"]["fitted"])
