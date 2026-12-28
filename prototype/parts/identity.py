"""Research groupings are deliberately weaker than permission to substitute."""
from collections import defaultdict
from pathlib import Path
import csv
import datetime

from prototype.shared.contract import decode, digest, require, unique
from prototype.shared.circuits import PART_FIELDS

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CHECKED = "2026-12-28"
IDENTITY_GAPS = {"order_code", "brand", "suffix", "supplier suffix", "programmed device identity",
                 "manufacturer evidence", "pinout", "model", "tube qualification",
                 "current supply route", *PART_FIELDS}

# Exact ordering strings only. No case folding, punctuation stripping or family matches.
# Each set describes labels to compare for research, never an alternate order.
LABELS = {
    "AD633ARZ": {"8-SOIC", "SOIC_N R-8"},
    "AS3340AD": {"SOIC-16", "SOIC-16, 150 mil"},
    "CD4017BM96": {"SOIC-16", "SOIC-16 (D)"},
    "DAC80502DRXT": {"WSON-10 (DRX)", "WSON-10 DRX"},
    "DS1001-01-08BT1NSF6X-JKB": {"DIP-8 socket, 7.62 mm between rows (THT)",
                                 "DIP-8 socket", "DIP-8 2.54 mm"},
    "MC79L05ACDR": {"SOIC-8", "SOIC-8 (D)"},
    "NOISE2": {"DIP-8", "DIP-8, programmed chip"},
    "OPA1652AIDR": {"SOIC-8 (D)", "D SOIC-8 reel"},
    "OPA4991IPWR": {"TSSOP-14 (PW)", "TSSOP-14 PW"},
    "SSI2164S-TU": {"16-lead SOP, 150 mil", "16-lead SOP 150 mil", "SOP-16 tube", "16-lead SOP"},
    "TMUX6112PWR": {"TSSOP-16 (PW)", "TSSOP-16 PW"},
    **{f"TC33X-2-{value}E": {"3 mm SMD trimmer", "SMD-3 3.8×3.6 mm"}
       for value in ("103", "203", "501")},
}


def token(line):
    return {field: line[field] for field in PART_FIELDS}


def route_id(line):
    return "R-" + digest(token(line))[:16]


def read(path):
    return decode(path.read_text(encoding="utf-8"))


def provider_checks():
    with (HERE / "access.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    unique((a["url"] for a in rows), "provider access")
    for a in rows:
        require(a["checked_utc"] == CHECKED and a["http"] in {"200", "403", "429"},
                "review provider receipt")
    return {a["url"]: a for a in rows}


def check_source(source, access):
    url = source["url"]
    date = source["date"]
    require(datetime.date.fromisoformat(date).isoformat() == date <= CHECKED, "source date")
    if not url.startswith("https://github.com/"):
        require(url in access, "no dated provider receipt for " + url)
        return url
    return None


def check_identities(routes):
    packages, makers, codes = defaultdict(set), defaultdict(set), defaultdict(set)
    for line in routes.values():
        p = line["mpn"]
        require(p and line["manufacturer"] and line["package"] and line["suffix"]
                and p.endswith(line["suffix"]), f"{p}: suffix or identity needs review")
        packages[p].add(line["package"])
        makers[p].add(line["manufacturer"])
        if line["order_code"]:
            supplier = line["supplier"]
            # LCSC numbers are also used by JLCPCB. A conflicting C number
            # across those listings is a collision, even with separate routes.
            namespace = "LCSC code" if supplier in ("JLCPCB", "LCSC") else supplier
            codes[namespace, line["order_code"]].add(p)
    for field, values in list(makers.items()) + list(codes.items()):
        require(len(values) == 1, f"identity collision {field}: {values}")
    for p, names in packages.items():
        if len(names) > 1 or p in LABELS:
            require(names == LABELS.get(p), f"{p}: review package labels {names}")


def references():
    usage = read(ROOT / "catalog/usage.json")
    inventory = read(ROOT / ".claude/skills/component-spec-audit/references/inventory.json")
    result = defaultdict(list)
    for origin, rows in (("usage", usage["parts"]), ("inventory", inventory["lines"])):
        for row in rows:
            link = {k: row[k] for k in ("manufacturer", "mpn", "lcsc", "function", "package")}
            link["origin"] = origin
            if origin == "usage":
                link["modules"] = {m: usage["modules"][m] for m in row["modules"]}
            else:
                link.update(owner=row["owner_skill"], line=row["line_id"],
                            identity=row["identity_state"], source=row["source_state"])
            result[row["mpn"]].append(link)
    return result


def compare(line, refs):
    """Even literal matches carry the owner's role. Do not count these as fitted."""
    entries = []
    for ref in refs.get(line["mpn"], []):
        require(ref["manufacturer"] == line["manufacturer"], "cross-catalog maker conflict")
        differences = []
        if ref["package"] != line["package"]:
            differences.append("package")
        if not ref["lcsc"] or ref["lcsc"] != line["order_code"] or line["supplier"] not in {"JLCPCB", "LCSC"}:
            differences.append("supplier code")
        entries.append(dict(ref, review=differences))
    return entries
