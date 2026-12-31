"""W1 source boundary. Never publish CSV rows, native inputs or owner records."""
import csv
from collections import Counter
from hashlib import sha256
from pathlib import Path

from prototype.curation.check import collect, VIEWS
from prototype.shared.contract import catalog, digest, require, unique, LOCK
from prototype.shared.groups import owned
from prototype.shared.designs import index_entry

ROOT = Path(__file__).resolve().parents[1]
P001 = {"P001-Core": 172, "P001-A": 188, "P001-B": 196}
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


def inventory():
    names, identities = catalog()
    require(LOCK == "adf0856a9243117321a63341cb8ac5df45f3e5f261a41da42a2272a164d2b185", "register")
    files, routes, entries, candidates = set(), set(), [], {}
    for choice, circuit, design in collect():
        key = choice["key"]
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
        if key in P001:
            require(circuit["population"]["csv"] == key + ".csv", key + " CSV")
            parts = fragment(key, circuit, needs, lines)
            included = {p["instance"] for p in parts}
            excluded = Counter(n["kind"] for i, n in needs.items() if i not in included)
            candidates[key] = dict(**entries[-1], parts=parts, excluded=dict(sorted(excluded.items())),
                                   engineering=sha(owned(folder, "engineering.md").read_bytes()))
    require([r["key"] for r in entries] == list(identities) and len(files) == 3360 and len(routes) == 140
            and candidates.keys() == P001.keys(), "collection coverage")
    return entries, candidates


if __name__ == "__main__":
    import json
    rows, candidates = inventory()
    print(json.dumps(dict(collection=digest(rows), candidates=candidates)))
