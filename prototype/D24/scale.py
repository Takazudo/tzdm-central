"""Separate Needlework scale proofs. Keep the shared renderer's four outputs intact."""
from shapely.geometry import box, LineString
from shapely.ops import unary_union
from panels import panel_art as art
from prototype.shared.contract import require
from .fronts import adapter, rendering


def proofs(circuit, hp, points, study):
    panel = rendering.generator_panel(adapter.build(circuit, hp, points, study)[0])
    pieces = []
    for p in panel.parts:
        if p.window:
            # Centre of each fifth of the nominal 30 mm throw. Read after lifting the finger.
            pieces += [art.text(p.x + 4.55, p.y + 6*(3-i), str(i), 2.4) for i in range(1, 6)]
        if p.name == "LEAN":
            pieces.append(box(p.x-.35, p.y-7.9, p.x+.35, p.y-6.5))
    marks = unary_union(pieces)
    require(len(pieces) == (26 if circuit["key"] == "P117-A" else 25), "scale count")
    for p in panel.parts:
        f = rendering.PROFILES[p.kind]
        require(marks.distance(rendering.travel(p)) >= f.radius+.15, p.name)
        if p.kind in art.JACKS:
            require(marks.distance(
                LineString([(p.x, p.y), (p.x, panel.h)])) >= 2.15, "lead")
    for axis in art.screw_heads(panel):
        require(marks.distance(axis) >= 3.1, "screw sweep")
    try:
        ink = art.draw(panel)
        field = marks.buffer(.55)
        cut = ink.difference(field)
        band = field.buffer(.6)
        rounded = cut.intersection(field.buffer(1)).buffer(-.08).buffer(.08)
        merged = cut.difference(band).union(rounded.intersection(band)).union(marks)
        require(merged.is_valid and not art.thin(merged), "mark feature")
        require(box(.6,.6,panel.w-.6,panel.h-.6).covers(merged)
                and art.cut(panel).buffer(-.2).covers(merged), "scale margin")
        printed = merged.buffer(.001)
        for p, x, y, text, size in art.labels(panel):
            require(printed.covers(art.text(x, y, text, size)), p.name)
        require(all(printed.covers(item) for item in art.title(panel)[1]), "logo or title")
        views = rendering.views(panel, [])
        for view in ("visual_evidence", "plugged", "print"):
            before, rest = views[view].split('<path id="print"', 1)
            after = rest.split('/>', 1)[1]
            yield view, (before + '<desc>Proposed count sectors. Verify after calibration.</desc>\n'
                         f'<path id="print" fill="{art.WHITE}" fill-rule="evenodd" d="{art._path(merged)}"/>' + after)
    finally:
        art._draw.cache_clear()
        art._PANELS.pop(repr(panel), None)
