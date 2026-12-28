"""Match front instances, diagrams, generated positions, scale and paired motions."""
import csv
import json
import sys
from collections import Counter
from runpy import run_path
from unittest.mock import patch
from xml.etree import ElementTree

from .build import ROOT, CIRCUITS
from .fronts import panel, adapter
from .scale import guide


def relay_runs(design):
    """Guard the two separate Core exercises against the C21 playback model."""
    override, hold = design["reject_test"].split("\n\n")
    assert "pulse NEXT" in override and "V4 should light with one new HIT" in override
    assert "four more clocks" not in override
    assert "unplug NEXT" in hold and "pulse NEXT" not in hold
    assert "V3 must stay lit through four more clocks" in hold
    assert "Drop WAIT3 low, then raise it again" in hold and "V4 light with one new HIT" in hold
    assert "Leave NEXT empty" in design["gesture"]
    card = (ROOT/design["comparison"]).read_text()
    assert design["gesture"] in card and design["reject_test"] in card
    assert all(front["reach"].endswith(design["reject_test"]) for front in design["layouts"])

    # C21's standalone test runner imports its siblings by filename.
    source = ROOT.parent / "C21"
    with patch.object(sys, "path", [str(source), *sys.path]), patch.dict(sys.modules):
        played = run_path(str(source / "test.py"))["played"]

    # Qualified events in microseconds. Use a fresh WAIT2 to enter the occupied bank.
    clock = [(0, "CLK"), (10000, "CLK")]
    bank = clock + [(11000, "LOW2"), (20000, "WAIT2"), (25000, "NEXT")]
    wins, starts, hits = played(bank, {2, 3, 4})
    assert starts[2:] == [(20000, 3, True), (25000, 4, True)]
    assert wins[-1] == (25000, 4, "NEXT") and hits[-1] == (26000, 28000)

    # Start again with only WAIT3 patched and already high before entry.
    waiting = clock + [(15000, "WAIT3"), (20000, "CLK")]
    waiting += [(t, "CLK") for t in range(30000, 70000, 10000)]
    assert played(waiting, {3})[1][2:] == [(20000, 3, True)]
    wins, starts, hits = played(waiting + [(65000, "LOW3"), (70000, "WAIT3")], {3})
    assert starts[2:] == [(20000, 3, True), (70000, 4, False)]
    assert wins[-1] == (70000, 4, "WAIT") and hits[-1] == (71000, 73000)
    print("PASS · Relay Core stage 4 at 25 ms by NEXT or 70 ms by fresh WAIT3")


def check_limit(circuit, layout, intent):
    """The independent proofs fix the proposed ink and metal, not calibration."""
    assert intent["sectors"] == {"control": "kLIMIT", "count": 8, "provisional": True}
    assert {m["check"] for m in layout["margins"] if m["check"].startswith("sector-")} == {
        "sector-" + name for name in ("spacing", "sweep", "lead", "label", "title", "screw", "edge")
    }
    proof = (ROOT/"P101-B"/f"{layout['id']}-limit.svg").read_text()
    assert guide(circuit, layout["id"] == "Play") == proof
    expected = ElementTree.fromstring(proof)
    for view in ("cut", "visual_evidence", "plugged", "print"):
        svg = ElementTree.parse(ROOT/layout[view])
        metal = ".//*[@id='metal']"
        ink = ".//*[@id='print']"
        assert svg.find(metal).attrib == expected.find(metal).attrib
        if view == "cut":
            assert svg.find(ink) is None
            continue
        assert svg.find(ink).attrib == expected.find(ink).attrib
        assert any("Provisional LIMIT" in (d.text or "") for d in svg.findall(".//{*}desc"))
        if view == "plugged":
            dial, = (g for g in svg.findall(".//{*}g") if g.findtext("{*}title") == "LIMIT")
            assert dial.find("{*}circle") is not None
            assert dial.find("{*}path[@stroke='white']") is None


def check():
    designs = json.loads((ROOT/"records.json").read_text())
    with (ROOT.parent/"C21/interfaces.csv").open() as handle:
        interfaces = list(csv.DictReader(handle))
    assert len(designs) == 15 and len(interfaces) == 253
    for circuit, design in zip(CIRCUITS, designs, strict=True):
        key = circuit["key"]
        assert design["key"] == key
        if key == "P101-Core":
            relay_runs(design)
        refs = {r["source"]: r for r in interfaces if r["version"] == key}
        with (ROOT.parent/"C21"/f"{key}.csv").open() as handle:
            fitted = [r for r in csv.DictReader(handle) if r["control"]]
        assert Counter(r["control"] for r in fitted) == Counter(refs.keys())
        controls = {c["id"]: c for c in circuit["controls"]}
        assert refs.keys() == controls.keys()
        for r in fitted:
            cid = r["control"]
            contact = refs[cid]
            assert r["board_role"] == "Front"
            assert all(r[field] == contact[field] for field in ("instance", "mpn", "order_code", "block"))
            assert all((controls[cid][k] or "") == contact[k] for k in ("label", "role", "normal", "function", "lamp", "range", "priority", "load"))
            assert controls[cid]["states"] == list(filter(bool, (contact["up"], contact["down"])))
            if cid.startswith("s"):
                assert all(t in r["terminals"] for t in ("2 wiper", "L isolated", "B via lamp", "E ground"))
        history = json.loads((ROOT/design["width_history"]).read_text())
        for layout in design["layouts"]:
            play = layout["id"] == "Play"
            hp, parts, intent = panel(key, play)
            assert (hp, parts, intent) == (layout["hp"], layout["parts"], history[layout["id"]])
            assert refs.keys() <= {ref for path in intent["signal"] for ref in path}
            report = adapter.diagnose(circuit, hp, parts, intent)
            assert not report.warnings and not report.failures()
            for t in intent["faders"]:
                assert (t["positive"], t["negative"], t["dummy"]) == ("B", "E", "L")
                assert (t["high"], t["low"]) == ((3, 1) if int(t["control"][-1])%2 else (1, 3))
            sheet = ElementTree.parse(ROOT/layout["print"])
            assert sheet.find(".//*[@id='reference']").get("d") == "M5 138v4m0 -2h50m0 -2v4"
            if key == "P101-B":
                check_limit(circuit, layout, intent)
            else:
                assert "sectors" not in intent
        print(key, len(fitted), "front instances · both layouts match")
    print("PASS · 253 interfaces, 30 fronts, six standard views matched both LIMIT proofs")


if __name__ == "__main__":
    check()
