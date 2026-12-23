#!/usr/bin/env python3
"""Checks the panel generator on sample panels of every width, and the numbers quoted in the style guide."""
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import panel_art as A  # noqa: E402

GUIDE = Path(__file__).resolve().parents[1] / 'doc/src/content/docs/architecture/panels.mdx'
WIDTHS = {2: 9.8, 3: 14.9, 4: 20.0, 5: 25.0, 6: 30.0, 8: 40.3, 10: 50.5, 12: 60.6, 14: 70.8}


def sample(hp: int, h: float) -> A.Panel:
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
    return A.Panel('mix5', w, h, parts, line)


def main() -> None:
    panels = [sample(hp, A.H_3U) for hp in WIDTHS] + [sample(hp, A.H_1U) for hp in WIDTHS if hp >= 5]
    for p in panels:
        name = f'{p.w} x {p.h}'
        assert not (faults := A.check(p)), (name, faults)
        art = A.draw(p)
        x0, y0, x1, y1 = art.bounds
        assert art.is_valid and min(x0, y0, p.w - x1, p.h - y1) >= A.MARGIN - 1e-3, name
        assert A.svg(p) == A.svg(p) and A.svg(p).startswith('<svg'), name
        assert A.grid_reach(p.w) >= 0, f'{name}: a slot misses the screws of a threaded strip'
        assert sorted(A.nut_colours(p)) == ['J1', 'J2'], name
        metal = A.meshes(p, 0.0)[0]
        metal.merge_vertices(merge_tex=True, merge_norm=True)      # edges are stored twice to look sharp
        assert metal.is_watertight and metal.is_winding_consistent, name
        want = A.cut(p).area * A.THICKNESS
        assert abs(metal.volume * 1e9 - want) < 0.01 * want, (name, metal.volume * 1e9, want)
    close = sample(4, A.H_3U)
    close.parts[1].y = close.parts[0].y + 10.0
    assert A.check(close), 'a name over a nut is not found'
    for fault, move in {'under J1': dict(y=30.0), 'at the edge': dict(x=17.0), 'mm to W1': dict(window=(33.4, 24.0, 1.5))}.items():
        shifted = sample(12, A.H_3U)
        vars(shifted['W1']).update(move)
        assert any(fault in found for found in A.check(shifted)), f'a window is not rejected: {fault}'

    guide = GUIDE.read_text()
    for quote in (f'{A.THICKNESS:.1f} mm', f'{A.SLOT_L} × {A.SLOT_W} mm', f'{A.SLOT_X} mm', f'{A.MARGIN} mm', f'{A.FIRST} mm', f'{A.PITCH} mm',
                  f'{A.LINE_TOP} mm', f'{A.LINE_FOOT} mm', A.BLACK, A.WHITE):
        assert re.search(re.escape(quote), guide), f'the style guide does not say {quote}'
    print(f'PASS panel generator: {len(panels)} sample panels, four faulty panels rejected, style guide agrees')


if __name__ == '__main__':
    main()
