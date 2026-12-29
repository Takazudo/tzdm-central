"""External precision conversion. No executable processing or firmware."""

from prototype.C01.parts import REG

# QFN-80, RP2350 Table 3. Manual selects keep framing independent of SSP word size.
PORTS = {
    "CONV": (1, "SIO output"),
    "RX": (0, "SPI0 RX"),
    "SCLK": (2, "SPI0 SCK"),
    "SYNC": (3, "SIO output"),
    "TX": (11, "SPI1 TX"),
    "DCLK": (10, "SPI1 SCK"),
    "ARM": (6, "SIO output"),
}

CONVERTERS = {
    "sar": (
        "ADS8866IDGSR",
        "VSSOP-10 DGS",
        "SBAS614C",
        "16 bit SAR 100 kSPS",
        "2.7…3.6 V AVDD",
        "296-39885-2-ND",
        "4571642",
        "Pin functions, timing, §9.4.1.1, Figs 43–44 and ordering addendum",
        "1 buffered REF4, 2 AVDD 3V2, 3 bucket, 4/5 GND, 6 CONV, 7 RX, 8 SCLK, 9/10 3V2",
        ["NOTE through input reservoir"],
        {"AVDD": "C1u", "DVDD": "C1u"},
    ),
    "pair": (
        "DAC80502DRXT",
        "WSON-10 DRX",
        "SBAS793A",
        "Dual 16 bit DAC",
        "2.7…5.5 V supply",
        "296-DAC80502DRXTTR-ND",
        "12352213",
        "DRX pin functions, electrical characteristics, gain register and ordering addendum",
        "1 and 3 3V2, 2 DA, 4/5 GND, 6 DCLK, 7 SYNC low true, 8 TX, 9 DB, 10 internal 2.5 V bypass",
        ["TUNED", "ERROR"],
        {"VDD": "C100", "bulk": "C1u", "VREFIO": "C1u"},
    ),
}


def converter(b, name):
    mpn, package, rev, spec, rating, order, index, loc, pins, slots, caps = CONVERTERS[name]
    choice = {
        "manufacturer": "Texas Instruments",
        "mpn": mpn,
        "package": package,
        "suffix": mpn,
        "supplier": "DigiKey",
        "order_code": order,
        "value_spec": spec,
        "tolerance": "See conditioned INL and offset limits",
        "rating": rating,
        "assembly": "unresolved",
        "rationale": "Separate conversion from pot acquisition",
        "gaps": [
            {
                "field": "assembly",
                "consequence": "Process and packing unconfirmed",
                "resolve": "Match suffix with JLCPCB, then Global Sourcing or consignment",
            },
            {
                "field": "dynamic accuracy",
                "consequence": "Unverified conversion during reference and lamp transients",
                "resolve": "Log code residual during full steps, boot and hot operation",
            },
        ],
    }

    def source(maker):
        fields = "manufacturer mpn package " + (
            "suffix value_spec tolerance rating" if maker else "supplier order_code"
        )
        return {
            "id": name + ("TI" if maker else "DK"),
            "authority": "manufacturer" if maker else "supplier",
            "url": "https://www.ti.com/lit/ds/symlink/"
            + (mpn[:7] if name == "sar" else mpn[:8]).lower()
            + ".pdf"
            if maker
            else "https://www.digikey.com/en/products/detail/texas-instruments/" + mpn + "/" + index,
            "revision": rev if maker else "Listing 2026-12-27",
            "locator": loc if maker else "Model, package and tape order code",
            "date": "2026-12-27",
            "conditions": " · ".join(k + "=" + choice[k] for k in fields.split()),
            "verdict": "PASS - primary-source confirmed"
            if maker
            else "CONFIRMED - distributor identity only",
        }

    rails = {k: b.rc(name + k, v, name + " " + k + " to GND", 3.4) for k, v in caps.items()}
    if name == "sar":
        for j in range(2):
            key = "refHold" + str(j)
            b.part(
                key,
                "path",
                "C45783",
                "passive",
                "ADC reference reservoir",
                "REF4 to GND",
                limits=REG["C45783"]["limits"],
                stress=5,
            )
            rails[key] = key
    b.plan["local"].append(
        {
            "id": name,
            "need": {"id": name, "block": "path", "kind": "ic", "role": spec, "terminals": pins},
            "reason": "Independent pitch conversion and dual synchronized reconstruction",
            "test": "Check identity, startup and endpoint codes before enabling outputs",
            "selection": choice,
            "sources": [source(True), source(False)],
            "rails": rails,
            "programming": None,
            "allocation": {
                "instance": name,
                "capacity": len(slots),
                "used": [{"slot": str(i + 1), "function": f} for i, f in enumerate(slots)],
                "unused": [],
                "bypass": list(rails.values()),
            },
        }
    )


def magnet(b):
    for j in range(5):
        b.resistor(
            "ref" + str(j),
            51,
            "GND" if j == 0 else "tap" + str(j),
            "+REF" if j == 4 else "tap" + str(j + 1),
        )
    b.amp("v4", "tap4")
    b.part(
        "refFeed",
        "path",
        "C109318",
        "passive",
        "Reference isolation",
        "v4 to REF4, steady state",
        limits=REG["C109318"]["limits"],
        stress=0.2,
    )
    for j, src in enumerate(["NOTE"] + ["+REF"] * 3 + ["GND"] * 4):
        b.resistor("average" + str(j), 51, src, "mean")
    b.amp("acquire", "mean")
    b.part(
        "charge",
        "path",
        "C105588",
        "passive",
        "SAR isolation",
        "acquire to bucket",
        limits=REG["C105588"]["limits"],
        stress=2,
    )
    b.rc("bucketC", "C1", "bucket to ground", 4)
    for k in CONVERTERS:
        converter(b, k)
    for net, (gpio, function) in PORTS.items():
        b.part(
            "edge" + net,
            "path",
            "C138002",
            "passive",
            "Logic edge damping",
            f"{net} to GP{gpio} ({function})",
            limits=REG["C138002"]["limits"],
            stress=0.5,
        )
        b.resistor(net + "safe", 4 if net == "ARM" else 10, net, "3V2" if net == "SYNC" else "GND", 4)
    pots = ["ROOT", "TRIM", "STICK"] + (["UP", "DOWN"] if b.v == "B" else ["PULL"])
    for j, src in enumerate(pots):
        dest = "ADC" + str(j)
        for i, leg in enumerate([src, "GND"] + (["+REF", "GND"] if src == "TRIM" else [])):
            b.resistor("pot" + src + str(i), 20, leg, dest, 8)
        b.rc(src + "bucket", "C10", dest + " to GND", 4)
        b.part(src + "protect", "path", "C47546", "discrete", "ADC clamp", "1 ground 2 3V2 3 " + dest)
    if b.v == "A":
        b.resistor("snapR", 20, "SNAP", "GP8", 6)
        b.resistor("snapA", 20, "GP8", "low", 4)
        b.resistor("snapB", 10, "low", "GND", 4)
        b.part("snapClamp", "path", "C47546", "discrete", "SNAP input", "1 ground 2 3V2 3 GP8")
    for ch, n in zip("AB", ["TUNED", "ERROR"]):
        b.resistor("monitor" + ch, 10, "D" + ch, "ADC" + str(5 + "AB".index(ch)), 4)
        b.rc("monitorC" + ch, "C1", "ADC" + str(5 + "AB".index(ch)) + " to GND", 4)
        b.resistor(n + "filter", 1, "D" + ch, n + "raw", 4)
        b.rc(n + "C", "C10", n + "raw to ground", 4)
        for i, leg in enumerate(["GND", "GND", "+REF", n + "live"]):
            b.resistor(n + "gain" + str(i), 51, leg, n + "null")
        b.amp(n + "live", n + "raw", n + "null")
        b.mux(n + "live", "ARM", n + "tap")
        b.resistor(n + "mute", "1M", n + "tap", "GND", 10)
        b.amp(n, n + "tap")
    b.number(
        "Input quantum",
        "8 × 4 / 65536",
        488.28125,
        "µV at jack",
        "ADC sees (NOTE + 15)/8 V, 4 V external reference",
    )
    b.number(
        "Output quantum",
        "4 × 2.5 / 65536",
        152.58789,
        "µV",
        "Internal DAC reference, gain 1 and external 4D − 5 V",
    )
    b.number(
        "Settled ideal rounding",
        "1200 × (0.00048828125 + 0.00015258789)/2",
        0.38452,
        "cent",
        "Unity pass. Reference, INL, gain, grid and source errors excluded",
    )
    b.number(
        "SPI0 receive margin",
        "0.45 × 1000/18 − 13.4 − 10",
        1.6,
        "ns",
        "Minimum clock low at 18 MHz less ADS8866 data delay and assumed total host and interconnect delay. Needs timing proof",
    )
    b.number(
        "Conversion schedule",
        "100 − (11 + 20 + 3 × 8 + 10 + 28)",
        7,
        "µs",
        "10 kframes/s, SPI0 conversion and read, processing, SPI1 writes including selects, DAC settling and local ADC scans",
    )
    b.number(
        "ARM during BOOT-only press",
        "3.208 × 4700 / (4700 + 33)",
        3.208 * 4700 / 4733,
        "V",
        "Ideal GP6 high. BOOT loads QSPI_SS only. Both output switches can remain on",
    )
    b.number(
        "ARM reset leakage screen",
        "120 µA × 4700 Ω × 1.01",
        0.56964,
        "V",
        "Illustrative A2 leakage from RP2350-E9, not a bound. Verify ARM ≤0.8 V when GP6 releases",
    )
    b.number(
        "Played note",
        "1.03 + 0.5 × (1 − 1.03)" if b.v != "B" else "1.03 + 0.25 × (1 − 1.03)",
        1.0225 if b.v == "B" else 1.015,
        "V",
        "Semitone grid, zero origin, target 1 V. A samples target before bend, B uses DOWN",
    )
