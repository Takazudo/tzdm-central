"""Reconciled negative fixtures for the real group plugin. No persistent study data."""
import json
import tempfile
from copy import deepcopy
from pathlib import Path

from prototype.shared.contract import catalog, require
from prototype.shared.fixtures import fixture
from prototype.shared.groups import load_group

BOARDS = {"panel": "front", "supply": "rear"}
OPS = dict(i="input", o="cv", s="slider", k="knob", b="signed", t="toggle")


def fragment(api, ref, code, kind, terminals, **fields):
    selection, sources, gaps = api["candidate"](code)
    need = dict(id=ref, block="supply", role=ref, kind=kind, terminals=terminals)
    return dict(id=ref, need=need, selection=dict(**selection, gaps=gaps), sources=sources,
                reason="Isolate the test channel", test="Reject a 1 mV step on the return",
                **fields)


def package(api, cpu):
    code = "C39843328" if cpu else "C2057327"
    rails = api["recipes"]["processor_bypass"]() if cpu else {"VCC": ("C14663", 12), "VEE": ("C14663", 12)}
    contacts = {rail: "cap"+rail for rail in rails}
    slots = ["1"] if cpu else ["1/2/3", "7/6/5", "8/9/10", "14/13/12"]
    allocation = dict(instance="part", capacity=len(slots), bypass=list(contacts.values()),
                      used=[dict(slot=slots[0], function="scan" if cpu else "sense")],
                      unused=[dict(slot=s, function="grounded follower") for s in slots[1:]])
    local = [fragment(api, "part", code, "ic", "local test package", allocation=allocation,
                      rails=contacts, programming="service" if cpu else None)]
    for rail, (cap, volts) in rails.items():
        local.append(fragment(api, contacts[rail], cap, "passive", rail+" to return", stress=volts,
                              limits=deepcopy(api["recipes"]["PARTS"][cap]["limits"])))
    if cpu:
        local.append(fragment(api, "service", "C41417360", "other", "SWCLK GND SWDIO"))
    return local


def sample(api, identity):
    calls = [dict(id="rack", recipe="power", block="supply"),
             dict(id="ref", recipe="reference", block="panel")]
    signals = ["VCC", "VEE", "GND"]
    toggles = [c[1:] for c in identity["controls"] if c.startswith("t")]
    if toggles:
        calls.append(dict(id="cpu", recipe="processor", block="supply"))
        signals.extend(["3V2", *toggles])
    for c in identity["controls"]:
        calls.append(dict(id=c, recipe=OPS[c[0]], control=c, block="panel"))
    for i in range(0, len(signals), 3):
        calls.append(dict(id="link"+str(i), recipe="stack", block="panel",
                          other="supply", signals=signals[i:i+3]))
    key = identity["key"]
    local = package(api, key == "P002-Core") if key in ("P001-Core", "P002-Core") else []
    plan = dict(version=1, calls=calls, extras=[], local=local)
    out = api["expand"](plan, BOARDS, key+".csv")
    row, _ = fixture(identity)
    row.update(population=out["population"], sources=out["sources"], supplemental=[])
    row["behavior"]["processing"] = "Sample at 1 kHz and reset to zero" if toggles or key == "P002-Core" else None
    for c in row["controls"]:
        name = c["id"]
        c.update(label=name[1:], block="panel", instance=out["front"][name],
                 normal=out["normals"].get(name, "idle"))
    for key, block in zip(BOARDS, row["diagram"]["blocks"]):
        block.update(id=key, board=BOARDS[key],
                     instances=[n["id"] for n in row["population"]["needs"] if n["block"] == key])
    row["diagram"]["edges"] = [
        dict(source="panel" if s in toggles else "supply", destination="supply" if s in toggles else "panel",
             signal=s, input=s, output=s, link=link["id"], kind="logic" if s in toggles else "power")
        for link in row["population"]["links"] for s in link["signals"]]
    return row, plan


def exercise_review(api, reject, drop, line):
    parts = api["recipes"]["PARTS"]
    require(len(parts) == 59 and sum(not any(s["verdict"].startswith("PASS") for s in p["sources"])
                                     for p in parts.values()) == 11, "candidate evidence counts")
    for code in parts:
        fields, sources, gaps = api["candidate"](code)
        model = dict(id="probe", board_role="test", description="identity check", instances=["item"],
                     controls=[], qty=1, evidence=[s["id"] for s in sources], gaps=gaps, **fields)
        api["recipes"]["ev"]["evidence"](model, sources)
    for v, inductance, rms, peak in [(11.3, 4.7, .30370, .59669), (11.3, 3.76, .37214, .72086),
                                      (12, 3.76, .38549, .74483)]:
        a, b = api["recipes"]["buck_current"](v, inductance)
        require(abs(a-rms) < .00001 and abs(b-peak) < .00001, "buck current")
    data = catalog()
    items = {k: sample(api, identity) for k, identity in data[1].items() if identity["circuit_group"] == "C01"}
    require(len(items) == 15, "synthetic group size")
    require(any("0.39 A RMS" in n["terminals"] for n in items["P001-A"][0]["population"]["needs"]
                if n["id"] == "cpu.coil"), "screened buck load")
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        d = root/"C01"
        d.mkdir()
        tool = root/"circuit-tools"
        tool.mkdir()
        # The temporary group runs the actual plugin, without creating a group in the checkout.
        path = Path(__file__).resolve().with_name("validate.py")
        (tool/"validate.py").write_text(f"import runpy\nvalidate_group = runpy.run_path({str(path)!r})['validate_group']\n")
        (d/"analysis.md").write_text("synthetic")
        (d/"diagram.svg").write_text("synthetic")

        def submit(key=None, replacement=None):
            batch = items.copy()
            if key:
                batch[key] = replacement
            rows = [r for r, _ in batch.values()]
            (d/"records.json").write_text(json.dumps(rows))
            (d/"recipes.json").write_text(json.dumps({k: p for k, (_, p) in batch.items()}))
            for row in rows:
                (d/row["population"]["csv"]).write_text(api["expanded_csv"](row), encoding="utf-8")
            load_group(root, data, "C01", fixtures=True)

        submit()
        core, cpu = "P001-Core", "P002-Core"

        def bad(key, label, change, reason):
            row, plan = deepcopy(items[key])
            change(row, plan)
            reject(label, lambda: submit(key, (row, plan)), key + ": " + reason)

        def missing_cap(row, plan):
            part = plan["local"][0]
            rail = next(reversed(part["rails"]))
            ref = part["rails"].pop(rail)
            plan["local"] = [x for x in plan["local"] if x["id"] != ref]
            # Plan and population are independent JSON objects after serialization.
            drop(row, ref)
            for index, group in enumerate(row["population"]["lines"], 1):
                group["id"] = f"L{index:04}"
            part["allocation"]["bypass"] = list(part["rails"].values())

        def slot(row, plan):
            plan["local"][0]["allocation"]["unused"][0]["slot"] = "3/2/1"
            row["population"]["channels"][-1]["unused"][0]["slot"] = "3/2/1"

        def swap(row, plan, ref, code, sources_only=False):
            x = next(x for x in plan["local"] if x["id"] == ref)
            fields, sources, gaps = api["candidate"](code)
            target = line(row, ref)
            if not sources_only:
                target.update(**fields, gaps=gaps)
                x["selection"] = dict(**fields, gaps=gaps)
            x["sources"] = sources
            target["evidence"] = [s["id"] for s in sources]
            used = {s for item in row["population"]["lines"] for s in item["evidence"]}
            pool = {s["id"]: s for s in row["sources"] + sources}
            row["sources"] = [v for k, v in pool.items() if k in used]

        def spoof(row, plan):
            x = plan["local"][1]
            x["limits"]["V"] = 500
            x["stress"] = 100
            for y in (x["selection"], line(row, "capVCC")):
                y.update(supplier="jlcpcb", rating="500 V")
            n = next(n for n in row["population"]["needs"] if n["id"] == "capVCC")
            n["terminals"] = "VCC to return · screened at 100 V"

        def shorten(row, plan):
            for y in (plan["local"][0]["selection"], line(row, "part")):
                y.update(mpn="OPA4197", order_code="C205", gaps=[], assembly="standard")

        def disconnect(row, plan, remove):
            call = next(c for c in plan["calls"] if c["recipe"] == "stack" and remove in c["signals"])
            signals = [s for s in call["signals"] if s != remove]
            call["signals"] = signals
            link = next(x for x in row["population"]["links"] if x["id"] == call["id"])
            link["signals"] = signals
            for n in row["population"]["needs"]:
                if n["id"] in (link["first"], link["second"]):
                    n["terminals"] = " / ".join(signals + ["NC"]*(3-len(signals)))
            diagram = row["diagram"]
            diagram["edges"] = [e for e in diagram["edges"] if e["signal"] != remove]

        def reverse_mode(row, plan):
            edge = next(e for e in row["diagram"]["edges"] if e["signal"] == "TIE1")
            edge["source"], edge["destination"] = edge["destination"], edge["source"]

        def vcc_only(row, plan):
            disconnect(row, plan, "VEE")
            disconnect(row, plan, "GND")

        def false_claim(row, plan):
            # Alter only the documented claim, keeping its source ID and URL.
            for src in [*plan["local"][0]["sources"], *row["sources"]]:
                if src["id"] == "src-rp2354b-ds":
                    src["conditions"] = "RP2354B · C39843328 · unverified substitute"

        bad(core, "one quad rail", missing_cap, "part: package supply bypass")
        bad(core, "reordered pins", slot, "part: noncanonical package slots")
        bad(core, "wrong passive evidence", lambda r,p: swap(r,p,"capVCC","C105578",True),
            "C14663: source claim mismatch")
        bad(core, "supplier alias", spoof, "capVCC: changed passive limits")
        bad(core, "partial order identity", shorten, "registered source on unrelated part")
        bad(cpu, "incomplete processor bypass", missing_cap, "part: package supply bypass")
        bad(cpu, "pushbutton programmer", lambda r,p: swap(r,p,"service","C318884"), "part: programming connector")
        bad(cpu, "local processing omitted", lambda r,p: r["behavior"].update(processing=None),
            "processor requirements")
        bad(core, "VCC alone", vcc_only, "missing crossing GND")
        bad("P001-A", "reversed control", reverse_mode, "missing crossing TIE1")
        bad(cpu, "rewritten primary claim", false_claim, "C39843328: source claim mismatch")
        for signal in ("VCC", "VEE", "GND", "3V2", "TIE1"):
            bad("P001-A", "lost "+signal, lambda r,p: disconnect(r,p,signal), "missing crossing "+signal)
    print("PASS · synthetic C01, 15 complete F records with matching plans and CSVs, 59 candidate identities")
