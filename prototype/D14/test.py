"""Verify every generated front against its circuit and repeat the caption checks."""
from copy import deepcopy
import json
from xml.etree import ElementTree

from prototype.shared.contract import require
from .build import HERE, CIRCUITS, GUIDES, reconcile
from .fronts import adapter, arrange, evidence


def check_priority(c, hp, parts, intent):
    """A change of pitch or width cannot fix ink too close to its own lever."""
    former = deepcopy(c)
    switch = next(p for p in former["controls"] if p["id"] == "tALOCK")
    require((switch["label"], switch["states"]) == ("LOCK", ["ALL", "A1ST"]),
            "check both priority captions against the circuit")
    switch["states"][1] = "A"
    failures = adapter.diagnose(former, hp, parts, intent).failures()
    require(any(m["check"] == "legend" and m["pair"] == "tALOCK A / tALOCK"
                and m["actual_mm"] == 0.012 and m["required_mm"] == 0.05 for m in failures),
            "the former lower caption must fail the lever sweep")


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
        if key == "P070-A":
            check_priority(c, hp, parts, intent)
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
