"""Group loading and fixed validator entry points. No plugin paths come from JSON."""
import csv
import copy
import re
import runpy
from pathlib import Path
from typing import Callable

from .circuits import check_circuit
from .contract import GROUPS, decode, require, unique
from .designs import check_design, coverage, index_entry
from .schema import Circuit, Design

Validator = Callable[[Path, list[Circuit], list[Design]], None]


def owned(root, path):
    require(re.fullmatch(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*", path),
            f"invalid relative path {path}")
    file = root
    for piece in path.split("/"):
        file = file / piece
        require(piece not in (".", "..") and not file.is_symlink(), f"unsafe path {path}")
    require(file.is_file() and file.stat().st_size, f"missing or empty {file}")
    return file


def records(root, group, expected):
    path = owned(root, group + "/records.json")
    rows = decode(path.read_text(encoding="utf-8"))
    require(type(rows) is list and all(type(r) is dict and type(r.get("key")) is str for r in rows),
            f"{group}: expected array of keyed records")
    require(unique((r["key"] for r in rows), group) == set(expected),
            f"{group}: expected exactly its 15 versions")
    return {r["key"]: r for r in rows}


def artifacts(root, row):
    if "population" in row:
        owned(root, row["analysis"])
        owned(root, row["diagram"]["drawing"])
        path = owned(root, row["population"]["csv"])
        with path.open(encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            unique(reader.fieldnames or [], "CSV columns")
            require({"instance", "line"} <= set(reader.fieldnames or []), "missing CSV columns")
            entries = list(reader)
        unique((e["instance"] for e in entries), "CSV instance")
        require(all(None not in e and None not in e.values() for e in entries), "ragged CSV")
        require({(e["instance"], e["line"]) for e in entries} ==
                {(i, line["id"]) for line in row["population"]["lines"] for i in line["instances"]},
                "CSV differs from proposed population")
    else:
        owned(root, row["width_history"])
        owned(root, row["comparison"])
        views = unique((layout[k] for layout in row["layouts"]
                        for k in ("visual_evidence", "cut", "plugged", "print")), "layout view")
        for path in views:
            owned(root, path)


def plugin(root, group, circuits, designs):
    tool = "circuit-tools" if group.startswith("C") else "panel-tools"
    entry = owned(root, tool + "/validate.py")
    try:
        validator: Validator = runpy.run_path(str(entry)).get("validate_group")
        require(callable(validator), f"{tool}: missing validate_group")
        result = validator(root / group, copy.deepcopy(circuits), copy.deepcopy(designs))
    except SystemExit as exc:
        raise ValueError(f"{group}: validator exited instead of returning") from exc
    require(result is None, f"{group}: validator must raise on failure and return None on success")


def load_group(root, catalog_data, group, *, fixtures=False):
    names, identities = catalog_data
    require(group[0:1] in ("C", "D") and group[1:] in GROUPS, f"unknown group {group}")
    circuit_group = "C" + group[1:]
    expected = {k: i for k, i in identities.items() if i["circuit_group"] == circuit_group}
    circuits = records(root, circuit_group, expected)
    for key, identity in expected.items():
        try:
            check_circuit(circuits[key], identity)
            require(circuits[key]["scope"] == ("fixture" if fixtures else "proposal"),
                    "wrong record scope")
            artifacts(root / circuit_group, circuits[key])
        except ValueError as exc:
            raise ValueError(f"{circuit_group}/{key}: {exc}") from exc
    ordered = [circuits[k] for k in expected]
    plugin(root, circuit_group, ordered, [])
    if group == circuit_group:
        return [], []
    designs = records(root, group, expected)
    index, rows = [], []
    for key, identity in expected.items():
        c, d = circuits[key], designs[key]
        try:
            check_design(d, c)
            artifacts(root / group, d)
        except ValueError as exc:
            raise ValueError(f"{group}/{key}: {exc}") from exc
        index.append(index_entry(names[key[:4]], identity, c, d))
        rows.append(coverage(c, d))
    plugin(root, group, ordered, [designs[k] for k in expected])
    return index, rows


def load_all(root, catalog_data, *, fixtures=False):
    index, rows = [], []
    for number in GROUPS:
        entries, summary = load_group(root, catalog_data, "D" + number, fixtures=fixtures)
        index.extend(entries)
        rows.extend(summary)
    require([e["key"] for e in index] == list(catalog_data[1]), "incomplete index")
    return index, rows
