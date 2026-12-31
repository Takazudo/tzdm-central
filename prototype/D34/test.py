"""Check every front against its circuit, and that spoiled fronts are refused."""
import json
from copy import deepcopy
from multiprocessing import Pool
from xml.etree import ElementTree

from prototype.shared.contract import require
from .build import CIRCUITS, HERE, front_parts
from .fronts import ZONES, adapter, arrange, evidence


REGISTER = HERE.parent / "shared/instruments.jsonl"
NAMES = {r["id"]: r["name"] for r in map(json.loads, REGISTER.read_text().splitlines()) if "name" in r}


def legends(path):
    view = ElementTree.parse(path)
    require(not view.find(".//*[@id='cable-warning']").text, f"{path}: a lead hides a name")
    return sorted(n.text for n in view.findall("./{*}g/{*}title"))


def check(c, row):
    key = c["key"]
    parts = front_parts(c)
    evidence.verify(HERE, c, row)
    history = json.loads((HERE / row["width_history"]).read_text())
    notes = (HERE / row["comparison"]).read_text()
    require(notes.startswith(f"# {key} {NAMES[key[:4]]}: "), key + " title")
    for layout in row["layouts"]:
        hp, points, intent = arrange(key, layout["id"] == "Play")
        require((layout["hp"], layout["parts"], history[layout["id"]]) == (hp, points, intent), key + " old drawing")
        require({r for path in intent["signal"] for r in path if r in parts} == parts.keys(), key + " signal line")
        require(legends(HERE / layout["plugged"]) == sorted(p["label"] for p in c["controls"]), key + " names")
        marked = set(intent.get("sectors", {"zones": {}})["zones"])
        require(marked == ZONES.keys() & parts.keys(), key + " zone marks")
    for p in c["controls"]:
        require(f"| {p['id']} | {' · '.join([p['label'], *p['states']])} |" in notes, f"{key} {p['id']} missing in notes")
        if p["id"] == "tMINOR":
            require(p["states"] == ["MINOR", "MAJOR"], key + " MINOR stands on top")


def refused(c, change, expected, hp=None):
    c = deepcopy(c)
    chosen, points, intent = deepcopy(arrange(c["key"], False))
    hp = hp or chosen
    change(c, points, intent)
    try:
        report = adapter.diagnose(c, hp, points, intent)
        found = [m["check"] for m in report.failures()] + (["hidden"] if report.warnings else [])
    except ValueError as error:
        found = [str(error)]
    require(any(expected in f for f in found), f"{c['key']}: expected {expected}, got {found}")


def move(ref, **place):
    def change(c, points, intent):
        next(p for p in points if p["control"] == ref).update(place)
        intent["faders"] = adapter.tracks(points)
    return change


def narrow(c, points, intent):
    # Tried by hand for P166: both faders, the numbers and two columns of jacks fit 25 mm, the M3 slot does not.
    for ref, x in {"sROUND": 5.6, "sSTEPS": 17, "bOFFSET": 12.5, "oOUT": 19.5, "oEDGE": 19.5}.items():
        next(p for p in points if p["control"] == ref)["x"] = x


def spoil(circuits):
    refused(circuits["P166-Core"], narrow, "strip", hp=5)
    refused(circuits["P168-Core"], lambda c, p, i: i.update(offsets=[]), "hidden")
    refused(circuits["P168-Core"], move("sTOP", x=27), "reach")
    refused(circuits["P170-B"], move("tMINOR", y=93), "reach")
    refused(circuits["P167-B"], move("tFAIR", x=11.5), "drape")
    refused(circuits["P166-Core"], move("sROUND", rotation=0), "orientation")
    refused(circuits["P169-Core"], lambda c, p, i: i["sectors"]["zones"]["kSTEP"].pop(), "zones")
    refused(circuits["P167-Core"], lambda c, p, i: p.pop(), "placement")
    refused(circuits["P170-Core"], lambda c, p, i: i["signal"].append(["sSWEEP", "brain", "iF-CV"]), "backwards")


if __name__ == "__main__":
    circuits = {c["key"]: c for c in json.loads((CIRCUITS / "records.json").read_text())}
    rows = json.loads((HERE / "records.json").read_text())
    require([r["key"] for r in rows] == list(circuits), "fifteen pairs")
    with Pool() as pool:
        pool.starmap(check, [(circuits[row["key"]], row) for row in rows], chunksize=1)
    spoil(circuits)
    print("30 fronts match their circuits, 9 spoiled ones refused")
