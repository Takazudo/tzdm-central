"""Check fronts against the expanded parts and the reader-facing source policy."""
from collections import Counter
import csv
import json
from pathlib import Path
import sys

from shapely.geometry import Point
from panels import panel_art as art
from prototype.shared.contract import ROLES, digest, require
from prototype.site.compiler import public_sources
from .fronts import adapter, panel, widths
from .notes import NOTES

HERE = Path(__file__).resolve().parent
ORDER = dict(s="C17590043", i="C56407603", o="C56407603", t="C908280", k="C5830005", b="C5440403")
STATES = dict(tPAIR=["MIR", "PAR"], tSIGN=["ABS", "R−L"], tSQUARE=["XY", "XX"], tWRAP=["OFF", "ADD D"])
HIDDEN = {"src-"+name+"-primary-unavailable" for name in
          ("idc2-54-01-05pzs", "littelfuse-1206l016wr", "hycw-pj301cm-146b")}


def guard(c, sources):
    key = c["key"]
    hidden = HIDDEN.copy()
    if any(p["id"] in STATES for p in c["controls"]):
        hidden.add("src-toggle-2ms1t1b1m2qes-5-official")
    require({s["id"] for s in sources if s["url"] is None} == hidden, key+" source disclosure")
    for old, new in zip(c["sources"], sources, strict=True):
        expected = dict(old, url=None) if old["id"] in hidden else old
        require(new == expected, key+" changed citation")
    return len(hidden)


def check_operands(routes):
    """Xdrive is fixed. XY selects Ydrive, XX selects Xdrive as the second operand."""
    for output in ("oPROD", "oMASK"):
        branches = Counter(tuple(route[:-5]) for route in routes
                           if route[-5:] == ["path", "kROUND", "sAMOUNT", "path", output])
        expected = Counter([("iX",), ("bXA",), ("iX", "path", "tSQUARE"),
                            ("bXA", "path", "tSQUARE"), ("iY", "path", "tSQUARE"),
                            ("bYB", "path", "tSQUARE")])
        require(branches == expected and sum(route[-1] == output for route in routes) == 6,
                "P064-A incorrect fixed or selected operand at "+output)


def exercise_selector(routes):
    check_operands(routes)
    for output in ("oPROD", "oMASK"):
        for source in ("iY", "bYB", "iX", "bXA"):
            # A direct Y bypass or a missing XX branch can still satisfy block adjacency.
            bad = [r for r in routes if not (r[0] == source and "tSQUARE" in r and r[-1] == output)]
            if source in ("iY", "bYB"):
                bad.append([source, "path", "kROUND", "sAMOUNT", "path", output])
            try:
                check_operands(bad)
            except ValueError:
                continue
            raise AssertionError(f"accepted invalid {source} branch to {output}")


def run(dist=None):
    circuits = json.loads((HERE.parent/"C13/records.json").read_text())
    designs = json.loads((HERE/"records.json").read_text())
    total = suppressed = 0
    for c, d in zip(circuits, designs, strict=True):
        key = c["key"]
        require(d["key"] == key and d["circuit_sha256"] == digest(c), key)
        guide = (HERE/d["comparison"]).read_text()
        require(all(note in guide for note in NOTES[key]), key+" incomplete guide")
        with (HERE.parent/"C13"/(key+".csv")).open(newline="") as stream:
            front = [r for r in csv.DictReader(stream) if r["control"]]
        ids = {p["id"]: p for p in c["controls"]}
        require(Counter(r["control"] for r in front) == Counter(ids.keys()), key+" front quantity")
        total += len(ids)
        for r in front:
            ref = r["control"]
            p = ids[ref]
            require((r["instance"], r["order_code"], r["board_role"]) ==
                    (p["instance"], ORDER[ref[0]], "front"), key+" front identity")
            require((p["label"], p["role"], p["states"], p["centre_zero"]) ==
                    (ref[1:], ROLES[ref[0]], STATES.get(ref, []), ref.startswith("b")), ref)
            require(bool(p["lamp"]) == ref.startswith("s"), ref+" lamp")
        study = json.loads((HERE/d["width_history"]).read_text())
        for layout in d["layouts"]:
            name = layout["id"]
            hp, pts, intent = panel(key, name == "Play")
            if key == "P064-A":
                exercise_selector(study[name]["signal"])
            if key in ("P061-A", "P064-B") and name == "Compact":
                require(layout["hp"] == 8, key+" recheck narrower alternative")
            if key in ("P063-Core", "P063-A") and name == "Compact":
                require(not any(item["control"] in ("oA", "oB", "oC", "oD")
                                for item in study[name]["offsets"]), "centre all four output names")
            require((hp, pts, intent) == (layout["hp"], layout["parts"], study[name]), key+" redraw")
            require(ids.keys() <= {v for route in intent["signal"] for v in route}, key+" path omissions")
            report = adapter.diagnose(c, hp, pts, intent)
            require(not report.failures() and not report.warnings, key+" covered or crowded")
            front_panel, _ = adapter.build(c, hp, pts, intent)
            for lever in front_panel.parts:
                if lever.kind == "toggle":
                    centre = Point(lever.x, lever.y)
                    clearance = min(art.text(x, y, text, size).distance(centre) - 7.87/2
                                    for _, x, y, text, size in art.labels(front_panel))
                    require(clearance >= .05, key+" washer covers legend")
            if key == "P062-B" and name == "Compact":
                # Even correcting the orientation at 7 HP leaves both dial grips overlapping.
                trial = [dict(p, x=round(p["x"]*widths.WIDTHS[7]/widths.WIDTHS[8], 4),
                              rotation=180 if p["control"] == "sRIGHT" else 0) for p in pts]
                r = adapter.diagnose(c, 7, trial, dict(intent, faders=adapter.tracks(trial)))
                require(r.limits["reach"]["actual_mm"] == -.5509, "recheck 7 HP grip")
        public = list(public_sources(c["sources"]))
        suppressed += guard(c, public)
        if dist:
            detail = (dist/"prototype-data"/(key+".json")).read_text()
            require("/.claude/" not in detail, key+" non-public path")
            guard(c, json.loads(detail)["circuit"]["sources"])
        damaged = [dict(s, url="https://example.invalid") if s["id"] in HIDDEN else s for s in public]
        try:
            guard(c, damaged)
        except ValueError:
            continue
        raise AssertionError(key+" missed source disclosure")
    require((len(designs), total, suppressed) == (15, 130, 49), "review population or policy change")
    print("PASS 15 pairs, 130 front roles, 16 rejected selector mutations, 49 withheld URLs, 15 rejected disclosures",
          "including built viewer checks" if dist else "in the viewer projection")


if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
