"""Recompute narrower trials, compare both fronts and verify exactly what was reviewed."""
from itertools import combinations
from typing import TypedDict

from prototype.shared.contract import decode, require, typed
from prototype.shared.designs import check_design
from prototype.shared.groups import owned
from prototype.shared.schema import Placement
from .adapter import Study, build, diagnose, tracks
from .geometry import body
from .sectors import base_study
from .render import render
from .widths import WIDTHS, source


class Trial(TypedDict):
    hp: int
    parts: list[Placement]


class History(TypedDict):
    Compact: Study
    Play: Study
    lower_hp: int
    trials: list[Trial]


def lower_bound(panel):
    """Optimistic area packing, ignoring all space between the rectangles."""
    area = sum((r-l)*(b-t) for l, t, r, b in map(body, panel.parts))
    return next(hp for hp, width in WIDTHS.items() if (width-.2)*109.8 >= area)


def ladder(circuit, layout, study, trials=None):
    """Check every narrower whole HP through the first possible body area.

    With no override, keep y and the relative x positions. The parts themselves
    never scale. A pass ends this rejection argument and must be investigated.
    """
    hp = layout["hp"]
    panel, _ = build(circuit, hp, layout["parts"], study)
    lower = lower_bound(panel)
    require(hp > min(WIDTHS), "no supported narrower trial")
    candidates = range(min(lower, hp-1), hp)
    overrides = {t["hp"]: t["parts"] for t in trials or []}
    require(len(overrides) == len(trials or []) and overrides.keys() <= set(candidates),
            "duplicate or out-of-range trial")
    failed = []
    for n in candidates:
        ratio = WIDTHS[n] / panel.w
        points = overrides.get(n, [dict(p, x=round(p["x"]*ratio, 4)) for p in layout["parts"]])
        # Alternative trials may swap adjacent track orientations to maintain
        # rising travel. They cannot change the set, type or scale of controls.
        test = dict(study, faders=tracks(points))
        failures = diagnose(circuit, n, points, test).failures()
        require(failures, f"{n} HP passed the physical screen, investigate before selecting {hp}")
        limit = min(failures, key=lambda m: m["actual_mm"]-m["required_mm"])
        method = "alternate grouping" if n in overrides else "same bank at reduced pitch"
        failed.append(dict(hp=n, why=f"{method}, {WIDTHS[n]} mm ({source(n)}). "
                           f"{limit['pair']} fails {limit['check']}.", limit=limit))
    return lower, failed


def distinct(circuit, layouts):
    """Require a changed relationship after removing translation and axis scale."""
    keys = {c["id"] for c in circuit["controls"]}

    def positions(layout):
        pts = {p["control"]: p for p in layout["parts"] if p["control"] in keys}
        return {axis: {key: p[axis] for key, p in pts.items()} for axis in ("x", "y")}

    a, b = map(positions, layouts)
    for axis in ("x", "y"):
        left, right = a[axis], b[axis]
        span = lambda pp: max(pp.values())-min(pp.values())
        scale = span(right)/span(left) if span(left) else 1
        for i, j in combinations(keys, 2):
            change = (left[i]-left[j])*scale - (right[i]-right[j])
            if abs(change) >= 4 or (not span(right) and span(left) >= 4):
                return
    raise ValueError("rescaled clone or less than 4 mm regrouping")


def verify(directory, circuit, design):
    check_design(design, circuit)
    distinct(circuit, design["layouts"])
    history = decode(owned(directory, design["width_history"]).read_text(encoding="utf-8"))
    core = dict(history) if isinstance(history, dict) else history
    if isinstance(core, dict):
        for name in ("Compact", "Play"):
            if name in core:
                core[name] = base_study(core[name])
    typed(core, History, "history")
    require(history["Compact"].get("sectors") == history["Play"].get("sectors"),
            "sector markings changed between layouts")
    require(history["Compact"]["signal"] == history["Play"]["signal"], "functional paths changed")
    require(history["Compact"]["pairs"] == history["Play"]["pairs"], "paired task changed")
    for layout in design["layouts"]:
        name = layout["id"]
        hp = layout["hp"]
        study = history[name]
        require(hp in WIDTHS and layout["width_mm"] == WIDTHS[hp] and layout["width_source"] == source(hp),
                f"{name}: wrong width or source")
        if name == design["selected"]:
            lower, failures = ladder(circuit, layout, study, history["trials"])
            require(lower == history["lower_hp"] and failures == design["rejections"],
                    f"{name}: stale width history")
        margins, files = render(circuit, hp, layout["parts"], study)
        require(margins == layout["margins"], f"{name}: stale numeric margins")
        for kind, text in files.items():
            require(owned(directory, layout[kind]).read_bytes() == text.encode(),
                    f"{name}: stale {kind} SVG")
