"""Research groupings are deliberately weaker than permission to substitute."""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import csv
import datetime
import hashlib
import io

from prototype.shared.contract import decode, digest, require, unique
from prototype.shared.circuits import PART_FIELDS
from prototype.shared.groups import owned

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
# The original sweep covers every external BOM citation. Owner follow-ups
# concern specific applications and do not redate that sweep or its claims.
CHECKED = "2026-12-28"
OWNER_RECEIPT = "2026-12-29"
# C29–C34 cite pages that the original sweep never opened and read two of its
# pages again. Their receipts stay in a file of their own.
QUANTIZER_RECEIPT = "2026-12-31"
LATEST_RECEIPT = QUANTIZER_RECEIPT
RECEIPTS = {
    "parts/access.csv": "4faf078b66aee6e454359b15c353b36f8d70fb1338362366a54cdb508b8ac4a8",
    "parts/quantizer-access.csv": "45517ddee9c634095a66287dc7eb2d6a7fef8a245d3019fccea49fc4ad61108a",
    "C27/access.csv": "43e721159d0b1a48dc3c68ffe579d0cf9707d2eed9ad4b43a53826a09803d1e1",
    "C28/receipts.json": "a100cd0c3e626f6a5ef2f1c9345cc80c5cfd66895336c1d70e833503097db5ad",
}
CLAIMS = (
    (range(1, 27), "3c4686c01141d74c65f75eb6c10fa0718bf300f257460d39d437b31dff145bd8"),
    (range(29, 35), "ade5dede328edd2674ff17750e67e2cc9768afaa63561647aa838b30d1e08f15"),
)
IDENTITY_GAPS = {"order_code", "brand", "suffix", "supplier suffix", "programmed device identity",
                 "manufacturer evidence", "pinout", "model", "tube qualification",
                 "current supply route", "supplier refresh", "current supplier evidence", *PART_FIELDS}

# Exact ordering strings only. No case folding, punctuation stripping or family matches.
# Each set describes labels to compare for research, never an alternate order.
LABELS = {
    "ACASA1003U1003P1AT": {"ACAS 0612 AT", "ACAS 0612"},
    "AD633ARZ": {"8-SOIC", "SOIC_N R-8"},
    "ADS8866IDGSR": {"VSSOP-10 (DGS)", "VSSOP-10 DGS"},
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


def receipt_rows(path):
    # Lock the reviewed inputs, including denied responses and fields that
    # differ between the owners. No network calls or synthetic CSV defaults.
    raw = owned(HERE.parent, path).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == RECEIPTS[path], "review receipt changes in " + path)
    text = raw.decode("utf-8")
    return decode(text) if path.endswith(".json") else list(csv.DictReader(io.StringIO(text)))


def receipt_map(rows, expected):
    unique((a["url"] for a in rows), "provider access")
    for a in rows:
        date = a["checked_utc"] if "checked_utc" in a else a["accessed"]
        require(datetime.date.fromisoformat(date).isoformat() == date == expected <= LATEST_RECEIPT
                and str(a["http"]) in {"200", "403", "429"}, "review provider receipt")
    return {a["url"]: a for a in rows}


def provider_checks():
    first = receipt_map(receipt_rows("parts/access.csv"), CHECKED)
    second = receipt_map(receipt_rows("parts/quantizer-access.csv"), QUANTIZER_RECEIPT)
    for url in first.keys() & second.keys():
        require(first[url]["http"] == second[url]["http"], "conflicting provider receipts for " + url)
    return first | second


def owner_receipts():
    # Independent observations may share URL and day. Never silently
    # overwrite one owner with the other or resolve conflicting statuses.
    reports = {"C27": receipt_map(receipt_rows("C27/access.csv"), OWNER_RECEIPT),
               "C28": receipt_map(receipt_rows("C28/receipts.json"), OWNER_RECEIPT)}
    for url in reports["C27"].keys() & reports["C28"].keys():
        require(reports["C27"][url]["http"] == str(reports["C28"][url]["http"]),
                "conflicting owner receipts for " + url)
    return reports


@lru_cache(maxsize=1)
def reviewed_claims():
    """Exact C01–C26 and C29–C34 source records, including URL, authority, verdict and locator.

    C27 and C28 reuse a subset. Lock each set independently of generated tables
    so editing a circuit or refreshing the register cannot admit a new claim.
    """
    claims = set()
    for numbers, lock in CLAIMS:
        found = set()
        for number in numbers:
            rows = read(owned(HERE.parent, f"C{number:02d}/records.json"))
            found.update(digest(s) for row in rows for s in row["sources"])
        require(digest(sorted(found - claims)) == lock,
                f"review changed source claims in C{numbers[0]:02d}–C{numbers[-1]:02d}")
        claims |= found
    return frozenset(claims)


def check_source(source, access):
    url = source["url"]
    date = source["date"]
    require(datetime.date.fromisoformat(date).isoformat() == date <= LATEST_RECEIPT, "source date")
    if url.startswith("https://github.com/"):
        require(source.get("authority") == "project"
                and source.get("verdict") in {"NEEDS BENCH", "UNSOURCED"}
                and digest(source) in reviewed_claims(), "unreviewed project reference " + url)
        return None
    require(url in access and access[url]["url"] == url, "no dated provider receipt for " + url)
    require(date <= access[url]["checked_utc"] <= LATEST_RECEIPT, "stale provider receipt for " + url)
    require(digest(source) in reviewed_claims(), "unreviewed provider claim " + url)
    return url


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
