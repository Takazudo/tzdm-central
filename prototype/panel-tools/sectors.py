"""The two provisional Relay B LIMIT proofs, using the master lettering and metal."""
from itertools import combinations
from typing import Literal, TypedDict

from shapely.geometry import Point, box
from shapely.ops import unary_union

from panels import panel_art as art
from prototype.shared.contract import require, typed
from .geometry import CABLE_RADIUS, PROFILES, lead, travel


class Sectors(TypedDict):
    control: Literal["kLIMIT"]
    count: Literal[8]
    provisional: Literal[True]


def base_study(study):
    """Validate the opt-in separately so the existing closed Study stays closed."""
    if not isinstance(study, dict) or "sectors" not in study:
        return study
    typed(study["sectors"], Sectors, "sectors")
    return {k: v for k, v in study.items() if k != "sectors"}


def check_target(circuit, controls, mpns):
    c = controls.get("kLIMIT")
    require(circuit["key"] == "P101-B" and c and c["role"] == "continuous"
            and c["label"] == "LIMIT" and not c["centre_zero"] and not c["states"]
            and mpns.get("kLIMIT") == "PTV09A-4025F-B104", "unsupported sector control")


def numerals(panel, report):
    dial = panel["kLIMIT"]
    require(dial.kind == "knob" and not dial.bipolar and dial.dx == 0 and dial.dy in (None, 7.9),
            "sector scale needs the unipolar knob and standard LIMIT legend")
    # Centres from the two proof drawings. They say nothing about actual endpoints.
    digits = [art.text(*art.polar(dial, 8.75, -122.5+35*i), str(i+1), 2.4) for i in range(8)]
    require(all(d.is_valid and not d.is_empty and not art.thin(d) for d in digits),
            "missing or unprintable sector numeral")
    marks = unary_union(digits)
    gap = report.add
    for (i, a), (j, b) in combinations(enumerate(digits, 1), 2):
        gap("sector-spacing", f"{i} / {j}", a.distance(b), .2, "Jost Bold numeral outlines")
    for p in panel.parts:
        profile = PROFILES[p.kind]
        gap("sector-sweep", "numbers / "+p.ref, marks.distance(travel(p))-profile.radius,
            .15, "hardware including the Ø12 knob and full slider movement")
        if p.kind in art.JACKS:
            gap("sector-lead", "numbers / "+p.ref, marks.distance(lead(p, panel.h))-CABLE_RADIUS,
                .15, "vertical Ø4 cable")
    for p, x, y, text, size in art.labels(panel):
        gap("sector-label", "numbers / "+p.ref+" "+text, marks.distance(art.text(x, y, text, size)),
            .2, "existing name or state")
    gap("sector-title", "numbers / title", marks.distance(unary_union(art.title(panel)[0])),
        .2, "logo and name fields")
    for i, axis in enumerate(art.screw_heads(panel), 1):
        gap("sector-screw", f"numbers / M3-{i}", marks.distance(axis)-3, .1, "swept Ø6 head")
    l, t, r, b = marks.bounds
    gap("sector-edge", "numbers / edge", min(l, t, panel.w-r, panel.h-b), .6, "print margin")
    return marks


def apply(panel, ink, metal, marks):
    """Clear a local field and round only clipped line ends, as in the proofs."""
    dial = panel["kLIMIT"]
    field = Point(dial.x, dial.y).buffer(10.35)
    contours = ink.difference(field)
    band = field.buffer(.7).difference(field)
    rounded = contours.buffer(-.08).buffer(.08)
    result = contours.difference(band).union(rounded.intersection(band)).union(marks)
    result = result.union(art.text(dial.x, dial.y+7.9, dial.name, 2.4))
    require(result.is_valid and not art.thin(result), "invalid sector ink or feature below 0.15 mm")
    require(box(.6, .6, panel.w-.6, panel.h-.6).covers(result)
            and metal.buffer(-.2).covers(result), "sector ink at edge or cut")
    printed = result.buffer(.001)
    require(printed.covers(marks), "missing sector numeral ink")
    for p, x, y, text, size in art.labels(panel):
        require(printed.covers(art.text(x, y, text, size)), f"sector field erased {p.ref} legend")
    for title in art.title(panel)[1]:
        require(printed.covers(title), "sector field erased logo or title")
    return result
