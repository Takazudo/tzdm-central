"""Audit actual outlines, moving envelopes and joins independently of full regeneration."""
from collections import Counter
from copy import deepcopy
from hashlib import sha256
from itertools import combinations
from math import hypot, isclose
from xml.etree import ElementTree as ET

from shapely import set_precision
from shapely.geometry import box

from prototype.shared.contract import digest
from prototype.shared.designs import check_design
from .build import ART, ROOT, VIEWS, accepted, read, visibility
from .fronts import adapter, evidence, plan

# Two independent deltas per family, never cumulative.
EXTRA = {
    "P131": ("iPITCH kSPAN", "iDAMP oENV"),
    "P132": ("kDRIVE oBODY", "iBENDCV oCLICK"),
    "P133": ("kRATIO oSKIN", "iNOISE kHP"),
    "P134": ("kSPLIT oWIRE", "iACC2 kGRAIN"),
    "P135": ("iRATIOCV oPAIR", "iCHOKE kATT"),
}


def rings(path):
    result = set()
    for ring in path.split("M")[1:]:
        values = iter(ring.removesuffix("z").split())
        result.add(frozenset(zip(values, values, strict=True)))
    return result


def path(root, name):
    return root.find(f".//*[@id='{name}']").get("d")


def verify_views(layout, panel, images):
    bare, cut, plugged, paper = [ET.parse(ROOT / layout[k]).getroot() for k in VIEWS]
    for kind in VIEWS:
        images.append(sha256((ROOT / layout[kind]).read_bytes()).digest())
    for view in (bare, cut, plugged):
        assert view.get("height") == "128.5mm" and view.get("width") == f"{panel.w}mm"
        assert view.get("viewBox") == f"0 0 {panel.w} 128.5"
    assert paper.get("height") == "150mm" and paper.get("width") == f"{max(60., panel.w+10)}mm"
    assert paper.get("viewBox") == f"0 0 {max(60., panel.w+10)} 150"
    assert paper.find("{*}g").get("transform") == f"translate({(max(60.,panel.w+10)-panel.w)/2} 5)"
    assert path(paper, "reference") == "M5 138v4m0 -2h50m0 -2v4"
    assert "50 mm" in paper.find("{*}text").text
    assert cut.find(".//*[@id='print']") is None
    assert bare.find(".//*[@id='metal']").get("fill") == "#1b1c1f"
    assert bare.find(".//*[@id='print']").get("fill") == "#eeeeea"
    for view in (bare, plugged, paper):
        assert path(view, "metal") == path(cut, "metal") == ART._path(ART.cut(panel))
        assert path(view, "print") == path(bare, "print")
    ink = rings(path(bare, "print"))
    leads = [box(p.x-2, p.y, p.x+2, panel.h) for p in panel.parts if p.kind in ART.JACKS]
    assert not plugged.find(".//*[@id='cable-warning']").text
    assert len(ART.labels(panel)) == len(panel.parts)
    for part, x, y, label, size in ART.labels(panel):
        assert size == 2.4 and label == part.ref[1:]
        glyph = set_precision(ART.text(x, y, label, size), .001)
        expected = rings(ART._path(glyph))
        assert expected and expected <= ink, part.ref
        assert all(not glyph.intersects(lead) for lead in leads), label

    for p, g in zip(panel.parts, plugged.findall("{*}g"), strict=True):
        assert g.find("{*}title").text == p.ref[1:]
        x, y = p.x, p.y
        rect, *stems = g.findall("{*}rect")
        bounds = tuple(float(rect.get(k)) for k in ("x", "y", "width", "height"))
        width, top, height, radius = {
            "in": (9.5, 6.3, 13.68, 5), "out": (9.5, 6.3, 13.68, 5),
            "knob": (11.7, 5.5, 13.35, 9), "window": (9.5, 22.75, 45.5, 5.5),
        }[p.kind]
        assert all(isclose(a, b) for a, b in zip(bounds, (x-width/2, y-top, width, height)))
        circles = g.findall("{*}circle")
        paths = g.findall("{*}path")
        if p.kind in ART.JACKS:
            assert paths[0].get("stroke-width") == "4" and paths[0].get("d") == f"M{x} {y}V128.5"
            assert [float(v.get("r")) for v in circles] == [5., 4.45, 3.]
            assert circles[1].get("fill") == ("#be222c" if p.kind == "out" else "#222327")
        else:
            assert paths[0].get("fill") == "#ffbd53"
            coords = [float(z) for z in paths[0].get("d")[1:-1].split()]
            dy = 15.25 if p.window else 0.
            assert (min(coords[::2]), max(coords[::2])) == (round(x-radius, 3), round(x+radius, 3))
            assert (min(coords[1::2]), max(coords[1::2])) == (round(y-dy-radius, 3), round(y+dy+radius, 3))
            if p.window:
                assert p.window == (3., 38., 1.5) and not circles
                for stem, dy in zip(stems, (-15.25, 0, 15.25), strict=True):
                    assert stem.get("fill") == "#ff554e"
                    assert (stem.get("width"), stem.get("height")) == ("2.05", "6")
                    assert isclose(float(stem.get("x")) + 1.025, x)
                    assert isclose(float(stem.get("y")) + 3, y+dy)
            else:
                assert len(circles) == 1 and float(circles[0].get("r")) == 6
                assert paths[1].get("d") == f"M{x} {y}v-6"
        assert all(float(v.get("cx")) == x and float(v.get("cy")) == y for v in circles)


def grips(layout):
    # Analytic distance between parallel strokes, including both ends.
    limits = []
    for a, b in combinations(layout["parts"], 2):
        i, j = a["control"][0], b["control"][0]
        dx, dy = abs(a["x"]-b["x"]), abs(a["y"]-b["y"])
        radii = dict(s=5.5, i=5., o=5., k=9.)
        stroke = 15.25 if "s" in (i, j) else 0.
        limits.append(hypot(dx, max(0., dy-stroke))-radii[i]-radii[j])
    reach, = [m for m in layout["margins"] if m["check"] == "reach"]
    assert round(min(limits), 6) == reach["actual_mm"] >= reach["required_mm"] == .1


def check():
    if not __debug__:
        raise RuntimeError("Run without -O")
    rows = read(ROOT / "records.json")
    sources = {c["key"]: c for c, _ in accepted()}
    assert len(rows) == len(sources) == 15 and {d["key"] for d in rows} == sources.keys()
    images, roles, counts = [], Counter(), Counter()
    for d in rows:
        key = d["key"]
        c = sources[key]
        check_design(d, c)
        evidence.distinct(c, d["layouts"])
        assert d["hold"] and d["tests"] == "NOT RUN" and digest(c) == d["circuit_sha256"]
        base, suffix = key.split("-")
        core = {p["id"] for p in sources[base+"-Core"]["controls"]}
        delta = set() if suffix == "Core" else set(EXTRA[base][suffix == "B"].split())
        ids = {p["id"] for p in c["controls"]}
        assert ids == core | delta
        roles.update(i[0] for i in ids)
        track, = [p for p in c["controls"] if p["id"].startswith("s")]
        assert track["normal"] == "Up increases" and "manual travel only" in track["lamp"]
        need, = [n for n in c["population"]["needs"] if n["id"] == track["instance"]]
        assert need["terminals"] == "lower ground, upper +REF, 2 wiper, B anode, E cathode, L free"
        guide = (ROOT / d["comparison"]).read_text()
        assert all(d[k] in guide for k in ("reject_test", "gesture", "selection_reason", "circuit_sha256"))
        history = read(ROOT / d["width_history"])
        for row in d["layouts"]:
            name = row["id"]
            hp, pts, intent = plan(c, name)
            assert (hp, pts, intent) == (row["hp"], row["parts"], history[name])
            assert all(row[k] in guide for k in ("reach", "grouping", "cable_path"))
            assert {s for line in intent["signal"] for s in line} >= ids
            assert intent["faders"] == [dict(control=track["id"], high=3, low=1,
                                             positive="B", negative="E", dummy="L")]
            panel, _ = adapter.build(c, hp, pts, intent)
            assert visibility(panel) in guide
            report = adapter.diagnose(c, hp, pts, intent)
            assert not report.warnings and not report.failures() and not row["generator_errors"]
            assert report.margins() == [m for m in row["margins"] if m["check"] not in ("feature", "print")]
            lower, failures = evidence.ladder(c, row, intent)
            assert lower == history["lower_hp"] and len(failures) == hp-lower
            if name == d["selected"]:
                assert d["rejections"] == failures
            counts[name] += len(failures)
            grips(row)
            verify_views(row, panel, images)
    assert roles == dict(i=37, o=21, k=58, s=15)
    assert len(images) == len(set(images)) == len(list(ROOT.rglob("*.svg"))) == 120
    stale = deepcopy(rows[0])
    stale["circuit_sha256"] = rows[1]["circuit_sha256"]
    try:
        check_design(stale, sources[stale["key"]])
    except ValueError as exc:
        assert "stale circuit" in str(exc)
    else:
        raise AssertionError("different population accepted")
    print("PASS 15 joins, 131 identities, 30 fronts, 262 placements and 120 distinct views")
    print("Narrower failures", dict(counts), "· physical hold · hardware NOT RUN")


if __name__ == "__main__":
    check()
