"""Wire formats for the front browser and part search. No change to option downloads."""
import json

from prototype.shared.contract import require


class Table:
    def __init__(self):
        self.rows = []
        self.lookup = {}

    def index(self, value):
        key = json.dumps(value)
        if key not in self.lookup:
            self.lookup[key] = len(self.rows)
            self.rows.append(value)
        return self.lookup[key]


def fronts(rows):
    labels, positions, sizes, profiles = Table(), Table(), Table(), Table()
    proposals = []
    for row in rows:
        refs = list(row["controls"])
        controls = [labels.index([ref, profiles.index(profile), label, centre])
                    for ref, (profile, label, centre) in row["controls"].items()]
        layouts = []
        for layout in row["layouts"]:
            size = sizes.index([layout[k] for k in ("hp", "w", "h", "screws")])
            points = [[refs.index(ref), positions.index(pos)] for ref, *pos in layout["points"]]
            layouts.append([layout["layout"], size, points])
        proposals.append([row["key"], row["name"], row["family"], row["selected"], controls, layouts])
    wire = dict(v=2, proposals=proposals, profiles=profiles.rows, labels=labels.rows,
                sizes=sizes.rows, positions=positions.rows)
    require(unpack(wire) == rows, "front round trip")
    return wire


def unpack(wire):
    require(wire["v"] == 2, "front format")
    rows = []
    for key, name, family, selected, labels, layouts in wire["proposals"]:
        controls = {}
        for i in labels:
            ref, profile, label, centre = wire["labels"][i]
            controls[ref] = [wire["profiles"][profile], label, centre]
        refs = list(controls)
        pair = []
        for layout, size, points in layouts:
            hp, w, h, screws = wire["sizes"][size]
            pair.append(dict(layout=layout, hp=hp, w=w, h=h, screws=screws,
                             points=[[refs[i], *wire["positions"][p]] for i, p in points]))
        rows.append(dict(key=key, name=name, family=family, selected=selected, controls=controls, layouts=pair))
    return rows


def runs(ids):
    result = []
    for i in ids:
        if result and isinstance(result[-1], list) and i == sum(result[-1]):
            result[-1][1] += 1
        elif result and isinstance(result[-1], int) and i == result[-1] + 1:
            result[-1] = [result[-1], 2]
        else:
            result.append(i)
    return result


def search(rows, terms):
    # A and B reference the Core term list first, then the global dictionary.
    versions = []
    for i, row in enumerate(rows):
        base = rows[i - i % 3]["parts"] if i % 3 else []
        lookup = {value: j for j, value in enumerate(base)}
        parts = runs(lookup.get(p, len(base) + p) for p in row["parts"])
        versions.append(dict(row, parts=parts))
    wire = dict(v=2, versions=versions, terms=terms)
    require(expand(wire)["versions"] == rows, "search round trip")
    return wire


def expand(wire):
    if "v" not in wire:
        return wire
    require(wire["v"] == 2, "search format")
    rows = []
    for i, row in enumerate(wire["versions"]):
        base = rows[i - i % 3]["parts"] if i % 3 else []
        parts = []
        for run in row["parts"]:
            start, length = run if isinstance(run, list) else (run, 1)
            require(0 <= start and 0 < length <= len(wire["terms"]), "invalid term run")
            parts.extend(base[j] if j < len(base) else j - len(base) for j in range(start, start + length))
        rows.append(dict(row, parts=parts))
    return dict(versions=rows, terms=wire["terms"])
