#!/usr/bin/env python3
"""Draws the logo again for the small sizes on a panel: no line and no gap thinner than the print allows.

    python3 panels/redraw_logo.py      writes panels/assets/panel-logo.svg

The logo of the website, doc/public/tzdm-logo.svg, is the source and stays as it is. On a panel it gets fewer and wider
feathers, solid fish and wider bars between the letters. Each size is drawn on its own, because the line width is fixed.
Needs scipy and scikit-image besides the packages of panel_art.py. Modules only read the result.
"""
import math
from pathlib import Path
import random
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union
from skimage.measure import find_contours

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import panel_art as A  # noqa: E402

SOURCE = Path(__file__).resolve().parents[1] / 'doc/public/tzdm-logo.svg'
SOURCE_BOX = {'bird': (50, 50, 950, 950), 'block': (1050, 50, 1973.2, 950)}
LINE = A.THINNEST + 0.01            # a little more than needed, so that rounding never falls below
PPM = 200                           # pixels per mm while lines are widened and gaps closed


def raster(shape, b):
    size = int((b[2] - b[0]) * PPM) + 1, int((b[3] - b[1]) * PPM) + 1
    out = np.zeros(size[::-1], bool)
    for p in A.polygons(shape):     # each one alone, so that a hole does not wipe a neighbour
        im = Image.new('1', size, 0)
        d = ImageDraw.Draw(im)
        for ring, fill in ((p.exterior, 1), *((r, 0) for r in p.interiors)):
            d.polygon([((x - b[0]) * PPM, (y - b[1]) * PPM) for x, y in ring.coords], fill=fill)
        out |= np.array(im)
    return out


def vector(m, b):
    f = np.pad(ndimage.gaussian_filter(m.astype(float), 1), 2)
    out = Polygon()
    for c in find_contours(f, 0.5):
        if len(c) >= 8:
            out = out.symmetric_difference(Polygon([((x - 2) / PPM + b[0], (y - 2) / PPM + b[1]) for y, x in c]).buffer(0))
    return out.simplify(0.003).buffer(0)


def grow(m, r):
    return ndimage.distance_transform_edt(~m) <= r


def opening(m, w):
    r = w / 2 * PPM
    return grow(ndimage.distance_transform_edt(m) > r, r)


def closing(m, w):
    return ~opening(~m, w)


def around(h):
    return -0.4, -0.4, h + 0.4, h + 0.4


def source(part, h):
    x0, y0, x1, y1 = SOURCE_BOX[part]
    shape = A.svg_paths(SOURCE.read_text())[{'bird': 1, 'block': 2}[part]]
    k = h / (y1 - y0)
    return affinity.scale(affinity.translate(shape, -x0, -y0), k, k, origin=(0, 0)), k


def split(h):
    """The bird and the seven fish."""
    whole, k = source('bird', h)
    parts = A.polygons(whole)
    big = max(parts, key=lambda p: p.area)
    is_fish = lambda p: p is not big and p.centroid.x < 650 * k and p.centroid.y < 510 * k and p.centroid.y < (620 - p.centroid.x / k * 0.55) * k
    fish = A.polygons(unary_union([Polygon(p.exterior).buffer(4 * k) for p in parts if is_fish(p)]))
    return unary_union([p for p in parts if not is_fish(p)]), [f.buffer(-4 * k) for f in fish if f.area > 3000 * k * k], k


def draw_block(h):
    """The same letters, moved apart and a little narrower where the bars between them need it."""
    shape, k = source('block', h)
    whole = box(*shape.bounds)
    letters = sorted((p for p in A.polygons(whole.difference(shape)) if p.area > 3000 * k * k), key=lambda p: p.bounds[0])
    assert len(letters) == 4
    gap, margin = max(16 * k, LINE), max(50 * k, 1.25 * LINE)
    widths = [p.bounds[2] - p.bounds[0] for p in letters]
    s = min(1, (whole.bounds[2] - whole.bounds[0] - 2 * margin - 3 * gap) / sum(widths))
    x = whole.centroid.x - (s * sum(widths) + 3 * gap) / 2
    for p, w in zip(letters, widths):
        p = affinity.scale(p, s, 1, origin=(p.bounds[0], 0))
        whole = whole.difference(affinity.translate(p, x - p.bounds[0], 0))
        x += w * s + gap
    return whole


def draw_bird(h):
    bird, _, k = split(h)
    b = around(h)
    holes = [Polygon(r) for p in A.polygons(bird) for r in p.interiors]
    hole = max((q for q in holes if math.hypot(q.centroid.x - 506 * k, q.centroid.y - 468 * k) < 60 * k), key=lambda q: q.area)
    eye = hole.centroid.buffer(max(0.09, math.sqrt(hole.area / math.pi)))
    m = raster(bird, b)
    core = vector(opening(raster(unary_union([bird, hole.buffer(0.02)]), b) | closing(m, LINE * 0.6), 0.26 if h > 5 else 0.2), b)
    core = max(A.polygons(core), key=lambda p: p.area)
    # The feathered edge, seen from the middle of the wing. Degrees run clockwise from the right
    cx, cy, first, last = 560 * k, 330 * k, -38, 152
    at = lambda a, r: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))

    def reach(a):
        ray = LineString([(cx, cy), at(a, 2 * h)]).intersection(bird)
        return 0 if ray.is_empty else max(math.hypot(x - cx, y - cy) for q in getattr(ray, 'geoms', [ray]) for x, y in q.coords)

    angles = np.arange(first, last + 0.1, 1.0)
    edge = np.array([reach(a) for a in angles])
    edge = np.array([np.percentile(edge[max(0, i - 5):i + 6], 75) for i in range(len(edge))])
    edge = ndimage.gaussian_filter1d(edge, 3)
    root = edge - 95 * k - 0.02
    ragged = Polygon([at(a, r) for a, r in zip(angles, root)] + [at(a, 3 * h) for a in angles[::-1]])
    out = [max(A.polygons(core.difference(ragged).buffer(0)), key=lambda p: p.area)]
    random.seed(4)                  # the feathers differ a little in length, the same way every time
    a = first + 2.0
    while a < last - 1:
        r, tip = np.interp(a, angles, root), np.interp(a, angles, edge) * (1 + random.uniform(-0.035, 0.03)) - LINE / 2
        t, wide, slim = a + random.uniform(-1, 1), math.degrees(LINE * 0.72 / r), math.degrees(LINE / 2 / tip)
        out += [Point(at(t, tip)).buffer(LINE / 2),
                Polygon([at(a - wide, r - 0.25), at(a - wide, r), at(t - slim, tip), at(t + slim, tip), at(a + wide, r), at(a + wide, r - 0.25)])]
        a += math.degrees((LINE + 0.21) / r)
    return unary_union(out).difference(eye)


def draw_fish(h, bird):
    """Solid fish, smaller where two would touch."""
    _, fish, k = split(h)
    shapes = []
    for f in fish:
        body = max(A.polygons(f.buffer(-26 * k).buffer(26 * k)), key=lambda p: p.area)
        x0, _, x1, _ = body.bounds
        tail = max((p for p in A.polygons(f.difference(body.buffer(2 * k))) if p.centroid.x > x1 - 15 * k), key=lambda p: p.area).convex_hull
        nose = [p for p in A.polygons(f.difference(body)) if p.centroid.x < x0 + 12 * k]
        shapes.append((unary_union([body, *nose]).convex_hull, tail))

    def small(body, tail, s):
        c = unary_union([body, tail]).centroid
        body, tail = (affinity.scale(p, s, s, origin=c) for p in (body, tail))
        neck = LineString([(body.bounds[2] - LINE * 0.6, body.centroid.y), (tail.centroid.x, tail.centroid.y)]).buffer(LINE / 2)
        return unary_union([body, tail.buffer(0.02), neck])

    for step in range(19):
        out = [small(*p, 1 - 0.02 * step) for p in shapes]
        if min(p.distance(q) for i, p in enumerate(out) for q in (*out[:i], bird)) >= LINE:
            return unary_union(out)
    raise ValueError(f'the fish do not fit at {h} mm')


def finish(shape, h):
    b = around(h)
    return vector(opening(closing(raster(shape, b), LINE - 0.005), LINE - 0.005), b)


def path(shape):
    rings = [r for p in A.polygons(shape) for r in (p.exterior, *p.interiors)]
    return ''.join('M' + 'L'.join(f'{x:.3f} {y:.3f}' for x, y in r.coords[:-1]) + 'Z' for r in rings)


def main():
    rows, y = [], 0.0
    for h in A.LOGO_SIZES:
        bird = draw_bird(h)
        shapes = {'bird': unary_union([finish(bird, h), finish(draw_fish(h, bird), h)]), 'block': draw_block(h)}
        for part, shape in shapes.items():
            gaps = box(*shape.bounds).buffer(1).difference(shape)
            assert not A.thin(shape) and not A.thin(gaps), f'{part} at {h} mm is thinner than {A.THINNEST} mm'
            x = 0 if part == 'bird' else round(h * 10 / 9, 4)
            rows.append(f'<path id="{part}-{h}" transform="translate({x} {round(y, 3):g})" d="{path(shape)}"/>')
        y += h + 1
    A.ASSETS.joinpath('panel-logo.svg').write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1 -1 15.5 {0:.1f}" width="775" height="{1:.0f}">\n'
        '<title>tzdm logo for panels, drawn for each height in mm. Made by panels/redraw_logo.py</title>\n'
        '<rect x="-1" y="-1" width="15.5" height="{0:.1f}" fill="{2}"/>\n<g fill="{3}" fill-rule="evenodd">\n{4}\n</g>\n</svg>\n'.format(
            y + 1, (y + 1) * 50, A.BLACK, A.WHITE, '\n'.join(rows)))
    print(f'wrote panel-logo.svg with {len(A.LOGO_SIZES)} sizes')


if __name__ == '__main__':
    main()
