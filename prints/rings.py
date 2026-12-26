#!/usr/bin/env python3
"""Rings for the gap between a switch body and the rear of the panel, as STL files for a 3D printer. Standard library only.

    python3 prints/rings.py            write the files
    python3 prints/rings.py --check    the files equal a fresh build, and every ring fits its switch
"""
import math
from pathlib import Path
import struct
import sys

HERE = Path(__file__).resolve().parent
STEPS = 96
GAP = 10.0              # board to panel, set by the jack
# body depth, bushing diameter, inside, outside, heights in mm. Dailywell 2MS and Alps SRBV160803 drawings
RINGS = {
    'toggle': (8.64, 4.83, 5.3, 8.0, (1.0, 1.2, 1.4, 1.6)),
    'octave': (7.5, 9.0, 9.4, 13.6, (2.3, 2.5, 2.7)),
}
KEY_INNER = 7.2         # locating key of the octave switch: distance of its near side from the axis


def ring(inside: float, outside: float, height: float) -> bytes:
    """A closed ring that stands on z = 0, as binary STL. The flats of the bore lie outside the inside diameter."""
    r, R = inside / 2 / math.cos(math.pi / STEPS), outside / 2
    at = lambda radius, i, z: (radius * math.cos(2 * math.pi * i / STEPS), radius * math.sin(2 * math.pi * i / STEPS), z)
    faces = []
    for i in range(STEPS):
        j = (i + 1) % STEPS
        for a, b, c, d in ((at(R, i, 0), at(R, j, 0), at(R, j, height), at(R, i, height)),
                           (at(r, j, 0), at(r, i, 0), at(r, i, height), at(r, j, height)),
                           (at(r, i, height), at(R, i, height), at(R, j, height), at(r, j, height)),
                           (at(R, i, 0), at(r, i, 0), at(r, j, 0), at(R, j, 0))):
            faces += [(a, b, c), (a, c, d)]
    return pack(faces, 'tzdm ring')


def pack(faces: list, title: str) -> bytes:
    """Triangles, corners counter-clockwise from outside, as binary STL."""
    out = [title.encode().ljust(80), struct.pack('<I', len(faces))]
    for a, b, c in faces:
        u, v = ([q - p for p, q in zip(a, k)] for k in (b, c))
        n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        size = math.sqrt(sum(k * k for k in n))
        out.append(struct.pack('<12fH', *(k / size for k in n), *a, *b, *c, 0))
    return b''.join(out)


def volume(stl: bytes) -> float:
    total = 0.0
    for k in range(struct.unpack_from('<I', stl, 80)[0]):
        a, b, c = (struct.unpack_from('<3f', stl, 84 + 50 * k + 12 * n) for n in (1, 2, 3))
        total += (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])) / 6
    return total


def main() -> None:
    check, count = '--check' in sys.argv, 0
    for name, (depth, bushing, inside, outside, heights) in RINGS.items():
        assert inside >= bushing + 0.3, f'{name}: the ring does not go over the thread'
        assert min(abs(GAP - depth - h) for h in heights) <= 0.05, f'{name}: no ring fills the nominal gap'
        assert name != 'octave' or outside / 2 <= KEY_INNER - 0.3, 'the ring meets the locating key'
        for h in heights:
            stl, file = ring(inside, outside, h), HERE / f'{name}-ring-{h:.1f}mm.stl'
            want = math.pi / 4 * (outside ** 2 - inside ** 2) * h
            assert abs(volume(stl) - want) < 0.01 * want, f'{file.name}: not a closed ring'
            if check:
                assert file.read_bytes() == stl, f'{file.name} is old: python3 prints/rings.py'
            else:
                file.write_bytes(stl)
            count += 1
    print(f'PASS {count} rings')


if __name__ == '__main__':
    main()
