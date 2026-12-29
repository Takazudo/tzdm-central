"""Exercise the real plugin with independent fixture identities, never product records."""
import json
import sys
import tempfile
from copy import deepcopy
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import require
from prototype.shared.fixtures import fixture
from prototype.shared.groups import artifacts

api = run_path(str(HERE / "validate.py"))
expand = api["expand"]
validate = api["validate_group"]
boards = dict(panel="front", supply="rear")
analog = dict(version=1, calls=[
    dict(recipe="power", block="supply", id="rack"),
    dict(recipe="input", block="panel", id="pitch", control="iNOTE"),
    dict(recipe="cv", block="panel", id="send", control="oCV"),
    dict(recipe="stack", block="panel", other="supply", id="rails", signals=["VCC", "VEE", "GND"])
], local=[], extras=[
    dict(id="nuts", category="finish", description="Black and red jack nut and washer sets",
         controls=["iNOTE", "oCV"], qty=2)])
processor = dict(version=1, calls=[
    dict(recipe="power", block="supply", id="rack"),
    dict(recipe="processor", block="supply", id="cpu"),
    dict(recipe="toggle", block="panel", id="mode", control="tMODE"),
    dict(recipe="stack", block="panel", other="supply", id="bus", signals=["3V2", "GND", "MODE"])
], local=[], extras=[
    dict(id="probe", category="lead", description="SWD service lead", controls=[], qty=1)])
for plan in [analog, processor]:
    plan["extras"].extend([
        dict(id="plate", category="mechanical", description="3U panel", controls=[], qty=1),
        dict(id="power", category="lead", description="Keyed ribbon", controls=[], qty=1),
        dict(id="posts", category="mechanical", description="12 mm threaded posts", controls=[], qty=2),
        dict(id="screws", category="mechanical", description="Stack screws", controls=[], qty=4)])


def build(key, plan):
    result = expand(plan, boards, key+".csv")
    identity = dict(key=key, family="test", controls=[c for c in result["front"] if not c.startswith("extra-")], delta=dict(add=[], remove=[]))
    row, _ = fixture(identity)
    pop = result["population"]
    row.update(population=pop, sources=result["sources"], supplemental=[])
    if "extra-clip" in result["front"]:
        row["supplemental"].append(dict(row["controls"][0], id="extra-clip", role="indicator"))
    for c in row["controls"] + row["supplemental"]:
        c.update(block="panel", instance=result["front"][c["id"]], label=c["id"][1:],
                 normal=result["normals"].get(c["id"], "inactive during reset"))
    row["behavior"]["processing"] = None
    if key == "switch":
        row["behavior"]["processing"] = "1 kHz sampling, eight equal observations, reset to low"
        row["controls"][0]["states"] = ["closed selects slow", "open selects fast"]
    for b, block in zip(boards, row["diagram"]["blocks"]):
        block.update(id=b, board=boards[b], instances=[n["id"] for n in pop["needs"] if n["block"] == b])
    row["diagram"]["edges"] = [
        dict(source="panel" if s == "MODE" else "supply", destination="supply" if s == "MODE" else "panel",
             signal=s, kind="logic" if s == "MODE" else "power", output=s, input=s, link=link["id"])
        for link in pop["links"] for s in link["signals"]]
    check_circuit(row, identity)
    return row


negative = []


def reject(label, run, match):
    try:
        run()
    except ValueError as exc:
        require(match in str(exc), f"{label}: unexpected failure {exc}")
        negative.append(label)
        return
    raise AssertionError("accepted " + label)


def drop(row, ref):
    """Remove every rollup trace, including quantity. The obligation must survive."""
    pop = row["population"]
    pop["needs"] = [n for n in pop["needs"] if n["id"] != ref]
    for b in row["diagram"]["blocks"]:
        if ref in b["instances"]:
            b["instances"].remove(ref)
    for line in pop["lines"]:
        if ref in line["instances"]:
            line["instances"].remove(ref)
            line["qty"] -= 1
    for a in pop["channels"]:
        if ref in a["bypass"]:
            a["bypass"].remove(ref)
    pop["lines"] = [x for x in pop["lines"] if x["qty"]]
    pop["fitted"] -= 1


def line(row, ref):
    return next(x for x in row["population"]["lines"] if ref in x["instances"])


def exercise():
    documented = (HERE/"README.md").read_text(encoding="utf-8").split("```json")[1].split("```")[0]
    require(json.loads(documented) == analog, "precision request drift")
    a, p = build("precision", analog), build("switch", processor)
    mixed = deepcopy(analog)
    for op, control in [("logic", None), ("threshold", None), ("gate", "iCLK"), ("pulse", None),
                        ("reference", None), ("knob", "kAMT"), ("slider", "sLEVEL"),
                        ("signed", "bDEPTH"), ("audio", "oMIX"), ("lamp", "extra-clip")]:
        call = dict(recipe=op, id=op, block="panel")
        if control:
            call["control"] = control
        mixed["calls"].append(call)
    mixed["extras"].append(dict(id="rod", category="finish", qty=1, controls=["extra-clip"],
                                description="Printed clip light guide"))
    m = build("mixed", mixed)
    plans = dict(precision=analog, switch=processor, mixed=mixed)
    require([r["population"]["fitted"] for r in (a, p, m)] == [20, 65, 68], "fixture totals")
    require(len(a["population"]["channels"]) == 1 and a["population"]["fitted"] == 20,
            "analog count")
    require([len(x["used"]) for x in m["population"]["channels"] if x["instance"].startswith("pool.front.amp")]
            == [4, 3], "quad packing")
    cpu = next(x for x in p["population"]["channels"] if x["instance"] == "cpu.processor")
    require(len(cpu["bypass"]) == 18, "14 supply pins plus four reservoirs")
    require(line(p, "cpu.swd")["qty"] == 1 and line(p, "cpu.processor")["qty"] == 1, "SWD access")
    with tempfile.TemporaryDirectory() as root:
        d = Path(root)
        (d/"recipes.json").write_text(json.dumps(plans))
        for row in (a, p, m):
            (d/row["analysis"]).write_text("Fixture only")
            (d/row["diagram"]["drawing"]).write_text("Fixture only")
            (d/row["population"]["csv"]).write_text(api["expanded_csv"](row), encoding="utf-8")
            artifacts(d, row)
            require("Physical hold" in api["table"](row), "visible table")
        validate(d, [a, p, m], [])
        path = d/a["population"]["csv"]
        path.write_text(path.read_text().replace("C155248", "C0000"))
        reject("CSV device drift", lambda: validate(d, [a, p, m], []), "CSV drift")

    def bad(row, label, mutate, reason):
        copy = deepcopy(row)
        mutate(copy)
        reject(label, lambda: api["reconcile"](copy, plans[row["key"]]), reason)

    for row, ref in [(m, "gate.pull"), (a, "pool.front.amp.1.VEE"), (p, "cpu.pull"),
                     (p, "cpu.processor.IO5"), (p, "cpu.swd"), (p, "cpu.clock"), (m, "slider.reverse"), (m, "lamp.window.VEE")]:
        bad(row, "missing "+ref, lambda x: drop(x, ref), "missing or changed "+ref)
    bad(a, "channel reuse", lambda x: x["population"]["channels"][0]["used"][1].update(slot="1/2/3"), "slot")
    bad(a, "parked slot missing", lambda x: x["population"]["channels"][0]["unused"].pop(), "capacity")
    bad(a, "mismatched role", lambda x: x["controls"][1].update(role="continuous"), "role")
    bad(a, "duplicate assembly", lambda x: line(x, "pitch.load")["instances"].append("pitch.load"), "duplicate")
    bad(a, "missing mate", lambda x: x["population"]["links"].clear(), "connector pairs")
    bad(a, "wrong mate", lambda x: line(x, "rails.socket").update(mpn="plug"), "changed L")
    bad(a, "stock only", lambda x: line(x, "pitch.load").update(evidence=["src-rc0603fr-071ml-jlcpcb"]),
        "stock-only")
    bad(a, "supplier code mismatch", lambda x: line(x, "pitch.load").update(order_code="C99782"),
        "changed L")
    bad(a, "empty input", lambda x: x["controls"][0].update(normal="open"), "normal")
    bad(a, "rated part", lambda x: line(x, "send.limit").update(rating="0.25 W"), "changed L")
    bad(p, "no processing", lambda x: x["behavior"].update(processing=None), "processor requirements")
    oversized = deepcopy(analog)
    oversized["calls"][-1]["signals"].append("CLOCK")
    reject("mate over capacity", lambda: expand(oversized, boards, "a.csv"), "contacts")
    lost_mode = deepcopy(processor)
    lost_mode["calls"][-1]["signals"].remove("MODE")
    reject("processor missing MODE", lambda: expand(lost_mode, boards, "p.csv"), "missing crossing MODE")
    duplicate = deepcopy(analog)
    duplicate["calls"].append(dict(recipe="power", block="supply", id="extra"))
    reject("double overhead", lambda: expand(duplicate, boards, "a.csv"), "overhead")
    limit = api["recipes"]["ev"]["screen"]
    reject("R over power", lambda: limit(dict(ohm=1000, W=.5, pct=1, V=200), 24), "power derating")
    reject("C over voltage", lambda: limit(dict(V=10), 12), "voltage derating")
    reject("L saturation", lambda: limit(dict(I=1, peak=1), [.2, .95]), "coil derating")
    local = deepcopy(analog)
    spec, refs, gaps = api["recipes"]["ev"]["candidate"]("C14663")
    extra = dict(id="filter", reason="Compare local filtering on a slow control",
                 test="Reject droop above 1 percent after 10 ms",
                 need=dict(id="filter", block="panel", role="control filter", kind="passive",
                           terminals="local reference to return"),
                 limits=dict(V=50), stress=5, sources=refs, selection=dict(**spec, gaps=gaps))
    local["local"].append(extra)
    more = expand(local, boards, "a.csv")
    require(more["population"]["fitted"] == 21, "local addition")
    # The same known part cannot silently acquire a different voltage limit.
    extra["limits"]["V"] = 100
    reject("local rating override", lambda: expand(local, boards, "a.csv"), "passive limits")
    extra["limits"]["V"] = 50
    extra["selection"]["gaps"].clear()
    reject("unresolved route without reason", lambda: expand(local, boards, "a.csv"), "assembly gap")
    extra["selection"].update(assembly="standard", rationale="Proposed standard assembly in test only")
    sourced = expand(local, boards, "a.csv")
    require(not sourced["population"]["lines"][-1]["gaps"], "source acceptance")
    extra["sources"] = [s for s in refs if s["authority"] != "manufacturer"]
    reject("no manufacturer support", lambda: expand(local, boards, "a.csv"), "primary")
    changed = deepcopy(analog)
    changed["calls"][1].update(normal="buffered CLK", reason="Pass the incoming clock when empty")
    require(expand(changed, boards, "c.csv")["normals"]["iNOTE"] == "buffered CLK", "explicit normal")
    changed["calls"][1].pop("reason")
    reject("unexplained normal", lambda: expand(changed, boards, "c.csv"), "reason")
    run_path(str(HERE / "test_review.py"))["exercise_review"](api, reject, drop, line)
    print("PASS · fixture totals", {x["key"]: x["population"]["fitted"] for x in (a,p,m)})
    print("PASS ·", len(negative), "negative checks:", ", ".join(negative))
    print("Proposal accounting only. Physical hold. Hardware tests NOT RUN.")


if __name__ == "__main__":
    exercise()
