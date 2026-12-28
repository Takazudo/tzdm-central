"""Opt-in Relay LIMIT and Needlework REP proofs using the master lettering and metal."""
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


class Counts(TypedDict):
    bank: Literal["REP"]
    count: Literal[5]
    lean: bool
    provisional: Literal[True]


def base_study(study):
    """Validate the opt-in separately so the existing closed Study stays closed."""
    if not isinstance(study, dict) or "sectors" not in study:
        return study
    spec = study["sectors"]
    typed(spec, Counts if isinstance(spec, dict) and "bank" in spec else Sectors, "sectors")
    return {k: v for k, v in study.items() if k != "sectors"}


def check_target(circuit, controls, mpns, spec=None):
    if spec and "bank" in spec:
        key = circuit["key"]
        require(key in ("P117-Core", "P117-A", "P117-B") and spec["lean"] == (key == "P117-A")
                and ("kLEAN" in controls) == spec["lean"], "wrong REP version or LEAN mark")
        for i in range(1, 6):
            ref = f"sREP{i}"
            c = controls.get(ref)
            require(c and c["label"] == ref[1:] and c["role"] == "unipolar fader"
                    and not c["centre_zero"] and not c["states"]
                    and c["range"] == "1…5 in five marked sectors" and c["normal"] == "As set, up increases"
                    and mpns.get(ref) == "PTL30-10R0-103B2", f"unsupported REP track {ref}")
        if spec["lean"]:
            c = controls["kLEAN"]
            require(c["label"] == "LEAN" and c["role"] == "continuous"
                    and not c["centre_zero"] and not c["states"]
                    and c["range"] == "0…5 V, centre mark, continuous"
                    and c["normal"] == "As set, clockwise increases, no detent"
                    and mpns.get("kLEAN") == "PTV09A-4025F-B104", "unsupported LEAN reference")
        return
    c = controls.get("kLIMIT")
    require(circuit["key"] == "P101-B" and c and c["role"] == "continuous"
            and c["label"] == "LIMIT" and not c["centre_zero"] and not c["states"]
            and mpns.get("kLIMIT") == "PTV09A-4025F-B104", "unsupported sector control")


def count_marks(panel, lean):
    # Nominal centres of the five count bands, independent of track wiring.
    pieces = {}
    if lean:
        p = panel["kLEAN"]
        pieces["LEAN"] = box(p.x-.35, p.y-7.9, p.x+.35, p.y-6.5)
    for i in range(1, 6):
        p = panel[f"sREP{i}"]
        for value in range(1, 6):
            pieces[f"REP{i} {value}"] = art.text(p.x+4.55, p.y+6*(3-value), str(value), 2.4)
    return pieces


def limit_marks(panel):
    dial = panel["kLIMIT"]
    require(dial.kind == "knob" and not dial.bipolar and dial.dx == 0 and dial.dy in (None, 7.9),
            "sector scale needs the unipolar knob and standard LIMIT legend")
    # Centres from the two proof drawings. They say nothing about actual endpoints.
    return {str(i+1): art.text(*art.polar(dial, 8.75, -122.5+35*i), str(i+1), 2.4) for i in range(8)}


def numerals(panel, report, spec=None):
    digits = count_marks(panel, spec["lean"]) if spec and "bank" in spec else limit_marks(panel)
    require(all(d.is_valid and not d.is_empty and not art.thin(d) for d in digits.values()),
            "missing or unprintable sector numeral")
    marks = unary_union(list(digits.values()))
    gap = report.add
    for (i, a), (j, b) in combinations(digits.items(), 2):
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


def limit_ink(panel, ink, marks):
    dial = panel["kLIMIT"]
    field = Point(dial.x, dial.y).buffer(10.35)
    contours = ink.difference(field)
    band = field.buffer(.7).difference(field)
    rounded = contours.buffer(-.08).buffer(.08)
    result = contours.difference(band).union(rounded.intersection(band)).union(marks)
    return result.union(art.text(dial.x, dial.y+7.9, dial.name, 2.4))


def apply(panel, ink, metal, marks, spec=None):
    """Clear local fields and round clipped line ends as in the respective proofs."""
    if spec and "bank" in spec:
        field = marks.buffer(.55)
        contours = ink.difference(field)
        band = field.buffer(.6)
        rounded = contours.intersection(field.buffer(1)).buffer(-.08).buffer(.08)
        result = contours.difference(band).union(rounded.intersection(band)).union(marks)
    else:
        result = limit_ink(panel, ink, marks)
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
