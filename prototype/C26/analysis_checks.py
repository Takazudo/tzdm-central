"""Finite hand calculations for proposed playing examples. No device IO."""

import math
from itertools import product


def pendulum():
    # Enumerate the jam code and stored direction independently of modular travel.
    for pos, direction, mask, kick in product(range(1, 8), (-1, 1), range(128), (False, True)):
        binary = pos + direction
        landing = binary if binary & 7 else (1 if direction == 1 else 7)
        assert landing == 1 + (pos - 1 + direction) % 7
        caught = bool(mask & (1 << (landing - 1)))
        parity = (direction < 0) ^ caught ^ kick
        assert (-1 if parity else 1) == direction * (-1 if caught else 1) * (-1 if kick else 1)
    pos, direction = 3, 1
    visits = []
    for _ in range(8):
        pos = 1 + (pos - 1 + direction) % 7
        visits.append((pos, direction, pos in (2, 6)))
        if visits[-1][2]:
            direction = -direction
    assert [x[0] for x in visits] == [4, 5, 6, 5, 4, 3, 2, 3]
    assert [(p, d) for p, d, hit in visits if hit] == [(6, 1), (2, -1)]
    assert 10 * 0.94 * 0.4 > 2 + 0.34
    assert 7 * 5.25 / 21.78 < 1.7
    assert 4.61 * (22.22 + 1.01 + 0.5) * 0.1 < 12
    assert 220 * 0.94 * 0.4 > 40 + 12
    assert 2000 * 0.94 * 0.4 > 100 * math.log(1000)


def bookmark():
    for pos, mask in product(range(1, 7), range(64)):
        saved = pos % 6 + 1
        anchor = next((k for k in range(1, 7) if mask & 1 << (k - 1)), 1)
        assert anchor == ((mask & -mask).bit_length() or 1)
        assert saved == (pos + 1 if pos < 6 else 1)
    for auto in (False, True):
        pos, saved = 2, None
        events = []
        for call, back in [(True, False), (True, False), (auto, not auto), (False, True)]:
            advance = pos % 6 + 1
            if saved is not None and (back or (auto and pos == 6)):
                pos, saved, jump = saved, None, True
            elif saved is None and call:
                pos, saved, jump = 5, advance, True
            else:
                pos, jump = advance, False
            events.append((pos, jump, saved or pos))
        assert events == [(5, True, 3), (6, False, 3), (3, True, 3), (4, False, 4)]
    assert 4 - 4e6 / 1001210 < 0.025


def treadle():
    for travel, brakes, expected in [
        ([0.5] * 4 + [0] * 8 + [-1] * 2, set(), ([2, 3, 2, 1], 1)),
        ([0.5] * 12, set(range(3, 11)), ([2, 3], 0)),
    ]:
        residual = last = turns = 0
        pos = 1
        visits = []
        for tick, x in enumerate(travel):
            if tick in brakes:
                assert residual == 0.5
                continue
            residual += x
            step = math.trunc(residual)
            residual -= step
            assert abs(residual) < 1
            if step:
                pos = 1 + (pos - 1 + step) % 5
                turns += int(last == -step)
                last = step
                visits.append(pos)
        assert (visits, turns) == expected
    assert 5 / 1.0047 > 4.94
    assert 10.25**2 / (4700 * 0.99) < 0.8 * 0.0625
    for x in (2.55, 0, -2.55, -5):
        level = max(0, (abs(x) - 0.1) / 4.9)
        assert round(1024 * 5 * level / 6.4) in (0, 400, 800)


def remainder():
    for ds in product(range(1, 6), repeat=5):
        first = math.lcm(*ds)
        assert 60 % first == 0
        assert next(l for l in range(1, 61) if all(l % d == 0 for d in ds)) == first
    assert math.lcm(1, 2, 3, 4, 5) == 60

    def mask(lap, ds):
        return [i for i, d in enumerate(ds, 1) if lap % d == 0]

    assert [i for lap in (1, 2, 3) for i in (mask(lap, [3] * 5) or [None])] == [None, None, 1, 2, 3, 4, 5]
    assert mask(2, range(1, 6)) == [1, 2] and mask(3, range(1, 6)) == [1, 3]
    assert [len(mask(lap, range(1, 6) if lap == 4 else [3] * 5)) for lap in (4, 5, 6)] == [3, 0, 5]
    assert round(1024 * 3 / 6.4) == 480


def cut_map():
    def split(mask):
        ends = [i for i in range(1, 8) if mask & (1 << (i - 1))] + [8]
        return [list(range(a + 1, b + 1)) for a, b in zip([0] + ends, ends)]

    for mask in range(128):
        parts = split(mask)
        assert sum(parts, []) == list(range(1, 9))
        for j, p in enumerate(parts):
            assert len(p) >= 1 and p[::-1][-1] == p[0]
            assert parts[(j + 1) % len(parts)][0] == p[-1] % 8 + 1
            assert 5 / len(parts) - 0.08 >= 0.545
    old, new = split(20), split(28)
    assert old[1] + new[1] * 2 == [4, 5, 4, 4]
    assert old[1] + old[2] + old[0][:1] == [4, 5, 6, 7, 8, 1]
    assert old[1] + old[1][::-1] == [4, 5, 5, 4]


def electrical():
    assert math.exp(-80 / (7.5 * 1.05)) < 4e-5
    assert 24**2 / 1485 < 0.8 * 0.5
    assert 5 * 1220 / 991220 < 0.00616
    for v, a, b, c in product((4.75, 5.25), (0.99, 1.01), (0.99, 1.01), (0.99, 1.01)):
        pad = v * 30 * a / (30 * a + 20 * b + 4.7 * c)
        assert 2.58 < pad < 2.91
    assert 4 * 3.2 / math.pi / (1 + (2 * math.pi * 46875 * 0.0001) ** 2) < 0.0048


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run assertions enabled")
    for case in (pendulum, bookmark, treadle, remainder, cut_map, electrical):
        case()
        print("PASS", case.__name__)
