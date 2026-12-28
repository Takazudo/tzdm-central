"""Fast cross-check of the physical handoff, including orientation and both width histories."""
import json
from copy import deepcopy

from prototype.shared.contract import digest, require
from prototype.shared.designs import check_design
from .build import ROOT, CIRCUITS, SCORES, cable_path, reconcile
from .fronts import adapter, evidence, surface


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_routes(key, layout, article):
    name, route = layout["id"], layout["cable_path"]
    section = article.split(f"### {name} ·", 1)[1].split("##", 1)[0]
    require(route == cable_path(layout["parts"]) and route in section, key + " stale lead order")
    require("Curved routes are untested" in section, key + " curved lead claim")
    if key == "P036-B":
        expected = ("IN left of OUT", "D-CV between OUT and EVEN", "X between EVEN and ODD") \
            if name == "Compact" else ("IN between OUT and EVEN", "D-CV between EVEN and ODD", "X right of ODD")
        require(all(text in route for text in expected), key + name)
    if key.startswith("P039"):
        outside = name == "Play" or key == "P039-B"
        require(("S-CV left of STAIR" if outside else "S-CV between STAIR and ERROR") in route, key + name)
        require(("IN between STAIR and ERROR" if outside else "IN between ERROR and MIX") in route, key + name)
        if key == "P039-B":
            require("CLOCK between ERROR and MIX" in route, key + name)
    if key.startswith("P040"):
        require("IN left of CLIP" in route, key + name)
        require(("D-CV between CLIP and CUT" if name == "Play" else "D-CV right of CUT") in route, key + name)


def check_phrase(key, circuit, row, article):
    require(all(t in article for t in SCORES[key]), key + " stale score")
    patch = circuit["patch"]
    require(article.split("## Try this phrase\n\n", 1)[1].split("\n\n", 1)[0] == patch,
            key + " opening phrase differs from circuit")
    if key == "P036-B":
        phrase = row["gesture"]
        require(phrase.index("2 V peak before connecting X") < phrase.index("4 V peak into X"), key)
        # The most adverse sign combination occurs at 50 ms for the two cosines.
        def odd(x, y):
            return 1.875*x - 0.1*x*x*y
        require(odd(5, -4) == 19.375 and odd(2, -4) == 5.35, key + " ideal ODD peak")
        for value in (odd(2, -4), 2*4/10):
            require(f"{value} V" in phrase, key + " playback levels")
        require("19.375 V" in article, key + " overload warning")
        require(patch.index("Leave X empty") < patch.index("2 V peak before connecting X")
                < patch.index("4 V peak to X") < patch.index("Unplug X before restoring"), key + " X sequence")
    if key == "P038-A":
        require("Hold SIZE, SCALE and F3 steady" in patch and "F3 band on HIGH" in patch
                and "top solo" not in article, key + " isolated band")
    if key == "P038-Core":
        require("HIGH always isolates the F3 band" in row["gesture"] and "highest alone" not in article, key)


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
        check_phrase(key, c, row, article)
        require(row["selected"] == ("Play" if key == "P037-B" else "Compact"), key + " choice")
        for layout in row["layouts"]:
            name = layout["id"]
            check_routes(key, layout, article)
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
    print(f"15 options, {count} placements, {checks} failed width trials, 30 lead maps, four reversed audio tracks rejected")


if __name__ == "__main__":
    main()
