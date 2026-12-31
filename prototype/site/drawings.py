"""Encode filled polygon vertices in integer micrometres. Leave strokes and rulers alone."""
from functools import lru_cache
import re

from prototype.shared.contract import require

FILLED = re.compile(r'(<path (?:id="(?:metal|print)" fill="#[a-f0-9]+" fill-rule="evenodd"|fill="#bbb" opacity=".72")) d="(M[0-9. Mz]+z)"')
SCALED = re.compile(r' transform="scale\(\.001\)" d="(M[-0-9 Mlz]+z)"')


def mm(value):
    return f"{value / 1000:.3f}".rstrip("0").rstrip(".")


@lru_cache(32)
def relative(path):
    result = []
    for polygon in path[1:-1].split("zM"):
        points = [round(float(token) * 1000) for token in polygon.split()]
        x, y = points[:2]
        steps = []
        for a, b in zip(points[2::2], points[3::2], strict=True):
            steps.extend((str(a - x), str(b - y)))
            x, y = a, b
        result.append(f"M{points[0]} {points[1]}l" + " ".join(steps).replace(" -", "-") + "z")
    return "".join(result)


@lru_cache(32)
def absolute(path):
    result = []
    for polygon in path[1:-1].split("zM"):
        start, steps = polygon.split("l")
        x, y = map(int, start.split())
        vertices = [mm(x), mm(y)]
        values = map(int, re.findall(r"-?\d+", steps))
        for dx, dy in zip(values, values, strict=True):
            x += dx
            y += dy
            vertices.extend((mm(x), mm(y)))
        result.append("M" + " ".join(vertices) + "z")
    return "".join(result)


def restore(data):
    return SCALED.sub(lambda m: f' d="{absolute(m[1])}"', data.decode()).encode()


def drawing(key, original):
    if key < "P171":
        return original
    encoded = FILLED.sub(lambda m: f'{m[1]} transform="scale(.001)" d="{relative(m[2])}"',
                         original.decode()).encode()
    require(restore(encoded) == original, key + " polygon precision")
    return encoded
