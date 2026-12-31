"""Offline witnesses and adversarial proposal checks."""
from copy import deepcopy
import json
import numpy as np
from prototype.shared.contract import catalog, digest
from prototype.shared.circuits import check_circuit
from .build import ROOT, API
from prototype.C47.variant_checks import exercise
from .reference import run, pick, power


def refuse(call):
    try:
        call()
    except (ValueError, AssertionError, KeyError):
        return
    raise AssertionError("damaged case accepted")


def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    first = run()
    assert first == run() and np.isfinite(first).all()
    print("Numerical witnesses",first)
    refuse(lambda:pick([],7))
    refuse(lambda:power(np.full(2048,np.nan)))
    rows=json.loads((ROOT/"records.json").read_text())
    plans=json.loads((ROOT/"recipes.json").read_text())
    locks=json.loads((ROOT/"digests.json").read_text())
    assert len(rows)==15
    API["validate_group"](ROOT,rows,[])
    for row in rows:
        key=row["key"]
        assert locks[key]==digest(row)
        assert row["calculations"][-1]["result"]>0
        assert all(m["result"]<40960 for m in row["calculations"] if m["units"]=="cycles/block")
        assert row["behavior"]["reset"] and row["tests"]=="NOT RUN"
        assert key in plans
        damaged=deepcopy(row)
        damaged["population"]["needs"].pop()
        refuse(lambda:API["reconcile"](damaged,plans[key]))
        damaged=deepcopy(row)
        damaged["diagram"]["edges"][0]["source"]="absent"
        refuse(lambda:API["reconcile"](damaged,plans[key]))
    ids=catalog()[1]
    exercise(rows,ids,refuse)
    for row in rows:
        ident=ids[row["key"]]
        check_circuit(row,ident)
        if row["key"].endswith("-A"):
            damaged=deepcopy(row)
            damaged["controls"][-1]["id"]=ids[row["key"][:-1]+"B"]["controls"][-1]
            refuse(lambda:check_circuit(damaged,ident))
    print("PASS",len(rows),"proposals",sum(r["population"]["fitted"] for r in rows),"fitted instances across alternatives")


if __name__=="__main__":
    main()
