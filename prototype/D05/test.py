"""Run after the shared validator. Rebuild the complete guide in isolation."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from prototype.D05 import build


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
    from prototype.D05.fronts import panel, adapter, widths
    warnings = {}
    for c in build.circuits():
        key = c["key"]
        hp, points, intent = panel(key, False)
        factor = (widths.WIDTHS[hp-1] - 10.4) / (widths.WIDTHS[hp] - 10.4)
        trial = [dict(p, x=round(5.2 + (p["x"] - 5.2)*factor, 4)) for p in points]
        report = adapter.diagnose(c, hp-1, trial, intent)
        if not report.failures():
            warnings[key] = report.warnings
    assert warnings == {
        **{f"P021-{v}": ["MATCH partly covered"] for v in ("Core", "A")},
        **{f"P025-{v}": ["COUNT partly covered", "GROUP partly covered"] for v in ("Core", "A", "B")},
    }, warnings
    actual = products(root)
    assert expected.keys() == actual.keys(), expected.keys() ^ actual.keys()
    for path, content in expected.items():
        assert content == actual[path], path
    assert len(expected) == 15 * (8 + 2) + 6 + 2
    print("PASS 15 circuit joins, all view bytes, six NEED scales, comparisons and ledger")
