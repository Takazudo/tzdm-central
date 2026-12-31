"""Read-only cross-check of line D. Run after the six C/D checks, never as a substitute."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from xml.etree import ElementTree
from prototype.shared.contract import digest

BASE = Path(__file__).resolve().parents[1]
VIEWS = ("cut", "visual_evidence", "plugged", "print")


def read(folder):
    return json.loads((folder/"records.json").read_bytes())


def audit():
    totals,metal,files = Counter(),{},set()
    print("Group, controls, fitted, ICs, used, parked, connector pairs, trials, C digest, D digest, SVG digest")
    worst = (0,"")
    for n,expected in enumerate([116,125,125,131,137,122],47):
        front = BASE/f"D{n}"
        cr,dr = read(BASE/f"C{n}"),read(front)
        assert len(cr)==len(dr)==15
        stats = Counter()
        hashes = sha256()
        for c,d in zip(cr,dr,strict=True):
            key = c["key"]
            assert key==d["key"] and d["circuit_sha256"]==digest(c)
            assert all(z["hold"] and z["scope"]=="proposal" and z["tests"]=="NOT RUN" for z in (c,d))
            items = c["population"]
            assert items["fitted"]==sum(a["qty"] for a in items["lines"])
            stats.update(controls=len(c["controls"]),fitted=items["fitted"],ics=len(items["channels"]),
                         links=len(items["links"]),options=1)
            for a in items["channels"]:
                stats.update(used=len(a["used"]),parked=len(a["unused"]))
            work, = [a for a in c["calculations"] if a["units"]=="cycles/block"]
            worst = max(worst,(work["result"],key))
            for l in d["layouts"]:
                stats["layouts"]+=1
                assert set(a["control"] for a in l["parts"])==set(a["id"] for a in c["controls"])
                for k in VIEWS:
                    path = front/l[k]
                    data = path.read_bytes()
                    assert path not in files
                    files.add(path)
                    hashes.update(sha256(data).digest())
                    if k=="cut":
                        # Ignore title and filenames. Measure uniqueness across groups too.
                        shape = ElementTree.fromstring(data).find(".//*[@id='metal']").get("d")
                        assert shape not in metal,(path,metal.get(shape))
                        metal[shape] = path
                assert l["pass"] and not l["generator_errors"]
            study = json.loads((front/d["width_history"]).read_bytes())
            lower = study["lower_hp"]
            assert len(d["rejections"])==d["layouts"][0]["hp"]-lower
            stats["trials"]+=sum(l["hp"]-lower for l in d["layouts"])
        assert stats["controls"]==expected
        print(n,*(stats[k] for k in ("controls","fitted","ics","used","parked","links","trials")),
              digest(cr),digest(dr),hashes.hexdigest())
        totals.update(stats)
    assert (totals["controls"],totals["options"],totals["layouts"],len(metal),len(files))==(756,90,180,180,720)
    assert worst[0]<40960
    print(dict(totals),len(metal),"metal paths",len(files),"views","peak estimated cycles",worst)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    audit()
