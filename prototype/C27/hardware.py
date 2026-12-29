"""C27 mixed-signal obligations. Reuse C19 supply primitives and C01 slot packing."""
from prototype.C01.parts import Build
from prototype.C19.parts import Instrument
from .front import surface, BIPOLAR, SIGNED_CV


class Voice(Instrument):
    def __init__(self, identity):
        Build.__init__(self)
        self.ident = identity
        self.idx = int(identity["key"][1:4])
        self.v = identity["key"].split("-")[1]
        self.math, self.special, self.digital = [], {}, True
        self.block("rack", "engine", "power", "Protect rack entry and establish reference",
                   "Supply the engine and front from protected rails",
                   "Shrouded bus, PTCs, series Schottkys, bulk storage and REF5050 with inverse")
        self.block("hands", "front", "mixed", "Sense patch and travel",
                   "Terminate normals locally and isolate every wiper",
                   "Switched jack normals, Schmitt comparators, followers and lamp current servo")
        self.block("send", "front", "analog", "Isolate patch leads",
                   "Limit current independently for each output", "Unity follower before 1.5 kΩ")
        self.block("clock", "engine", "logic", "Capture strikes and service the voice",
                   "Latch accent on qualified edges and schedule the two codec channels",
                   "RP2354B, crystal, integrated flash, local regulators, RUN, BOOT and SWD")
        self.call("power", "rack", "rack")
        self.call("reference", "rack", "ref")
        self.call("processor", "clock", "cpu")
        self.cross("rack", "hands", "supply", ["VCC", "VEE", "GND", "+REF", "GND"])
        self.edge("hands", "send", "VCC VEE GND", "power")
        self.edge("rack", "path", "VCC VEE GND +REF", "power")
        self.edge("rack", "clock", "VCC GND", "power")
        self.edge("clock", "path", "3V2 RESET MCLK BCLK LRCK DAC", "power and digital interface")
        self.edge("path", "clock", "ADC and scan bank", "I²S and 0…3 V")
        self.cross("clock", "hands", "collector supply", ["3V2", "GND"])
        self.converter()
        self.block("path", "engine", "mixed", "Convert controls and sound",
                   "Protect ADC pins and separate the two codec channels",
                   "PCM3060 in single-ended hardware mode, local bias and inverting returns")
        surface(self)
        self.condition()
        tanks = {131: ["Bass"], 133: ["Low", "High"]}.get(self.idx, [])
        if tanks:
            self.block("tank", "engine", "analog", "Ring the physical bridges",
                       "Separate shunt tuning from regenerative damping",
                       "Capacitive T with 1 MΩ bridge, returned inverted voltage and switched conductance")
            self.edge("rack", "tank", "VCC VEE GND", "power")
            for j, name in enumerate(tanks):
                self.bridge(name, j)
                self.edge("tank", "path", name+"Tap", "filtered analog")
        self.converter_io(tanks)
        if "ENV" in self.outs:
            self.edge("clock", "path", "GPIO14", "envelope PWM")
            self.resistor("envIdle", 100, "GPIO14", "GND", 4)
            self.lowpass("envA", "GPIO14", 10, "C100")
            self.lowpass("envB", "envA", 10, "C100")
            self.resistor("envFB", 10, "ENV", "envNeg")
            self.resistor("envBase", 20, "envNeg", "GND")
            self.amp("ENV", "envB", "envNeg")
        self.pack()

    def condition(self):
        assert len(self.scan) <= 8
        for j, name in enumerate(self.scan):
            pin = f"GPIO{40+j}"
            src = name
            if name == "NOISE":
                for k in range(3):
                    src = self.lowpass("AA"+str(k), src, 20, "C1")
            if name in BIPOLAR:
                self.resistor(name+"offset", 20, "+REF", pin, 6)
            if name in SIGNED_CV:
                self.resistor(name+"bias", 100, "+REF", pin, 6)
            self.resistor(name+"feed", 20 if name in BIPOLAR else 10, src, pin)
            self.resistor(name+"lower", 10, pin, "GND", 6)
            self.rc(name+"hold", "C1" if name == "NOISE" else "C10", pin+" to GND", 6)
            self.part(name+"rail", "path", "C47546", "discrete", "ADC guard",
                      "1 GND 2 3V2 3 "+pin)

    def bridge(self, name, j):
        kick = self.idx == 131
        mid, inv, y = name+"M", name+"N", name+"Y"

        def resistor(tag, r, a, b):
            self.resistor(name+tag, r, a, b, 12, "tank")

        def command(tag, gpio):
            pin = "GPIO"+str(gpio)
            self.edge("clock", "tank", pin, tag+" 3V2")
            resistor(tag+"Idle", 100, pin, "GND")
            return pin

        def switch(src, pin, dst):
            self.job("mux", f"{src} through switch high on {pin} to {dst}", "tank")

        # C1 and C2 each consist of equal parallel C0G units.
        for cap, ends in [("C1", y+" to "+mid), ("C2", mid+" to "+inv)]:
            for z in range(3 if kick else 1):
                self.rc(name+cap+str(z), "C10", ends, 12, "tank")
        self.amp(y, "GND", inv, "tank")
        resistor("bridge", "1M", y, inv)
        resistor("inject", 51, command("Pulse", 8+j), mid)
        resistor("shunt", 2, mid, name+"Foot")
        resistor("range", 37, mid, name+"Foot")
        switch(name+"Foot", command("Tune", 10+j), "GND")
        resistor("phaseA", 51, y, name+"Joint")
        resistor("phaseB", 10, name+"Joint", name+"Neg")
        resistor("phaseFB", 51, name+"Anti", name+"Neg")
        self.amp(name+"Anti", "GND", name+"Neg", "tank")
        src = name+"Anti"
        if kick:
            src = name+"Return"
            switch(name+"Anti", command("Tail", 12), src)
            if self.v == "B":
                resistor("brake", 100, y, "Brake")
                switch("Brake", command("Damp", 13), inv)
        for z in range(2):
            resistor("regen"+str(z), "1M", src, mid)
        resistor("pole", 10, y, name+"Tap")
        self.rc(name+"roll", "C10", name+"Tap to GND", 12, "tank")
        self.amp(name+"LP", name+"Tap", block="path")

    def converter_io(self, tanks):
        aux = next((n for n in self.outs if n not in ("OUT", "ENV")), None)
        if "NOISE" in self.scan:
            aux = "NOISEBUS"
        pins = ("1 FMT 2 DEMP 27 IFMD low, 28 MODE via 220 kΩ to 3V2, 15 RESET from GPIO5. "
                "6/9 MCLK GPIO0, 5/10 BCLK GPIO1, 4/11 LRCK GPIO2, 3 DOUT to GPIO3, "
                "12 DIN from GPIO4. 7 3V2 24 VA 8/16/22/23 GND 21 VCOM. "
                "17/19 negative outputs and 13/14 flags open.")
        used = [("20", "Left VOUTL+ to OUT")]
        parked = []
        for j, pin in enumerate(("25", "26")):
            node = "VIN"+"LR"[j]
            if j >= len(tanks):
                parked.append((pin, node+" AC grounded, ignore samples"))
                self.raw(node+"quiet", "C13585", node+" to GND", 6)
                continue
            used.append((pin, node+" captures "+tanks[j]+"LP"))
            self.resistor(node+"in", 20, tanks[j]+"LP", node+"Tap")
            self.resistor(node+"foot", 10, node+"Tap", "GND")
            self.rc(node+"RF", "C1", node+"Tap to GND", 12)
            self.raw(node+"DC", "C13585", node+"Tap to "+node, 12)
            self.part(node+"guard", "path", "C47546", "discrete", "Codec input guard",
                      "1 GND 2 VA 3 "+node)
        if aux:
            used.append(("18", "Right VOUTR+ to "+aux))
        else:
            parked.append(("18", "Right channel zero words, leave VOUTR+ open"))
        self.chip("codec", "codec", pins, used+parked, ["VA", "3V2"])
        codec = self.plan["local"][-1]
        codec["selection"]["gaps"].append(dict(
            field="supplier refresh",
            consequence="DigiKey returned an HTTP 403 challenge on 2026-12-29. Only earlier order evidence is available.",
            resolve="Confirm TI PCM3060PWR PW reel and DigiKey 296-38201-2-ND together before route review."))
        alloc = codec["allocation"]
        alloc["unused"] = alloc["used"][len(used):]
        del alloc["used"][len(used):]
        for rail in ("VA", "3V2", "VCOM"):
            self.raw(rail+"Bulk", "C13585", rail+" to GND at codec", 6)
        self.rc("biasRF", "C100", "VCOM to GND", 6)
        for j, (a, d, r) in enumerate([("3V2", "ma", 100), ("ma", "mb", 100), ("mb", "MODE", 20)]):
            self.resistor("mode"+str(j), r, a, d, 4)
        self.resistor("resetLow", 10, "RESET", "GND", 4)
        for side, dest in zip("LR", ["OUT", aux]):
            if dest:
                self.raw(dest+"ac", "C13585", "VOUT"+side+"+ to "+dest+"High", 6)
                self.invert(dest, [(dest+"High", "R10")], "R22")
                for j in range(3):
                    self.rc(dest+"RF"+str(j), "C22p", dest+" across feedback", 12)
