"""Opt-in Relay LIMIT, Needlework REP, Bookends SPAN and Remainder STEP proofs, and zone marks for any control."""
import re
from itertools import combinations
from math import hypot
from typing import Literal, TypedDict

from shapely.affinity import rotate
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


class Divisors(TypedDict):
    bank: Literal["STEP"]
    count: Literal[5]
    provisional: Literal[True]


class Span(TypedDict):
    control: Literal["kSPAN"]
    count: Literal[3]
    provisional: Literal[True]


ARC, STROKE = 280, 30       # nominal dial angle and fader travel, shared equally by the zones


def zone_labels(dials):
    require(isinstance(dials, dict) and dials, "sectors: zones need a control")
    for ref, labels in dials.items():
        require(isinstance(ref, str) and isinstance(labels, list) and 2 <= len(labels) <= 24
                and all(isinstance(t, str) and len(t) <= 3 and t == t.strip() for t in labels) and any(labels),
                f"sectors: {ref} needs 2 to 24 labels of up to 3 characters, '' for a tick")


def base_study(study):
    """Validate the opt-in separately so the existing closed Study stays closed."""
    if not isinstance(study, dict) or "sectors" not in study:
        return study
    spec = study["sectors"]
    if isinstance(spec, dict) and "zones" in spec:
        require(spec.keys() == {"zones", "provisional"} and spec["provisional"] is True, "sectors: zones and provisional")
        zone_labels(spec["zones"])
        return {k: v for k, v in study.items() if k != "sectors"}
    schema = Sectors
    if isinstance(spec, dict):
        if "bank" in spec:
            schema = Divisors if spec["bank"] == "STEP" else Counts
        elif spec.get("control") == "kSPAN":
            schema = Span
    typed(spec, schema, "sectors")
    return {k: v for k, v in study.items() if k != "sectors"}


def check_target(circuit, controls, mpns, spec=None):
    if spec and "zones" in spec:
        for ref, labels in spec["zones"].items():
            c = controls.get(ref)
            require(c and c["role"] in ("continuous", "unipolar fader") and not c["centre_zero"] and not c["states"],
                    f"zone marks need a plain dial or fader, not {ref}")
            require(re.search(rf"(?<!\d){len(labels)} zones\b", c["range"]), f"{ref}: the range must say {len(labels)} zones")
        return
    if spec and spec.get("control") == "kSPAN":
        c = controls.get("kSPAN")
        require(circuit["key"] in ("P122-Core", "P122-A", "P122-B")
                and c and c["label"] == "SPAN" and c["role"] == "continuous"
                and not c["centre_zero"] and not c["states"]
                and c["range"] == "3 / 4 / 5 sectors" and c["normal"] == "physical, no click"
                and c["load"] == "100 kΩ linear" and c["function"] == "Clockwise extends next lap"
                and mpns.get("kSPAN") == "PTV09A-4025F-B104", "unsupported SPAN dial")
        return
    if spec and spec.get("bank") == "STEP":
        require(circuit["key"] in ("P129-Core", "P129-A", "P129-B"), "wrong STEP version")
        for i in range(1, 6):
            ref = f"kSTEP{i}"
            c = controls.get(ref)
            require(c and c["label"] == ref[1:] and c["role"] == "continuous"
                    and not c["centre_zero"] and not c["states"]
                    and c["range"] == "five sectors 1–5" and c["normal"] == "retained, no detent"
                    and c["load"] == "100 kΩ linear, clockwise increases"
                    and mpns.get(ref) == "PTV09A-4025F-B104", f"unsupported STEP dial {ref}")
        return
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


def divisor_marks(panel):
    pieces = {}
    for i in range(1, 6):
        dial = panel[f"kSTEP{i}"]
        for value in range(1, 6):
            xy = art.polar(dial, 8.75, (value-3)*60)
            pieces[f"{dial.name}.{value}"] = art.text(*xy, str(value), 2.4)
    return pieces


def zone_marks(panel, zones):
    pieces = {}
    for ref, labels in zones.items():
        p, count = panel[ref], len(labels)
        for i, label in enumerate(labels):
            if p.kind == "window":
                # Left aligned, so that a two-digit label clears the slider cap.
                x, y = p.x+3.9, p.y+STROKE*((count-1)/2-i)/count
                pieces[f"{ref}.{i+1}"] = (art.text(x, y, label, 2.4, anchor="start") if label
                                          else box(x, y-.175, x+1.4, y+.175))
                continue
            turn = ARC*((i+.5)/count-.5)
            x, y = art.polar(p, PROFILES[p.kind].radius+2.75, turn)
            mark = (art.text(x, y, label, 2.4) if label else
                    rotate(box(x-.175, y-.7, x+.175, y+.7), turn, origin=(x, y)))
            pieces[f"{ref}.{i+1}"] = mark
    return pieces


def limit_marks(panel):
    dial = panel["kLIMIT"]
    require(dial.kind == "knob" and not dial.bipolar and dial.dx == 0 and dial.dy in (None, 7.9),
            "sector scale needs the unipolar knob and standard LIMIT legend")
    # Centres from the two proof drawings. They say nothing about actual endpoints.
    return {str(i+1): art.text(*art.polar(dial, 8.75, -122.5+35*i), str(i+1), 2.4) for i in range(8)}


def numerals(panel, report, spec=None):
    if spec and "zones" in spec:
        digits = zone_marks(panel, spec["zones"])
    elif spec and spec.get("control") == "kSPAN":
        dial = panel["kSPAN"]
        digits = {str(n): art.text(*art.polar(dial, 8.3, (n-4)*280/3), str(n), 2.4) for n in (3, 4, 5)}
    elif spec and spec.get("bank") == "STEP":
        digits = divisor_marks(panel)
    elif spec and "bank" in spec:
        digits = count_marks(panel, spec["lean"])
    else:
        digits = limit_marks(panel)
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
    if spec and ("zones" in spec or spec.get("bank") == "STEP"):
        # The staggered STEP bank needs the proof's smaller contour field.
        # Restore the original legends after rounding the clipped line ends.
        field = marks.buffer(.45)
        contours = ink.difference(field)
        band = field.buffer(.35)
        rounded = contours.intersection(field.buffer(1)).buffer(-.08).buffer(.08)
        legends = [art.text(x, y, text, size) for _, x, y, text, size in art.labels(panel)]
        lines = [contours.difference(band), rounded.intersection(band)]
        # One flat union keeps the bytes of the committed STEP drawings.
        result = unary_union([*lines, marks, *legends])
        lines = unary_union(lines)
        if "zones" in spec:
            # A crumb of line between two labels reads as a decimal point or as another tick.
            near = field.buffer(.6)
            lines = unary_union([p for p in art.polygons(lines)
                                 if hypot(p.bounds[2]-p.bounds[0], p.bounds[3]-p.bounds[1]) > 3.2
                                 or not p.intersects(near)])
        for _ in range(4 if "zones" in spec else 0):
            result = unary_union([lines, marks, *legends])
            rest = art.thin(result)
            if not rest:
                break
            # A field that just touches a contour leaves a sliver. Only contour ink is removed here.
            lines = lines.difference(unary_union(rest).buffer(.03)).buffer(0)
    elif spec and ("bank" in spec or spec.get("control") == "kSPAN"):
        field = marks.buffer(.7 if spec.get("control") == "kSPAN" else .55)
        contours = ink.difference(field)
        band = field.buffer(.6)
        rounded = contours.intersection(field.buffer(1)).buffer(-.08).buffer(.08)
        result = contours.difference(band).union(rounded.intersection(band)).union(marks)
    else:
        result = limit_ink(panel, ink, marks)
    require(result.is_valid and not art.thin(result), "invalid sector ink or feature below 0.15 mm")
    # 40.3 - 0.6 is 39.699999999999996 in floating point, the contours end at 39.7.
    require(box(.6, .6, panel.w-.6, panel.h-.6).buffer(1e-6).covers(result)
            and metal.buffer(-.2).covers(result), "sector ink at edge or cut")
    printed = result.buffer(.001)
    require(printed.covers(marks), "missing sector numeral ink")
    for p, x, y, text, size in art.labels(panel):
        require(printed.covers(art.text(x, y, text, size)), f"sector field erased {p.ref} legend")
    for title in art.title(panel)[1]:
        require(printed.covers(title), "sector field erased logo or title")
    return result
