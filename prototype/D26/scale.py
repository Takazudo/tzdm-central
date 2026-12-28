"""Supplemental five-sector STEP prints for the continuously variable dividers."""
from itertools import combinations

from shapely.geometry import box
from shapely.ops import unary_union
from panels import panel_art as art
from prototype.shared.contract import require
from .fronts import adapter, renderer, import_module

geometry = import_module("prototype.panel-tools.geometry")


def dials(panel):
    pieces = {}
    for i in range(1, 6):
        dial = panel[f"kSTEP{i}"]
        require(dial.kind == "knob" and not dial.bipolar, "STEP profile")
        for j in range(1, 6):
            xy = art.polar(dial, 8.75, (j-3)*60)
            pieces[f"{dial.name}.{j}"] = art.text(*xy, str(j), 2.4)
    return pieces


def inspect(panel):
    pieces = dials(panel)
    report = geometry.Report()
    add = report.add
    marks = unary_union(list(pieces.values()))
    for (i, a), (j, b) in combinations(pieces.items(), 2):
        add("spacing", f"{i} / {j}", a.distance(b), .2, "number outlines")
    for p in panel.parts:
        f = geometry.PROFILES[p.kind]
        add("motion", p.ref, marks.distance(geometry.travel(p))-f.radius, .15, "swept body")
        if p.kind in art.JACKS:
            add("lead", p.ref, marks.distance(geometry.lead(p, panel.h))-2, .15, "vertical lead")
    for p, x, y, text, size in art.labels(panel):
        add("label", text, marks.distance(art.text(x, y, text, size)), .2, "existing legend")
    for axis in art.screw_heads(panel):
        add("fastener", "M3", marks.distance(axis)-3, .1, "swept head")
    add("title", "title", marks.distance(unary_union(art.title(panel)[0])), .2, "title fields")
    l, t, r, b = marks.bounds
    add("edge", "edge", min(l, t, panel.w-r, panel.h-b), .6, "ink margin")
    require(not report.failures(), str(report.failures()))
    return marks, report.margins()


def proofs(c, hp, points, intent):
    # Start with the plain master. Derive the reference ink independently of the shared STEP profile.
    plain = {key: value for key, value in intent.items() if key != "sectors"}
    raw, _ = adapter.build(c, hp, points, plain)
    panel = renderer.generator_panel(raw)
    marks, margins = inspect(panel)
    try:
        require(not art.check(panel), "base generator")
        field = marks.buffer(.45)
        shapes = art.draw(panel).difference(field)
        # Round only the clipped ends. Restore each original legend at master precision.
        band = field.buffer(.35)
        ends = shapes.intersection(field.buffer(1)).buffer(-.08).buffer(.08)
        legends = [art.text(x, y, text, size) for _, x, y, text, size in art.labels(panel)]
        ink = unary_union([shapes.difference(band), ends.intersection(band), marks, *legends])
        require(ink.is_valid and not art.thin(ink), "sector print below 0.15 mm")
        require(box(.6, .6, panel.w-.6, panel.h-.6).covers(ink), "print edge")
        require(art.cut(panel).buffer(-.2).covers(ink), "cut margin")
        printed = ink.buffer(.001)
        require(all(printed.covers(p) for p in [marks, *legends, *art.title(panel)[1]]), "lost legend")
        views = renderer.views(panel, [], ink, counts=True)
        del views["cut"]
        return views, margins
    finally:
        art._draw.cache_clear()
        art._PANELS.pop(repr(panel), None)
