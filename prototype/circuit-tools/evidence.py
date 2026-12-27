"""Resolve proposed parts offline. No placements or availability inference."""
from pathlib import Path
from copy import deepcopy
from functools import lru_cache
from prototype.shared.contract import decode, require, typed, unique
from prototype.shared.schema import Line, Source
from prototype.shared.circuits import check_sources

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PRIMARY = "PASS - primary-source confirmed"
ORDER = "CONFIRMED - distributor identity only"


def read(path):
    return decode(path.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def register():
    data = read(HERE / "candidates.json")
    usage = read(ROOT / "catalog/usage.json")
    hub = read(ROOT / "catalog/hub.json")
    pins = {m["id"]: m["commit"] for m in hub["modules"]}
    require(pins == usage["modules"], "usage revision mismatch")
    for name, sha in data["pins"].items():
        require(pins["tzdm-" + name] == sha, name + ": review changed pin")
    owners = ROOT / ".claude/skills"
    inventory = read(owners / "component-spec-audit/references/inventory.json")["lines"]
    for code, item in data["parts"].items():
        name = "tzdm-" + item["module"]
        matches = [p for p in usage["parts"] if p["lcsc"] == code]
        require(len(matches) == 1 and name in matches[0]["modules"] and
                matches[0]["package"] == item["catalog_package"] and
                all(matches[0][k] == item[k] for k in ("manufacturer", "mpn")),
                code + ": catalog identity")
        owner, directory = item["owner"].split("/")
        if owner == "tzdm-central":
            rows = [p for p in inventory if p["lcsc"] == code]
            require(len(rows) == 1 and rows[0]["owner_skill"] == directory and
                    all(rows[0][k] == item[k] for k in ("manufacturer", "mpn", "package")),
                    code + ": owner identity")
            bundle = owners / directory
            record, = [r for r in read(bundle / "manifest.json")["records"]
                       if r["record_id"] == item["record"] and r["lcsc"] == code]
            facts = read(bundle / "facts.json")["facts"]
            originals = {s["source_id"]: s for s in read(bundle / "sources.json")["sources"]}
            for s in item["sources"]:
                original = originals[s["id"]]
                if s["verdict"] in (PRIMARY, ORDER):
                    claims = [f["fact_id"] for f in facts if f["record_id"] == item["record"]
                              and f["source_id"] == s["id"] and f["verdict"] == s["verdict"]]
                    require(claims and s["conditions"].endswith(" · " + ", ".join(claims)),
                            code + ": owner claims changed")
                require(s["id"] in record["source_ids"] and
                        original["document_number"] + " " + original["revision"] == s["revision"] and
                        original["authoritative_url"] == s["url"] and
                        original["retrieval_date"] == s["date"] and
                        original["locator"] in s["locator"], code + ": stale evidence")
        for s in item["sources"]:
            typed(s, Source, code)
        require(any(s["verdict"] == ORDER and s["conditions"].split(" · ")[1:3] == [item["mpn"], code] for s in item["sources"]), code + ": order")
    return data


def positive(n):
    typed(n, float, "stress or limit")
    require(n > 0, "stress or limit must be positive")
    return n


def screen(limits, stress):
    """R: worst voltage and minimum R. L: RMS/peak amperes. C: voltage."""
    if "I" in limits:
        require(set(limits) == {"I", "peak"} and len(stress) == 2 and
                positive(stress[0]) <= stress[1] and
                positive(stress[0]) <= .8 * positive(limits["I"]) and
                positive(stress[1]) <= .8 * positive(limits["peak"]), "coil derating")
        return f"{stress[0]} A RMS, {stress[1]} A peak"
    v = positive(stress)
    require(v <= .8 * positive(limits["V"]), "voltage derating")
    if set(limits) == {"V"}:
        return f"{v} V"
    require(set(limits) == {"V", "W", "ohm", "pct"} and
            0 < positive(limits["pct"]) < 100, "resistor specification")
    watts = v*v / (positive(limits["ohm"]) * (1 - limits["pct"]/100))
    require(watts <= .8 * positive(limits["W"]), "power derating")
    return f"{v} V, {watts:.6g} W at Rmin"


def gap(field, consequence, resolve):
    return dict(field=field, consequence=consequence, resolve=resolve)


def candidate(code):
    data = register()
    item = data["parts"][code]
    module = "tzdm-" + item["module"]
    revision = data["pins"][item["module"]]
    sources = []
    for original in item["sources"]:
        source = deepcopy(original)
        if source["url"].startswith("UNAVAILABLE:"):
            source["conditions"] += " · " + source["url"]
            source["authority"] = "project"
            source["url"] = ("https://github.com/Takazudo/tzdm-central/blob/"
                             "82f30f2e27c7657598e5ce6a47eefa01190f5d28/.claude/skills/" +
                             item["owner"].split("/")[1] + "/sources.json")
        sources.append(source)
    sources.append(dict(
        id="design-" + code, authority="project", revision=revision,
        url=f"https://github.com/Takazudo/{module}/blob/{revision}/" + item["bom"],
        locator=item["example"] + " / " + item["mpn"] + " / " + code,
        date="2026-12-26", conditions="Reference BOM only. Owner " + item["owner"] +
        " / " + item["record"], verdict="NEEDS BENCH"))
    fields = {k: item[k] for k in ("manufacturer", "mpn", "package", "value_spec",
                                   "tolerance", "rating")}
    # Preserve the entire ordering string even when the vendor has no separate suffix.
    fields.update(suffix=item["mpn"], supplier="LCSC" if code == "C5360599" else "JLCPCB", order_code=code,
                  assembly="unresolved", rationale="Try JLCPCB standard, Global Sourcing, then consignment")
    gaps = [gap("assembly", "No assembly commitment for " + item["mpn"],
                "Confirm exact package, process and service for " + code + " before route selection")]
    if not any(s["verdict"] == PRIMARY for s in sources):
        gaps.append(gap("manufacturer evidence", "Mirror or family limits cannot qualify this role",
                        "Obtain exact manufacturer drawing and limits for " + item["mpn"]))
    special = {
        "C155248": ("pinout", "Wrong clamp direction", "Confirm numbered leads and diode polarity"),
        "C47546": ("suffix", "Packing variant only in listing", "Check 12NC against manufacturer"),
        "C56407603": ("model", "Drawing lacks listing cross-reference", "Match PJ-301CM contacts to sample"),
        "C7501626": ("key", "Shifted or reversed cable", "Confirm pin 1 and shroud with keyed cable"),
        "C17590043": ("lamp", "Low-current brightness unspecified", "Check B positive and E negative at 1 mA"),
        "C39843328": ("programming", "Unprogrammed control", "Verify SWD access, reset and image readback"),
        "C5360599": ("brightness", "Clip indication may be too dim", "Check rod contrast at 2.5 mA"),
        "C908280": ("contacts", "State may be reversed", "Measure each throw at logic current"),
    }
    if code in special:
        gaps.append(gap(*special[code]))
    return fields, sources, gaps


def evidence(line, sources):
    """Stock, URLs without claims and dated order identities cannot prove a role."""
    typed(line, Line, line["id"])
    for source in sources:
        typed(source, Source, source["id"])
    check_sources(sources, [line])
    require(set(line["evidence"]) == {s["id"] for s in sources}, "unlinked evidence")
    require(any(s["authority"] != "supplier" and s["verdict"] != "NOT APPLICABLE"
                for s in sources), "stock-only evidence")
    unique((g["field"] for g in line["gaps"]), "gap field")
    if not any(s["verdict"] == PRIMARY for s in sources):
        require(any(g["field"] != "assembly" for g in line["gaps"]), "missing specification gap")
    code = known_code(line)
    if code:
        fields, bound, gaps = candidate(code)
        for field in ("manufacturer", "mpn", "package", "suffix", "order_code",
                      "rating", "value_spec", "tolerance"):
            require(line[field] == fields[field], f"changed {line['id']}: {field} for {code}")
        require((line["supplier"] or "").casefold() == fields["supplier"].casefold(),
                f"changed {line['id']}: supplier for {code}")
        originals = {s["id"]: s for s in bound}
        require(originals == {s["id"]: s for s in sources}, f"{code}: source claim mismatch")
        for missing in gaps:
            if missing["field"] != "assembly":
                require(missing in line["gaps"], f"{code}: missing retained gap {missing['field']}")
    else:
        # Reserve registered IDs even when a caller changes both identifiers.
        for s in sources:
            require(s["id"] not in reserved_ids(), "registered source on unrelated part")
            if s["verdict"] == PRIMARY:
                keys = ("manufacturer", "mpn", "package", "suffix", "value_spec", "tolerance", "rating")
            elif s["verdict"] == ORDER:
                keys = ("manufacturer", "mpn", "package", "supplier", "order_code")
            else:
                continue
            tokens = s["conditions"].split(" · ")
            require(all(line[k] and f"{k}={line[k]}" in tokens for k in keys),
                    "unbound source claim")
    if line["assembly"] != "unresolved":
        require(any(s["verdict"] == ORDER for s in sources), "assembly route without order evidence")


@lru_cache(maxsize=1)
def reserved_ids():
    return {s["id"] for code in register()["parts"] for s in candidate(code)[1]}


def known_code(selection):
    """Either identifier triggers the full identity check, regardless of assembly status."""
    parts = register()["parts"]
    code = (selection["order_code"] or "").strip().upper()
    mpn = (selection["mpn"] or "").strip().casefold()
    if code in parts:
        return code
    return next((key for key, item in parts.items() if item["mpn"].casefold() == mpn), None)
