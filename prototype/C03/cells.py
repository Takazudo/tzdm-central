"""C03 local obligations. Reuse only the reviewed package and channel allocator."""
from prototype.C01.parts import Build


class Clock(Build):
    def store_cap(self, key, nodes):
        self.part(key, "path", "laneStore", "passive", "Time or level storage",
                  nodes, limits={"V": 50}, stress=12)

    def integrator(self, name, drive, resistors, run, zero, small=False):
        node = name + " minus"
        self.mux(drive, run, name + " feed")
        for i, r in enumerate(resistors):
            self.rc(name+"charge"+str(i), r, name+" feed" + str(i or "") +
                    " to " + (node if i+1 == len(resistors) else name+" feed"+str(i+1)), 12)
        if small:
            self.rc(name+"C", "C10", name+" to "+node, 12)
        else:
            self.store_cap(name+"C", name+" to "+node)
        self.rc(name+"zero", "R15", name+" to "+name+" discharge", 12)
        self.mux(name+" discharge", zero, node)
        self.amp(name, "ground", node)

    def split(self, name, high, low="GND", top="R100", foot="R100"):
        self.rc(name+"top", top, high+" to "+name, 12)
        self.rc(name+"foot", foot, name+" to "+low, 12)
        return name

    def difference(self, name, plus, minus):
        self.split(name+"half", plus)
        self.rc(name+"in", "R100", minus+" to "+name+" minus", 12)
        self.rc(name+"fb", "R100", name+" to "+name+" minus", 12)
        self.amp(name, name+"half", name+" minus")
        return name

    def select(self, name, cond, high, low):
        # Limit momentary source contention during a complementary logic transition.
        for tag, src, gate in (("H", high, cond), ("L", low, self.neg(cond))):
            self.rc(name+tag, "R10", src+" to "+name+tag, 12)
            self.mux(name+tag, gate, name+" input")
        return self.amp(name, name+" input")

    def shot(self, name, edge, r="R20", c="C100", clear="RUN"):
        # Never let clear release with B already high. Acknowledge after Q is established.
        ack = self.delay(name, name+"Ack")
        request = self.reg(name+"Req", "5V", edge, self.both(clear, self.neg(ack)))
        self.job("time", name+" on "+request+" rising at B, A grounded, /CLR "+clear+
                 ", inverse not"+name, "time")
        self.rc(name+"R", r, name+" RXCX to 5V", block="time")
        if c=="C100":
            self.part(name+"C","time","laneStore","passive","Aperture timing",
                      name+" CX to RXCX",limits={"V":50},stress=5.3)
        else:
            self.rc(name+"C", c, name+" CX to RXCX", block="time")
        self.inv[name], self.inv["not"+name] = "not"+name, name
        return name

    def alias(self, name, src):
        self.gate(self.neg(src), self.neg(src), name)
        return name

    def pll(self):
        part = dict(manufacturer="Texas Instruments", mpn="CD4046BPWR", suffix="PWR",
                    package="TSSOP-16 (PW)", value_spec="CMOS PLL with VCO",
                    rating="5 V operation", tolerance="See gain spread in figure 4",
                    supplier="LCSC", order_code="C2651240", assembly="unresolved",
                    rationale="Phase comparator II gives signed corrections and an error interval",
                    gaps=[dict(field="assembly", consequence="Placement service unconfirmed",
                               resolve="Check exact JLCPCB process, then Global Sourcing and consignment"),
                          dict(field="capture", consequence="Tuning spread could exclude 5 Hz",
                               resolve="Sweep VCOIN on the selected R and C over temperature")])

        def claim(keys):
            return " · ".join(k+"="+part[k] for k in keys.split())

        sources = [
            dict(id="ti4046", authority="manufacturer", date="2026-12-27",
                 url="https://www.ti.com/lit/ds/symlink/cd4046b.pdf",
                 revision="SCHS043B, July 2003, order addendum 18 Sep 2026",
                 locator="Terminal diagram, printed 3-127 Fig 4, 3-129 Fig 10, CD4046BPWR row",
                 conditions=claim("manufacturer mpn package suffix value_spec tolerance rating")+
                 " · 25 °C VCOIN = VDD/2, R2 open. Typical tuning only",
                 verdict="PASS - primary-source confirmed"),
            dict(id="lcsc4046", authority="supplier", date="2026-12-27",
                 url="https://www.lcsc.com/it/product-detail/C2651240.html",
                 revision="Listing checked 27 Dec 2026", locator="Manufacturer model, packaging and code",
                 conditions=claim("manufacturer mpn package supplier order_code"),
                 verdict="CONFIRMED - distributor identity only")]
        self.rc("pllBypass", "C100", "16 to 8", block="time")
        pins = ("16 5V, 8 ground, 14 clean REF, 3 feedback, 13 PC2, 4 VCO, 5 STOP, "
                "6/7 C1, 9 tune, 11 R1, 12 open, 2/10/15 open, 1 phaseOK on tolerance version else open")
        self.plan["local"].append(dict(
            id="pll", reason="Compare reference and divided oscillator edges",
            test="Capture at 4 and 5 Hz from each end of the tuning interval",
            need=dict(id="pll", kind="ic", block="time", role="Clock recovery", terminals=pins),
            selection=part, sources=sources, rails={"5V":"pllBypass"}, programming=None,
            allocation=dict(instance="pll", capacity=1, used=[dict(slot="1", function="VCO and phase II, phase I parked")],
                            unused=[], bypass=["pllBypass"])))

    def ratio(self):
        """External-denominator mode, Fig 29, including its external servo."""
        part = dict(manufacturer="Analog Devices",mpn="AD734ANZ",suffix="ANZ",
                    package="PDIP-14 (N-14)",value_spec="Four-quadrant multiplier/divider",
                    rating="±8 to ±16.5 V", tolerance="DC errors depend on denominator and supply",
                    supplier="Mouser",order_code="584-AD734ANZ",assembly="unresolved",
                    rationale="Direct division preserves a common 0…5 V phase for the output and trigger comparator",
                    gaps=[dict(field="assembly",consequence="No approved through-hole route",
                               resolve="Check JLCPCB, then Global Sourcing or consignment for the exact PDIP"),
                          dict(field="divider accuracy",consequence="Gain and offset can move the UP edge",
                               resolve="Sweep 0.25…5 V denominator at Y = 5 V on ±11.3 V rails over temperature"),
                          dict(field="current supply route",consequence="Catalog identification alone cannot establish supply",
                               resolve="Reconfirm exact suffix and service acceptance with a dated listing")])
        def claim(keys):
            return " · ".join(k+"="+part[k] for k in keys.split())
        sources = [
            dict(id="adi734",authority="manufacturer",date="2026-12-27",
                 url="https://www.analog.com/media/en/technical-documentation/data-sheets/ad734.pdf",
                 revision="AD734 Rev E",locator="pp 4 and 11, Fig 29 p 15, ordering guide p 19",
                 conditions=claim("manufacturer mpn package suffix value_spec tolerance rating")+
                 " · Direct denominator, operating range and identity only",verdict="PASS - primary-source confirmed"),
            dict(id="order734",authority="supplier",date="2026-12-27",
                 url="https://www.mouser.com/catalog/catalogusd/648/488.pdf",
                 revision="Catalog 648, historical listing inspected 27 Dec 2026",locator="p 488 AD734ANZ row",
                 conditions=claim("manufacturer mpn package supplier order_code"),
                 verdict="CONFIRMED - distributor identity only")]
        rails = {r:self.rc("divider"+r,"C100","AD734 "+r+" to ground",12) for r in ("VCC","VEE")}
        self.amp("Udrive","denominator","U1")
        self.rc("servo1","R1M","Udrive to midpoint",12)
        self.rc("servo2","R1M","midpoint to U1",12)
        pins = ("1 X, 2 ground, 3 Udrive, 4 U1, 5 ground, 6 +REF, 7 ground, 8 VEE, "
                "9 open, 10 ground, 11 tied to 12 quotient, 13 and 14 VCC")
        self.plan["local"].append(dict(
            id="divider",reason="Render normalized phase on the same signal used by UP",
            test="At three quarters of each unsaturated preceding period check 3.75 V at the UP crossing",
            need=dict(id="divider",kind="ic",block="path",role="Ratiometric phase",terminals=pins),
            selection=part,sources=sources,rails=rails,programming=None,
            allocation=dict(instance="divider",capacity=1,used=[dict(slot="1",function="quotient = X × +REF / U1")],
                            unused=[],bypass=list(rails.values()))))

    def bank(self,name,src,track,initial="GND",count=3):
        # Each added 100 nF has a separate limited charging path on the same node.
        self.hold(name,src,track,initial,trial=True,lane=True)
        for suffix in range(2,count+1):
            ident = name+str(suffix)
            self.store_cap(ident,name+" memory to GND")
            self.rc(ident+"feed","R15",src+" to "+ident+" arm",12)
            self.mux(ident+" arm",track,name+" memory")
