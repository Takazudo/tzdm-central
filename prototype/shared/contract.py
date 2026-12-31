"""Strict JSON decoding, control identities and group ownership for Prototype v1."""
import hashlib
import json
import math
import re
import types
from pathlib import Path
from typing import Literal, get_args, get_origin, is_typeddict

from .schema import Identity, Instrument

LOCK = "3c0efae1ee552aff8ea634a2a980e4f740ad76315eee9cef9c5ead977c47618b"
ROLES = {"s": "unipolar fader", "b": "centre click", "k": "continuous",
         "i": "input", "o": "output", "t": "two-state toggle"}
GROUPS = tuple(f"{n:02}" for n in range(1, 35))


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def unique(values, where):
    items = list(values)
    result = set(items)
    require(len(result) == len(items), f"{where}: duplicate")
    return result


def decode(text):
    def object_pairs(pairs):
        unique((name for name, _ in pairs), "JSON property")
        return dict(pairs)

    return json.loads(text, object_pairs_hook=object_pairs)


def typed(obj, schema, path):
    """Only the closed subset of typing used in schema.py is supported."""
    origin, args = get_origin(schema), get_args(schema)
    if is_typeddict(schema):
        fields = schema.__annotations__
        require(type(obj) is dict, f"{path}: expected object")
        require(obj.keys() == fields.keys(), f"{path}: missing or extra {obj.keys() ^ fields.keys()}")
        for key, inner in fields.items():
            typed(obj[key], inner, f"{path}.{key}")
    elif origin is list:
        require(type(obj) is list, f"{path}: expected array")
        for i, item in enumerate(obj):
            typed(item, args[0], f"{path}[{i}]")
    elif origin is types.UnionType and args[1] is type(None):
        if obj is not None:
            typed(obj, args[0], path)
    elif origin is Literal:
        require(any(type(obj) is type(v) and obj == v for v in args), f"{path}: expected {args}")
    elif schema is float:
        require(type(obj) in (int, float) and math.isfinite(obj), f"{path}: expected finite number")
    elif schema is str:
        require(type(obj) is str and obj == obj.strip() and obj.casefold() not in
                {"", "todo", "tbd", "?", "n/a", "unknown", "pending", "placeholder"},
                f"{path}: expected meaningful text")
        obj.encode("utf-8")
    elif schema in (bool, int):
        require(type(obj) is schema, f"{path}: expected {schema.__name__}")
    else:
        raise TypeError(f"unsupported contract type {schema}")


def digest(record):
    canonical = json.dumps(record, ensure_ascii=False, sort_keys=True, allow_nan=False,
                           separators=(",", ":"))
    return hashlib.sha256(canonical.encode()).hexdigest()


def expand(study: Instrument) -> list[Identity]:
    key = study["id"]
    typed(study, Instrument, key)
    core = unique(study["Core"], key)
    group = GROUPS[(int(key[1:]) - 1) // 5]
    result = []
    for version in ("Core", "A", "B"):
        name = f"{key}-{version}"
        change = {"add": [], "remove": []} if version == "Core" else study[version]
        added = unique(change["add"], name)
        removed = unique(change["remove"], name)
        require(removed <= core and not added & core, f"{name}: invalid delta")
        require(version == "Core" or added or removed, f"{name}: empty delta")
        controls = [c for c in study["Core"] if c not in removed] + change["add"]
        unique((c[1:] for c in controls), f"{name} labels")
        require(all(c[0] in ROLES and re.fullmatch("[A-Z0-9-]+", c[1:]) for c in controls),
                f"{name}: control ID")
        result.append(dict(key=name, family=study["family"], controls=controls, delta=change,
                           circuit_group="C" + group, design_group="D" + group))
    return result


def catalog():
    raw = Path(__file__).with_name("instruments.jsonl").read_bytes()
    return parse_register(raw)


def parse_register(raw: bytes):
    require(hashlib.sha256(raw).hexdigest() == LOCK, "v1 instrument lock changed")
    rows = [decode(line) for line in raw.decode().splitlines()]
    require([r["id"] for r in rows] == [f"P{i:03}" for i in range(1, 171)], "study sequence")
    require(len({r["family"] for r in rows}) == 27, "family count")
    versions = {v["key"]: v for r in rows for v in expand(r)}
    require(len(versions) == 510, "version count")
    require(sum(len(v["controls"]) for v in versions.values()) == 5917, "control count")
    return {r["id"]: r["name"] for r in rows}, versions
