"""Read one version's fitted CSV and decide what the PCB generator can draw."""
import csv
import json
import re
from decimal import Decimal
from pathlib import Path

from prototype.shared.contract import require, unique

ROOT = Path(__file__).resolve().parents[1]
CHIPS = {"0402", "0603", "0805", "1206", "1210"}
SCALE = {"": 0, "p": -12, "n": -9, "u": -6, "µ": -6, "μ": -6, "m": -3, "k": 3, "M": 6}
# A rail or ground has one meaning on a whole tile. Every other end of a
# recipe part ("tip", "minus", ...) belongs to that one invocation.
GROUND = {"ground", "gnd", "return", "0 v"}
RAILS = {"+REF": "+REF", "−REF": "-REF", "-REF": "-REF", "+5 V": "5V", "+5V": "5V", "5V": "5V", "3V2": "3V2",
         "VCC": "VCC", "VEE": "VEE", "CREF": "CREF", "1V1": "1V1"}


def measure(spec):
    """Kind and value from a value_spec such as '4.7k 1%', '499000 Ω' or '100n 50V X7R'."""
    m = re.match(r"(\d+(?:\.\d+)?)\s*([pnuµμmkM]?)(F|Ω)?(?=\s|$)", spec)
    if not m:
        return None, None
    rest = spec[m.end():]
    if re.search(r"\d(?:\.\d+)?\s*m?A\b", rest) or re.search(r"\d\s*m?H\b", spec):
        return "inductor", None
    small = m[2] in ("p", "n", "u", "µ", "μ")
    if m[3] == "F" or (not m[3] and small and re.search(r"\d\s*V\b|C0G|NP0|X[57]R", rest)):
        kind = "capacitor"
    elif m[3] == "Ω" or (not small and "%" in rest):
        kind = "resistor"
    else:
        return None, None
    return kind, Decimal(m[1]).scaleb(SCALE[m[2]])


def short(kind, value):
    """Up to 16 plain characters, exact. 499000 -> 499k."""
    for unit in (("p", "n", "u") if kind == "capacitor" else ("", "k", "M")):
        n = value.scaleb(-SCALE[unit])
        if n < 1000 or unit in "uM" and unit:
            text = format(n.normalize(), "f")
            return text + unit
    raise ValueError("value range")


def ends(row):
    """Two net names for 'A to B · note'. Recipe-local names get the invocation as prefix."""
    text = row["terminals"].split(" · ")[0]
    m = re.fullmatch(r"(.+?) to (.+)", text)
    require(m, f"{row['instance']}: write terminals as 'A to B', found {text!r}")
    scope = row["instance"].rpartition(".")[0]
    found = []
    for end in m.groups():
        end = re.sub(r"\s*\(.*\)$", "", end.split(",")[0]).strip()
        if end.lower() in GROUND:
            found.append("GND")
        elif end in RAILS:
            found.append(RAILS[end])
        else:
            found.append(f"{scope}/{end}" if scope else end)
    require(found[0] != found[1], f"{row['instance']}: both ends on {found[0]}")
    return found


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    unique((r["instance"] for r in rows), path.name)
    for r in rows:
        kind, value = measure(r["value_spec"]) if r["kind"] == "passive" and r["package"] in CHIPS else (None, None)
        r["draw"] = kind if kind in ("resistor", "capacitor") else None
        r["value"] = value
    return {r["instance"]: r for r in rows}


def group(number, root=ROOT):
    """Matching C and D records, keyed by version. The CSV is the fitted authority."""
    load = lambda name: {r["key"]: r for r in json.loads((root / f"{name}{number}/records.json").read_text("utf-8"))}
    return load("C"), load("D")


def board_area(design):
    """Usable board of the narrower front, 0.1 mm inset each side, 109.8 mm between the rails."""
    return round(min(x["width_mm"] for x in design["layouts"]) - .2, 3), 109.8
