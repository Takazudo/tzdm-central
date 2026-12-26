#!/usr/bin/env python3
"""Checks the panel generator on sample panels of every width, and the numbers quoted in the style guide."""
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import holes  # noqa: E402
import panel_art as A  # noqa: E402

GUIDE = Path(__file__).resolve().parents[1] / 'doc/src/content/docs/architecture/panels.mdx'
WIDTHS = {2: 9.8, 3: 14.9, 4: 20.0, 5: 25.0, 6: 30.0, 8: 40.3, 10: 50.5, 12: 60.6, 14: 70.8}


def sample(hp: int, h: float, screw: str = '') -> A.Panel:
    """An input, an output and, where there is room, a knob on one signal path."""
    w = WIDTHS[hp]
    x, ys = (w / 2, (40.0, 60.0)) if h == A.H_3U else (w - 6.5, (14.5, 26.0))
    parts = [A.Part('J1', 'in', x, ys[0], 'IN'), A.Part('J2', 'out', x, ys[1], 'OUT', dy=5.6 if h == A.H_1U else None)]
    line = [['J1', 'J2']]
    if h == A.H_3U and hp > 3:
        parts.append(A.Part('RV1', 'knob', w / 2, 90.0, 'LEVEL', 6.8, bipolar=True))
        line.append(['J2', 'RV1'])
    if h == A.H_3U and hp >= 10:
        parts.append(A.Part('W1', 'window', w / 2, 22.0, window=(33.4, 18.2, 1.5)))
    return A.Panel('mix5', w, h, parts, line, screw=screw)


def between(p: A.Panel):
    """The strip between the lower screw hole and a module name beside it. A line above may dip 0.6 mm past the hole's upper edge."""
    x, y, length, height = A.screws(p)[1]
    return (x + length / 2 + 0.1, y - 1.0, A.title(p)[0][-1].bounds[0], p.h) if p.w >= 18 else None


def main() -> None:
    panels = [sample(hp, A.H_3U) for hp in WIDTHS] + [sample(hp, A.H_1U) for hp in WIDTHS if hp >= 5]
    panels += [sample(hp, A.H_3U, 'fit') for hp in (6, 12)]
    for p in panels:
        name = f'{p.w} x {p.h}'
        assert not (faults := A.check(p)), (name, faults)
        art = A.draw(p)
        x0, y0, x1, y1 = art.bounds
        assert art.is_valid and min(x0, y0, p.w - x1, p.h - y1) >= A.MARGIN - 1e-3, name
        assert A.svg(p) == A.svg(p) and A.svg(p).startswith('<svg'), name
        # The short slot is the owner's. A full 3.0 mm screw would need up to 0.13 mm more on a threaded strip
        assert A.strip_play(p) >= (-0.066 if A.screw_kind(p.w) == 'slot' else 0), f'{name}: a screw hole misses the screws of a threaded strip'
        foot = between(p)
        assert not foot or not art.intersects(A.box(*foot)), f'{name}: print between the lower screw hole and the name'
        assert sorted(A.nut_colours(p)) == ['J1', 'J2'], name
        metal = A.meshes(p, 0.0)[0]
        metal.merge_vertices(merge_tex=True, merge_norm=True)      # edges are stored twice to look sharp
        assert metal.is_watertight and metal.is_winding_consistent, name
        want = A.cut(p).area * A.THICKNESS
        assert abs(metal.volume * 1e9 - want) < 0.01 * want, (name, metal.volume * 1e9, want)
    for h in A.LOGO_SIZES:
        mark = A.logo('all', 0, 0, h)
        assert not A.thin(mark) and not A.thin(A.box(*mark.bounds).buffer(1).difference(mark)), f'a line or gap of the {h} mm logo is thinner than {A.THINNEST} mm'
        assert abs(mark.bounds[2] - A.logo_width('all', h)) < 0.01 and -0.03 < mark.bounds[1] and mark.bounds[3] < h + 0.001, f'the {h} mm logo is not in its box'
    assert A.thin(A.box(0, 0, 3, 0.14)) and not A.thin(A.box(0, 0, 3, 0.15)), 'a line below the printable width is not found'
    try:
        A.logo('all', 0, 0, 3.5)
    except ValueError:
        pass
    else:
        raise AssertionError('a logo smaller than its smallest drawing is accepted')
    lined = sample(12, A.H_3U)
    lined.foot_line = True
    (x0, y0, x1, y1), art = between(lined), A.draw(lined)
    assert art.intersects(A.box(x0, y0, x1, y1)), 'the line at the foot does not come back'
    assert not art.intersects(A.box(x0, y0, x0 + 1.8, y1)) and not art.intersects(A.box(x1 - 1.0, y0, x1, y1)), 'the line at the foot touches the hole or the name'
    # Jacks with the name below them, as low as on tzdm-minmax: only the one-line name leaves room for the last one
    under = A.Panel('minmax', WIDTHS[2], A.H_3U, [A.Part(f'J{i}', 'out', 4.9, 15.4 + 13.68 * i, 'MIN', dy=5.5, size=2.0) for i in range(8)], one_line_name=True)
    assert not (faults := A.check(under)), ('one-line name', faults)
    (foot, *more) = A.title(under)[1][1:]
    assert not more and foot.bounds[3] - foot.bounds[1] < 2.0 and foot.bounds[2] - foot.bounds[0] > 8.0, 'the name is not one line across the panel'
    strip = A.box(0, foot.bounds[3] + 0.1, under.w, under.h)
    assert not A.draw(under).intersects(strip), 'print between the one-line name and the lower edge'
    under.one_line_name = False
    assert any('title' in f for f in A.check(under)), 'a name under the last jack that meets the two-line name is not found'
    for wrong in (dict(w=WIDTHS[3]), dict(h=A.H_1U)):
        other = A.Panel('minmax', WIDTHS[2], A.H_3U, [], one_line_name=True)
        vars(other).update(wrong)
        try:
            A.title(other)
        except ValueError:
            continue
        raise AssertionError(f'the one-line name is accepted on another panel: {wrong}')
    dial = sample(8, A.H_3U)
    dial.parts[2].kind = 'trimmer'
    dial.parts.append(A.Part('SW1', 'octave', 14.0, 22.0, 'OCT', 9.4, dy=11.2))
    assert not (faults := A.check(dial)), ('octave switch and small pot', faults)
    numbers = {t: (round(x - 14.0, 1), round(y - 22.0, 1)) for p, x, y, t, _ in A.labels(dial) if p.ref == 'SW1'}
    assert numbers['\u22122'] == (0.0, -10.0) and numbers['+1'] == (10.0, 0.0), 'the octave dial does not start at the top'
    lever = sample(8, A.H_3U)
    lever.parts.append(A.Part('SW1', 'toggle', 20.15, 75.0, bore=5.8, sideways=('1', '2', '3')))
    assert not (faults := A.check(lever)), ('a lever that moves left and right', faults)
    places = {t: (x, y) for p, x, y, t, _ in A.labels(lever) if p.ref == 'SW1'}
    assert sorted(places) == ['1', '2', '3'] and places['1'][0] < places['2'][0] == 20.15 < places['3'][0], 'the positions of the lever are not left, centre, right'
    assert max(y for _, y in places.values()) < 75.0, 'the positions of the lever are not above it'
    lever['SW1'].sideways = ('1000', '2', '3')
    assert A.check(lever), 'a long position name over the nut is not found'
    round_1hp = A.screws(A.Panel('', 5.0, A.H_3U, [], screw='fit'))
    assert round_1hp == [(2.5, 3.0, 3.2, 3.2), (2.5, 125.5, 3.2, 3.2)], 'the round hole is not that of the 1HP blank'
    low = sample(6, A.H_3U)
    low.parts[0].x, low.parts[0].y = 18.0, 9.0
    assert any('screw head at J1' in f for f in A.check(low)), 'a jack in the way of a wide slot is not found'
    low.screw = 'fit'
    assert not any('screw head' in f for f in A.check(low)), 'the round hole does not make room for the jack'
    close = sample(4, A.H_3U)
    close.parts[1].y = close.parts[0].y + 10.0
    assert A.check(close), 'a name over a nut is not found'
    for fault, move in {'under J1': dict(y=30.0), 'at the edge': dict(x=17.0), 'mm to W1': dict(window=(33.4, 24.0, 1.5))}.items():
        shifted = sample(12, A.H_3U)
        vars(shifted['W1']).update(move)
        assert any(fault in found for found in A.check(shifted)), f'a window is not rejected: {fault}'

    guide = GUIDE.read_text()
    for quote in (f'{A.THICKNESS:.1f} mm', '{} × {} | {}'.format(*A.SCREW_HOLES['wide']), '{} × {} | {}'.format(*A.SCREW_HOLES['slot']), f'Ø{A.SCREW_HOLES["fit"][0]}', f'from {A.WIDE_FROM}HP', f'{A.MARGIN} mm', f'{A.FIRST} mm', f'{A.PITCH} mm',
                  f'{A.LINE_TOP} mm', f'{A.LINE_FOOT} mm', A.BLACK, A.WHITE,
                  f'at least {A.THINNEST} mm', '{}, {}, {}, {} and {} mm'.format(*A.LOGO_SIZES)):
        assert re.search(re.escape(quote), guide), f'the style guide does not say {quote}'
    for file, make in holes.DRAWINGS.items():
        assert (holes.IMG / file).read_text() == make(), f'{file} is old: python3 panels/holes.py'
    print(f'PASS panel generator: {len(panels)} sample panels, six faulty panels rejected, style guide agrees')


if __name__ == '__main__':
    main()
