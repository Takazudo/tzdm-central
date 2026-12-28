"""Replay the seven passing alternatives which overturned the earlier width decisions."""
import json

from .build import CIRCUITS
from .fronts import adapter, front, ladder, render


def alternative(key):
    chosen, parts, intent = front(key, False)
    by_id = {p["control"]: p for p in parts}

    def move(name, x, y):
        by_id[name].update(x=round(x, 3), y=round(y, 3))

    if key.startswith("P042"):
        loop = key == "P042-B"
        hp, gap = (9, 0.1) if loop else (7, 0.15)
        move("kRATE", 34 if loop else 24, 20)
        move("kRANGE", 25, 43)
        move("sBLEND", 17.55 if loop else 18.4, 76)
        move("sDEPTH", 28.65 if loop else 29.55, 76)
        if loop:
            move("sLOOP", 39.75, 76)
        jacks = ["iIN", "iR-CV"] + (["iI", "iQ"] if key == "P042-A" else []) + ["oUP", "oDOWN", "oBOTH"]
        intent["offsets"] = []
        for i, name in enumerate(jacks):
            move(name, 5.08 if loop else 5.1, 18 + 91*i/(len(jacks)-1))
            if i:
                dx = 6.35 if loop and name == "oDOWN" else 6.6
                intent["offsets"].append(dict(control=name, dx=dx, dy=-6.55))
    elif key.startswith("P043"):
        hp, gap = 11, 0.2
        for i, name in enumerate(("sDRY", "sTAP2", "sTAP4", "sTAP6")):
            move(name, 5.9 + 11.2*i, 35)
        move("sSWEEP", 49.7, 71)
        move("kSPREAD", 31, 77)
        if key == "P043-A":
            move("tFLIP", 10, 77)
        jacks = ["iIN", "iF-CV"] + (["iSPLIT"] if key == "P043-B" else []) + ["oWET", "oMIX"]
        for i, name in enumerate(jacks):
            move(name, 6 + 43.48*i/(len(jacks)-1), 109)
    else:
        assert key == "P044-A"
        hp, gap = 9, 0.24
        _, bank, original = front("P044-Core", False)
        for p in bank:
            move(p["control"], p["x"], p["y"])
        intent["offsets"] = original["offsets"]
        move("kATTACK", 9.2, 68)
        move("kDECAY", 36.12, 68)
        move("tFLIP", 22.66, 74.5)
        move("bSHIFT", 22.66, 92)
    assert chosen <= hp
    intent["faders"] = adapter.tracks(parts)
    return hp, parts, intent, gap


def test():
    for c in json.loads((CIRCUITS / "records.json").read_text()):
        key = c["key"]
        if not key.startswith(("P042", "P043")) and key != "P044-A":
            continue
        hp, parts, intent, expected = alternative(key)
        result = adapter.diagnose(c, hp, parts, intent)
        assert not result.failures() and not result.warnings
        assert result.limits["reach"]["actual_mm"] == expected
        render(c, hp, parts, intent)
        lower, rejected = ladder(c, dict(hp=hp, parts=parts), intent)
        assert len(rejected) == hp-lower
        print(f"PASS {key} at {hp} HP, {expected} mm grip gap, {len(rejected)} scaled trials")


if __name__ == "__main__":
    test()
