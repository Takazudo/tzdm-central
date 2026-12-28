"""Supplementary NEED dial comparison with four setting targets on the shared print."""
from shapely.geometry import Point, box
from shapely.ops import unary_union
from panels import panel_art as art
from .fronts import adapter


def dial_proof(circuit, layout, study, bare):
    panel, _ = adapter.build(circuit, layout["hp"], layout["parts"], study)
    dial = next(p for p in panel.parts if p.ref == "kNEED")
    marks = []
    for number, fraction in enumerate((.10, .35, .65, .90), 1):
        x, y = art.polar(dial, 8.6, (fraction - .5) * 280)
        marks.append(art.text(x, y, str(number), 2.4))
    ink = unary_union(marks)
    field = unary_union([box(*g.bounds).buffer(.65) for g in marks])
    assert field.disjoint(unary_union(art.name_print(panel)[0] + art.title(panel)[0]))
    assert art.cut(panel).buffer(-.6).covers(field)
    assert Point(dial.x, dial.y).distance(ink) > 6.1
    for p in panel.parts:
        if p.kind in art.JACKS:
            assert field.disjoint(box(p.x-2, p.y, p.x+2, panel.h))
        elif p.window:
            assert art._opening(p).distance(ink) > 2
    # Use the shared generator's exact print as the starting geometry.
    from importlib import import_module
    base = import_module("prototype.panel-tools.render").generator_panel(panel)
    try:
        original = art.draw(base)
        # Trim any very short contour ends cut by the new number fields.
        # Never remove existing lettering or edit the four numeral outlines.
        contours = original.difference(field)
        for _ in range(5):
            fragments = art.thin(contours)
            if not fragments:
                break
            trim = unary_union(fragments).buffer(.25)
            assert trim.disjoint(unary_union(art.name_print(panel)[0] + art.title(panel)[0]))
            contours = contours.difference(trim)
        proposed = contours.union(ink)
        assert proposed.is_valid and not art.thin(proposed)
        path = art._path(original)
        assert bare.count(path) == 1
        return bare.replace(path, art._path(proposed)).replace(" panel</title>", " NEED scale study</title>")
    finally:
        art._draw.cache_clear()
        art._PANELS.pop(repr(base), None)
