"""Local obligations. Use the reviewed package and channel helpers, never another instrument's plan."""

from prototype.C01.parts import Build
from prototype.C09.parts import Circuit


class Study(Circuit):
    def __init__(self, ident):
        Build.__init__(self)
        self.idx = int(ident["key"][1:4])
        self.v = ident["key"].split("-")[1]
        self.ident, self.math = ident, []
        self.special = {"cell": [], "product": []}
        self.trigger = set(ident["controls"]) & {"iSNAP", "iHOLD", "iPAUSE"}
        self.logic = self.idx != 69 or bool(self.trigger)
        self.block(
            "rack",
            "engine",
            "power",
            "Protect and bias",
            "Separate analog, reference and logic loads",
            "Keyed bus, dual PTC and rectifier, filtered ±5 V reference"
            + (", regulated logic" if self.logic else ""),
        )
        self.block(
            "hands",
            "front",
            "mixed",
            "Sense the patch and hand movements",
            "Local wiper followers and tip clamps",
            "Switched jacks, continuous tracks, independent lamp current returns",
        )
        self.block(
            "send",
            "front",
            "analog",
            "Drive one cable per output",
            "Slow tip correction with fast local feedback",
            "1.5 kΩ isolation, 100 kΩ and 1 nF split loop",
        )
        for op in (
            ["power", "reference"]
            + (["logic"] if self.logic else [])
            + (["threshold"] if self.trigger else [])
        ):
            self.call(op, "rack", op)
        self.cross("rack", "hands", "supply", ["VCC", "VEE", "GND", "+REF", "-REF", "GND"])
        self.edge("hands", "send", "VCC VEE GND", "supply")
        self.edge("rack", "path", "VCC VEE GND ±REF" + (" 5V" if self.logic else ""), "supply")
        if self.logic:
            self.cross("rack", "hands", "supply", ["5V", "GND"] + (["CREF"] if self.trigger else []))
        if self.idx == 69:
            self.call("processor", "path", "cpu")
            self.cross("path", "hands", "logic supply", ["3V2", "GND"])

    def pack(self):
        # Lower quiescent current on large, slow banks. Keep wideband buffers for ADC drive.
        if self.idx in (68, 70):
            jobs = self.jobs["path", "amp"]
            for i in range(0, len(jobs), 4):
                name = "bank" + str(i // 4)
                pins = ["1/2/3", "7/6/5", "8/9/10", "14/13/12"]
                rails = {
                    s: self.rc(name + s, "C100", name + " " + s + " to GND", 12) for s in ["VCC", "VEE"]
                }
                used = [{"slot": p, "function": f} for p, f in zip(pins, jobs[i : i + 4])]
                unused = [
                    {"slot": p, "function": "Plus ground, minus local output, isolated"}
                    for p in pins[len(used) :]
                ]
                self.part(
                    name,
                    "path",
                    "quiet",
                    "ic",
                    "Slow control bank",
                    "OUT/−/+ with 4 VCC 11 VEE",
                    rails=rails,
                    programming=None,
                    allocation={
                        "instance": name,
                        "capacity": 4,
                        "used": used,
                        "unused": unused,
                        "bypass": list(rails.values()),
                    },
                )
            jobs.clear()
        super().pack()

    def invsum(self, name, *signals):
        return self.invert(name, [(s, "R100") for s in signals])

    def choose_path(self, name, one, zero, bit):
        # Limit current if both complementary paths briefly close.
        for tag, src, en in [("yes", one, bit), ("no", zero, self.neg(bit))]:
            self.resistor(name + tag, 10, src, name + tag + "arm")
            self.mux(name + tag + "arm", en, name + "tap")
        return self.amp(name, name + "tap")

    def hinge(self, name, positive):
        """Precision inverting half-wave, negative output for positive difference."""
        self.resistor(name + "in", 51, positive, name + "null")
        self.resistor(name + "fb", 51, name, name + "null")
        self.amp(name + "drive", "GND", name + "null")
        self.diode(name + "diodes", name, name + "drive", name + "null")
        return name

    def negative(self, name, signal):
        # Isolate unipolar diode output and its virtual earth from downstream networks.
        self.hinge(name + "raw", signal)
        self.resistor(name + "load", 10, name + "raw", "GND")
        return self.amp(name, name + "raw")

    def compare(self, name, a, b, hyst=False):
        for side, src in [("p", a), ("m", b)]:
            self.resistor(name + side + "in", 51, src, name + side)
            self.resistor(name + side + "lift", 51, "+REF", name + side)
            if hyst:
                self.resistor(name + side + "band", "1M", name if side == "p" else "mid", name + side)
        return self.comparator(name, name + "p", name + "m")

    def freeze(self, src, gate, out):
        self.run()
        self.hold(out, src, self.both("RUN", self.neg(gate)), lane=True)
        self.number(
            "Warm storage screen",
            "1 nA × 0.10 s / 95 nF",
            1.05263,
            "mV",
            "Total leakage assumption, includes capacitor and board. Charge step separate",
        )
        self.number(
            "Reacquisition",
            "10 × (1001 + 300) Ω × 105 nF",
            1.36605,
            "ms",
            "Assume switch ≤300 Ω and stationary source after the slew",
        )

    def scale(self, name, src, high, low, *, ref="GND"):
        self.resistor(name + "top", high, src, name + "tap")
        self.resistor(name + "foot", low, name + "tap", ref, 6)
        return self.amp(name, name + "tap")

    def ladder(self):
        prev = "GND"
        for j in range(1, 6):
            end = "tap" + str(j) if j < 5 else "+REF"
            self.resistor("step" + str(j), 51, prev, end)
            if j < 4:
                self.amp("v" + str(j), end)
            prev = end

    def slew(self, name, src, out, cap):
        # At zero travel the wiper connects directly to the driving source.
        self.front("k" + name, "C5830005", f"1 driven {src}, 2 and 3 joined at {name} tap")
        self.resistor(name + "stop", 15, name + " tap", name + "store", 12, "hands")
        self.rc(name + "cap", cap, name + "store to ground", 12, "hands")
        self.amp(out, name + " tap", block="hands")
        self.cross("path", "hands", "buffered before time control", [src])
        self.cross("hands", "path", "buffered after time control", [out])
