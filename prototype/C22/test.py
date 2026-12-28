"""Independent event and population checks. No sampled audio or firmware."""

import csv
import json
import math
from analysis_checks import sweep, transitions, rearm, break_test, dac_test
from obligations import verify, requirements
from copy import deepcopy

from build import HERE, api, catalog, check_circuit
from studies import counts

if not __debug__:
    raise SystemExit("Run without -O")


EXPECTED = catalog()[1]


def rank(values):
    waiting = sorted(range(6), key=values.__getitem__)
    result = []
    while waiting:
        limit = values[waiting[0]] + 32
        group = sorted(i for i in waiting if values[i] <= limit)
        result.extend(i + 1 for i in group)
        waiting = waiting[len(group) :]
    return result


def witnesses():
    old = [3000, 3000, 300, 700, 900, 1300]
    new = old.copy()
    new[1] = 100
    assert rank(old) == [3, 4, 5, 6, 1, 2]
    assert rank(new) == [2, 3, 4, 5, 6, 1]
    assert rank([160, 130, 100, 200, 200, 200]) == [2, 3, 1, 4, 5, 6]
    saved = rank([600, 1200, 1800, 2400, 3000, 3600])
    pending = rank([600, 1200, 1800, 100, 3000, 3600])
    laps = [saved if frozen else pending for frozen in (True, True, False)]
    assert laps == [list(range(1, 7))] * 2 + [[4, 1, 2, 3, 5, 6]]
    assert 2 * 2.5 * 32768 / 65536 == 2.5
    held = [0] * 8
    for step in range(8):
        live = [2 if i == step == 4 else 0 for i in range(8)]
        held[step] = live[step]
        wet = sum(live)
        dry = 4 - wet
        assert wet + dry == 4
        if step == 5:
            assert held[4] == 2 and dry == 4 and wet == 0
    assert 0.25 * 0.7 / 19 < 0.02
    for a, b in ((2, 2), (4, -4), (2, -2)):
        for x in (0, 0.25, 0.5, 0.75, 1):
            for swap in (False, True):
                w = 1 - x if swap else x
                left, right = (1 - w) * a + w * b, w * a + (1 - w) * b
                assert left + right == a + b
                if a == b or x == 0.5:
                    assert left - right == 0
                if x == 0.25 and swap and a == 2 and b == -2:
                    assert left == -1
    assert 0.63 < 1 - math.exp(-101 / 101) < 0.64
    for step in range(4):
        sends = [4 if i == step else 0 for i in range(4)]
        returns = sends.copy()
        assert sum(returns) - returns[step] == 0
        assert 0.5 * returns[step] + 0.5 * 4 == 4
        returns[step] = -2
        assert [4 if byp else 0.5 * returns[step] + 2 for byp in [True, False]] == [4, 1]
        assert sends[step] == 4
    assert sum([4, 0, 4, 0]) / 4 == 2
    assert max(sweep(8)) < 0.036 and max(sweep(1)) < 0.055
    assert max(break_test()) < 0.001
    dac_test()
    rearm()
    transitions()
    # Take a snapshot at zero, leave the applied selection immutable until LAP.
    for release, expected in [(-101, pending), (-100, pending), (-99, saved), (500, saved)]:
        snapshot = pending if release + 100 <= 0 else saved
        for time in (10, 500, 1010):
            assert snapshot == expected
            if release == 500 and time == 1010:
                assert release + 100 < time and snapshot != pending


def panel_contract(rows):
    # Use only the panel consumer's electrical profile and directed path checks.
    from importlib import import_module
    import sys

    adapter = import_module("prototype.panel-tools.adapter") if "--panel" in sys.argv else None
    with (HERE / "interfaces.csv").open(newline="") as source:
        entries = list(csv.DictReader(source))
    interfaces = {(e["version"], e["source"]): e for e in entries}
    assert len(interfaces) == len(entries) == 286
    paths = {
        106: ["sR1", "time", "route", "oBUS"],
        107: ["iIN", "sLV5", "route", "oOUT5"],
        108: ["iA", "route", "oL"],
        109: ["iR3", "sSEND3", "route", "oOUT"],
        110: ["sFADE6", "time", "route", "oOUT"],
    }
    for row in rows:
        k = row["key"]
        controls = {c["id"]: c for c in row["controls"]}
        if adapter:
            adapter.signal_paths(row, controls, [paths[int(k[1:4])]])
        for key, c in controls.items():
            line = interfaces[k, key]
            assert line["label"] == c["label"] and line["instance"] == c["instance"]
            if adapter:
                adapter.check_profile(key, adapter.KINDS[c["role"]], line["mpn"], c["centre_zero"])
            if key.startswith("t"):
                assert (
                    [line["up"], line["down"]]
                    == c["states"]
                    == (["HOLD", "CLEAR"] if key == "tTAIL" else ["MIRROR", "DIRECT"])
                )
                assert all(len(s) <= 7 for s in c["states"])


def check(row, plan):
    key = row["key"]
    check_circuit(row, EXPECTED[key])
    api["reconcile"](row, plan)
    verify(row)
    n = int(key[1:4])
    a, b = key.endswith("-A"), key.endswith("-B")
    pop = row["population"]
    by_part = {ref: l["mpn"] for l in pop["lines"] for ref in l["instances"]}
    quantity = counts(row)
    expected = {106: 6 + b, 107: 24 + 8 * a, 108: 5, 109: 8 + 4 * a + 2 * b, 110: 14 + 2 * b}[n]
    actual = sum(len(c["used"]) for c in pop["channels"] if by_part[c["instance"]] == "TMUX6112PWR")
    assert actual == expected and quantity["TMUX6112PWR"] == math.ceil(expected / 4)
    assert quantity["PTL30-10R0-103B2"] == [6, 8, 5, 4, 6][n - 106]
    assert quantity["DAC80502DRXR"] == int(n == 110 or n == 106 and b)
    assert quantity["SSI2164S-TU"] == {108: 2, 110: 1}.get(n, 0)
    assert quantity["CD4017BM96"] == int(n in (107, 108, 109))
    assert len([x for x in pop["needs"] if x["role"] == "storage"]) == 16 * (n == 107 and a)
    assert sum(x["kind"] == "mate" for x in pop["needs"]) == 2 * len(pop["links"])
    assert all("GND" in link["signals"] for link in pop["links"])
    assert (
        len([x for x in pop["needs"] if x["role"] == "red step current"]) == quantity["PTL30-10R0-103B2"]
    )
    assert all(0 < c["result"] < 96 for c in row["calculations"][1:3])
    assert all(l["order_code"] and l["gaps"] for l in pop["lines"])
    if n == 109:
        assert sum(c["normal"].startswith("S") for c in row["controls"] if c["id"].startswith("iR")) == 4
    return actual


def errors(row, plan):
    for mutation in (
        "duplicate",
        "missing",
        "allocation",
        "pair",
        "role",
        "quantity",
        "normal",
        "source",
    ):
        r = deepcopy(row)
        p = r["population"]
        if mutation == "duplicate":
            p["needs"].append(p["needs"][0])
        if mutation == "missing":
            p["needs"].pop()
        if mutation == "allocation":
            p["channels"][0]["used"].pop()
        if mutation == "pair":
            p["links"][0]["second"] = p["links"][0]["first"]
        if mutation == "role":
            r["controls"][0]["role"] = "output"
        if mutation == "quantity":
            p["lines"][0]["qty"] += 1
        if mutation == "normal":
            r["controls"][0]["normal"] = "5 V"
        if mutation == "source":
            r["sources"][0]["locator"] = "stale"
        try:
            check(r, plan)
        except ValueError:
            continue
        raise AssertionError(mutation + " accepted")


def rebuild(r, bad):
    key = r["key"]
    blocks = r["diagram"]["blocks"]
    rebuilt = api["expand"](bad, {b["id"]: b["board"] for b in blocks}, key + ".csv")
    r["population"], r["sources"] = rebuilt["population"], rebuilt["sources"]
    for block in blocks:
        block["instances"] = [x["id"] for x in r["population"]["needs"] if x["block"] == block["id"]]
    check_circuit(r, EXPECTED[key])
    api["reconcile"](r, bad)


def balance_errors(row, plan):
    key = row["key"]
    if key.startswith("P107-"):
        target = "DRY plus and minus balanced nine-arm difference → DRY"
        wiring = ["dryMatch", "dryIn", "dryFb", "dryCf"] + [
            f"{arm}{i}" for i in range(1, 9) for arm in ("mix", "match")
        ]
    elif key == "P108-A":
        target = "difference minus, plus balanced L → DIFF"
        wiring = ["diffMatch", "diffL", "diffG", "differenceIn", "differenceFb", "differenceCf"]
    else:
        return 0
    for mutation in ["replace", "park", *wiring]:
        r, bad = deepcopy(row), deepcopy(plan)
        parts = {item["id"]: item for item in bad["local"]}
        if mutation in wiring:
            parts[mutation]["need"]["terminals"] = "spare input to ground"
            expected = mutation
        else:
            allocation = next(
                item["allocation"]
                for item in parts.values()
                if any(x["function"] == target for x in item.get("allocation", {}).get("used", []))
            )
            section = next(x for x in allocation["used"] if x["function"] == target)
            if mutation == "replace":
                section["function"] = "unrelated unity follower"
            else:
                allocation["used"].remove(section)
                section["function"] = "plus ground, local unity feedback, OUT isolated"
                allocation["unused"].append(section)
                if not allocation["used"]:
                    # Move a follower into a different slot, so the package still
                    # does real work and the shared expander can rebuild it.
                    donor = next(
                        x["allocation"]
                        for x in bad["local"]
                        if any(
                            u["function"] == "raw8 follower → tap8"
                            for u in x.get("allocation", {}).get("used", [])
                        )
                    )
                    old = donor["used"].pop()
                    spare = allocation["unused"].pop(0)
                    old["function"], spare["function"] = spare["function"], old["function"]
                    donor["unused"].append(old)
                    allocation["used"].append(spare)
            expected = "channel"
        rebuild(r, bad)
        try:
            verify(r)
        except ValueError as e:
            assert expected in str(e), e
            continue
        raise AssertionError(key + " accepted " + mutation)
    return 2 + len(wiring)


def parked_errors(row):
    # Challenge each active function independently, keeping physical capacity.
    trial = deepcopy(row)
    count = 0
    for chip in trial["population"]["channels"]:
        for pos in range(len(chip["used"])):
            job = chip["used"].pop(pos)
            chip["unused"].append(dict(slot=job["slot"], function="parked"))
            try:
                verify(trial)
            except ValueError as e:
                assert "channel mismatch" in str(e)
            else:
                raise AssertionError(row["key"] + " accepted parked " + job["function"])
            chip["unused"].pop()
            chip["used"].insert(pos, job)
            count += 1
    return count


def topology_errors(row, plan):
    key = row["key"]
    victim = ["isolate1", "bleed1", "protect1", "mixProtect1", "isolateX1"][int(key[1:4]) - 106]
    for mutation in ("regenerated", "lamp", "positive", "negative"):
        r = deepcopy(row)
        if mutation == "regenerated":
            # Both projections, BOM and block membership agree with the bad request.
            bad = deepcopy(plan)
            bad["local"] = [x for x in bad["local"] if x["id"] != victim]
            rebuild(r, bad)
        elif mutation == "lamp":
            next(x for x in r["controls"] if x["lamp"])["lamp"] = "Follows fader amplitude"
        else:
            subject = "Hot " + mutation + " margin with one short"
            next(c for c in r["calculations"] if c["subject"] == subject)["result"] = -1
        try:
            verify(r)
        except ValueError as e:
            if mutation == "regenerated":
                assert victim in str(e)
            continue
        raise AssertionError(key + " accepted " + mutation)
    # Exercise every independent obligation in isolation.
    trial = deepcopy(row)
    needs = trial["population"]["needs"]
    for ref in requirements(key):
        pos = next(i for i, x in enumerate(needs) if x["id"] == ref)
        missing = needs.pop(pos)
        try:
            verify(trial)
        except ValueError as e:
            assert ref in str(e)
        else:
            raise AssertionError("omission accepted " + ref)
        finally:
            needs.insert(pos, missing)
    return len(requirements(key))


if __name__ == "__main__":
    witnesses()
    plans = json.loads((HERE / "recipes.json").read_text())
    rows = json.loads((HERE / "records.json").read_text())
    assert len(rows) == len(plans) == 15
    panel_contract(rows)
    deletions = parked = regenerated = 0
    for row in rows:
        k = row["key"]
        used = check(row, plans[k])
        errors(row, plans[k])
        deletions += topology_errors(row, plans[k])
        parked += parked_errors(row)
        regenerated += balance_errors(row, plans[k])
        print(
            k,
            len(row["controls"]),
            "controls",
            row["population"]["fitted"],
            "fitted",
            used,
            "switch paths",
        )
    assert (parked, regenerated) == (917, 74)
    print(
        "Rejected",
        parked,
        "parked channels and",
        regenerated,
        "regenerated amplifier and balance faults.",
    )
    print(
        "PASS · 120 structural and 60 independent negative cases plus",
        deletions,
        "single omissions. NEXT collisions unresolved. Hardware NOT RUN.",
    )
