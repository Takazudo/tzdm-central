"""Reconcile every publication and exercise intentional damage in memory."""

from copy import deepcopy
import csv
from importlib import import_module
import json
import sys

from build import HERE, catalog, check_circuit, files
from obligations import verify


def check():
    for path, body in files():
        assert (HERE / path).read_bytes() == body.encode(), path
    rows = json.loads((HERE / "records.json").read_text())
    manifest = list(csv.DictReader((HERE / "interfaces.csv").open()))
    assert len(rows) == 15 and len(manifest) == 277
    expected = catalog()[1]
    if "--panel" in sys.argv:
        adapter = import_module("prototype.panel-tools.adapter")
    for row in rows:
        key = row["key"]
        check_circuit(row, expected[key])
        verify(row)
        controls = row["controls"] + row["supplemental"]
        front = {x["source"]: x for x in manifest if x["version"] == key}
        assert set(front) == {c["id"] for c in controls}
        for c in controls:
            f = front[c["id"]]
            assert f["instance"] == c["instance"] and f["normal"] == c["normal"]
            if c["id"].startswith("t"):
                assert [f["up"], f["down"]] == c["states"]
            if "--panel" in sys.argv:
                adapter.check_profile(c["id"], adapter.KINDS[c["role"]], f["mpn"], False)
        pop = row["population"]
        csvrows = list(csv.DictReader((HERE / pop["csv"]).open()))
        assert len(csvrows) == pop["fitted"]
        assert {r["instance"] for r in csvrows} == {n["id"] for n in pop["needs"]}
        assert all(l["gaps"] and l["assembly"] == "unresolved" for l in pop["lines"])
        assert min(c["result"] for c in row["calculations"][-2:]) > 0
        print(key, len(controls), pop["fitted"], len(pop["lines"]), len(pop["links"]))

    def reject(label, edit, key="P127-B"):
        r = deepcopy(next(x for x in rows if x["key"] == key))
        edit(r, r["population"])
        try:
            check_circuit(r, expected[key])
            verify(r)
        except (ValueError, AssertionError):
            return
        raise AssertionError(label)

    reject("missing branch", lambda r, p: p["needs"].pop())
    reject("duplicate assignment", lambda r, p: p["lines"].append(p["lines"][0]))
    reject("lost bypass", lambda r, p: p["channels"][0]["bypass"].clear())
    reject("overcapacity", lambda r, p: p["channels"][0].update(capacity=100))
    reject("missing return", lambda r, p: p["links"][0]["signals"].remove("GND"))
    reject("unassigned lamp", lambda r, p: r["supplemental"].pop(), "P126-B")
    reject("front polarity", lambda r, p: r["controls"][0].update(role="output"))
    reject(
        "wrong package",
        lambda r, p: next(l for l in p["lines"] if l["mpn"] == "TMUX6112PWR").update(mpn="dual"),
    )
    reject(
        "reversed REV semantics",
        lambda r, p: next(c for c in r["controls"] if c["id"] == "tREV")["states"].reverse(),
        "P130-B",
    )
    reject(
        "preload tied to wrong supply",
        lambda r, p: next(x for x in p["needs"] if x["id"] == "logicPreload").update(
            terminals="3V2 to ground"
        ),
    )
    reject(
        "underloaded regulator",
        lambda r, p: next(
            x for x in r["calculations"] if x["subject"] == "Regulator minimum output load"
        ).update(result=0.62),
    )
    print("PASS 15 reports, 277 front matches and 11 fault injections")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run assertions enabled")
    check()
