"""Referential integrity for one independent, quantity-one circuit proposal."""
import datetime
import unicodedata
from urllib.parse import urlsplit

from .contract import ROLES, require, typed, unique
from .schema import Circuit, Identity

PART_FIELDS = ("manufacturer", "mpn", "suffix", "package", "supplier", "order_code")
EXTRA_ROLES = {"indicator", "button", "selector", "trim"}


def by_id(items, where):
    unique((item["id"] for item in items), where)
    return {item["id"]: item for item in items}


def check_sources(sources, lines):
    evidence = by_id(sources, "source")
    for source in sources:
        datetime.date.fromisoformat(source["date"])
        url = urlsplit(source["url"])
        require(url.scheme in ("https", "http") and url.hostname and not url.username,
                "source URL")
        if source["verdict"].startswith("CONFIRMED"):
            require(source["authority"] == "supplier", "order authority")
        if source["verdict"].startswith("PASS"):
            require(source["authority"] == "manufacturer", "specification authority")
    for line in lines:
        refs = unique(line["evidence"], "line evidence")
        require(refs and refs <= evidence.keys(), "missing source")
        gaps = {gap["field"] for gap in line["gaps"]}
        for field in PART_FIELDS:
            require(line[field] or field in gaps, f"unexplained {field}")
        require(line["assembly"] != "unresolved" or "assembly" in gaps, "assembly gap")
        if not gaps:
            verdicts = {evidence[k]["verdict"] for k in refs}
            require({"PASS - primary-source confirmed", "CONFIRMED - distributor identity only"}
                    <= verdicts and not any(v.startswith(("BLOCKER", "UNSOURCED")) for v in verdicts),
                    "exact identity needs primary and supplier evidence or explicit gap")


def normalized_label(text):
    return " ".join(unicodedata.normalize("NFKC", text).casefold().split())


def check_front(row, expected, needs):
    controls = by_id(row["controls"] + row["supplemental"], "front")
    require({c["id"] for c in row["controls"]} == set(expected["controls"]), "front set")
    unique((normalized_label(c["label"]) for c in controls.values()), "printed labels")
    physical = unique((c["instance"] for c in controls.values()), "front assignment")
    require(physical == {k for k, n in needs.items() if n["kind"] == "front"}, "front instances")
    for key, control in controls.items():
        part = needs[control["instance"]]
        require(part["block"] == control["block"] and part["role"] == control["role"],
                f"{key}: front role or block")
        if key in expected["controls"]:
            role = ROLES[key[0]]
            require(control["role"] == role, f"{key}: stable role")
            if control["label"] != key[1:] or control["role_alias"] is not None:
                require(control["reason"], f"{key}: alias reason")
            require(control["centre_zero"] == (key[0] == "b"), f"{key}: centre zero")
            if key.startswith("t"):
                states = {normalized_label(state) for state in control["states"]}
                require(len(control["states"]) == len(states) == 2, f"{key}: toggle meanings")
            if key.startswith("s"):
                require(control["lamp"], f"{key}: lamp")
        else:
            require(key.startswith("extra-") and control["reason"] and control["role"] in EXTRA_ROLES,
                    f"{key}: supplemental role")
    return {c["instance"]: k for k, c in controls.items()}


def check_population(pop, blocks, needs, front):
    def ids(kind):
        return {k for k, n in needs.items() if n["kind"] == kind}

    by_id(pop["lines"], "BOM")
    fitted = unique((i for line in pop["lines"] for i in line["instances"]), "fitted instance")
    require(fitted == needs.keys() and len(fitted) == pop["fitted"], "fitted ledger mismatch")
    for line in pop["lines"]:
        parts = line["instances"]
        require(line["qty"] == len(parts) > 0, f"{line['id']}: quantity")
        require(all(blocks[needs[i]["block"]]["board"] == line["board_role"] for i in parts),
                f"{line['id']}: board role")
        kinds = {needs[i]["kind"] for i in parts}
        require(len(kinds) == 1, f"{line['id']}: mixed physical kinds")
        if "front" in kinds:
            require(len({needs[i]["role"] for i in parts}) == 1,
                    f"{line['id']}: different front roles on one line")
        require(unique(line["controls"], "line controls") == {front[i] for i in parts if i in front},
                f"{line['id']}: control assignment")
    extras = by_id(pop["extras"], "extras")
    require(not fitted.intersection(extras), "non-fitted item counted")
    for item in extras.values():
        require(item["qty"] > 0 and unique(item["controls"], "extras") <= set(front.values()),
                "extra quantity or orphan link")
    require(unique((a["instance"] for a in pop["channels"]), "IC") == ids("ic"), "IC ledger")
    unique((i for a in pop["channels"] for i in a["bypass"]), "bypass assignment")
    for a in pop["channels"]:
        require(a["used"] and len(a["used"]) + len(a["unused"]) == a["capacity"],
                "IC capacity or unused channels")
        unique((ch["slot"] for ch in a["used"] + a["unused"]), "channel slot")
        require(a["bypass"] and set(a["bypass"]) <= ids("passive"), "missing bypass")
    links = by_id(pop["links"], "connector")
    ends = unique((link[end] for link in links.values() for end in ("first", "second")),
                  "connector end")
    require(ends == ids("mate"), "connector pairs")
    for link in links.values():
        require(unique(link["signals"], "connector signals"), "empty connector")
    return links


def check_paths(blocks, edges, links, needs):
    boards = {b["board"] for b in blocks.values()}
    require(2 <= len(boards) <= 3, "board roles")
    adjacent = {k: set() for k in blocks}
    signals = {k: set() for k in links}
    for edge in edges:
        a, b, link = edge["source"], edge["destination"], edge["link"]
        require(a in blocks and b in blocks and a != b, "unknown or self path")
        adjacent[a].add(b)
        adjacent[b].add(a)
        pair = {blocks[a]["board"], blocks[b]["board"]}
        if len(pair) == 1:
            require(link is None, "internal path marked as interconnect")
        else:
            require(link in links, "missing connector")
            mates = {blocks[needs[links[link][end]]["block"]]["board"] for end in ("first", "second")}
            require(pair == mates, "wrong connector boards")
            signals[link].add(edge["signal"])
    for k in links:
        require(signals[k] == set(links[k]["signals"]), "connector signals differ")
    seen = set()
    todo = [next(iter(blocks))]
    while todo:
        node = todo.pop()
        seen.add(node)
        todo.extend(adjacent[node] - seen)
    require(seen == blocks.keys(), "disconnected diagram")


def check_circuit(row: Circuit, expected: Identity):
    typed(row, Circuit, expected["key"])
    require(row["key"] == expected["key"] and row["family"] == expected["family"], "identity")
    require(row["delta"] == expected["delta"], "stale delta")
    require(row["calculations"], "missing calculations")
    pop = row["population"]
    needs = by_id(pop["needs"], "need")
    blocks = by_id(row["diagram"]["blocks"], "block")
    require(unique((i for b in blocks.values() for i in b["instances"]), "block ledger")
            == needs.keys(), "block ledger mismatch")
    for key, block in blocks.items():
        require(block["instances"] and all(needs[i]["block"] == key for i in block["instances"]),
                f"{key}: missing or misplaced obligation")
    front = check_front(row, expected, needs)
    links = check_population(pop, blocks, needs, front)
    check_paths(blocks, row["diagram"]["edges"], links, needs)
    check_sources(row["sources"], pop["lines"])
