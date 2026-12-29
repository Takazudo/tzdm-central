"""Deterministic, ideal event tests tied to the actual allocated logic sections."""
from copy import deepcopy
from itertools import product
from math import log
import re


def functions(row):
    return [slot["function"] for ic in row["population"]["channels"] for slot in ic["used"]]


def gates(jobs, values):
    # Package allocation preserves gate request order. Evaluate only supplied cones.
    v = dict(values)
    for job in jobs:
        match = re.fullmatch(r"(\w+) = NAND\((\w+), (\w+)\)", job)
        if match:
            out, a, b = match.groups()
            if a in v and b in v:
                v[out] = not (v[a] and v[b])
    return v


def falling_test(row):
    jobs = functions(row)
    d = {j.split()[0]: j.split()[2] for j in jobs if " samples " in j}
    step, = [j.split()[2] for j in jobs if j.startswith("STEP on ")]
    wait, = [j.split()[2] for j in jobs if j.startswith("wait on ")]
    selectors = [(int(j[4]), j.split()[5]) for j in jobs if j.startswith("feed")]

    def state(old, new, falling, fall, changed):
        bits = dict(falling=falling, FALL=fall, RUN=True, take=True, late=True, changed=changed)
        for n in range(1,5):
            bits[f"T{n}"] = new > n
            bits[f"Q{n}"] = old > n
            bits[f"notQ{n}"] = old <= n
        return gates(jobs,bits)

    # Every transient address, prior direction and switch setting, including 2→3→2.
    cases = 0
    for old, transient, new, prior, enabled in product(range(1,6),range(1,6),range(1,6),[0,1],[0,1]):
        if old == transient:
            continue
        assert state(old,transient,prior,enabled,False)[wait]
        take = state(old,new,prior,enabled,False)
        after = take[d["falling"]]
        changed = take[d["changed"]]
        assert changed == (old != new)
        assert after == (prior if old==new else new<old)
        settled = state(new,new,after,enabled,changed)
        assert settled[step] == changed
        assert [x for x,en in selectors if settled[en]] == [6-new if enabled and after else new]
        cases += 1
    assert cases == 400


def reset_test(row):
    jobs = functions(row)
    phases = ["read","gap","copy"]
    inputs = {j.split()[0]: j.split()[2] for j in jobs if " rise at B," in j}
    reset = "CLEAR" if row["key"].startswith("P003") else "RESET"
    ff = {}
    for phase in phases:
        name = phase+"Request"
        job, = [j for j in jobs if j.startswith(name+" samples 5V on ") and "/CLR arm," in j]
        ff[name] = job.split()[4]
    assert ff == dict(readRequest="freshCLK",gapRequest="notread",copyRequest="notgap")
    assert any("copy to ackRC" in n["terminals"] for n in row["population"]["needs"])
    assert any("ackRC to GND" in n["terminals"] for n in row["population"]["needs"])

    for interrupted, held in product([None,*phases],[False,True]):
        clk = False
        stop = True
        ack = False
        q = {p:False for p in phases}
        requests = dict.fromkeys(ff,False)
        history = []
        previous = {}

        def advance():
            # Quiescent events, no propagation delays. An asserted reset dominates.
            nonlocal previous
            for _ in range(10):
                if stop:
                    q.update(dict.fromkeys(phases,False))
                v = gates(jobs,{"POR":True,reset:stop,"CLK":clk,"ackRC":ack,**requests,
                                **q,**{"not"+p:not x for p,x in q.items()}})
                for name,clock in ff.items():
                    if not v["arm"]:
                        requests[name] = False
                    elif v[clock] and not previous.get(clock,True):
                        requests[name] = True
                # Conservative 221 model, A low. A held-high B may also fire
                # on release. An ongoing pulse ends only by timeout or reset.
                for phase in phases:
                    b = inputs[phase]
                    if v["RUN"] and v[b] and (not previous.get("RUN") or not previous.get(b)) and not q[phase]:
                        q[phase] = True
                        history.append(phase)
                if previous == v:
                    return
                previous = v
            raise AssertionError("unstable phase logic")

        advance()
        stop = False
        advance()
        assert not history
        if interrupted:
            clk = True
            advance()
            for phase in phases:
                assert q[phase]
                if interrupted == phase:
                    break
                q[phase] = False
                advance()
        stop = True
        clk = held
        advance()
        if not held:
            clk = True
            advance()
        assert not any(requests.values()) and not any(q.values())
        history.clear()
        stop = False
        advance()
        assert not history and not any(q.values())
        # During release every downstream timer must have a low B input
        # even with an active limit and a previous freeze request.
        for limit, freeze, last in product([0,1], repeat=3):
            off = gates(jobs, dict(previous, low=limit, high=False, step3=True, Q3=False,
                                   notice=not freeze, lastIce=last))
            for name in set(inputs)-set(phases):
                assert not off[inputs[name]], name
        clk = False
        advance()
        assert not history
        clk = True
        advance()
        for phase in phases:
            assert [p for p in phases if q[p]] == [phase]
            if phase=="copy":
                ack = True
                advance()
                assert not any(requests.values()) and q["copy"]
            q[phase] = False
            advance()
        ack = False
        advance()
        assert history == phases and not any(q.values())
        # No additional pulse on the level. A later edge starts the next read.
        clk = False
        advance()
        clk = True
        advance()
        assert history == phases+["read"]


def trial_test(plan):
    parts = {p["id"]:p for p in plan["local"]}
    for ref in ("triallimit","trialclear"):
        x = parts[ref]
        assert x["stress"] >= 24 and x["selection"]["mpn"]=="RC1206FR-7W1K5L"
        assert any(g["field"]=="repetitive pulse" for g in x["selection"]["gaps"])
        assert x["limits"]["ohm"]==1500 and x["limits"]["pct"]==1
        assert 24**2/1485 < .8*x["limits"]["W"]
    assert parts["trialcap"]["stress"]>=12
    assert log(1000)*1865*10.5e-9 < 220e-6
    assert 24/1485 < .025
    # Enumerate both extremes and the saturation knees of the two-step trajectory.
    for swing in (11.3,12):
        differences=[]
        for old,inc in product((-7,0,5,swing),(-7,7)):
            next_value = min(swing,max(0,min(5,old))+inc)
            differences.append(abs(next_value-old))
        assert max(differences)==14


def retention_test(row):
    split = row["key"]=="P002-B"
    lines = row["population"]["lines"]
    for node in (("CVA","CVB") if split else ("Q3","Q4")):
        caps = {n["id"] for n in row["population"]["needs"] if
                n["terminals"].startswith(node+" memory to GND")}
        assert caps == ({node+"cap"} if split else {node+"cap",node+"reserve"})
        code = "C2167479" if split else "C85973"
        assert all(any(c in l["instances"] and l["order_code"]==code for l in lines) for c in caps)
        assert sum(j.endswith(" to "+node+" memory") and "through switch" in j for j in functions(row)) == 2
        nominal = len(caps)*(100 if split else 10)
        limit = .015 if split else .1
        dielectric = len(caps)*5.1/(5 if split else 10)
        room = dielectric+2*.020+.020+.10
        hot = dielectric+2*.14+15+.10
        assert room/(nominal*.95)<limit<hot/(nominal*.95)
        assert log(1000)*1351*nominal*1.05e-9 < (.0015 if split else .00022)
    assert 1/9.5>.1 and (10*.51)/95>.015


def revised(rows,plans):
    by_key = {row["key"]:row for row in rows}
    failures = 0

    def reject(test,bad):
        nonlocal failures
        try:
            test(bad)
        except AssertionError:
            failures+=1
            return
        raise AssertionError("defective revision accepted")

    for key,row in by_key.items():
        if key[:4] in ("P003","P004"):
            reset_test(row)
            for phase,old in [("read","CLK"),("gap","notread"),("copy","notgap")]:
                bad=deepcopy(row)
                for ic in bad["population"]["channels"]:
                    for slot in ic["used"]:
                        slot["function"]=slot["function"].replace(phase+"Request rise at B",old+" rise at B")
                reject(reset_test,bad)
        if key.startswith("P004"):
            trial_test(plans[key])
            bad=deepcopy(plans[key])
            next(x for x in bad["local"] if x["id"]=="triallimit")["stress"]=8
            reject(trial_test,bad)
        if key in ("P002-B","P003-B"):
            retention_test(row)
            bad=deepcopy(row)
            node = "CVAcap" if key=="P002-B" else "Q3reserve"
            bad["population"]["needs"]=[x for x in bad["population"]["needs"] if x["id"]!=node]
            reject(retention_test,bad)
    row=by_key["P005-A"]
    falling_test(row)
    # Recreate the previous defect by bypassing the OR with the hold term.
    bad=deepcopy(row)
    jobs=functions(row)
    direction,=[j.split()[2] for j in jobs if j.startswith("falling samples")]
    combine,=[j for j in jobs if j.startswith(direction+" = NAND(")]
    inverse_down=combine.split("(")[1].split(",")[0]
    down,=[j.split("(")[1].split(",")[0] for j in jobs if j.startswith(inverse_down+" = NAND(")]
    for ic in bad["population"]["channels"]:
        for slot in ic["used"]:
            if slot["function"].startswith("falling samples"):
                slot["function"]="falling samples "+down+" on take rise"
    reject(falling_test,bad)
    assert failures==24
    print("PASS · 48 phase interruptions or releases, 400 direction cases, stress and leakage screens, 24 negative revisions")
