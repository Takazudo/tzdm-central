"""Read back the delivered outlines, overlay geometry and C50 mapping without regeneration."""
import json
import math
from hashlib import sha256
from itertools import combinations
from xml.etree import ElementTree

import shapely as sh

from prototype.shared.designs import check_design
from .build import ROOT, cable_review, circuits, evidence
from .fronts import adapter, plan

NS = "{http://www.w3.org/2000/svg}"
STATES = {'tHALF': ['FULL', 'HALF'], 'tHOLD': ['RUN', 'HOLD'], 'tOCT': ['WIDE', 'FOLD'], 'tSTACK': ['SOLO', 'STACK'], 'tPUSH': ['EARLY', 'LATE']}
PARTS = {
    "in": ("HOAUC", "HYCW-PJ301CM-146B", "C56407603"),
    "knob": ("Bourns", "PTV09A-4025F-B104", "C5830005"),
    "window": ("Bourns", "PTL30-10R0-103B2", "C17590043"),
    "toggle": ("Dailywell", "2MS1T1B1M2QES-5", "C908280"),
}
PARTS["out"] = PARTS["in"]


def outlines(path):
    """The master serializes closed polygon rings as M x y ... z, at 0.001 mm."""
    rings = []
    for ring in path.rstrip("z").split("z"):
        assert ring.startswith("M")
        coords = iter(map(float, ring[1:].split()))
        rings.append(sh.LinearRing(list(zip(coords, coords, strict=True))))
    return sh.build_area(sh.MultiLineString(rings))


def drawings(layout, files, cuts):
    docs = {}
    for view in ("visual_evidence", "plugged", "cut", "print"):
        path = ROOT / layout[view]
        data = path.read_bytes()
        files[path] = sha256(data).hexdigest()
        doc = docs[view] = ElementTree.fromstring(data)
        w = layout["width_mm"]
        if view == "print":
            w = max(60., w+10)
            assert doc.find(NS+"g").get("transform") == f"translate({(w-layout['width_mm'])/2} 5)"
            assert doc.find(".//*[@id='reference']").get("d") == "M5 138v4m0 -2h50m0 -2v4"
            assert doc.find(NS+"text").text == "50 mm · print at 100%"
        h = 150 if view == "print" else 128.5
        assert doc.get("width") == f"{w}mm" and doc.get("height") == f"{h}mm"
        assert doc.get("viewBox") == f"0 0 {w} {h}"
    for ident, colour in (("metal", "#1b1c1f"), ("print", "#eeeeea")):
        nodes = [doc.find(f".//*[@id='{ident}']") for doc in docs.values()]
        if ident == "print":
            assert nodes.pop(2) is None
        assert all(node.attrib == nodes[0].attrib and node.get("fill") == colour for node in nodes)
    metal, ink = [docs["visual_evidence"].find(f".//*[@id='{id_}']").get("d") for id_ in ("metal", "print")]
    cuts.add(metal)
    return outlines(metal), outlines(ink), docs["plugged"]


def readback(c, layout, panel, docs):
    metal, ink, plugged = docs
    assert metal.is_valid and ink.is_valid
    assert len(metal.interiors) == len(panel.parts)+2
    assert not plugged.find(".//*[@id='cable-warning']").text
    assert cable_review(panel) in layout["cable_path"]
    controls = {p["id"]: p for p in c["controls"]}
    lines = {ref: line for line in c["population"]["lines"] for ref in line["controls"]}
    grips = {}
    cables, hardware = [], []
    for p, g in zip(panel.parts, plugged.findall(NS+"g"), strict=True):
        ctrl, part = controls[p.ref], lines[p.ref]
        assert (part["manufacturer"], part["mpn"], part["order_code"]) == PARTS[p.kind]
        assert ctrl["instance"] in part["instances"] and not ctrl["centre_zero"] and not p.bipolar
        assert g.find(NS+"title").text == p.name == ctrl["label"] == p.ref[1:]
        x, y = p.x, p.y
        bore = next(sh.Polygon(r) for r in metal.interiors if sh.Polygon(r).contains(sh.Point(x, y)))
        w, h = (3, 38) if p.window else (5.8, 5.8) if p.kind == "toggle" else (7, 7)
        assert all(abs(a-b) < .002 for a, b in zip(bore.bounds, (x-w/2, y-h/2, x+w/2, y+h/2)))
        j = p.kind in ("in", "out")
        stroke = 15.25 if p.window else 3.2 if p.kind == "toggle" else 0
        axis = sh.LineString([(x, y-stroke), (x, y+stroke)]) if stroke else sh.Point(x, y)
        radius = 5 if j else 5.5 if p.window else 4.5 if stroke else 9
        grips[p.ref] = (axis, radius)
        if j:
            plug = g.find(NS+"circle")
            assert [float(plug.get(k)) for k in ("cx", "cy", "r")] == [x, y, 5]
            lead = g.find(NS+"path")
            assert lead.get("d") == f"M{x} {y}V128.5" and float(lead.get("stroke-width")) == 4
            cables.append(sh.box(x-2, y, x+2, 128.5))
            hardware.append(axis.buffer(5))
        else:
            sweep = outlines(g.find(NS+"path").get("d"))
            assert sweep.hausdorff_distance(axis.buffer(radius, quad_segs=16)) < .002
            if p.window:
                marks = g.findall(NS+"rect")[1:]
                assert [float(m.get("y"))+3 for m in marks] == [y-15.25, y, y+15.25]
                assert all(float(m.get("x"))+1.025 == x and m.get("fill") == "#ff554e" for m in marks)
                hardware.append(sh.box(x-1.075, y-18.6, x+1.075, y+18.6))
            elif stroke:
                assert g.findall(NS+"path")[-1].get("d") == f"M{x} {y-3.2}v6.4"
                hardware += [axis.buffer(1.4), sh.Point(x, y).buffer(4)]
            else:
                assert float(g.find(NS+"circle").get("r")) == 6
                hardware.append(axis.buffer(6))
    for (a, r), (b, s) in combinations(grips.values(), 2):
        assert a.distance(b) - r - s >= .1 - 1e-6
    opaque = sh.union_all(cables+hardware)
    labels = adapter.art.labels(panel)
    for ref, ctrl in controls.items():
        assert ctrl["states"] == STATES.get(ref, [])
        assert [t for p, _, _, t, _ in labels if p.ref == ref] == [ctrl["label"], *ctrl["states"]]
    for p, x, y, text, size in labels:
        glyph = adapter.art.text(x, y, text, size)
        assert glyph.disjoint(opaque), (p.ref, text, "obscured")
        # Compare actual outlined white area in the name field, allowing SVG rounding.
        field = sh.box(*glyph.bounds)
        assert glyph.symmetric_difference(ink.intersection(field)).area < .01*glyph.area, (p.ref, text)
    return len(labels)


def check():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rows = json.loads((ROOT / "records.json").read_text())
    files, cuts = {}, set()
    labels = count = rejects = 0
    for c, row in zip(circuits(), rows, strict=True):
        key = c["key"]
        check_design(row, c)
        guide = (ROOT / row["comparison"]).read_text()
        study = json.loads((ROOT / row["width_history"]).read_text())
        assert all(row[k] in guide for k in ("selection_reason", "reject_test", "gesture"))
        for layout in row["layouts"]:
            name = layout["id"]
            hp, pts, intent = plan(c, name == "Play")
            assert (hp, pts, intent) == (layout["hp"], layout["parts"], study[name])
            assert {x["control"] for x in pts} <= set(sum(intent["signal"], []))
            assert all(p["rotation"] == 0 for p in pts)
            track, = intent["faders"]
            assert track == dict(control=track["control"], high=3, low=1, positive="B", negative="E", dummy="L")
            panel, _ = adapter.build(c, hp, pts, intent)
            report = adapter.diagnose(c, hp, pts, intent)
            assert not report.failures() and not report.warnings
            assert all(m in layout["margins"] for m in report.margins())
            lower, failed = evidence.ladder(c, layout, intent)
            assert lower == study["lower_hp"] and len(failed) == hp-lower
            if name == "Compact":
                assert row["rejections"] == failed
            rejects += len(failed)
            labels += readback(c, layout, panel, drawings(layout, files, cuts))
            count += len(pts)
    assert set(ROOT.rglob("*.svg")) == files.keys() and len(set(files.values())) == len(files) == 120
    assert (len(rows),len(cuts),count)==(15,30,2*sum(len(c["controls"]) for c in circuits()))
    print("PASS 15 joins, 30 cuts, 120 views,",count,"positions,", labels,"legends,",rejects,"failed trials")
    from copy import deepcopy
    row = deepcopy(rows[0])
    row["circuit_sha256"]="0"*64
    first=circuits()[0]
    def refuse(call):
        try:
            call()
        except ValueError:
            return
        raise AssertionError("Bad front accepted")
    refuse(lambda:check_design(row,first))
    hp,pts,intent=plan(first,False)
    ports=[p for p in pts if p["control"][0] in "io"]
    ports[0].update(x=ports[1]["x"],y=ports[1]["y"])
    assert adapter.diagnose(first,hp,pts,intent).failures()
    hp,pts,intent=plan(first,False)
    intent["faders"][0].update(high=1,low=3)
    refuse(lambda:adapter.build(first,hp,pts,intent))
    hp,pts,intent=plan(first,False)
    intent["signal"][0].reverse()
    refuse(lambda:adapter.build(first,hp,pts,intent))


if __name__ == "__main__":
    check()
