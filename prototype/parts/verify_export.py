"""Rebuild the register from checked repository evidence and verify standalone exports."""
import sys
from pathlib import Path
from runpy import run_path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from prototype.parts.identity import HERE, read, route_id
from prototype.parts.register import build, compact
from prototype.shared.contract import digest, require


def checked_index(index):
    # Only the requested studies and layouts are user input. Recompute everything
    # else, including the original circuit digests, from validated C01–C28 data.
    choices = []
    if "selection" in index:
        choices = [c["key"] + ":" + c["layout"] for c in index["selection"]["choices"]]
        require(choices, "empty selection")
    expected = build(choices=choices)
    compare_index(index, expected)
    return expected


def compare_index(index, expected):
    require(index.keys() == expected.keys(), "index sections differ")
    for section, value in expected.items():
        # Canonical JSON also distinguishes true from 1 and a missing key from
        # an explicit zero in the counters returned by the repository builder.
        require(compact(index[section]) == compact(value), f"export {section} differs from repository")


def verify_pair(path, key, info, access, expanded_csv):
    row = read(path / (key + ".json"))
    require(row.pop("owner") == info["owner"] and row["key"] == key, key + " identity")
    require(row.pop("provider_access") == {s["url"]: access[s["url"]] for s in row["sources"]
                                           if s["url"] in access}, key + " access")
    require(row.pop("line_routes") == {a["id"]: route_id(a) for a in row["population"]["lines"]},
            key + " line routes")
    require(digest(row) == info["digest"], key + " standalone JSON differs from repository")
    csv_bytes = (path / (key + ".csv")).read_bytes()
    # Re-expand the JSON with the circuit contract. This checks all columns,
    # including specifications, channel allocations, resolved evidence and gaps.
    require(csv_bytes == expanded_csv(row).encode("utf-8"), key + " CSV differs from JSON")
    require(csv_bytes == (HERE.parent / info["owner"] / info["csv"]).read_bytes(),
            key + " source CSV differs")


def verify(path):
    expected = checked_index(read(path / "index.json"))
    expanded_csv = run_path(str(HERE.parent / "circuit-tools/validate.py"))["expanded_csv"]
    options = expected["options"]
    names = {"index.json"} | {k + ext for k in options for ext in (".csv", ".json")}
    require({p.name for p in path.iterdir()} == names, "unexpected or missing export files")
    for key, info in options.items():
        verify_pair(path, key, info, expected["access"], expanded_csv)
    print(f"PASS {len(options)} JSON/CSV pairs, {sum(o['proposed'] for o in options.values())}"
          f" instance mappings, {len(expected['gaps'])} gap records. Coverage only. Physical hold.")


if __name__ == "__main__":
    try:
        verify(Path(sys.argv[1]))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        sys.exit(f"FAIL {exc}")
