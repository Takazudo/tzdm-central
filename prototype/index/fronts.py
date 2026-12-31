"""Small public projection. Refresh the profile table with the pinned panel tools."""
from collections import Counter
from importlib import import_module
import json
from pathlib import Path
import sys

from prototype.curation.check import collect
from prototype.shared.contract import catalog, decode, require
from prototype.shared.groups import owned
from prototype.site.compiler import SOURCE

TABLE = Path(__file__).with_name("profiles.json")


def identities(circuit):
    mpns = {ref: line["mpn"] or "" for line in circuit["population"]["lines"] for ref in line["controls"]}
    return {c["id"]: (c["role"] + "/" + mpns[c["id"]], c)
            for c in circuit["controls"] + circuit["supplemental"]}


def project_fronts(table, info, circuit, design):
    controls = identities(circuit)
    row = {k: info[k] for k in ("key", "name", "family", "selected")}
    row["controls"] = {ref: [table["profiles"][profile], c["label"], c["centre_zero"]]
                       for ref, (profile, c) in controls.items()}
    row["layouts"] = []
    for layout in design["layouts"]:
        hp = layout["hp"]
        w, h, screws = table["sizes"][str(hp)]
        require((w, h) == (layout["width_mm"], layout["height_mm"]), "front size")
        points = [[p["control"], p["x"], p["y"], p["rotation"]] for p in layout["parts"]]
        require(sorted(p[0] for p in points) == sorted(controls), "front controls")
        row["layouts"].append(dict(layout=layout["id"], hp=hp, w=w, h=h, screws=screws, points=points))
    require(sorted(x["layout"] for x in row["layouts"]) == ["Compact", "Play"], "front pair")
    return row


def pack(rows):
    """Send each part profile once. Most of the 5,917 controls share a few."""
    profiles = []
    for row in rows:
        for control in row["controls"].values():
            if control[0] not in profiles:
                profiles.append(control[0])
            control[0] = profiles.index(control[0])
    return dict(profiles=profiles, proposals=rows)


def replay():
    adapter = import_module("prototype.panel-tools.adapter")
    table = dict(profiles={}, sizes={})
    counts = Counter()
    _, catalog_ids = catalog()
    seen = set()
    for choice, circuit, design in collect():
        key = choice["key"]
        controls = identities(circuit)
        directory = SOURCE / catalog_ids[key]["design_group"]
        history = decode(owned(directory, design["width_history"]).read_text())
        for layout in design["layouts"]:
            name, hp = layout["id"], layout["hp"]
            panel, rotations = adapter.build(circuit, hp, layout["parts"], history[name])
            size = [panel.w, panel.h, [list(s[:2]) for s in adapter.art.screws(panel)]]
            require(table["sizes"].setdefault(str(hp), size) == size, key + " screws")
            parts = {p.ref: p for p in panel.parts}
            require(parts.keys() == controls.keys() and len(parts) == len(panel.parts), key + " identities")
            for point in layout["parts"]:
                ref = point["control"]
                p = parts[ref]
                profile, control = controls[ref]
                require((p.x, p.y, rotations[ref], p.name, p.bipolar) ==
                        (point["x"], point["y"], point["rotation"], control["label"], control["centre_zero"]),
                        key + " " + ref)
                kind = "slider" if p.kind == "window" else p.kind
                value = [kind, p.bore, p.red, list(p.window)]
                require(table["profiles"].setdefault(profile, value) == value, key + " profile")
                counts[kind] += 1
            seen.add((key, name))
        project_fronts(table, choice, circuit, design)
    require(len(seen) == 1020, "panel coverage")
    print(len(seen), counts)
    return json.dumps(table, sort_keys=True, ensure_ascii=False, indent=2) + "\n"


if __name__ == "__main__":
    result = replay()
    if sys.argv[1:] == ["--write"]:
        TABLE.write_text(result)
    else:
        require(result == TABLE.read_text(), "refresh viewer profiles")
