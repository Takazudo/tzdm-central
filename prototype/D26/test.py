"""Read-only checks for Travel's control semantics and supplemental scale sheets."""
from collections import Counter
import csv
import json
from prototype.shared.contract import require
from .fronts import ROOT, CIRCUITS, adapter, panel
from .notes import MUSIC
from .scale import proofs


def source(name):
    with (ROOT.parent / "C26" / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


def check_population(c, rows):
    key = c["key"]
    expected = {x["id"]: x for x in c["controls"] + c["supplemental"]}
    parts = source(key + ".csv")
    qty = Counter(p["line"] for p in parts)
    front = [p for p in parts if p["control"]]
    require(Counter(p["control"] for p in front) == Counter(expected.keys()), key + " population")
    require(Counter(row["source"] for row in rows) == Counter(expected.keys()), key + " interface")
    for part in front:
        ref = part["control"]
        control = expected[ref]
        row = next(r for r in rows if r["source"] == ref)
        require(part["board_role"] == "Front" and qty[part["line"]] == int(part["group_qty"]), ref)
        for field in ("label", "role", "lamp", "priority", "function", "normal", "range", "load", "block", "instance"):
            require(row[field] == (control[field] or ""), key + " " + ref + " " + field)
        require(control["states"] == [x for x in (row["up"], row["down"]) if x], ref + " states")
        for field in ("instance", "mpn", "order_code"):
            require(part[field] == row[field], ref + " " + field)
        if ref.startswith("kSTEP"):
            require(part["mpn"] == "PTV09A-4025F-B104" and not control["centre_zero"], ref)
    return set(expected)


def check_bank(points, intent, ids):
    x = {p["control"]: p["x"] for p in points}
    require(set(x) == ids == {path[j] for path in intent["signal"] for j in (0, -1)}, "path coverage")
    for ref in x:
        if ref.startswith(("tTURN", "tHOME", "kSTEP")):
            require(x[ref] == x["sV"+ref[-1]], ref + " lane")
        if ref.startswith("tCUT"):
            i = int(ref[-1])
            require(abs(x[ref] - (x[f"sV{i}"] + x[f"sV{i+1}"])/2) <= .001, ref + " gap")
    for t in intent["faders"]:
        i = int(t["control"][-1])
        require((t["high"], t["low"]) == ((3, 1) if i % 2 else (1, 3)), "terminal order")
        require((t["positive"], t["negative"], t["dummy"]) == ("B", "E", "L"), "lamp and dummy")


def run():
    rows = source("interfaces.csv")
    records = json.loads((ROOT / "records.json").read_text())
    require(len(CIRCUITS) == len(records) == len(MUSIC) == 15 and len(rows) == 277, "totals")
    for c, design in zip(CIRCUITS, records, strict=True):
        key = c["key"]
        require(design["key"] == key and design["selected"] == "Compact", key)
        ids = check_population(c, [r for r in rows if r["version"] == key])
        history = json.loads((ROOT / design["width_history"]).read_text())
        require(all(s in (ROOT / design["comparison"]).read_text() for s in MUSIC[key]), key + " patch")
        for i, name in enumerate(("Compact", "Play")):
            hp, points, intent = panel(c, i)
            layout = design["layouts"][i]
            require((layout["id"], layout["hp"], layout["parts"]) == (name, hp, points), key + " front")
            require(intent == history[name], key + " paths")
            check_bank(points, intent, ids)
            report = adapter.diagnose(c, hp, points, intent)
            require(not report.warnings and not report.failures(), key + " leads")
            if key.startswith("P129"):
                require(intent.get("sectors") == {"bank": "STEP", "count": 5, "provisional": True},
                        key + " provisional divisors")
                views, margins = proofs(c, hp, points, intent)
                prefix = name + "-numbered"
                require(margins == json.loads((ROOT / key / (prefix + ".json")).read_text()), prefix)
                # Cross-check every shared margin against the independently drawn digits.
                names = {"motion": "sweep", "fastener": "screw"}
                shared = {m["check"]: m for m in layout["margins"] if m["check"].startswith("sector-")}
                require(len(shared) == len(margins) == 7, key + " sector checks")
                for m in margins:
                    check = m["check"]
                    actual = shared["sector-" + names.get(check, check)]
                    for field in ("actual_mm", "required_mm"):
                        require(actual[field] == m[field], f"{key} {name} {check} {field}")
                require(set(views) == {"visual_evidence", "plugged", "print"}, key + " ink views")
                for role, svg in views.items():
                    path = ROOT / key / f"{prefix}-{role}.svg"
                    require(path.read_bytes() == svg.encode(), str(path))
                    require((ROOT / layout[role]).read_bytes() == svg.encode(), key + " " + name + " " + role)
            else:
                require("sectors" not in intent, key + " unexpected scale")
    require(len(list(ROOT.glob("P*/*.svg"))) == 138, "drawing count")
    print("Travel passed · 277 front roles · 15 patches · 30 banks · 18 shared views match the independent proofs")


if __name__ == "__main__":
    run()
