"""Read a generated export back without rebuilding it. Run check.py first."""
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from prototype.parts.identity import HERE, read, references, route_id, token
from prototype.parts.register import count_lines, selected_set, verify_matrix
from prototype.shared.contract import catalog, digest, require, unique


def verify(path):
    index = read(path / "index.json")
    verify_matrix(index)
    require(index["hold"] is True and index["tests"] == "NOT RUN", "hold")
    require(set(index["options"]) == catalog()[1].keys(), "incomplete set")
    selected = index.get("selection")
    layouts = {}
    if selected is not None:
        unique((c["key"][:4] for c in selected["choices"]), "selected study")
        layouts = {c["key"]: c["layout"] for c in selected["choices"]}
    rows = []
    seen = defaultdict(lambda: defaultdict(list))
    routes = {t: token(r) for t, r in index["candidates"].items()}
    totals = Counter()
    check_sources = {}
    for key, info in index["options"].items():
        r = read(path / (key + ".json"))
        if key in layouts:
            rows.append(r)
        ids = r.pop("line_routes")
        access = r.pop("provider_access")
        require(access == {s["url"]: index["access"][s["url"]] for s in r["sources"]
                           if s["url"] in index["access"]}, key + " access")
        require(r.pop("owner") == info["owner"] and r["key"] == key, key + " identity")
        require(digest(r) == info["digest"], key + " standalone JSON differs")
        check_sources.update({digest(s): s for s in r["sources"]})
        pop = r["population"]
        require(ids == {a["id"]: route_id(a) for a in pop["lines"]}, key + " line routes")
        require(count_lines(r) == (info["routes"], info["assembly"]), key + " rollup")
        for line in pop["lines"]:
            t = ids[line["id"]]
            require(routes[t] == token(line), key + " route identity")
            for gap in line["gaps"]:
                seen[digest([t, gap])][key].append(line["id"])
        csv_path = path / (key + ".csv")
        require(csv_path.read_bytes() == (HERE.parent / info["owner"] / info["csv"]).read_bytes(),
                key + " source CSV differs")
        with csv_path.open(newline="", encoding="utf-8") as f:
            counts = Counter((x["instance"], x["line"]) for x in csv.DictReader(f))
        require(counts == Counter((i, a["id"]) for a in pop["lines"] for i in a["instances"]),
                key + " standalone CSV differs")
        totals.update(info["routes"])
    require(check_sources == index["sources"], "export source register")
    require(seen == {k: g["occurrences"] for k, g in index["gaps"].items()}, "gap coverage")
    if selected is not None:
        # Recover register order for a direct comparison with the selector.
        order = list(catalog()[1])
        require(selected_set(sorted(rows, key=lambda x: order.index(x["key"])),
                             layouts, routes, references()) == selected, "selection totals")
    print(f"PASS {len(index['options'])} JSON/CSV pairs, {sum(totals.values())} instance mappings,"
          f" {len(seen)} gap records. Coverage only. Physical hold.")


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
