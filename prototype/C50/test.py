"""Offline witnesses and adversarial proposal checks."""
from copy import deepcopy
import json
import numpy as np
from prototype.shared.contract import catalog, digest
from prototype.shared.circuits import check_circuit
from .build import ROOT, API
from prototype.C47.variant_checks import exercise
from .reference import run, invalid, latch, texture_step


def refuse(call):
    try:
        call()
    except (ValueError, AssertionError, KeyError):
        return
    raise AssertionError("damaged case accepted")


def texture_ties():
    """Independent decimal setpoints and reachable 512-sample decisions for P249."""
    # Explicit lower and upper levels from the panel spec, including extreme controls.
    levels = (
        (.10, .05, .05, .15),
        (.10, .09, .01, .19),
        (.40, .00, .40, .40),
        (.40, .05, .35, .45),
        (.40, .09, .31, .49),
        (.45, .00, .45, .45),
        (.45, .05, .40, .50),
        (.45, .09, .36, .54),
        (.90, .09, .81, .99),
    )
    for centre, width, lower, upper in levels:
        for active, tie in ((False, upper), (True, lower)):
            probes = (np.nextafter(tie, 0.), tie, np.nextafter(tie, 1.))
            decisions = [latch(v, active, centre, width) for v in probes]
            assert decisions == [False, True, True], (centre, width, active, decisions)

    t = np.arange(512) / 46875
    window = np.hanning(512)
    air, body, hit = (True, False, False), (False, True, False), (False, False, True)
    x = np.sin(2*np.pi*406*t)
    for gain, expected in ((.8500000001, body), (.85, hit), (.8499999999, hit)):
        prior = abs(np.fft.rfft(gain*x*window))
        gates, flux, state = texture_step(x, prior, edge=.1, hyst=.05)
        if gain == .85:
            assert flux == .15
        assert gates == expected and state == (False, expected == hit)
    for shift, expected in ((-1e-6, body), (0., air), (1e-6, air)):
        y = np.sin(2*np.pi*(3501.580405795459+shift)*t+.07)
        prior = abs(np.fft.rfft(y*window))
        gates, flux, state = texture_step(y, prior, (True, False))
        assert flux == 0. and gates == expected and state == (expected == air, False)
    print("PASS P249 inclusive entry and retention, 54 scalar probes and six spectral frames")


def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    texture_ties()
    first = run()
    assert first == run() and np.isfinite(first).all()
    print("Numerical witnesses",first)
    refuse(invalid)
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
