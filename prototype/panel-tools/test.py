"""Offline panel checks. Run from the repository root."""
from copy import deepcopy
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
if not __debug__:
    sys.exit("run without -O")

from panels import panel_art as art
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog, digest
from prototype.shared.fixtures import fixture, reject
from prototype.shared.groups import artifacts, plugin

sectors = import_module("prototype.panel-tools.sectors")
geometry = import_module("prototype.panel-tools.geometry")
adapter = import_module("prototype.panel-tools.adapter")
evidence = import_module("prototype.panel-tools.evidence")
rendering = import_module("prototype.panel-tools.render")
widths = import_module("prototype.panel-tools.widths")
example = import_module("prototype.panel-tools.examples").example


def reference():
    records = json.loads((ROOT/"doc/src/components/panels.json").read_text())
    modules = [r for r in records if r["units"] == 3]
    assert len(modules) == 15 and len(records) == 20
    for r in modules:
        assert r["w"] == widths.WIDTHS[r["hp"]] and r["h"] == 128.5
        panel = art.Panel(r["module"], r["w"], r["h"], [])
        assert r["screws"] == [list(row[:2]) for row in art.screws(panel)]
        assert all(p["window"] == [3, 38, 1.5] for p in r["parts"] if p["kind"] == "slider")
        svg = (ROOT/"doc/public/panels"/(r["id"]+".svg")).read_bytes()
        assert sha256(svg).hexdigest() == r["sha256"]
    print("PASS 15 reference drawings, axes and slider windows")


def all_ids():
    identities = catalog()[1]
    assert list(identities) == [f"P{n:03}-{variant}" for n in range(1, 261)
                                for variant in ("Core", "A", "B")]
    counts = []
    for key, identity in identities.items():
        assert identity["key"] == key
        c, d = fixture(identity)
        points = d["layouts"][0]["parts"]
        controls = identity["controls"]
        output = next(k for k in controls if k.startswith("o"))
        start = next(k for k in controls if not k.startswith("o"))
        intent = dict(pairs=[], signal=[[start, output]], offsets=[], faders=adapter.tracks(points))
        panel, _ = adapter.build(c, 14, points, intent)
        assert {p.ref for p in panel.parts} == set(controls) | {"extra-status"}
        assert len(panel.parts) == len(controls) + 1
        counts.append(len(controls))
    assert len(counts[:390]) == 390 and sum(counts[:390]) == 4763
    assert len(counts[390:420]) == 30 and sum(counts[390:420]) == 323
    assert [sum(counts[n:n+15]) for n in range(420, 510, 15)] == [142, 145, 140, 147, 126, 131]
    assert len(counts[:420]) == 420 and sum(counts[:420]) == 5086
    assert len(counts[:510]) == 510 and sum(counts[:510]) == 5917
    assert len(counts) == 780 and sum(counts) == 8185
    print("PASS 780 synthetic mappings, 8185 stable and 780 supplemental controls")


def negatives():
    c, _, hp, pts, study = example()
    panel, _ = adapter.build(c, hp, pts, study)
    screws = art.screws(panel)
    with patch.object(art, "screws", return_value=[(1, *screws[0][1:]), screws[1]]):
        reject("moved screw", lambda: widths.fasteners(panel))

    def move(name, x, y):
        return [dict(p, x=x, y=y) if p["control"] == name else p for p in pts]

    def fails(kind, points, intent=study):
        errors = adapter.diagnose(c, hp, points, intent).failures()
        assert kind in {m["check"] for m in errors}, (kind, errors)

    fails("motion", move("kSENSE", 22, 59))
    fails("drape", move("oPOS", 22, 15))
    fails("column", move("oUP", 9, 33.67))
    fails("adjacent", move("kSENSE", 8.5, 80))
    fails("pitch", move("sDECAY", 31.6, 42))
    trim = deepcopy(c)
    next(k for k in trim["controls"] if k["id"] == "kSENSE")["priority"] = "setup"
    line = next(k for k in trim["population"]["lines"] if "kSENSE" in k["controls"])
    line["mpn"] = "RV09AF-40-25K-B10K-0085"
    limits = adapter.diagnose(trim, hp, move("kSENSE", 22, 70.5), study).limits
    assert limits["trim"]["actual_mm"] == 28.5 < limits["trim"]["required_mm"] == 28.7
    close = move("sDECAY", 34, 42)
    close[1]["rotation"] = 0
    fails("orientation", close, dict(study, faders=adapter.tracks(close)))
    for field, value in (("high", 1), ("positive", "E"), ("dummy", "B")):
        bad = deepcopy(study)
        bad["faders"][0][field] = value
        reject("PTL30", lambda: adapter.build(c, hp, pts, bad))
    reject("signal", lambda: adapter.build(c, hp, pts, dict(study, signal=[["oUP", "sPLAY"]])))
    reject("no matching", lambda: adapter.check_profile("bBIAS", "knob", "PTV09A-4025F-B103", True))
    label = dict(study, offsets=[dict(control="sPLAY", dx=0, dy=0)])
    fails("legend", pts, label)
    bad, _ = adapter.build(c, hp, pts, label)
    assert any("to sPLAY" in error for error in art.check(bad))
    art._draw.cache_clear()
    art._PANELS.pop(repr(bad))
    clone = [dict(p, x=1.2*p["x"]+1, y=.8*p["y"]+2) for p in pts]
    reject("rescaled clone", lambda: evidence.distinct(c, [dict(parts=pts), dict(parts=clone)]))
    switch, _, n, points, intent = example("P001-A")
    for p in points:
        if p["control"] == "tTIE2":
            p.update(x=25, y=111.8)
    errors = adapter.diagnose(switch, n, points, intent).failures()
    assert any(m["check"] == "motion" and "tTIE1 / tTIE2" in m["pair"] for m in errors)
    print("PASS rejected moved screw, throw conflict, touching legend, obstructed fader, rescaled clone, "
          "cable, pitch, adjacency, polarity, direction and orientation errors")


def pilot_checks():
    for study in ("P001", "P061", "P106", "P130"):
        for version in ("Core", "A", "B"):
            for play in (False, True):
                c, _, hp, pts, intent = example(study+"-"+version, play)
                panel, _ = adapter.build(c, hp, pts, intent)
                sliders = [p for p in panel.parts if p.window]
                assert sliders and all(p.dy == 21 and p.dx == 0 for p in sliders)
                report = adapter.diagnose(c, hp, pts, intent)
                assert not report.failures(), (c["key"], play, report.failures())
                expected = {"P001": ["CV"], "P061": ["UP"], "P130": ["CV"],
                            "P106": [] if play else [f"G{i}" for i in range(1, 7)]}
                full = [w for w in report.warnings if "fully covered" in w]
                assert full == [f"{k} fully covered" for k in expected[study]]
                assert any("partly covered" in w for w in report.warnings)
    print("PASS 24 below-slot layouts and opaque cable warnings")


def roles():
    c, _, hp, pts, intent = example("P001-A")
    for line in (["iCLK", "oCV", "iRESET", "oENTER"], ["iCLK", "oCV", "kLEN1", "oENTER"],
                 ["iCLK", "kLEN1", "iRESET", "oENTER"]):
        reject("backwards signal", lambda: adapter.build(c, hp, pts, dict(intent, signal=[line])))

    c, _, hp, pts, intent = example()
    extra = c["supplemental"][0]
    extra["role"] = "trim"
    pop = c["population"]
    next(n for n in pop["needs"] if n["id"] == extra["instance"])["role"] = "trim"
    line = next(n for n in pop["lines"] if extra["id"] in n["controls"])
    line["mpn"] = "RV09AF-40-25K-B10K-0085"
    check_circuit(c, catalog()[1][c["key"]])
    reject("exposed trim", lambda: adapter.build(c, hp, pts, intent))
    for priority in ("setup", "secondary"):
        extra["priority"] = priority
        panel, _ = adapter.build(c, hp, pts, intent)
        assert panel[extra["id"]].kind == "trimmer"
    print("PASS interior port direction and reconciled supplemental trim priorities")


def masked_pair(group, circuit, design, check):
    # Reconstruct a fully consistent but defective submission, including its
    # recomputed narrower trials. The master alone accepts this label position.
    path = group/design["width_history"]
    history = json.loads(path.read_text())
    study = history["Compact"]
    study["offsets"] = [dict(control="bBIAS", dx=0, dy=-7.1)]
    compact = design["layouts"][0]
    args = circuit, compact["hp"], compact["parts"], study
    assert "centre" in {m["check"] for m in adapter.diagnose(*args).failures()}
    with patch.object(geometry, "centre_marks", return_value=[]):
        reject("missing exposed centre tick", lambda: rendering.render(*args))
        with patch.object(rendering, "centre_marks", return_value=[]):
            compact["margins"], files = rendering.render(*args)
            history["lower_hp"], design["rejections"] = evidence.ladder(circuit, compact, study)
    for kind, text in files.items():
        (group/compact[kind]).write_bytes(text.encode())
    path.write_text(json.dumps(history))
    reject("centre", check)
    print("PASS rejected rebuilt pair with zero exposed bBIAS tick")


def outlines(path):
    # Ignore winding and start vertex but require every digit and counter.
    rings = set()
    for ring in path.split("M")[1:]:
        values = iter(ring.removesuffix("z").split())
        rings.add(frozenset(zip(values, values)))
    return rings


def relay_sectors():
    # Minimal synthetic surrounding controls, with the two proof shaft positions.
    identity = dict(catalog()[1]["P101-B"], controls=["iCLK", "kLIMIT", "oHIT"])
    c, _ = fixture(identity)
    c["controls"][0]["label"] = "CLK"
    line = next(n for n in c["population"]["lines"] if "kLIMIT" in n["controls"])
    line["mpn"] = "PTV09A-4025F-B104"
    config = dict(control="kLIMIT", count=8, provisional=True)
    plain = dict(signal=[["iCLK", "kLIMIT", "oHIT"]], pairs=[], offsets=[], faders=[])
    intent = dict(plain, sectors=config)
    for hp, x in ((12, 30.3), (18, 78.3)):
        pts = [dict(control=k, x=u, y=v, group="test", rotation=0)
               for k, u, v in (("iCLK", 8, 55), ("kLIMIT", x, 19),
                               ("oHIT", 8, 90), ("extra-status", 23, 90))]
        panel, _ = adapter.build(c, hp, pts, intent)
        knob = panel["kLIMIT"]
        assert not knob.bipolar and knob.kind == "knob"
        _, old = rendering.render(c, hp, pts, plain)
        margins, files = rendering.render(c, hp, pts, intent)
        assert all(m["actual_mm"] >= m["required_mm"] for m in margins)
        assert {m["check"] for m in margins} >= {"sector-edge", "sector-sweep", "sector-label",
                                               "sector-screw", "sector-spacing", "sector-title", "sector-lead"}
        assert files["cut"] == old["cut"]
        assert "Provisional LIMIT" not in old["visual_evidence"]
        inks = [ElementTree.fromstring(files[v]).find(".//*[@id='print']").get("d")
                for v in ("visual_evidence", "plugged", "print")]
        assert len(set(inks)) == 1 and inks[0] not in old["visual_evidence"]
        # Inspect the serialized outlines, independently of the scale builder.
        rings = outlines(inks[0])
        for i, angle in enumerate((-122.5, -87.5, -52.5, -17.5, 17.5, 52.5, 87.5, 122.5), 1):
            glyph = art.text(*art.polar(knob, 8.75, angle), str(i), 2.4)
            assert glyph.distance(art.Point(x, 19)) > 6.15
            assert outlines(art._path(glyph)) <= rings
        line["mpn"] = "PTV09A-4025F-B103"
        reject("unsupported sector", lambda: adapter.build(c, hp, pts, intent))
        line["mpn"] = "PTV09A-4025F-B104"
        for change in (dict(count=7), dict(provisional=False), dict(control="iCLK"), dict(travel=280)):
            reject("sectors", lambda: adapter.build(c, hp, pts, dict(plain, sectors=config | change)))
        reject("unsupported sector", lambda: adapter.build(dict(c, key="P101-A"), hp, pts, intent))
        bad = deepcopy(c)
        bad["controls"][1]["centre_zero"] = True
        reject("unsupported sector", lambda: adapter.build(bad, hp, pts, intent))
        displaced = dict(intent, offsets=[dict(control="kLIMIT", dx=0, dy=-7.9)])
        reject("standard LIMIT", lambda: adapter.diagnose(c, hp, pts, displaced))
        obstructed = deepcopy(pts)
        obstructed[-1].update(x=x-9, y=19)
        assert "sector-sweep" in {m["check"] for m in adapter.diagnose(c, hp, obstructed, intent).failures()}
        original = art.text
        with patch.object(art, "text", side_effect=lambda x, y, t, s: art.Polygon() if t == "8"
                          else original(x, y, t, s)):
            reject("missing or unprintable", lambda: sectors.numerals(panel, geometry.Report()))
    print("PASS provisional 1–8 scale, 12/18 HP, three views, unchanged cuts and negative cases")


def needlework():
    tracks = [f"sREP{i}" for i in range(1, 6)]
    for key in ("P117-Core", "P117-A", "P117-B"):
        lean = key == "P117-A"
        spec = dict(bank="REP", count=5, lean=lean, provisional=True)
        # Exercise the proof scales without depending on a design group.
        ids = ["iCLK", "oHIT", *tracks] + (["kLEAN"] if lean else [])
        c, _ = fixture(dict(catalog()[1][key], controls=ids))
        controls = {p["id"]: p for p in c["controls"]}
        controls["iCLK"]["label"] = "CLK"
        c["supplemental"][0]["label"] = "LED"
        for ref in tracks:
            controls[ref].update(range="1…5 in five marked sectors", normal="As set, up increases")
        if lean:
            controls["kLEAN"].update(range="0…5 V, centre mark, continuous",
                                    normal="As set, clockwise increases, no detent")
        for line in c["population"]["lines"]:
            if line["controls"] and line["controls"][0] in tracks:
                line["mpn"] = "PTL30-10R0-103B2"
            if "kLEAN" in line["controls"]:
                line["mpn"] = "PTV09A-4025F-B104"
        for hp in (12, 17):
            positions = [(ref, (6.3 if hp == 12 else 21) + 12*i, 50) for i, ref in enumerate(tracks)]
            positions.extend([("iCLK", 8, 105), ("oHIT", 26, 105), ("extra-status", 45, 105)])
            if lean:
                positions.append(("kLEAN", 30.3, 18))
            pts = [dict(control=k, x=x, y=y, group="test", rotation=180 if k in tracks[1::2] else 0)
                   for k, x, y in positions]
            plain = dict(signal=[["iCLK", ref, "oHIT"] for ref in tracks], pairs=[],
                         offsets=[], faders=adapter.tracks(pts))
            intent = dict(plain, sectors=spec)
            args = c, hp, pts
            panel, _ = adapter.build(*args, plain)
            assert adapter.build(*args, intent)[0] == panel
            margins, files = rendering.render(*args, intent)
            assert next(m["actual_mm"] for m in margins if m["check"] == "sector-sweep") >= .15
            assert files["cut"] == rendering.render(*args, plain)[1]["cut"]
            inks = [ElementTree.fromstring(files[v]).find(".//*[@id='print']").get("d")
                    for v in ("visual_evidence", "plugged", "print")]
            assert len(set(inks)) == 1
            rings = outlines(inks[0])
            for ref in tracks:
                for value, y in enumerate((62, 56, 50, 44, 38), 1):
                    glyph = art.text(panel[ref].x+4.55, y, str(value), 2.4)
                    assert outlines(art._path(glyph)) <= rings
            tick = geometry.box(29.95, 10.1, 30.65, 11.5)
            assert (outlines(art._path(tick)) <= rings) == lean
            if lean:
                assert not panel["kLEAN"].bipolar
                controls["kLEAN"]["centre_zero"] = True
                reject("unsupported LEAN", lambda: adapter.build(*args, intent))
                controls["kLEAN"]["centre_zero"] = False
            for change in (dict(bank="OTHER"), dict(count=4), dict(provisional=False),
                           dict(lean=1), dict(control="kLIMIT")):
                reject("sectors", lambda: adapter.build(*args, dict(plain, sectors=spec | change)))
            reject("wrong REP", lambda: adapter.build(*args, dict(plain, sectors=dict(spec, lean=not lean))))
            reject("wrong REP", lambda: adapter.build(dict(c, key="P116-A"), hp, pts, intent))
            controls["sREP4"]["range"] = "0…5"
            reject("unsupported REP", lambda: adapter.build(*args, intent))
            controls["sREP4"]["range"] = "1…5 in five marked sectors"
            hit = dict(intent, offsets=[dict(control="sREP1", dx=4.55, dy=0)])
            assert "sector-label" in {m["check"] for m in adapter.diagnose(*args, hit).failures()}
            reject("sector-label", lambda: rendering.render(*args, hit))
            if hp == 12:
                narrow = [dict(p, x=round(p["x"]*widths.WIDTHS[11]/panel.w, 4)) for p in pts]
                failures = adapter.diagnose(c, 11, narrow, intent).failures()
                assert next(m["actual_mm"] for m in failures if m["check"] == "sector-edge") == .4809
    print("PASS Needlework 25 count labels, A-only continuous tick, both widths and invalid intents")


def marked_views(c, hp, pts, plain, spec):
    intent = dict(plain, sectors=spec)
    panel, _ = adapter.build(c, hp, pts, intent)
    assert adapter.build(c, hp, pts, plain)[0] == panel
    margins, files = rendering.render(c, hp, pts, intent)
    _, original = rendering.render(c, hp, pts, plain)
    assert files["cut"] == original["cut"]
    inks = [ElementTree.fromstring(files[v]).find(".//*[@id='print']").get("d")
            for v in ("visual_evidence", "plugged", "print")]
    assert len(set(inks)) == 1 and inks[0] not in original["visual_evidence"]
    return panel, margins, outlines(inks[0])


def bookends():
    spec = dict(control="kSPAN", count=3, provisional=True)
    # SPAN centres from Core Compact, the other Compacts and the common Play.
    for key, hp, x, y in (("P122-Core", 12, 49.6, 82.5), ("P122-A", 12, 39.5, 82.5),
                          ("P122-B", 18, 80.3, 67)):
        c, _ = fixture(dict(catalog()[1][key], controls=["iCLK", "kSPAN", "oMEET"]))
        c["controls"][0]["label"] = "CLK"
        c["supplemental"][0]["label"] = "LED"
        dial = c["controls"][1]
        dial.update(range="3 / 4 / 5 sectors", normal="physical, no click",
                    load="100 kΩ linear", function="Clockwise extends next lap")
        line = next(l for l in c["population"]["lines"] if "kSPAN" in l["controls"])
        line["mpn"] = "PTV09A-4025F-B104"
        positions = [("iCLK", 8, 109), ("kSPAN", x, y), ("oMEET", 30, 109), ("extra-status", 10, 45)]
        pts = [dict(control=k, x=u, y=v, rotation=0, group="test") for k, u, v in positions]
        plain = dict(signal=[["iCLK", "kSPAN", "oMEET"]], pairs=[], offsets=[], faders=[])
        intent = dict(plain, sectors=spec)
        panel, _, rings = marked_views(c, hp, pts, plain, spec)
        assert not panel["kSPAN"].bipolar
        for value, angle in zip("345", (-280/3, 0, 280/3)):
            glyph = art.text(*art.polar(panel["kSPAN"], 8.3, angle), value, 2.4)
            assert outlines(art._path(glyph)) <= rings
        for change in (dict(count=5), dict(bank="STEP"), dict(provisional=False)):
            reject("sectors", lambda: adapter.build(c, hp, pts, dict(plain, sectors=spec | change)))
        reject("unsupported SPAN", lambda: adapter.build(dict(c, key="P129-A"), hp, pts, intent))
        hit = dict(intent, offsets=[dict(control="kSPAN", dx=0, dy=-8.3)])
        reject("sector-label", lambda: rendering.render(c, hp, pts, hit))
        dial["centre_zero"] = True
        reject("unsupported SPAN", lambda: adapter.build(c, hp, pts, intent))
        dial["centre_zero"] = False
        line["mpn"] = "PTV09A-4025F-B103"
        reject("unsupported SPAN", lambda: adapter.build(c, hp, pts, intent))
    print("PASS Bookends SPAN 3/4/5 marks, 12/18 HP, three views, unchanged cuts and invalid intents")


def remainder():
    # The three distinct dial arrangements from the numbered proofs. Other
    # controls are synthetic so this test does not depend on a D26 checkout.
    dials = [f"kSTEP{i}" for i in range(1, 6)]
    spec = dict(bank="STEP", count=5, provisional=True)
    for key, hp, xs in (("P129-Core", 13, (10, 21.41, 32.82, 44.23, 55.64)),
                        ("P129-A", 14, (10, 22.7, 35.4, 48.1, 60.8)),
                        ("P129-B", 24, (29, 49.38, 69.76, 90.14, 110.52))):
        c, _ = fixture(dict(catalog()[1][key], controls=["iCLK", "oHIT", *dials]))
        c["controls"][0]["label"] = "CLK"
        c["supplemental"][0]["label"] = "LED"
        for dial in c["controls"][2:]:
            dial.update(range="five sectors 1–5", normal="retained, no detent",
                        load="100 kΩ linear, clockwise increases", priority="secondary")
        for line in c["population"]["lines"]:
            if set(dials).intersection(line["controls"]):
                line["mpn"] = "PTV09A-4025F-B104"
        ys = [27]*5 if hp == 24 else [21, 36, 21, 36, 21]
        positions = [*zip(dials, xs, ys), ("iCLK", 10, 109), ("oHIT", 30, 109), ("extra-status", 50, 109)]
        pts = [dict(control=k, x=x, y=y, rotation=0, group="test") for k, x, y in positions]
        plain = dict(signal=[["iCLK", k, "oHIT"] for k in dials], pairs=[], offsets=[], faders=[])
        intent = dict(plain, sectors=spec)
        panel, margins, rings = marked_views(c, hp, pts, plain, spec)
        for ref in dials:
            assert not panel[ref].bipolar and panel[ref].kind == "knob"
            for value, angle in enumerate((-120, -60, 0, 60, 120), 1):
                glyph = art.text(*art.polar(panel[ref], 8.75, angle), str(value), 2.4)
                assert outlines(art._path(glyph)) <= rings
        if hp == 13:
            assert next(m["actual_mm"] for m in margins if m["check"] == "sector-label") == .9922
        for change in (dict(count=8), dict(lean=False), dict(provisional=False), dict(radius=9)):
            reject("sectors", lambda: adapter.build(c, hp, pts, dict(plain, sectors=spec | change)))
        reject("wrong STEP", lambda: adapter.build(dict(c, key="P117-A"), hp, pts, intent))
        for change in (dict(centre_zero=True), dict(role="selector"), dict(range="0–5"),
                       dict(load="counterclockwise increases"), dict(label="RATE")):
            bad = deepcopy(c)
            bad["controls"][4].update(change)
            reject("unsupported STEP", lambda: adapter.build(bad, hp, pts, intent))
        hit = dict(intent, offsets=[dict(control="kSTEP3", dx=0, dy=-8.75)])
        reject("sector-label", lambda: rendering.render(c, hp, pts, hit))
        next(l for l in c["population"]["lines"] if "kSTEP3" in l["controls"])["mpn"] = "PTV09A-4025F-B103"
        reject("unsupported STEP", lambda: adapter.build(c, hp, pts, intent))
    print("PASS Remainder 25 STEP marks, 13/14/24 HP, three views, unchanged cuts and invalid intents")


def zones():
    notes = ["C", "", "D", "", "E", "F", "", "G", "", "A", "", "B"]
    spec = dict(zones=dict(kROOT=notes, sSPARSE=["12", "7", "5", "3", "2", "1"]), provisional=True)
    c, _ = fixture(dict(catalog()[1]["P142-Core"], controls=["iNOTE", "kROOT", "sSPARSE", "oOUT"]))
    c["supplemental"][0]["label"] = "LED"
    dial, fader = c["controls"][1:3]
    dial["range"], fader["range"] = "12 zones C…B", "6 zones, 12 to 1 notes"
    for line in c["population"]["lines"]:
        if "kROOT" in line["controls"]:
            line["mpn"] = "PTV09A-4025F-B104"
    positions = [("iNOTE", 8, 109), ("kROOT", 15, 60), ("sSPARSE", 36, 60), ("oOUT", 40, 109), ("extra-status", 25, 25)]
    pts = [dict(control=k, x=x, y=y, rotation=0, group="test") for k, x, y in positions]
    plain = dict(signal=[["iNOTE", "kROOT", "sSPARSE", "oOUT"]], pairs=[], offsets=[], faders=adapter.tracks(pts))
    panel, _, rings = marked_views(c, 10, pts, plain, spec)
    for label, angle in (("C", -140+140/12), ("B", 140-140/12)):
        assert outlines(art._path(art.text(*art.polar(panel["kROOT"], 8.75, angle), label, 2.4))) <= rings
    for label, y in (("12", 72.5), ("1", 47.5)):
        assert outlines(art._path(art.text(39.9, y, label, 2.4, anchor="start"))) <= rings
    # A narrow front whose edge is no exact float, and a field that only touches a contour line.
    for hp, x, y, out in ((7, 17.5, 60, 27), (8, 14, 60, 31), (10, 27, 60, 40), (11, 25, 60, 45)):
        moved = dict(c, controls=[c["controls"][i] for i in (0, 1, 3)])
        spots = [("iNOTE", 8, 109), ("kROOT", x, y), ("oOUT", out, 109), ("extra-status", 17.5, 28)]
        rendering.render(moved, hp, [dict(control=k, x=u, y=v, rotation=0, group="test") for k, u, v in spots],
                         dict(signal=[["iNOTE", "kROOT", "oOUT"]], pairs=[], offsets=[], faders=[],
                              sectors=dict(spec, zones=dict(kROOT=notes))))
    intent = dict(plain, sectors=spec)
    for change in (dict(provisional=False), dict(count=12), dict(zones={}), dict(zones=dict(kROOT=["C"])),
                   dict(zones=dict(kROOT=[""]*12)), dict(zones=dict(kROOT=["C", "Long"]))):
        reject("sectors", lambda: adapter.build(c, 10, pts, dict(plain, sectors=spec | change)))
    reject("must say 2 zones", lambda: adapter.build(c, 10, pts, dict(plain, sectors=dict(spec, zones=dict(kROOT=["a", "b"])))))
    reject("must say 11 zones", lambda: adapter.build(c, 10, pts, dict(plain, sectors=dict(spec, zones=dict(kROOT=notes[1:])))))
    for ref in ("iNOTE", "kGONE"):
        reject("plain dial or fader", lambda: adapter.build(c, 10, pts, dict(plain, sectors=dict(spec, zones={ref: notes}))))
    reject("sector-label", lambda: rendering.render(c, 10, pts, dict(intent, offsets=[dict(control="kROOT", dx=0, dy=-8.75)])))
    dial["range"] = "24 zones"
    reject("sector-spacing", lambda: rendering.render(c, 10, pts, dict(plain, sectors=dict(spec, zones=dict(kROOT=notes*2)))))
    dial["centre_zero"] = True
    reject("plain dial or fader", lambda: adapter.build(c, 10, pts, intent))
    print("PASS zone marks on a dial and a fader, three views, unchanged cuts and invalid intents")


def pair(root):
    c, design, _, _, _ = example()
    design["circuit_sha256"] = digest(c)
    history = dict(trials=[])
    for layout in design["layouts"]:
        name = layout["id"]
        _, _, hp, pts, study = example(play=name == "Play")
        history[name] = study
        margins, files = rendering.render(c, hp, pts, study)
        layout.update(parts=pts, hp=hp, width_mm=widths.WIDTHS[hp],
                      width_source=widths.source(hp), margins=margins)
        for kind, text in files.items():
            svg = ElementTree.fromstring(text)
            assert svg.get("height") == ("150mm" if kind == "print" else "128.5mm")
            (root/layout[kind]).write_bytes(text.encode())
        locked = json.loads(Path(__file__).with_name("paired.json").read_text())
        assert rendering.hashes(files) == locked["P061-Core-"+name], name
        print(name, rendering.hashes(files)["visual_evidence"])
        if name == "Compact":
            history["lower_hp"], design["rejections"] = evidence.ladder(c, layout, study)
            assert [m["hp"] for m in design["rejections"]] == list(range(3, 10))
    design.update(width_history="search.json", comparison="comparison.md")
    (root/design["width_history"]).write_text(json.dumps(history))
    (root/design["comparison"]).write_text("Synthetic paired test")
    return c, design


def joined():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        group = root/"D13"
        group.mkdir()
        (root/"panel-tools").mkdir()
        (root/"panel-tools/validate.py").write_bytes(Path(__file__).with_name("validate.py").read_bytes())
        c, design = pair(group)
        artifacts(group, design)
        before = digest([c, design])
        check = lambda: plugin(root, "D13", [c], [design])
        check()
        assert digest([c, design]) == before and not art._draw.cache_info().currsize
        path = group/design["width_history"]
        original = path.read_bytes()
        amended = json.loads(original)
        amended["Compact"]["sectors"] = dict(control="kLIMIT", count=8, provisional=True)
        path.write_text(json.dumps(amended))
        reject("sector markings changed", check)
        path.write_bytes(original)
        old = design["rejections"][0]["limit"]["actual_mm"]
        design["rejections"][0]["limit"]["actual_mm"] -= .5
        reject("stale width history", check)
        design["rejections"][0]["limit"]["actual_mm"] = old
        (group/design["layouts"][0]["plugged"]).write_text("<svg/>")
        reject("stale plugged", check)
        masked_pair(group, c, design, check)
        print("PASS read-only shared plugin, both views rebuilt, stale trials and altered overlay rejected")


if __name__ == "__main__":
    reference()
    all_ids()
    negatives()
    roles()
    pilot_checks()
    relay_sectors()
    needlework()
    bookends()
    remainder()
    zones()
    joined()
    import_module("prototype.panel-tools.width_test").run()
