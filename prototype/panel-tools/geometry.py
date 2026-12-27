"""Independent planar screens. Distances in mm, including the full moving stroke."""
from dataclasses import dataclass
from itertools import combinations
from math import hypot

from shapely.ops import unary_union
from shapely.geometry import Point, LineString, box
from panels import panel_art as art
from prototype.shared.contract import require
from .widths import fasteners


@dataclass(frozen=True)
class Profile:
    half: float
    above: float
    below: float
    radius: float   # swept obstacle, excluding hand
    finger: float   # hand or obstacle, whichever is larger
    stroke: float = 0


JACK = Profile(4.75, 6.3, 7.38, 5, 5)
PROFILES = {
    "in": JACK, "out": JACK,
    "window": Profile(4.75, 22.75, 22.75, 3.35, 5.5, 15.25),
    "knob": Profile(5.85, 5.5, 7.85, 6, 9),
    "trimmer": Profile(5.95, 5.55, 8, 3.5, 6),
    "toggle": Profile(3.25, 4.32, 4.32, 1.4, 4.5, 3.2),
    "lamp": Profile(2.5, 2.5, 2.5, 1.7, 1.7),
    "button": Profile(4, 4, 4, 2.15, 5.5),
    "octave": Profile(9, 9, 9, 7.5, 11),
}
SETBACK = (128.5 - 109.8) / 2
TOL = .05
CABLE_RADIUS = 2.


def body(p):
    f = PROFILES[p.kind]
    return (p.x-f.half, p.y-f.above, p.x+f.half, p.y+f.below)


def travel(p):
    t = PROFILES[p.kind].stroke
    if t:
        return LineString([(p.x, p.y-t), (p.x, p.y+t)])
    return Point(p.x, p.y)


def lead(p, height):
    return LineString([(p.x, p.y), (p.x, height)])


def gap(a, b):
    """Signed separating-axis gap for two axis-aligned boxes."""
    return max(a[0]-b[2], b[0]-a[2], a[1]-b[3], b[1]-a[3])


class Report:
    def __init__(self):
        self.limits = {}
        self.warnings = []

    def add(self, name, pair, actual, required, basis):
        m = dict(check=name, pair=pair, actual_mm=round(float(actual), 6),
                 required_mm=required, basis=basis)
        old = self.limits.get(name)
        if old is None or m["actual_mm"]-required < old["actual_mm"]-old["required_mm"]:
            self.limits[name] = m

    def margins(self):
        return [self.limits[k] for k in sorted(self.limits)]

    def failures(self):
        return [m for m in self.margins() if m["actual_mm"] < m["required_mm"]]


def centre_marks(panel):
    """Reserve the entire rectangular core visible beyond the swept knob.

    The master draws the 0.8 mm bar before subtracting name and title fields.
    A label glyph later printed there does not restore the centre mark.
    """
    for p in panel.parts:
        if p.bipolar:
            top, foot = {"knob": (7.6, 5.35), "trimmer": (5.9, 4.1)}[p.kind]
            foot = max(foot, PROFILES[p.kind].radius)
            yield p.ref, box(p.x-.4, p.y-top, p.x+.4, p.y-foot)


def screen(panel, rotations, pairs):
    report = Report()
    add = report.add
    add("strip", "M3 / rail", fasteners(panel), 0, "5.08 threaded strip play")
    heads = art.screw_heads(panel)
    parts = panel.parts
    jacks = [p for p in parts if p.kind in art.JACKS]
    require(len(jacks) >= 2, "need two jack shoulders for support")
    span = max(hypot(a.x-b.x, a.y-b.y) for a, b in combinations(jacks, 2))
    add("support", "jack shoulders", span, 12, "minimum proposed support span at 10 mm")
    axes = {p.ref: travel(p) for p in parts}
    cuts = {}
    for p in parts:
        f = PROFILES[p.kind]
        axis = axes[p.ref]
        l, t, r, b = body(p)
        add("body", p.ref+" / support", min(l-.1, panel.w-r-.1, t-SETBACK, panel.h-SETBACK-b),
            TOL, "109.8 high support inset 0.1 per side")
        add("adjacent", p.ref+" / neighbour", min(p.x, panel.w-p.x)-f.finger, TOL,
            "continuous obstacle flush to either module seam")
        if p.window:
            cuts[p.ref] = LineString([(p.x, p.y-17.5), (p.x, p.y+17.5)]), 1.5
        else:
            cuts[p.ref] = Point(p.x, p.y), p.bore/2
        for i, head in enumerate(heads):
            name = f"M3-{i+1}"
            add("screw", p.ref+" / "+name, axis.distance(head)-3-f.finger, TOL,
                "full Ø6 head sweep vs hand or hardware")
    for i, (x, y, length, _) in enumerate(art.screws(panel)):
        d = (length-3.2)/2
        cuts[f"M3-{i+1}"] = LineString([(x-d, y), (x+d, y)]), 1.6
    for key, (axis, radius) in cuts.items():
        l, t, r, b = axis.bounds
        add("web", key+" / edge", min(l, t, panel.w-r, panel.h-b)-radius,
            .8 if key.startswith("M3-") else 1., "metal from opening to edge")
    for (k, (a, r)), (j, (b, s)) in combinations(cuts.items(), 2):
        add("web", k+" / "+j, a.distance(b)-r-s, 1., "metal between openings")
    for a, b in combinations(parts, 2):
        name = a.ref+" / "+b.ref
        f, g = PROFILES[a.kind], PROFILES[b.kind]
        add("body", name, gap(body(a), body(b)), 2*TOL, "asymmetric rear envelopes")
        d = axes[a.ref].distance(axes[b.ref])
        check = "plug" if JACK in (f, g) else "motion"
        add(check, name, d-f.radius-g.radius, 2*TOL, "swept envelopes incl Ø10 plugs and Ø12 knobs")
        add("reach", name, d-f.finger-g.finger, 2*TOL, "simultaneous grip across both strokes")
        dx, dy = abs(a.x-b.x), abs(a.y-b.y)
        if f == g == JACK and dx < 9.5:
            add("column", name, dy, 13.68, "jack column pitch")
        if a.window and b.window and dy < 45.6:
            add("pitch", name, dx, 9.7, "no zero-room MIX4 exception")
            if dx < 14 and rotations[a.ref] == rotations[b.ref]:
                add("orientation", name, dx, 14., "alternate faders below 14 mm")
        for p, q in ((a, b), (b, a)):
            if p.window and q.kind == "trimmer" and q.y > p.y and dx < 10.7:
                add("trim", name, dy, 28.7, "slider midpoint to lower shaft")
            if p.kind in art.JACKS and q.kind not in art.JACKS:
                add("drape", name, axes[q.ref].distance(lead(p, panel.h))-CABLE_RADIUS-PROFILES[q.kind].finger,
                    2*TOL, "hanging Ø4 cable vs hand, lever or indicator")
    for left, right in pairs:
        far = max(hypot(x-u, y-v) for x, y in axes[left].coords for u, v in axes[right].coords)
        add("span", left+" / "+right, 105-far, 0, "remaining two-finger span at opposite stops")
    marks = list(centre_marks(panel))
    if marks:
        fields = unary_union(art.name_print(panel)[0] + art.title(panel)[0])
        for ref, mark in marks:
            add("centre", ref+" / label mask", mark.distance(fields), TOL,
                "clearance from exposed centre tick to name and title masks")
    # Treat each cable as opaque even though the review overlay is translucent.
    cables = unary_union([box(j.x-CABLE_RADIUS, j.y, j.x+CABLE_RADIUS, panel.h) for j in jacks])
    boxes = []
    for p, x, y, text, size in art.labels(panel):
        glyph = art.text(x, y, text, size)
        require(not glyph.is_empty, f"{p.ref}: empty legend")
        if glyph.intersection(cables).area > 0:
            extent = "fully" if cables.covers(glyph) else "partly"
            report.warnings.append(f"{text} {extent} covered")
        bounds = glyph.bounds
        rect = box(*bounds)
        for q in parts:
            f = PROFILES[q.kind]
            if q.window:
                # Narrow sliding stem, including max travel and full foot height.
                obstacle = box(q.x-1.075, q.y-18.6, q.x+1.075, q.y+18.6)
                distance = rect.distance(obstacle)
            else:
                distance = rect.distance(axes[q.ref])-f.radius
            add("legend", p.ref+" "+text+" / "+q.ref, distance, .05, "legend vs swept silhouette")
        for other, old in boxes:
            add("label", p.ref+" "+text+" / "+other, gap(bounds, old), .05, "separate label boxes")
        boxes.append((p.ref+" "+text, bounds))
    return report
