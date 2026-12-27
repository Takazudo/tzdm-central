"""Match front instances, diagrams, generated positions, scale and paired motions."""
import csv
import json
from collections import Counter
from xml.etree import ElementTree

from .build import ROOT, CIRCUITS
from .fronts import panel, adapter
from .scale import guide


def check():
    designs = json.loads((ROOT/"records.json").read_text())
    with (ROOT.parent/"C21/interfaces.csv").open() as handle:
        interfaces = list(csv.DictReader(handle))
    assert len(designs) == 15 and len(interfaces) == 253
    for circuit, design in zip(CIRCUITS, designs, strict=True):
        key = circuit["key"]
        assert design["key"] == key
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
                assert guide(circuit, play) == (ROOT/key/f"{layout['id']}-limit.svg").read_text()
        print(key, len(fitted), "front instances · both layouts match")
    print("PASS · 253 interfaces, 30 fronts, two sector studies")


if __name__ == "__main__":
    check()
