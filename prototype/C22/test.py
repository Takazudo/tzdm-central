"""Independent event and population checks. No sampled audio or firmware."""

import csv
import json
import math
from collections import Counter
from copy import deepcopy

from build import HERE, api, catalog, check_circuit
from studies import counts

if not __debug__:
    raise SystemExit("Run without -O")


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
    # Compare each deadline against the next edge. Equal times belong to the edge.
    for fade in ([0.5] * 6, [0] * 5 + [1], [1] * 6):
        prior = None
        ticks, events, owners = 0, [], []
        for pos, duration in enumerate([500, 250] * 30):
            owner = pos % 6
            owners.append(owner)
            onset = prior * (1 - fade[owner]) if prior else duration
            early = onset < duration
            if early:
                events.append(ticks + onset)
            ticks += duration
            if not early:
                events.append(ticks)
            prior = duration
        assert len(events) == 60 and Counter(owners) == Counter({i: 10 for i in range(6)})
        pulses = []
        for e in events:
            pulses.append(max(e, pulses[-1] + 3) if pulses else e)
        assert all(0 <= p - e <= 3 for e, p in zip(events, pulses))
    owner, phase = 6, 0.5
    for lock in (True, True, True):
        if lock:
            phase = 0
        else:
            owner = owner % 6 + 1
    assert (owner, phase) == (6, 0)
    assert (4 * 0.5, 4 * 0.5 + 2 * 0.5) == (2, 3)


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
    check_circuit(row, catalog()[1][key])
    api["reconcile"](row, plan)
    n = int(key[1:4])
    a, b = key.endswith("-A"), key.endswith("-B")
    pop = row["population"]
    by_part = {ref: l["mpn"] for l in pop["lines"] for ref in l["instances"]}
    quantity = counts(row)
    expected = {106: 6, 107: 16 + 8 * a, 108: 5, 109: 8 + 4 * a + 2 * b, 110: 12 + 2 * b}[n]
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


if __name__ == "__main__":
    witnesses()
    plans = json.loads((HERE / "recipes.json").read_text())
    rows = json.loads((HERE / "records.json").read_text())
    assert len(rows) == len(plans) == 15
    panel_contract(rows)
    for row in rows:
        k = row["key"]
        used = check(row, plans[k])
        errors(row, plans[k])
        print(
            k,
            len(row["controls"]),
            "controls",
            row["population"]["fitted"],
            "fitted",
            used,
            "switch paths",
        )
    print("PASS · ideal event cases and 120 rejected mutations. Physical hold. Hardware tests NOT RUN.")
