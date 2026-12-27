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
    inputs = sum(k.startswith("i") for k in controls)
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
