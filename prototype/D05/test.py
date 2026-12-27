"""Run after the shared validator. Rebuild the complete guide in isolation."""
from math import radians, tan
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from shapely.geometry import LineString, box
from shapely.ops import unary_union

from panels import panel_art as art
from prototype.D05 import build
from prototype.D05.fronts import adapter, panel, widths


def cable_gaps(circuit, hp, points, intent):
    """Ink to straight leads, and names hidden by a 3° rightward drape."""
    face, _ = adapter.build(circuit, hp, points, intent)
    leads = [p for p in face.parts if p.kind in art.JACKS]
    straight = unary_union([box(p.x-2, p.y, p.x+2, face.h) for p in leads])
    tilted = unary_union([
        LineString([(p.x, p.y), (p.x+(face.h-p.y)*tan(radians(3)), face.h)]).buffer(2, cap_style=2)
        for p in leads
    ])
    gaps, hidden = {}, set()
    for p, x, y, text, size in art.labels(face):
        ink = art.text(x, y, text, size)
        gaps[p.ref] = min(gaps.get(p.ref, face.h), round(ink.distance(straight), 6))
        if ink.intersection(tilted).area:
            hidden.add(p.ref)
    return gaps, hidden


def check_revisions(c, hp, points, intent, gaps):
    if c["key"] in ("P021-Core", "P021-A"):
        assert hp == 6 and gaps["oMATCH"] == .5428 and gaps["iCLEAR"] == .5728
        # Reproduce the straight-column pass, with the original y coordinates.
        ys = {"oSOLOA": 63, "oSOLOB": 63, "iA": 79, "iB": 79, "oLEAD": 95, "oLAG": 95}
        trial = []
        for p in points:
            k = p["control"]
            if k.startswith("s"):
                trial.append(p)
            else:
                y = ys[k] + (16 if c["key"].endswith("Core") else 0) if k in ys else 111
                trial.append(dict(p, x=5.06 if p["x"] < 15 else 18.65, y=y))
        dx = {"iA": 3.28, "iB": 3.02, "oMATCH": 6.84, "iCLEAR": 6.66, "oLEAD": 5.7, "oLAG": 4.95}
        study = dict(intent, offsets=[dict(a, dx=dx[a["control"]], dy=-5.95) for a in intent["offsets"]])
        assert not adapter.diagnose(c, 6, trial, study).warnings
        build.render(c, 6, trial, study)
        old, _ = cable_gaps(c, 6, trial, study)
        assert old["oMATCH"] == .0328 and old["iCLEAR"] == .058
    if c["key"] == "P024-B":
        assert hp == 7 and min(gaps.values()) == .3956
        trial = [dict(p, x=p["x"]+2.5) if p["control"][0] in "io" else p for p in points]
        build.render(c, 7, trial, intent)
        old, _ = cable_gaps(c, 7, trial, intent)
        assert old["oCLEAR"] == .068



def products(directory):
    return {p.relative_to(directory): p.read_bytes() for p in directory.rglob("*")
            if p.suffix in (".md", ".json", ".svg") and p.parent != directory
            or p.name in ("choices.md", "records.json")}


if __name__ == "__main__":
    assert __debug__
    root = build.ROOT
    with TemporaryDirectory() as directory:
        build.ROOT = Path(directory)
        try:
            build.build()
            expected = products(build.ROOT)
        finally:
            build.ROOT = root
    # Hold the outer offsets fixed instead of squeezing all x coordinates.
    # A mechanical pass still fails this study if a result name loses ink.
    warnings = {}
    for c in build.circuits():
        key = c["key"]
        hp, points, intent = panel(key, False)
        gaps, hidden = cable_gaps(c, hp, points, intent)
        play_gaps, play_hidden = cable_gaps(c, *panel(key, True))
        assert min(gaps.values()) > 0 and min(play_gaps.values()) > 0
        if hidden or play_hidden:
            print(key, "3° right drape, Compact / Play", sorted(hidden), sorted(play_hidden))
        check_revisions(c, hp, points, intent, gaps)
        factor = (widths.WIDTHS[hp-1] - 10.4) / (widths.WIDTHS[hp] - 10.4)
        trial = [dict(p, x=round(5.2 + (p["x"] - 5.2)*factor, 4)) for p in points]
        report = adapter.diagnose(c, hp-1, trial, intent)
        if not report.failures():
            warnings[key] = report.warnings
    assert warnings == {
        **{f"P025-{v}": ["COUNT partly covered", "GROUP partly covered"] for v in ("Core", "A", "B")},
    }, warnings
    actual = products(root)
    assert expected.keys() == actual.keys(), expected.keys() ^ actual.keys()
    for path, content in expected.items():
        assert content == actual[path], path
    assert len(expected) == 15 * (8 + 2) + 6 + 2
    print("PASS 15 circuit joins, all view bytes, six NEED scales, comparisons and ledger")
