"""Optional full-size sector study, separate from the unmodified standard views."""
from importlib import import_module

from panels import panel_art as art
from shapely.geometry import Point, box
from shapely.ops import unary_union

from .fronts import adapter, panel


def guide(circuit, play):
    p, _ = adapter.build(circuit, *panel(circuit["key"], play))
    generator = import_module("prototype.panel-tools.render")
    p = generator.generator_panel(p)
    dial = next(x for x in p.parts if x.ref == "kLIMIT")
    # Provisional full mechanical sweep. Each numeral marks the middle of a band.
    numerals = [art.text(*art.polar(dial, 8.75, -122.5+35*i), str(i+1), 2.4) for i in range(8)]
    marks = unary_union(numerals)
    assert marks.distance(Point(dial.x, dial.y)) > 6.15
    assert all(marks.distance(path) > 3.1 for path in art.screw_heads(p))
    assert all(marks.distance(art.text(x, y, t, s)) > .2 for _, x, y, t, s in art.labels(p))
    assert marks.distance(unary_union(art.title(p)[0])) > .2
    assert not art.check(p)
    # Clear contour ink behind the scale, preserving metal, names and logo.
    field = Point(dial.x, dial.y).buffer(10.35)
    contours = art.draw(p).difference(field)
    # Round the clipped ends locally to preserve the master line minimum.
    area = field.buffer(.7).difference(field)
    rounded = contours.buffer(-.08).buffer(.08)
    ink = contours.difference(area).union(rounded.intersection(area)).union(marks)
    ink = ink.union(art.text(dial.x, dial.y+7.9, "LIMIT", 2.4))
    assert ink.is_valid and not ink.difference(art.cut(p).buffer(-.2)).area
    assert not art.thin(ink)
    assert all(ink.buffer(.001).covers(art.text(x, y, t, s)) for _, x, y, t, s in art.labels(p))
    assert box(.6, .6, p.w-.6, p.h-.6).covers(ink)
    return (art.svg(p).split('<path id="print"')[0] +
            f'<path id="print" fill="{art.WHITE}" fill-rule="evenodd" d="{art._path(ink)}"/>\n</svg>\n')
