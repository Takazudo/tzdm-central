"""Offline C01–C52 consumer. One physical instance, one proposed line, one route."""
import csv
import io
import json
from collections import Counter, defaultdict
from shutil import copyfile

from prototype.shared.contract import GROUPS, catalog, digest, require, unique
from prototype.shared.groups import artifacts, plugin, records
from prototype.shared.circuits import check_circuit
from prototype.site.compiler import public_sources
from .identity import (CHECKED, HERE, IDENTITY_GAPS, LATEST_RECEIPT, check_identities,
                       check_group_sources, check_source, compare, owner_receipts, provider_checks, references, route_id, token)

PROTOTYPE = HERE.parent
ASSEMBLY = ("standard", "global", "consigned", "hand", "unresolved")


def compact(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def csv_text(rows):
    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer, lineterminator="\n")
    for row in rows:
        writer.writerow(compact(x) if isinstance(x, (dict, list)) else x for x in row)
    return buffer.getvalue()


def group_rows(group, data):
    # Same structural and recipe checks as shared.groups.load_group, on the exact
    # objects consumed below. Never require a D group or accept fixture records.
    expected = {k: v for k, v in data[1].items() if v["circuit_group"] == group}
    rows = records(PROTOTYPE, group, expected)
    for key, identity in expected.items():
        row = rows[key]
        try:
            require(row["scope"] == "proposal", "wrong scope")
            check_circuit(row, identity)
            artifacts(PROTOTYPE / group, row)
        except ValueError as exc:
            raise ValueError(f"{group}/{key}: {exc}") from exc
    ordered = [rows[k] for k in expected]
    check_group_sources(group, ordered)
    plugin(PROTOTYPE, group, ordered, [])
    return ordered


def selection(args, identities):
    selected = {}
    for arg in args:
        version, _, layout = arg.partition(":")
        key = version + "-Core" if len(version) == 4 else version
        layout = layout if ":" in arg else "Compact"
        require(key in identities and layout in ("Compact", "Play"), "invalid choice " + arg)
        require(key[:4] not in selected, "choose a study only once: " + key[:4])
        selected[key[:4]] = (key, layout)
    return dict(selected.values())


def count_lines(row):
    pop = row["population"]
    by_route = Counter()
    by_work = Counter()
    needs = {n["id"]: n for n in pop["needs"]}
    covered = []
    for line in pop["lines"]:
        qty = line["qty"]
        require(type(qty) is int and qty == len(line["instances"]) > 0, "quantity")
        covered.extend(line["instances"])
        by_route[route_id(line)] += qty
        by_work[line["assembly"]] += qty
    require(unique(covered, "package") == needs.keys() and
            len(needs) == len(pop["needs"]) == pop["fitted"] == sum(by_route.values()),
            row["key"] + " obligation mismatch")
    return by_route, by_work


def export_bom(directory, group, row, access):
    key = row["key"]
    pop = row["population"]
    # The domain validator already compares every byte of the owner's expanded
    # instance table (including the source locators, channels and gaps).
    copyfile(PROTOTYPE / group / pop["csv"], directory / (key + ".csv"))
    bom = dict(row, line_routes={x["id"]: route_id(x) for x in pop["lines"]},
               provider_access={s["url"]: access[s["url"]] for s in row["sources"]
                                if s["url"] in access}, owner=group)
    bom["population"] = dict(pop, csv=key + ".csv")
    (directory / (key + ".json")).write_text(compact(bom) + "\n", encoding="utf-8")


def selected_set(rows, layouts, routes, refs):
    require(layouts and set(layouts) == {r["key"] for r in rows}, "empty or incomplete selection")
    unique((r["key"][:4] for r in rows), "selection")
    work, quantities, extra, roles = Counter(), Counter(), Counter(), defaultdict(list)
    choices = []
    open_qty = 0
    for r in rows:
        key, pop = r["key"], r["population"]
        require(layouts[key] in {"Compact", "Play"}, "layout")
        by_route, by_work = count_lines(r)
        quantities.update(by_route)
        work.update(by_work)
        for x in pop["extras"]:
            extra[x["category"]] += x["qty"]
        choices.append(dict(key=key, layout=layouts[key], proposed=pop["fitted"], extras=pop["extras"]))
        for line in pop["lines"]:
            if line["gaps"]:
                open_qty += line["qty"]
            roles[route_id(line)].append(dict(key=key, **line))
    mpns = Counter()
    for rid, qty in quantities.items():
        mpns[routes[rid]["mpn"]] += qty
    return dict(hold=True, tests="NOT RUN", choices=choices, proposed=sum(quantities.values()),
                distinct_mpns=len(mpns), by_mpn=mpns,
                absent_from_both=sorted(mpns.keys() - refs.keys()),
                sources={r["key"]: r["sources"] for r in rows},
                by_assembly={k: work[k] for k in ASSEMBLY}, with_gaps=open_qty,
                separate_extras=extra,
                routes={t: dict(**routes[t], qty=quantities[t], lines=roles[t]) for t in sorted(roles)})


def checked_public_sources(sources, access):
    # Validate the original claims before the site filter can mask a URL.
    for source in sources:
        check_source(source, access)
    return list(public_sources(sources))


def build(directory=None, choices=()):
    data = catalog()
    layouts = selection(choices, data[1])
    access, refs = provider_checks(), references()
    followups = owner_receipts()
    seen = set()
    routes, options = {}, {}
    uses, work = defaultdict(Counter), defaultdict(Counter)
    examples, gaps, sources = {}, {}, {}
    source_links = defaultdict(set)
    fields, problems = defaultdict(set), Counter()
    selected = []
    for number in GROUPS:
        group = "C" + number
        try:
            rows = group_rows(group, data)
        except ValueError as exc:
            raise ValueError(f"{group}: return to circuit owner: {exc}") from exc
        for row in rows:
            key, pop = row["key"], row["population"]
            by_route, by_work = count_lines(row)
            options[key] = dict(owner=group, name=data[0][key[:4]], family=row["family"],
                                digest=digest(row), analysis=row["analysis"], csv=pop["csv"],
                                proposed=pop["fitted"], routes=by_route, assembly=by_work,
                                lines=len(pop["lines"]), extras=len(pop["extras"]),
                                open_lines=sum(bool(x["gaps"]) for x in pop["lines"]),
                                with_gaps=sum(x["qty"] for x in pop["lines"] if x["gaps"]))
            if key in layouts:
                selected.append(row)
            projected = checked_public_sources(row["sources"], access)
            evidence = {}
            for s, public in zip(row["sources"], projected, strict=True):
                require(public["url"] in (None, s["url"]) and public == dict(s, url=public["url"]),
                        key + " changed public source claim")
                evidence[s["id"]] = sid = digest(s)
                sources[sid] = s
                if s["url"] in access:
                    seen.add(s["url"])
            if directory:
                export_bom(directory, group, row, access)
            for line in pop["lines"]:
                rid = route_id(line)
                require(routes.setdefault(rid, token(line)) == token(line), "route collision")
                uses[rid][key] += line["qty"]
                work[rid][line["assembly"]] += line["qty"]
                source_links[rid].update(evidence[i] for i in line["evidence"])
                examples.setdefault(rid, dict(key=key, line=line["id"], role=line["description"],
                                               value=line["value_spec"], rating=line["rating"],
                                               tolerance=line["tolerance"]))
                for gap in line["gaps"]:
                    fields[rid].add(gap["field"])
                    gid = digest([rid, gap])
                    item = gaps.setdefault(gid, dict(route=rid, **gap, occurrences=defaultdict(list)))
                    item["occurrences"][key].append(line["id"])
                if line["gaps"]:
                    problems[rid] += line["qty"]
    require(list(options) == list(data[1]) and seen == access.keys(), "incomplete options or receipts")
    check_identities(routes)
    by_mpn = defaultdict(list)
    candidates = {}
    for rid, line in sorted(routes.items()):
        by_mpn[line["mpn"]].append(rid)
        candidates[rid] = dict(**line, example=examples[rid], references=compare(line, refs),
                               evidence=sorted(source_links[rid]), open_fields=sorted(fields[rid]),
                               with_gaps=problems[rid], assembly=work[rid], where_used=uses[rid])
    index = dict(checked=CHECKED, hold=True, tests="NOT RUN", options=options, candidates=candidates,
                 by_mpn=by_mpn, sources=sources, gaps=gaps, access=access,
                 latest_receipt=LATEST_RECEIPT, owner_receipts=followups)
    verify_matrix(index)
    if choices:
        index["selection"] = selected_set(selected, layouts, routes, refs)
    return index


def verify_matrix(index):
    options, candidates = index["options"], index["candidates"]
    forward = {(k, t): q for k, r in options.items() for t, q in r["routes"].items()}
    back = {(k, t): q for t, r in candidates.items() for k, q in r["where_used"].items()}
    require(forward == back, "nonreciprocal usage")
    for key, r in options.items():
        require(sum(r["routes"].values()) == r["proposed"] == sum(r["assembly"].values()), key)
    for t, r in candidates.items():
        require(sum(r["where_used"].values()) == sum(r["assembly"].values()), t)


def summary(index):
    """Coverage only. No sum of competing versions is a selected configuration."""
    candidates, options = index["candidates"], index["options"]
    rows = [["manufacturer", "mpn", "distinct_studies", "Core_studies", "A_studies", "B_studies",
             "branch_only_studies", "origins", "research_routes", "gap_fields"]]
    for mpn, ids in sorted(index["by_mpn"].items()):
        records = [candidates[t] for t in ids]
        keys = set().union(*(r["where_used"] for r in records))
        cores, a, b = [{k[:4] for k in keys if k.endswith("-" + v)} for v in ("Core", "A", "B")]
        origins = sorted({ref["origin"] for ref in records[0]["references"]})
        rows.append([records[0]["manufacturer"], mpn, len(cores | a | b), len(cores), len(a), len(b),
                     len((a | b) - cores), "+".join(origins) or "new", ids,
                     sorted({f for r in records for f in r["open_fields"]})])
    route_rows = [["route", "manufacturer", "mpn", "suffix", "package", "supplier", "order_code",
                   "example_version", "example_line", "role_example", "value_example", "rating_example",
                   "tolerance_example", "reference_review", "proposed_routes", "identity_review",
                   "open_fields", "source_dates", "access_exceptions"]]
    matrix = [["route", "mpn", *options]]
    for t, r in candidates.items():
        evidence = [index["sources"][i] for i in r["evidence"]]
        dates = sorted({s["date"] for s in evidence})
        blocked = sorted({s["url"] for s in evidence if s["url"] in index["access"] and
                          index["access"][s["url"]]["http"] != "200"})
        route_rows.append([t, *(r[k] for k in ("manufacturer", "mpn", "suffix", "package",
                                               "supplier", "order_code")),
                           *(r["example"][k] for k in ("key", "line", "role", "value",
                                                       "rating", "tolerance")),
                           {a["origin"]: a["review"] for a in r["references"]},
                           sorted(r["assembly"]), sorted(IDENTITY_GAPS.intersection(r["open_fields"])),
                           r["open_fields"], [dates[0], dates[-1]], blocked])
        matrix.append([t, r["mpn"], *(r["where_used"].get(k, "") for k in options)])
    gaps = [["route", "mpn", "field", "consequence", "resolve", "versions"]]
    for _, g in sorted(index["gaps"].items()):
        gaps.append([g["route"], candidates[g["route"]]["mpn"], g["field"], g["consequence"],
                     g["resolve"], " ".join(g["occurrences"])])
    versions = [["version", "name", "source", "instance_csv", "proposed", "distinct_mpns",
                 "new_mpns", *ASSEMBLY, "circuit_sha256", "routes", "lines", "open_lines", "with_gaps"]]
    for key, r in options.items():
        parts = [candidates[t] for t in r["routes"]]
        versions.append([key, r["name"], f"../{r['owner']}/records.json", f"../{r['owner']}/{r['csv']}",
                         r["proposed"], len({p["mpn"] for p in parts}),
                         len({p["mpn"] for p in parts if not p["references"]}),
                         *(r["assembly"].get(k, 0) for k in ASSEMBLY), r["digest"],
                         len(parts), r["lines"], r["open_lines"], r["with_gaps"]])
    return {file: csv_text(data) for file, data in
            [("reuse.csv", rows), ("candidates.csv", route_rows), ("where-used.csv", matrix),
             ("gaps.csv", gaps), ("versions.csv", versions)]}
