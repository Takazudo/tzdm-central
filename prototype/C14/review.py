"""Independent checks on the generated obligations, CSV and calculated limits."""

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def terminal(needs, csv, key):
    text = needs[key]["terminals"]
    assert text == csv[key]["terminals"], key
    return text.split(" · ")[0]


def check_guard(needs, csv, results):
    owner = HERE.parents[1] / ".claude/skills/component-vishay-ss14-e3-61t/pin-map.json"
    pins = json.loads(owner.read_text())["pin_maps"][0]["pins"]
    assert {p["symbol_pin"]: p["name"] for p in pins} == {"1": "K", "2": "A"}
    assert csv["negativeGuard"]["mpn"] == "SS14-E3/61T"
    assert csv["negativeGuard"]["order_code"] == "C47460"
    guard = terminal(needs, csv, "negativeGuard")
    assert guard == "1 K (band) GND, 2 A VEE"
    cathode, anode = [part.split()[-1] for part in guard.split(", ")]
    rails = {"GND": 0, "VEE": -11.3}
    assert rails[anode] - rails[cathode] == results["Missing-rail clamp bias"] < 0
    rails["VEE"] = 0.6
    assert rails[anode] - rails[cathode] > 0


def check_ports(needs, csv, variant):
    # RP2350 Table 3, F1 SPI and F5 manual signals. GP7 is GRID, GP8 is SNAP in A.
    pins = {7} if variant != "A" else {7, 8}
    for net, number, function in [
        ("RX", 0, "SPI0 RX"),
        ("CONV", 1, "SIO output"),
        ("SCLK", 2, "SPI0 SCK"),
        ("SYNC", 3, "SIO output"),
        ("ARM", 6, "SIO output"),
        ("DCLK", 10, "SPI1 SCK"),
        ("TX", 11, "SPI1 TX"),
    ]:
        assert number not in pins
        pins.add(number)
        assert terminal(needs, csv, "edge" + net) == f"{net} to GP{number} ({function})"


def check_service(needs, csv, behavior, results):
    assert terminal(needs, csv, "cpu.BOOTR") == "BOOT to service button"
    assert terminal(needs, csv, "cpu.RUNR") == "RUN to service button"
    assert terminal(needs, csv, "cpu.pull") == "3V2 to RUN 35"
    assert terminal(needs, csv, "ARMsafe") == "ARM to GND"
    for key, code in [("cpu.BOOTR", "C106235"), ("edgeARM", "C138002"), ("ARMsafe", "C99782")]:
        assert csv[key]["order_code"] == code
    assert "BOOT alone does not mute" in behavior["reset"]
    assert "Reset or BOOT deasserts ARM" not in behavior["reset"]
    assert "RUN low" in behavior["reset"] and "BOOTSEL" in behavior["reset"]
    # BOOT loads a different pin. A driven GP6 remains high even during the press.
    high = 3.208 * 4700 / (4700 + 33)
    assert math.isclose(high, results["ARM during BOOT-only press"], abs_tol=0.00001)
    assert high > 2.0
    assert 4700 * 1.01 + 33 * 1.01 < 8200
    low = 120e-6 * 4700 * 1.01
    assert math.isclose(low, results["ARM reset leakage screen"]) and low < 0.8
    assert 120e-6 * 10000 > 0.8
    assert 3.4 * 1010 / (9900 + 1010) < 0.8  # RUN divider, external pull only


def check_schedule(
    results,
    *,
    adc_clocks=16,
    dac_clocks=24,
    host_ns=10,
    extra_us=0,
    conversion_us=9.25,
    sync_high_us=1,
    guard_us=0.25,
):
    peripheral = 12 * 84 / (7 * 2 * 2)
    assert peripheral == 36 and peripheral <= 48
    sar, dac = peripheral / 2, peripheral / 8
    assert 16 <= sar <= 66.6 and dac <= 50
    half_min = 0.45 * 1000 / sar
    residual = half_min - 13.4 - host_ns
    assert residual > 0 and math.isclose(residual, results["SPI0 receive margin"])
    assert half_min + 3 - host_ns > 0
    assert conversion_us > 8.8 and guard_us * 1000 > 12.3 + host_ns
    assert adc_clocks == 16 and conversion_us + guard_us + adc_clocks / sar < 11
    assert (100 - 11) > max(1.2, 0.020)
    assert 500 / dac > max(9, 5, 10)
    assert guard_us * 1000 > max(13, 10, 15) and sync_high_us * 1000 > 160
    assert dac_clocks == 24 and 2 * guard_us + dac_clocks / dac + sync_high_us < 8
    remaining = 100 - (11 + 20 + 3 * 8 + 10 + 14 * 2 + extra_us)
    assert remaining > 0 and remaining == results["Conversion schedule"]


def reject(fn, *args, **kwargs):
    try:
        fn(*args, **kwargs)
    except AssertionError:
        return
    raise AssertionError(f"{fn.__name__} accepted a damaged proposal")


def regressions(record, needs, entries):
    csv = {e["instance"]: e for e in entries}
    results = {c["subject"]: c["result"] for c in record["calculations"]}

    def changed(key, value):
        # Change both exports so a simple equality check cannot catch the mutation.
        return tuple({**data, key: {**data[key], "terminals": value}} for data in [needs, csv])

    if record["key"].startswith("P070"):
        check_guard(needs, csv, results)
        reject(check_guard, *changed("negativeGuard", "1 K (band) VEE, 2 A GND"), results)
    if record["key"].startswith("P069"):
        variant = record["key"].split("-")[1]
        check_ports(needs, csv, variant)
        for key, pin in [("RX", 1), ("TX", 4), ("DCLK", 5)]:
            old = terminal(needs, csv, "edge" + key)
            wrong = old.split("GP")[0] + f"GP{pin} " + old.split(" ", 3)[3]
            reject(check_ports, *changed("edge" + key, wrong), variant)
        check_schedule(results)
        reject(check_schedule, results, host_ns=11.6)
        reject(check_schedule, results, host_ns=2000 / 48)
        reject(check_schedule, results, adc_clocks=15)
        reject(check_schedule, results, dac_clocks=23)
        reject(check_schedule, results, extra_us=8)
        reject(check_schedule, results, conversion_us=8.5)
        reject(check_schedule, results, sync_high_us=0.125)
        reject(check_schedule, results, guard_us=0.01)
        check_service(needs, csv, record["behavior"], results)
        reject(check_service, needs, csv, {"reset": "Reset or BOOT deasserts ARM"}, results)
        reject(
            check_service,
            needs,
            {**csv, "ARMsafe": {**csv["ARMsafe"], "order_code": "C98220"}},
            record["behavior"],
            results,
        )
