"""Check C26 citations with the integration compiler, independently of panel availability."""

import argparse
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PIN = "dd86868c7ba8e03e56fef7b8ef21479731575e82"
REVISION = "6de85b23d89a0cd65f2b4bb22f2dbd027e952572"
SPEC = f"https://github.com/Takazudo/tzdm-ar/blob/{REVISION}/hardware/shared/gen/spec.py"
OWNERS = {"C2673384": "TMUX6112PWR", "C132995": "SN74HC132PWR", "C6761": "SN74HC74PWR"}
TOGGLE = "src-toggle-2ms1t1b1m2qes-5-official"


def check_owners(rows):
    usage = json.loads((ROOT / "catalog/usage.json").read_text())
    assert usage["modules"]["tzdm-ar"] == PIN
    parts = {p["lcsc"]: p for p in usage["parts"] if "tzdm-ar" in p["modules"]}
    counts = Counter()
    for row in rows:
        refs = {s["id"]: s for s in row["sources"]}
        seen = set()
        for line in row["population"]["lines"]:
            code = line["order_code"]
            if code not in OWNERS:
                continue
            mpn = OWNERS[code]
            assert line["mpn"] == mpn
            assert all(line[k] == parts[code][k] for k in ("manufacturer", "mpn", "package"))
            sid = "owner-" + code
            assert sid in line["evidence"]
            ref = refs[sid]
            assert ref["authority"] == "project" and ref["verdict"] == "NEEDS BENCH"
            assert ref["url"] == SPEC and ref["revision"] == REVISION
            assert ref["date"] == "2026-12-23"
            assert ref["locator"] == f"LINES · {mpn} · {code} · src-{mpn.lower()}-project"
            seen.add(code)
        assert seen == (set(OWNERS) if row["key"].startswith("P126-") else {"C2673384"})
        counts.update(seen)
    assert counts == {"C2673384": 15, "C132995": 3, "C6761": 3}


def check_projection(root):
    sys.path.insert(0, str(root))
    from prototype.site.compiler import SOURCE, public_sources

    assert SOURCE == root / "prototype"
    rows = json.loads((HERE / "records.json").read_text())
    check_owners(rows)
    selection = json.loads((root / "circuit/publication/selection.json").read_text())
    hidden = set(selection["sourceIds"]) - set(selection["linkableSourceIds"])
    assert TOGGLE in hidden
    counts = Counter()
    for row in rows:
        sources = row["sources"]
        projected = list(public_sources(deepcopy(sources)))
        for ref, public in zip(sources, projected, strict=True):
            if "/.claude/" in ref["url"]:
                assert ref["verdict"] == "UNSOURCED"
                kind = "unavailable"
            elif ref["id"] in hidden:
                assert ref["id"] == TOGGLE
                kind = "metadata"
            else:
                kind = "public"
            assert public == dict(ref, url=ref["url"] if kind == "public" else None)
            counts[kind] += 1
    assert counts == {"public": 2142, "unavailable": 45, "metadata": 9}

    # Recreate the former path class without persisting any restricted target.
    sample = next(r for r in rows if r["key"] == "P126-Core")
    refs = {s["id"]: s for s in sample["sources"]}
    for code in OWNERS:
        ref = refs["owner-" + code]
        try:
            list(public_sources([dict(ref, url="https://example.invalid/.claude/source")]))
        except ValueError as exc:
            assert str(exc) == "review non-public evidence link"
        else:
            raise AssertionError("non-public project link accepted for " + code)
    # Even a linkable URL must be hidden when the source ID is metadata-only.
    masked = dict(refs[TOGGLE], url=SPEC)
    assert list(public_sources([masked])) == [dict(masked, url=None)]
    print("PASS 21 pinned citations, 3 rejected private links, metadata guard", dict(counts))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run assertions enabled")
    parser = argparse.ArgumentParser()
    parser.add_argument("--compiler-root", type=Path, default=ROOT)
    check_projection(parser.parse_args().compiler_root.resolve())
