"""W1 source boundary. Never publish CSV rows, native inputs or owner records."""
import csv
from collections import Counter
from hashlib import sha256
from pathlib import Path

from prototype.curation.check import collect, VIEWS
from prototype.shared.contract import catalog, decode, digest, require, unique, PREFIXES
from prototype.shared.groups import owned
from prototype.shared.designs import index_entry

ROOT = Path(__file__).resolve().parents[1]
REGISTER = PREFIXES[1][2]
P001 = {"P001-Core": 172, "P001-A": 188, "P001-B": 196}
TILED = [f"P{n}-{v}" for n in range(141, 171) for v in ("Core", "A", "B")]
# C01/engineering.md, output bank. Pin order is our passive convention.
FUNCTIONS = {
    "limit": ("output limit", "1.5k 1% 0.5W", "RC1206FR-7W1K5L", "driver", "tip"),
    "sense": ("remote feedback", "100k 0.1%", "RT0603BRD07100KL", "tip", "minus"),
    "fast": ("local compensation", "1n 50V C0G", "CL10C102JB8NNNC", "driver", "minus"),
}


def sha(data):
    return sha256(data).hexdigest()


def population(folder, record):
    key, pop = record["key"], record["population"]
    needs = {n["id"]: n for n in pop["needs"]}
    fitted = {i: line for line in pop["lines"] for i in line["instances"]}
    require(len(needs) == len(pop["needs"]) == pop["fitted"] ==
            sum(len(line["instances"]) for line in pop["lines"]) and
            needs.keys() == fitted.keys(), key + " ledger")
    file = owned(folder, pop["csv"])
    with file.open(encoding="utf8", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        unique(reader.fieldnames, key + " columns")
        rows = list(reader)
    require(unique((r["instance"] for r in rows), key) == needs.keys(), key + " instances")
    for row in rows:
        i = row["instance"]
        need, line = needs[i], fitted[i]
        require(None not in row and None not in row.values() and need["terminals"].strip()
                and line["qty"] == len(line["instances"]), key + " " + i)
        fields = {k: need[k] for k in ("block", "role", "kind", "terminals")}
        fields.update({k: line[k] or "" for k in ("board_role", "value_spec", "mpn", "package",
                                                  "suffix", "manufacturer", "order_code")})
        fields.update(key=key, line=line["id"], group_qty=str(line["qty"]))
        for k, value in fields.items():
            require(row[k] == value, f"{key}/{i}: inconsistent {k}")
    return sha(file.read_bytes()), needs, fitted


def fragment(key, record, needs, lines):
    outputs = ["oCV", "oENTER", "oWRAP"] + (["oDONE"] if key == "P001-B" else [])
    controls = {c["id"] for c in record["controls"] if c["role"] == "output"}
    require(controls == set(outputs) and len(needs) == P001[key], key + " output bank")
    mapping = []
    for output in outputs:
        for suffix, (role, spec, mpn, first, second) in FUNCTIONS.items():
            instance = output + "." + suffix
            need, line = needs[instance], lines[instance]
            require((need["block"], need["kind"], need["role"]) == ("send", "passive", role)
                    and need["terminals"].split(" · ")[0] == first + " to " + second
                    and (line["value_spec"], line["mpn"], line["board_role"]) == (spec, mpn, "front"),
                    key + " output mismatch " + instance)
            scope = output.lower()
            mapping.append(dict(instance=instance, line=line["id"], mpn=mpn,
                                id=scope + "-" + suffix, value=spec.split()[0],
                                pins=[scope + "-" + first, scope + "-" + second]))
    return mapping


def tiles(key, entry, needs, lines):
    """Counts come from the instances that the tile map names, never from its own totals."""
    group = ROOT / ("B" + f"{1 + (int(key[1:4]) - 1) // 5:02}")
    mapping = decode(owned(group, key + "/map.json").read_text("utf8"))
    receipt = decode(owned(group, "receipt.json").read_text("utf8"))["versions"][key]
    require((mapping["key"], mapping["circuit"], mapping["csv"], mapping["fitted"]) ==
            (key, entry["source"], entry["csv"], entry["fitted"]), key + " stale tiles")
    drawn = unique((p["instance"] for t in mapping["tiles"] for p in t["parts"]), key + " tile parts")
    for tile in mapping["tiles"]:
        for part in tile["parts"]:
            i = part["instance"]
            require(i in needs and needs[i]["kind"] == "passive" and
                    (lines[i]["id"], lines[i]["mpn"]) == (part["line"], part["mpn"]), key + " tile " + i)
        require(all(p["instance"] in needs and p["instance"] not in drawn for p in tile["points"]), key + " test point")
    excluded = Counter(n["kind"] for i, n in needs.items() if i not in drawn)
    return dict(**entry, tiles=[[t["id"], len(t["parts"]), len(t["points"])] for t in mapping["tiles"]],
                selected=mapping["tiles"][0]["id"] + ":" + mapping["tiles"][0]["parts"][0]["id"],
                excluded=dict(sorted(excluded.items())), view=receipt["view"], revision=receipt["revision"])


def inventory():
    names, identities = catalog()
    require(REGISTER == "3c0efae1ee552aff8ea634a2a980e4f740ad76315eee9cef9c5ead977c47618b", "register")
    files, routes, entries, candidates, tiled = set(), set(), [], {}, {}
    for choice, circuit, design in collect():
        key = choice["key"]
        # The reviewed PCB manifest ends at P170. The rest have no board evidence.
        if key >= "P171":
            continue
        identity = identities[key]
        group = f"{1 + (int(key[1:4]) - 1) // 5:02}"
        require(identity["circuit_group"] == "C" + group and identity["design_group"] == "D" + group,
                key + " assignment")
        info = index_entry(names[key[:4]], identity, circuit, design)
        routes.add(info["path"])
        for front in design["layouts"]:
            for view in VIEWS:
                path = owned(ROOT / ("D" + group), front[view])
                require(path.suffix == ".svg" and path not in files, key + " drawing")
                files.add(path)
        folder = ROOT / ("C" + group)
        csv_sha, needs, lines = population(folder, circuit)
        entries.append(dict(key=key, source=design["circuit_sha256"], csv=csv_sha,
                            design=digest(design), fitted=info["fitted"]))
        if key in TILED:
            tiled[key] = tiles(key, entries[-1], needs, lines)
        if key in P001:
            require(circuit["population"]["csv"] == key + ".csv", key + " CSV")
            parts = fragment(key, circuit, needs, lines)
            included = {p["instance"] for p in parts}
            excluded = Counter(n["kind"] for i, n in needs.items() if i not in included)
            candidates[key] = dict(**entries[-1], parts=parts, excluded=dict(sorted(excluded.items())),
                                   engineering=sha(owned(folder, "engineering.md").read_bytes()))
    require([r["key"] for r in entries] == list(identities)[:510] and len(files) == 4080 and len(routes) == 170
            and candidates.keys() == P001.keys() and list(tiled) == TILED, "collection coverage")
    return entries, candidates, tiled


if __name__ == "__main__":
    import json
    rows, candidates, _ = inventory()
    print(json.dumps(dict(collection=digest(rows), candidates=candidates)))
