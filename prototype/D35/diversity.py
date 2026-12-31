"""Compare bare locations with names, part types, origin and axis scale removed."""
from itertools import combinations
from math import hypot
from pathlib import Path
import json
from prototype.shared.contract import require


def normalized(points):
    # Use a common 30 × 90 mm reference field for all arrangements.
    def stretch(axis,span):
        values=[p[axis] for p in points]
        return [span*(v-min(values))/(max(values)-min(values)) for v in values]
    return tuple(zip(stretch("x",30),stretch("y",90),strict=True))


def distance(a,b):
    def directed(left,right):
        return max(min(hypot(x-u,y-v) for u,v in right) for x,y in left)
    return max(directed(a,b),directed(b,a))


def compare(fronts):
    candidates=[]
    for (s,a),(t,b) in combinations(fronts,2):
        if len(a)==len(b):
            candidates.append((distance(a,b),s,t))
    return min(candidates)


def audit():
    root=Path(__file__).resolve().parents[1]
    fronts=[]
    for n in range(35,41):
        for row in json.loads((root/f"D{n}"/"records.json").read_text()):
            for l in row["layouts"]:
                fronts.append((row["key"]+"-"+l["id"],normalized(l["parts"])))
    require(len(fronts)==180,"all six R pairs required")
    d,s,t=compare(fronts)
    require(d>=4,f"repeated physical arrangement {s}, {t}, {d}")
    print(f"180 unlabeled layouts, minimum normalized distance {d:.4f} mm, {s} vs {t}")


if __name__=="__main__":
    audit()
