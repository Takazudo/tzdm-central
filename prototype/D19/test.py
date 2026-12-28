"""Check C19 assignments, guide claims and fader orientation independently of the SVG rebuild."""
import json
from xml.etree import ElementTree

from prototype.shared.contract import digest
from .build import CIRCUIT, ROOT, verify_front
from .fronts import adapter, plan
from .music import GUIDES

DELTAS = (("iPAUSE", "tFLIP"), ("iKICK", "oROOM"), ("iREV", "oEND"),
          ("sRETURN", "iANCHOR"), ("iFREEZE", "oTAPS"))


def spring_ready(key, gesture):
    """FIRE admits only 7–77 ms. The intended strike must start with drive and monitoring ready."""
    monitor = "monitor MIX and WET" if key == "P092-Core" else "connect ROOM and WET"
    steps = ("successful dummy-load check", "qualified isolated tank", "HIT down", "FIRE low",
             "500 ms to settle", monitor, "open BRAKE", "set WASH", "raise HIT",
             "chord at IN", "pulse FIRE")
    positions = [gesture.casefold().find(step.casefold()) for step in steps]
    return min(positions) >= 0 and positions == sorted(positions)


def check():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    circuits = {c["key"]: c for c in json.loads((CIRCUIT / "records.json").read_text())}
    manifest = json.loads((CIRCUIT / "interfaces.json").read_text())
    rows = json.loads((ROOT / "records.json").read_text())
    assert len(rows) == 15 and {d["key"] for d in rows} == set(circuits) == set(manifest)
    for d in rows:
        key = d["key"]
        c = circuits[key]
        verify_front(c, manifest[key])
        assert digest(c) == d["circuit_sha256"] and d["hold"] and d["tests"] == "NOT RUN"
        ids = {p["id"] for p in c["controls"]}
        core = {p["id"] for p in circuits[key[:4]+"-Core"]["controls"]}
        extra = () if key.endswith("Core") else (DELTAS[int(key[1:4])-91][key.endswith("B")],)
        assert ids == core.union(extra)
        guide = (ROOT / d["comparison"]).read_text()
        assert all(d[field] in guide for field in ("gesture", "reject_test", "selection_reason"))
        assert guide.count("**Curation.**") == 1
        if key in ("P092-Core", "P092-B"):
            gesture = d["gesture"]
            assert gesture == GUIDES[key][0] and spring_ready(key, gesture), key
            late_hit = gesture.replace("Raise HIT cautiously. ", "") + " Raise HIT cautiously."
            assert not spring_ready(key, late_hit), key
            if key == "P092-B":
                buses = "Connect ROOM and WET to separate monitor buses."
                assert not spring_ready(key, gesture.replace(buses, "") + buses), key
        history = json.loads((ROOT / d["width_history"]).read_text())
        assert [r["hp"] for r in d["rejections"]] == list(range(history["lower_hp"], d["layouts"][0]["hp"]))
        for layout in d["layouts"]:
            name = layout["id"]
            hp, pts, intent = plan(key, name == "Play")
            assert (hp, pts, intent) == (layout["hp"], layout["parts"], history[name])
            assert all(layout[k] in guide for k in ("grouping", "cable_path", "reach"))
            assert ids <= {item for route in intent["signal"] for item in route}
            assert intent["faders"] == adapter.tracks(pts)
            for track in intent["faders"]:
                if track["control"] in ("sTIME1", "sTIME2"):
                    assert track["low"] == 1 and track["high"] == 3
            panel, _ = adapter.build(c, hp, pts, intent)
            labels = adapter.art.labels(panel)
            for x in c["controls"]:
                assert {t for p, _, _, t, _ in labels if p.ref == x["id"]} == {x["label"], *x["states"]}
            assert not adapter.diagnose(c, hp, pts, intent).warnings
            for field in ("visual_evidence", "plugged", "cut", "print"):
                path = ROOT / layout[field]
                assert path.name in guide
                svg = ElementTree.parse(path).getroot()
                if field == "print":
                    assert svg.find(".//*[@id='reference']").get("d") == "M5 138v4m0 -2h50m0 -2v4"
                else:
                    assert float(svg.get("height").removesuffix("mm")) == 128.5
    print("PASS Spring Brake Core/B setup, rejected two late HIT cases and late B monitoring")
    print("PASS 15 circuit joins, 30 label sets and cable screens, 120 views")
    print(sum(len(c["controls"]) for c in circuits.values()), "front roles,",
          sum(len(d["rejections"]) for d in rows), "narrower rejections. Physical tests NOT RUN.")


if __name__ == "__main__":
    check()
