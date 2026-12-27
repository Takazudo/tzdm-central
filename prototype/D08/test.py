"""Fast cross-check of the physical handoff, including orientation and both width histories."""
import json
from copy import deepcopy

from prototype.shared.contract import digest, require
from prototype.shared.designs import check_design
from .build import ROOT, CIRCUITS, SCORES, reconcile
from .fronts import adapter, evidence, surface


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    interfaces = read(CIRCUITS / "interfaces.json")
    rows = read(ROOT / "records.json")
    circuits = {c["key"]: c for c in read(CIRCUITS / "records.json")}
    require(len(rows) == 15 and {r["key"] for r in rows} == SCORES.keys(), "wrong versions")
    count = checks = 0
    for row in rows:
        key = row["key"]
        c = circuits[key]
        history = read(ROOT / row["width_history"])
        article = (ROOT / row["comparison"]).read_text()
        require(row["circuit_sha256"] == digest(c), key)
        check_design(row, c)
        evidence.distinct(c, row["layouts"])
        require(all(t in article for t in SCORES[key]) and c["patch"] in article, key + " stale score")
        require(row["selected"] == ("Play" if key == "P037-B" else "Compact"), key + " choice")
        for layout in row["layouts"]:
            name = layout["id"]
            hp, points, study = surface(key, name)
            require((hp, points, study) == (layout["hp"], layout["parts"], history[name]), key + name)
            reconcile(c, interfaces[key], points, study)
            report = adapter.diagnose(c, hp, points, study)
            require(not report.failures() and not report.warnings, key + name + " fit")
            lower, rejected = evidence.ladder(c, layout, study)
            require(lower == history["lower_hp"] and len(rejected) == hp-lower, key + " widths")
            for t in rejected:
                require(f"| {name} | {t['hp']} |" in article, key + " missing trial")
            count += len(points)
            checks += len(rejected)

    # A consistent track witness alone would accept an upside-down audio drawbar.
    # The terminal assignments in the electrical study must still veto it.
    for key, control in (("P036-B", "sH2"), ("P038-A", "sNASAL"),
                         ("P039-A", "sBLEND"), ("P040-B", "sADD")):
        _, points, study = deepcopy(surface(key, "Compact"))
        next(p for p in points if p["control"] == control)["rotation"] = 180
        study["faders"] = adapter.tracks(points)
        try:
            reconcile(circuits[key], interfaces[key], points, study)
        except ValueError as error:
            require(str(error) == control + " reversed audio", str(error))
        else:
            raise ValueError("reversed track accepted")
    print(f"15 options, {count} placements, {checks} failed width trials, four reversed audio tracks rejected")


if __name__ == "__main__":
    main()
