#!/usr/bin/env python3
"""Clear rod that carries the light of a 0402 LED on the board to the front of the panel, as STL files. Standard library only.

    python3 prints/lamp_rod.py            write the files
    python3 prints/lamp_rod.py --check    the files equal a fresh build, and the rod cannot fall through the panel or press on the LED
"""
import math
import sys

from rings import GAP, HERE, STEPS, pack, volume

PANEL_T, HOLE_D = 1.5, 3.4
HEIGHTS = (9.6, 9.8, 10.0)      # board to the rear of the panel; three to choose from, because the gap differs a little
FOOT_D, TIP_D = 4.4, 3.0        # behind the panel, in and in front of the panel
TIP_OUT, CHAMFER = 1.0, 0.4     # beyond the front of the panel
POCKET_D, POCKET_H = 2.8, 0.8   # room over the LED
LED_L, LED_W, LED_H = 1.0, 0.5, 0.2         # APG1005SEC/E-T
PRINT, HOLE_TOL, PLACE = 0.2, 0.1, 0.1      # trial: error of a printed diameter; hole; LED on its pads and hole over the LED


def profile(height: float) -> list[tuple[float, float]]:
    """Radius and height of the outline, from the ceiling of the pocket round the outside to the tip."""
    end = height + PANEL_T + TIP_OUT
    return [(0, POCKET_H), (POCKET_D / 2, POCKET_H), (POCKET_D / 2, 0), (FOOT_D / 2, 0), (FOOT_D / 2, height), (TIP_D / 2, height),
            (TIP_D / 2, end - CHAMFER), (TIP_D / 2 - CHAMFER, end), (0, end)]


def rod(height: float) -> bytes:
    at = lambda p, i: (p[0] * math.cos(2 * math.pi * i / STEPS), p[0] * math.sin(2 * math.pi * i / STEPS), p[1])
    line, faces = profile(height), []
    for p, q in zip(line, line[1:]):
        for i in range(STEPS):
            a, b, c, d = at(p, i), at(p, (i + 1) % STEPS), at(q, (i + 1) % STEPS), at(q, i)
            faces += ([(a, b, c)] if p[0] else []) + ([(a, c, d)] if q[0] else [])
    return pack(faces, 'tzdm lamp rod')


def main() -> None:
    check = '--check' in sys.argv
    slack = (HOLE_D + HOLE_TOL - (TIP_D - PRINT)) / 2       # farthest the rod stands off the middle of its hole
    assert (HOLE_D - HOLE_TOL) - (TIP_D + PRINT) >= 0, 'the tip does not go into the hole'
    assert (FOOT_D - PRINT) / 2 - slack >= (HOLE_D + HOLE_TOL) / 2, 'the foot can slip into the hole'
    assert (POCKET_D - PRINT) / 2 - slack - 2 * PLACE >= math.hypot(LED_L, LED_W) / 2, 'the foot can stand on the LED'
    assert POCKET_H - PRINT >= 2 * LED_H, 'the pocket is too low for the LED'
    assert GAP in HEIGHTS and max(HEIGHTS) <= GAP, 'the longest rod is the nominal gap'
    for h in HEIGHTS:
        stl, file = rod(h), HERE / f'lamp-rod-{h:.1f}mm.stl'
        r = TIP_D / 2
        want = math.pi * ((FOOT_D / 2) ** 2 * h - (POCKET_D / 2) ** 2 * POCKET_H + r ** 2 * (PANEL_T + TIP_OUT - CHAMFER)
                          + CHAMFER * (r ** 2 + r * (r - CHAMFER) + (r - CHAMFER) ** 2) / 3)
        assert abs(volume(stl) - want) < 0.01 * want, f'{file.name}: not a closed body'
        if check:
            assert file.read_bytes() == stl, f'{file.name} is old: python3 prints/lamp_rod.py'
        else:
            file.write_bytes(stl)
    print(f'PASS {len(HEIGHTS)} lamp rods')


if __name__ == '__main__':
    main()
