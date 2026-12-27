"""Independent capacity and signal obligations for the travel family."""

from collections import Counter
from math import ceil


def verify(row):
    n = int(row["key"][1:4])
    a, b = [row["key"].endswith("-" + k) for k in "AB"]
    stages = {126: 7, 127: 6, 128: 5, 129: 5, 130: 8}[n]
    parked = n == 127 and b
    controls = {x["id"]: x for x in row["controls"] + row["supplemental"]}
    p = row["population"]
    needs = {x["id"]: x for x in p["needs"]}
    catalog = {i: l for l in p["lines"] for i in l["instances"]}
    count = Counter(x["mpn"] for x in catalog.values())
    slots = Counter()
    for ic in p["channels"]:
        slots[catalog[ic["instance"]]["mpn"]] += len(ic["used"])
        assert ic["bypass"] and len(ic["used"]) + len(ic["unused"]) == ic["capacity"]
    # The gate pulls can source nearly zero. Their presence cannot discharge
    # the separate regulator obligation, even though the MPN is identical.
    gates = inputs = sum(k.startswith("i") for k in controls)
    gates -= int(n in (128, 130))
    assert ("logicPreload" in needs) == (n != 126)
    if n != 126:
        preload = catalog["logicPreload"]
        assert preload["instances"] == ["logicPreload"]
        assert preload["board_role"] == "Rear" and preload["order_code"] == "C99782"
        assert preload["mpn"] == "RC0603FR-074K7L"
        assert needs["logicPreload"]["block"] == "rack"
        assert "logic.ic pin 1 (+5 V) to ground" in needs["logicPreload"]["terminals"]
        assert sum(l["description"] == "regulator minimum load" for l in p["lines"]) == 1
        assert sum(x["role"] == "collector pull-up" for x in needs.values()) == gates
        results = {c["subject"]: c["result"] for c in row["calculations"]}
        assert 1 <= results["Regulator minimum output load"] <= 4.75 / 4.794 + 4.75 / 30.6 + 1e-5
        assert (gates + 1) * 5.25 / 4.606 + 5.25 / 29.4 <= results["Regulator maximum output load"] <= 40
        assert abs(results["Regulator input budget"] - (10.68 + 1.14 * (gates + 1))) < 1e-6
        assert results["Minimum pin 8 voltage"] >= 7
        assert results["Regulator junction screen"] < 125
        assert max(results[k] for k in ("Preload dissipation", "Logic filter dissipation")) < 80
    if row["key"] == "P130-B":
        # The source switch maps up to a high through the 10 kΩ pull.
        # A well-formed pair of distinct captions can still mean the opposite.
        rev = controls["tREV"]
        assert rev["states"] == ["REV", "FWD"] and rev["normal"].startswith("FWD ")
        assert rev["instance"] == "tREV.panel"
        assert "1 ground, 3 isolated" in needs[rev["instance"]]["terminals"]
    assert count["RP2354B"] == int(n != 126)
    assert count["CD4029BM96"] == int(n == 126)
    assert count["SN74HC138PWR"] == 2 * int(n == 126)
    assert count["SN74HC74PWR"] == int(n == 126) * (1 + a + b)
    assert count["74HC4051PW,118"] == int(n in (126, 129))
    assert count["TMUX6112PWR"] == ceil(stages * (1 + parked) / 4)
    assert slots["TMUX6112PWR"] == stages * (1 + parked)
    assert count["PTL30-10R0-103B2"] == stages
    assert count["APG1005SEC/E-T"] == 2 * int(n == 126)
    knobs = sum(k.startswith("k") for k in controls)
    analog = int(n in (128, 130))
    outputs = sum(k.startswith("o") for k in controls)
    assert count["HYCW-PJ301CM-146B"] == inputs + outputs
    assert slots["LM393BIPWR"] == inputs - analog
    assert slots["OPA4197IPWR"] == 1 + stages + knobs + analog + outputs + 2 * int(n in (128, 129) and b)
    assert count["2MS1T1B1M2QES-5"] == sum(k.startswith("t") for k in controls)
    assert count["PTV09A-4025F-B104"] == knobs
    for i in range(1, stages + 1):
        assert f"sV{i}LED" in needs
        for prefix in ("S", "P") if parked else ("S",):
            assert all(prefix + str(i) + s in needs for s in ("Limit", "Off"))
    assert len(needs) == p["fitted"] == len(catalog)
    assert len(p["links"]) * 2 == sum(x["kind"] == "mate" for x in needs.values())
    assert all("GND" in x["signals"] for x in p["links"])
