"""Independently reconstruct the original Bookends proofs from an unnumbered front."""
from shapely.geometry import box
from shapely.ops import unary_union
from panels import panel_art as art
from prototype.shared.contract import require
from .fronts import adapter, render


def proof(circuit, hp, points, study):
    panel = render.generator_panel(adapter.build(circuit, hp, points, study)[0])
    dial = panel["kSPAN"]
    # Provisional centres of the three equal bands over a nominal 280° mechanical arc.
    numbers = [art.text(*art.polar(dial, 8.3, (n-4)*280/3), str(n), 2.4) for n in (3, 4, 5)]
    marks = unary_union(numbers)
    require(len(marks.geoms) == 3 and not art.thin(marks), "SPAN digits")
    for p in panel.parts:
        require(marks.distance(render.travel(p)) >= render.PROFILES[p.kind].radius+.15, p.ref)
        if p.kind in art.JACKS:
            require(marks.distance(box(p.x-2, p.y, p.x+2, panel.h)) >= .15, "cable")
    for screw in art.screw_heads(panel):
        require(marks.distance(screw) >= 3.1, "M3")
    for p, x, y, text, size in art.labels(panel):
        require(marks.distance(art.text(x, y, text, size)) >= .2, p.name)
    try:
        views = render.views(panel, [])
        field = marks.buffer(.7)
        ink = art.draw(panel).difference(field)
        band = field.buffer(.6)
        ends = ink.intersection(field.buffer(1)).buffer(-.08).buffer(.08)
        result = ink.difference(band).union(ends.intersection(band)).union(marks)
        require(result.is_valid and not art.thin(result), "SPAN feature")
        require(box(.6, .6, panel.w-.6, panel.h-.6).covers(result)
                and art.cut(panel).buffer(-.2).covers(result), "SPAN edge")
        original = [*art.title(panel)[1], *art.name_print(panel)[1]]
        printed = result.buffer(.001)
        require(all(printed.covers(g) for g in original), "obscured name")
        for view in ("visual_evidence", "plugged", "print"):
            opening, rest = views[view].split('<path id="print"', 1)
            yield view, (opening + '<desc>Provisional SPAN centres at three, four and five.</desc>\n'
                         f'<path id="print" fill="{art.WHITE}" fill-rule="evenodd" d="{art._path(result)}"/>'
                         + rest.split('/>', 1)[1])
    finally:
        art._draw.cache_clear()
        art._PANELS.pop(repr(panel), None)
