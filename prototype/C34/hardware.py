"""Shared kit of group 34: rack services, converters, clamped scans and gate stages."""

from prototype.C01.parts import REG, Build
from prototype.C09.parts import Circuit
from prototype.C14.magnet import converter

from .engines import pitch_budget

READ = "2026-12-31"
SCAN_PIN = 40
PORTS = {
    "CONV": (1, "SIO output"),
    "RX": (0, "SPI0 RX"),
    "SCLK": (2, "SPI0 SCK"),
    "SYNC": (3, "SIO output"),
    "TX": (11, "SPI1 TX"),
    "DCLK": (10, "SPI1 SCK"),
}
LOGIC = {
    "and": (
        "SN74HC08PWR", "TSSOP-14 (PW)", "C7642", "SCLS081J", "sn74hc08", "Quad 2-input AND",
        "p3 pin functions, p4 supply range and p1 package table",
        "A/B/Y. 14 5V 7 GND", "1/2/3 4/5/6 9/10/8 12/13/11", "Both inputs grounded, Y open",
    ),
    "latch": (
        "SN74HC573APWR", "TSSOP-20 (PW)", "C6759", "SCLS147G", "sn74hc573a", "Octal transparent latch",
        "p3 pin functions, function table, supply range and package addendum",
        "D/Q. 20 5V 10 GND 1 /OE to GND 11 LE", "2/19 3/18 4/17 5/16 6/15 7/14 8/13 9/12",
        "D grounded, Q open",
    ),
}
THERMAL = {
    "ptc": (
        "Vishay", "TFPT0603L1001FV", "0603", "1k 1% 4110 ppm/K", "1%", "30 V 0.075 W", "C143724",
        ("https://www.vishay.com/docs/33017/tfpt.pdf", "33017 15-Apr-2026",
         "p1 quick reference data, p2 part number key, p3 resistance against temperature"),
        "https://jlcpcb.com/partdetail/C143724",
        dict(ohm=1000, pct=1, W=0.075, V=30),
    ),
    "pad": (
        "YAGEO", "RT0603BRD07300RL", "0603", "300 Ω 0.1%", "0.1%", "75 V 0.1 W", "C705763",
        None, "https://jlcpcb.com/partdetail/C705763", dict(ohm=300, pct=0.1, W=0.1, V=75),
    ),
}


def claim(fields, maker):
    keys = "manufacturer mpn package " + (
        "suffix value_spec tolerance rating" if maker else "supplier order_code"
    )
    return " · ".join(k + "=" + fields[k] for k in keys.split())


def identity(maker, mpn, package, spec, tolerance, rating, supplier, code, why):
    return dict(
        manufacturer=maker, mpn=mpn, suffix=mpn, package=package, value_spec=spec,
        tolerance=tolerance, rating=rating, supplier=supplier, order_code=code,
        assembly="unresolved", rationale=why,
        gaps=[dict(field="assembly", consequence="No assembly commitment for " + mpn,
                   resolve="Check " + code + " with JLCPCB, then Global Sourcing, then consignment")],
    )


def source(key, maker, url, revision, locator, fields, date=READ):
    return dict(
        id="g34-" + key + ("-maker" if maker else "-order"),
        authority="manufacturer" if maker else "supplier", url=url, revision=revision, locator=locator,
        date=date, conditions=claim(fields, maker),
        verdict="PASS - primary-source confirmed" if maker else "CONFIRMED - distributor identity only",
    )


class Study(Circuit):
    """One instrument. `brain` holds the processor and converters, `path` the analog signal."""

    def __init__(self, ident):
        Build.__init__(self)
        self.idx, self.v = int(ident["key"][1:4]), ident["key"].split("-")[1]
        self.ident, self.math = ident, []
        self.special = {"cell": [], "product": []}
        ids = ident["controls"]
        self.digital = self.idx != 168
        self.gates = [c[1:] for c in ids if c in ("iCLK", "iTRIG", "iHIT", "iLATCH")]
        self.toggles = [c[1:] for c in ids if c[0] == "t"]
        events = self.gates + [c for c in ids if c in ("oEDGE", "oUPPER", "oLOWER", "oMOVE")]
        self.need_cref = bool(events)
        self.need_5v = bool(events) or not self.digital
        self.block(
            "rack", "engine", "power", "Protect the bus and make the references",
            "Both rails rise through a Schottky and a PTC. The 5 V reference feeds every track and every decision level",
            "Shrouded bus header, REF5050 with inverter" + (", 5 V regulator" if self.need_5v else "")
            + (", CREF divider" if self.need_cref else ""),
        )
        self.block(
            "hands", "front", "mixed", "Read what the player touches and patches",
            "Each wiper has its own follower beside it. Tips are clamped before anything else sees them",
            "Lit faders, dials, levers and switched jacks",
        )
        self.block(
            "send", "front", "analog", "Drive the cables",
            "Every output has its own driver behind 1.5 kΩ", "Pitch and level outputs sense the tip, gate outputs do not",
        )
        for op in ["power", "reference"] + (["logic"] if self.need_5v else []) + (["threshold"] if self.need_cref else []):
            self.call(op, "rack", op)
        signed = any(c[0] == "b" for c in ids)
        self.cross("rack", "hands", "supply", ["VCC", "VEE", "GND"])
        self.cross("rack", "hands", "supply", ["+REF", "GND"] + (["-REF"] if signed else []))
        if self.gates or "DOT" in self.toggles:
            self.cross("rack", "hands", "supply", ["5V", "GND"] + (["CREF"] if self.gates else []))
        self.edge("hands", "send", "VCC VEE GND", "supply")
        self.edge("rack", "path", "VCC VEE GND +REF" + (" 5V" if self.need_5v else ""), "supply")
        self.pins = {}
        if self.digital:
            self.edge("rack", "brain", "VCC GND +REF" + (" 5V CREF" if self.need_cref else ""), "supply")
            self.call("processor", "brain", "cpu")
            if self.toggles:
                self.cross("brain", "hands", "lever supply", ["3V2", "GND"])

    # Parts that the shared register does not hold.
    def part(self, key, block, code, kind, role, terminals, **params):
        if code in LOGIC:
            mpn, package, order, rev, doc, spec, loc, *_ = LOGIC[code]
            fields = identity("Texas Instruments", mpn, package, spec, "IC limits by parameter",
                              "2 to 6 V", "LCSC", order, "Plain 5 V logic, hand-solderable package")
            sources = [
                source(code, True, f"https://www.ti.com/lit/ds/symlink/{doc}.pdf", rev, loc, fields),
                source(code, False, f"https://www.lcsc.com/product-detail/{order}.html", "Listing read " + READ,
                       "Product model, brand, package and part number", fields),
            ]
        elif code in THERMAL:
            maker, mpn, package, spec, tol, rating, order, primary, shop, limits = THERMAL[code]
            fields = identity(maker, mpn, package, spec, tol, rating, "JLCPCB", order,
                              "Same temperature law as the voltage controlled filter of the module family")
            sources = [source(code, False, shop, "Listing read 2026-12-23", "Model, brand and package", fields,
                              "2026-12-23")]
            if primary:
                sources.insert(0, source(code, True, *primary, fields, "2026-12-23"))
            else:
                sources.insert(0, dict(
                    id="g34-pad-owner", authority="project", revision="Owner bundle read " + READ, date=READ,
                    url="https://github.com/Takazudo/tzdm-vcf/blob/15f1b52fbbfab224eea35e2113ea3c004e3ee043/.claude/skills/component-yageo-rt-precision-resistors/sources.json",
                    locator="RT0603BRD07300RL record", conditions="Same part and role as the released filter module",
                    verdict="UNSOURCED"))
                fields["gaps"].append(dict(
                    field="manufacturer evidence", consequence="Rating taken from the owner bundle of another module",
                    resolve="Copy the YAGEO RT record into the hub before an order"))
            params = dict(params, limits=limits)
        else:
            return super().part(key, block, code, kind, role, terminals, **params)
        self.plan["local"].append(dict(
            id=key, reason=role + " needs " + terminals, test="Check the function of " + key + " at its limits",
            need=dict(id=key, block=block, kind=kind, role=role, terminals=terminals),
            selection=fields, sources=sources, **params))

    def rc(self, key, val, ends, v=5.3, block="path"):
        # The package helper of group 1 writes "<chip> VCC bypass to GND". Rails keep one name here.
        words = ends.split(" ")
        if words[2:] == ["bypass", "to", "GND"]:
            ends = f"{words[1]} to GND · beside {words[0]}"
        return super().rc(key, val, ends, v, block)

    def invert(self, name, terms, feedback="R100"):
        node = name + "minus"
        for i, (src, val) in enumerate(terms):
            self.rc(name + "in" + str(i + 1), val, f"{src} to {node}", 12)
        self.rc(name + "fb", feedback, f"{name} to {node}", 12)
        self.rc(name + "comp", "C22p", f"{name} to {node}", 12)
        return self.amp(name, "GND", node)

    def raw(self, key, code, a, b, stress, block, note="part"):
        self.part(key, block, code, "passive", note, a + " to " + b, limits=REG[code]["limits"], stress=stress)
        return key

    def clamp(self, key, low, high, node, block):
        self.part(key, block, "C47546", "discrete", "Input clamp", f"1 {low} 2 {high} 3 {node}")

    def precise(self, name, slots):
        """ADS8866 or DAC80502 as wired and sourced in group 14, here beside the processor."""
        start = len(self.plan["local"])
        converter(self, name)
        added = self.plan["local"][start:]
        for item in added:
            item["need"]["block"] = "brain"
            if item["need"]["kind"] == "passive" and item["id"].startswith(name):
                rail = item["id"].removeprefix(name)
                net = "VREFIO" if rail == "VREFIO" else "3V2"
                item["need"]["terminals"] = f"{net} to GND · beside {name}"
        chip = added[-1]
        jobs = [dict(slot=str(i + 1), function=f) for i, f in enumerate(slots)]
        chip["allocation"]["used"] = [j for j in jobs if not j["function"].startswith("Code zero")]
        chip["allocation"]["unused"] = [j for j in jobs if j["function"].startswith("Code zero")]
        if name == "pair":
            # RSTSEL low: both outputs start at 0 V. REF-DIV and BUFF-GAIN are set before the first code.
            chip["need"]["terminals"] = (
                "1 VDD 3V2, 2 DA, 3 RSTSEL GND, 4/5 GND, 6 DCLK, 7 SYNC low true, 8 TX, 9 DB, 10 VREFIO 2.5 V")
            chip["test"] = "Read back GAIN = 0x0103 and check both ends of the range before the first musical code"

    def ports(self, *nets):
        for net in nets:
            gpio, function = PORTS[net]
            self.raw("edge" + net, "C138002", net, f"GP{gpio}", 0.5, "brain", function + " edge damping")
            if net != "RX":
                self.resistor(net + "rest", 10, net, "3V2" if net == "SYNC" else "GND", 4, "brain")

    def scan(self, names):
        """Internal 12 bit converter. Unipolar tracks are halved, ±5 V sources read (V + 6)/4.2."""
        names = names + ["+REF"]
        assert len(names) <= 8
        for i, n in enumerate(names):
            k = "GP" + str(SCAN_PIN + i)
            signed = n in ("OFFSET", "IN", "S-CV", "F-CV", "G-CV")
            self.resistor(k + "feed", 20 if signed else 10, n, k, 12, "brain")
            if signed:
                self.resistor(k + "bias", 20, "+REF", k, 6, "brain")
                self.resistor(k + "guard", 100, "+REF", k, 6, "brain")
            self.resistor(k + "load", 10, k, "GND", 6, "brain")
            self.rc(k + "hold", "C10", k + " to GND", 6, "brain")
            self.clamp(k + "clamp", "GND", "3V2", k, "brain")
        self.pins["scan"] = names
        self.number("Setting resolution", "3208 mV / 4096 × 4.2", 3208 / 4096 * 4.2, "mV",
                    "One internal converter step at a ±5 V source. Tracks use half of the 3.2 V span and are twice as fine")
        self.number("Track settling", "5 kΩ × 10 nF × ln(8192)", 5 * 10e-3 * 9.0109, "ms",
                    "Down to half a step after a full jump. Shorter than the 1 ms frame that reads it")

    def gate_out(self, name, gpio):
        """GPIO to a 0/5 V level. Low while the processor is held in reset."""
        self.resistor(name + "rest", 10, f"GP{gpio}", "GND", 4, "brain")
        self.job("cmp", f"{name} open collector, + GP{gpio} and − CREF", "brain")
        self.resistor(name + "pull", 10, "5V", name, 6, "brain")
        self.call("audio", "send", "fronto" + name, control="o" + name)
        self.cross("brain", "send", "0/5 V event", [name])

    def gate_to_cpu(self, name, gpio, src=None):
        src = src or name
        self.resistor(name + "drop", 20, src, f"GP{gpio}", 6, "brain")
        self.resistor(name + "foot", 20, f"GP{gpio}", name + "low", 4, "brain")
        self.resistor(name + "foot2", 10, name + "low", "GND", 4, "brain")
        pull = 10 if name == "CROSS" else 4.7
        self.number(name + " logic high", f"5 × 30/({pull} + 20 + 30)", 150 / (pull + 50), "V",
                    "At the GPIO, from the collector pull-up. The RP2350 needs 0.625 × 3.208 = 2.0 V")

    def probe(self, name, gpio, out):
        """The switched contact carries a known pattern, so a cable at 0 V differs from no cable."""
        self.resistor("probeFeed", 10, f"GP{out}", "PROBE", 4, "brain")
        self.resistor("probeRest", 100, f"GP{out}", "GND", 4, "brain")
        self.cross("brain", "hands", "plug test", ["PROBE"])
        self.gate_to_cpu(name, gpio)
        self.number("Plug test level", "3.208 × 100/(100 + 10)", 3.208 / 1.1, "V",
                    "At the open jack. The receiver switches at about 1.83 V up and 1.33 V down")

    def pitch(self, name, live="PITCHLEVEL"):
        """DAC A to 0…5 V. A small pedestal keeps 0 V away from the end of the DAC range."""
        self.resistor("pitchRF", 1, "DA", "pitchPlus", 4)
        self.rc("pitchRFc", "C10", "pitchPlus to GND", 4)
        self.resistor("pitchFoot", 51, "pitchMinus", "GND", 6)
        self.resistor("pitchTop", 51, live, "pitchTrim", 6)
        self.raw("pitchAdd", "C705772", "pitchTrim", "pitchMinus", 1, "path", "Range extension")
        self.resistor("pedestal1", "1M", "+REF", "pedestalTap", 6)
        self.resistor("pedestal2", "1M", "pedestalTap", "pitchMinus", 6)
        self.amp(live, "pitchPlus", "pitchMinus")
        self.call("cv", "send", "fronto" + name, control="o" + name)
        self.cross("path", "send", "pitch", [live])
        pitch_budget(self)

    def reservoir(self):
        # Without VEE the cell array would pull its negative pin above ground.
        self.part("reverse", "rack", "C47460", "discrete", "Protect the gain cells", "Anode VEE cathode ground")

    def pack(self):
        for block in ("path", "time"):
            for code in LOGIC:
                jobs = self.jobs.pop((block, code), [])
                if jobs:
                    self.logic(block, code, jobs)
        super().pack()

    def logic(self, block, code, jobs):
        *_, pins, slots, park = LOGIC[code]
        slots = slots.split()
        for i in range(0, len(jobs), len(slots)):
            key = code + str(1 + i // len(slots))
            bypass = self.rc(key + "5V", "C100", f"{key} 5V bypass to GND", 5.3, block)
            chunk = jobs[i : i + len(slots)]
            used = [dict(slot=s, function=f) for s, f in zip(slots, chunk)]
            spare = [dict(slot=s, function=park) for s in slots[len(chunk):]]
            self.part(key, block, code, "ic", LOGIC[code][5], pins, rails={"5V": bypass}, programming=None,
                      allocation=dict(instance=key, capacity=len(slots), used=used, unused=spare, bypass=[bypass]))

