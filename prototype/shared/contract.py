"""Strict JSON decoding, control identities and group ownership for Prototype v1."""
import hashlib
import json
import math
import re
import types
from pathlib import Path
from typing import Literal, get_args, get_origin, is_typeddict

from .schema import Identity, Instrument

PREFIXES = (
    (140, 32502, "adf0856a9243117321a63341cb8ac5df45f3e5f261a41da42a2272a164d2b185"),
    (170, 38819, "3c0efae1ee552aff8ea634a2a980e4f740ad76315eee9cef9c5ead977c47618b"),
)
LOCK = "f0a258e54f919efeba12146c51d2c242fa5561ff28e19aec2a6ad16b637959f2"
ROLES = {"s": "unipolar fader", "b": "centre click", "k": "continuous",
         "i": "input", "o": "output", "t": "two-state toggle"}
GROUPS = tuple(f"{n:02}" for n in range(1, 53))
STUDIES = tuple(f"P{n:03}" for n in range(1, 261))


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
    require(key in STUDIES, f"{key}: study out of range")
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
    for last, size, expected in PREFIXES:
        require(hashlib.sha256(raw[:size]).hexdigest() == expected,
                f"v1 instrument lock changed through P{last}")
    require(len(raw) == 57385 and hashlib.sha256(raw).hexdigest() == LOCK,
            "v1 instrument lock changed")
    rows = [decode(line) for line in raw.decode().splitlines()]
    require(tuple(r["id"] for r in rows) == STUDIES, "study sequence")
    require(len({r["family"] for r in rows}) == 45, "family count")
    versions = {v["key"]: v for r in rows for v in expand(r)}
    require(len(versions) == 780, "version count")
    require(sum(len(v["controls"]) for v in versions.values()) == 8185, "control count")
    return {r["id"]: r["name"] for r in rows}, versions
