"""Join the two proposed fronts to their exact circuit and produce projections."""
from .contract import digest, require, typed, unique
from .schema import Circuit, Design, Identity, IndexEntry

WIDTHS = {2: 9.8, 3: 14.9, 4: 20., 5: 25., 6: 30., 8: 40.3, 10: 50.5, 12: 60.6, 14: 70.8}
MINIMUM = {"print": 0.6, "feature": 0.15, "body": 0, "plug": 0, "screw": 0, "reach": 0}


def geometry(points, width):
    """Compare both the panel-relative positions and the arrangement independent of frame."""
    def normalize(axis):
        values = [p[axis] for p in points]
        start = min(values)
        span = max(values) - start or 1
        return tuple(round((v - start) / span, 3) for v in values)

    return (tuple((round(p["x"] / width, 3), round(p["y"] / 128.5, 3)) for p in points),
            (normalize("x"), normalize("y")))


def check_design(row: Design, circuit: Circuit):
    typed(row, Design, circuit["key"])
    require(row["key"] == circuit["key"] and row["family"] == circuit["family"], "design identity")
    require(row["circuit_sha256"] == digest(circuit), "stale circuit")
    require(row["scope"] == circuit["scope"], "mixed record scope")
    stable = {c["id"] for c in circuit["controls"]}
    controls = stable | {c["id"] for c in circuit["supplemental"]}
    require(unique((x["id"] for x in row["layouts"]), "layouts") == {"Compact", "Play"},
            "need Compact and Play")
    shapes, widths = [], {}
    for layout in row["layouts"]:
        width, hp = layout["width_mm"], layout["hp"]
        require(hp > 0 and 0 < width <= 5.08 * hp and width == WIDTHS.get(hp, width)
                and layout["height_mm"] == 128.5, "panel dimensions")
        widths[layout["id"]] = hp
        require(not layout["generator_errors"], "panel generator errors")
        require(MINIMUM.keys() <= {m["check"] for m in layout["margins"]}, "missing margins")
        for margin in layout["margins"]:
            require(margin["actual_mm"] >= margin["required_mm"] >= MINIMUM.get(margin["check"], 0),
                    f"{margin['check']}: insufficient margin")
        points = sorted(layout["parts"], key=lambda p: p["control"])
        require(unique((p["control"] for p in points), "placement") == controls, "panel set")
        unique(((p["x"], p["y"]) for p in points), "coincident controls")
        for p in points:
            require(0 < p["x"] < width and 0 < p["y"] < 128.5, "control outside panel")
        # A moved accessory alone must not make the two functional layouts distinct.
        shapes.append(geometry([p for p in points if p["control"] in stable], width))
    require(all(a != b for a, b in zip(*shapes)), "cloned layout")
    unique((x["grouping"] for x in row["layouts"]), "grouping")
    selected = widths[row["selected"]]
    require(selected == min(widths.values()), "wider selection")
    require(row["rejections"], "missing narrower rejection")
    for trial in row["rejections"]:
        limit = trial["limit"]
        require(0 < trial["hp"] < selected and limit["actual_mm"] < limit["required_mm"],
                "expected a failed narrower measurement")


def index_entry(name: str, identity: Identity, circuit: Circuit, design: Design) -> IndexEntry:
    key = circuit["key"]
    pop = circuit["population"]
    entry = dict(scope=circuit["scope"], version=1, key=key, family=circuit["family"], hold=True, tests="NOT RUN",
                 name=name, path=f"/docs/prototype/{key[:4].lower()}/",
                 circuit_group=identity["circuit_group"], design_group=identity["design_group"],
                 selected=design["selected"], hp=min(x["hp"] for x in design["layouts"]),
                 fitted=pop["fitted"], open_lines=sum(bool(x["gaps"]) for x in pop["lines"]))
    typed(entry, IndexEntry, key)
    return entry


def coverage(circuit: Circuit, design: Design):
    """Project stable functional IDs only. The richer join has already checked every extra."""
    controls = [c["id"] for c in circuit["controls"]]
    diagram, pop = circuit["diagram"], circuit["population"]
    lines = []
    for line in pop["lines"]:
        projected = {k: line[k] for k in ("id", "board_role", "description", "value_spec",
                                         "assembly", "manufacturer", "mpn", "package",
                                         "order_code", "instances", "qty")}
        projected["controls"] = [k for k in line["controls"] if k in controls]
        projected["evidence"] = ", ".join(line["evidence"])
        if line["gaps"]:
            projected["gap"] = " / ".join(g["field"] + " — " + g["consequence"] for g in line["gaps"])
            projected["resolve"] = " / ".join(g["resolve"] for g in line["gaps"])
        lines.append(projected)
    layouts = []
    for layout in design["layouts"]:
        view = {k: layout[k] for k in ("id", "hp", "width_mm", "height_mm", "grouping",
                                       "visual_evidence", "pass")}
        view["parts"] = [{k: p[k] for k in ("control", "x", "y")} for p in layout["parts"]
                         if p["control"] in controls]
        layouts.append(view)
    return dict(scope=circuit["scope"], key=circuit["key"], patch=circuit["patch"], controls=controls, hold=circuit["hold"],
                blocks=diagram["blocks"], edges=diagram["edges"], needs=pop["needs"],
                fitted=pop["fitted"], lines=lines, layouts=layouts, selected=design["selected"],
                reject_test=design["reject_test"], selection_reason=design["selection_reason"],
                rejections=design["rejections"])
