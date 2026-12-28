"""Check the player guides, both width ladders and the front population."""
from xml.etree import ElementTree as ET
import json

from prototype.shared.contract import require
from prototype.shared.designs import check_design
from .build import ROOT, audit, measure
from .fronts import adapter, arrange, ladder
from .notes import LISTEN, ROUTES


def read(path):
    return json.loads((ROOT/path).read_text())


def main():
    designs = read("records.json")
    interfaces = read("../C15/interfaces.json")
    circuits = {c["key"]: c for c in read("../C15/records.json")}
    require(len(designs) == 15 and circuits.keys() == interfaces.keys() == {d["key"] for d in designs},
            "D15 coverage")
    n = rejects = 0
    ledger = (ROOT/"choices.md").read_text()
    for d in designs:
        key = d["key"]
        c = circuits[key]
        check_design(d, c)
        actual = {k: line for line in audit(c) for k in line["controls"]}
        expected = [dict(p, mpn=actual[p["id"]]["mpn"], code=actual[p["id"]]["order_code"])
                    for p in c["controls"]]
        require(interfaces[key] == expected, key+" interface")
        n += len(actual)
        guide = (ROOT/d["comparison"]).read_text()
        for line in (*LISTEN[key], *ROUTES[key], d["selection_reason"], d["reject_test"]):
            require(line in guide, key+" guide")
        study = read(d["width_history"])
        for layout in d["layouts"]:
            title = layout["id"]
            hp, points, intent = arrange(key, title == "Play")
            require((hp, points, intent) == (layout["hp"], layout["parts"], study[title]), key+" coordinates")
            require(layout["grouping"] in guide and layout["cable_path"] in guide, key+" directions")
            require(set(actual) <= set(sum(intent["signal"], [])), key+" paths")
            report = adapter.diagnose(c, hp, points, intent)
            require(not report.warnings and not report.failures(), key+" geometry")
            require(measure(report.limits["reach"]) in ledger, key+" grip")
            lower, trials = ladder(c, layout, intent)
            require(lower == study["lower_hp"], key+" body area")
            for trial in trials:
                require(f"| {title} | {trial['hp']} | {trial['why']} | {measure(trial['limit'])} |" in guide,
                        key+" narrower trial")
            rejects += len(trials)
            paper = ET.parse(ROOT/layout["print"]).getroot()
            require(paper.get("height") == "150mm" and paper.find(".//*[@id='reference']").get("d")
                    == "M5 138v4m0 -2h50m0 -2v4", key+" paper ruler")
            if key == "P072-B":
                require(any(p["control"] == "tUP" and p["dy"] == 0 and p["dx"] > 6
                            for p in intent["offsets"]), "keep switch name off the throw")
    print(f"PASS {n} front assignments, {2*len(designs)} layouts and {rejects} narrower trials · physical hold")


if __name__ == "__main__":
    main()
