"""Verify every generated front against its circuit and repeat the caption checks."""
import json
from xml.etree import ElementTree

from prototype.shared.contract import require
from .build import HERE, CIRCUITS, GUIDES, reconcile
from .fronts import adapter, arrange, evidence


def check(c, row):
    front = reconcile(c)
    key = c["key"]
    evidence.verify(HERE, c, row)
    history = json.loads((HERE / row["width_history"]).read_text())
    notes = (HERE / row["comparison"]).read_text()
    require(all(text in notes for text in GUIDES[key]), key + " stale notes")
    for layout in row["layouts"]:
        name = layout["id"]
        hp, parts, intent = arrange(key, name == "Play")
        require((layout["hp"], layout["parts"], history[name]) == (hp, parts, intent), key + " drawing source")
        refs = {ref for path in intent["signal"] for ref in path if ref in front}
        require(refs == front.keys(), key + " incomplete contour")
        view = ElementTree.parse(HERE / layout["plugged"])
        require(not view.find(".//*[@id='cable-warning']").text, key + " hidden name")
        labels = sorted(n.text for n in view.findall("./{*}g/{*}title"))
        require(labels == sorted(p["label"] for p in c["controls"]), key + " wrong overlay labels")
        for control in c["controls"]:
            ref = control["id"]
            label = " · ".join([control["label"], *control["states"]])
            require(f"| {ref} | {label} |" in notes, key + " legend table")
            require(control["centre_zero"] == ref.startswith("b"), key + " incorrect click")
    print(key, len(front), "front roles, both drawings and width trials checked", flush=True)


if __name__ == "__main__":
    circuits = {c["key"]: c for c in json.loads((CIRCUITS / "records.json").read_text())}
    rows = json.loads((HERE / "records.json").read_text())
    for row in rows:
        check(circuits[row["key"]], row)
    require(len(rows) == len(circuits) == len({r["key"] for r in rows}), "incomplete front group")
