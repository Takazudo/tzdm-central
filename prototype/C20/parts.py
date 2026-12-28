"""Local application parts and analog sections. Keep the accepted recipe registry immutable."""
from prototype.C07.parts import Voice, DEV, choose, API
from prototype.C01.interface import finish
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TI = "Texas Instruments"
LCSC = "https://www.lcsc.com/product-detail/"
DS = "https://www.ti.com/lit/ds/symlink/"
NEW = {
    "R499": ("YAGEO","RC0603FR-07499RL","0603","499 Ω","±1%","0.1 W, 75 V",
             "JLCPCB","C137714","https://jlcpcb.com/partdetail/C137714",
             "https://www.yageogroup.com/content/datasheet/asset/file/pyu-rc_group_51_rohs_l",
             "PYu-RC_Group_51_RoHS_L V.14","Ordering p 2 and standard-power RC0603 row p 5, PDF index 4"),
    "C560": ("YAGEO","CC0603JRNPO9BN561","0603","560 pF C0G","±5%","50 V",
             "JLCPCB","C107054","https://jlcpcb.com/partdetail/C107054",
             "https://yageogroup.com/download/specsheet/CC0603JRNPO9BN561",
             "Spec sheet generated 2026-12-23","PDF index 0, unnumbered first page, specifications and packaging"),

    "fet": (TI, "OPA1652AIDR", "SOIC-8 (D)", "Dual FET audio amplifier", "IC parameter limits",
            "±2.25…18 V", "LCSC", "C30025", LCSC+"C30025.html", DS+"opa1652.pdf",
            "SBOS477B", "D pin functions, pp 3–7 including common mode and bias, package option addendum"),
    "dual": (TI, "OPA2197IDR", "SOIC-8 (D)", "Dual precision amplifier", "IC parameter limits",
             "±2.25…18 V", "JLCPCB", "C139363", "https://jlcpcb.com/partdetail/C139363", DS+"opa197.pdf",
             "SBOS737C", "Dual D pin functions, recommended operating conditions, package option addendum"),
    "ratio": ("Analog Devices", "LT5400ACMS8E-1#PBF", "8-MSOP-EP", "4 × 10 kΩ isolated",
              "±7.5% absolute, ±0.01% matching", "80 V differential, 0.8 W per element absolute, 0…70 °C grade",
              "DigiKey", "505-LT5400ACMS8E-1#PBF-ND",
              "https://www.digikey.com/en/products/detail/analog-devices-inc/LT5400ACMS8E-1-PBF/2752784",
              "https://www.analog.com/media/en/technical-documentation/data-sheets/5400fc.pdf",
              "5400fc", "pp 2–4 pin configuration, ordering, electrical characteristics and note 6"),
}


def candidate(code, key):
    if code == "laneStore":
        fields, sources = choose(code)
        fields["rationale"] = "Use a ±5% C0G timing capacitor for the ramp or peak memory. Verify hot leakage and actual time constant."
        insulation = next(g for g in fields["gaps"] if g["field"] == "warm insulation")
        insulation["consequence"] = {
            "memory": "Leakage may lower the PEAK reading after 100 ms of release",
            "toneint": "Leakage may shift the FREQ ramp and sweep endpoints",
        }[key]
        return fields, sources
    if code not in NEW:
        return choose(code)
    maker, mpn, package, spec, tol, rating, vendor, order, url, pdf, rev, loc = NEW[code]
    fields = dict(manufacturer=maker, mpn=mpn, suffix=mpn, package=package, value_spec=spec,
                  tolerance=tol, rating=rating, assembly="unresolved", supplier=vendor,
                  order_code=order, rationale="Qualify "+spec+" under the signal and temperature limits in the study",
                  gaps=[dict(field="assembly", consequence="No approved process for "+mpn,
                             resolve="Check JLCPCB standard, Global Sourcing and consignment in that order")])

    def cite(authority, address, revision, locator, keys, verdict):
        date="2026-12-27"
        if code in ("R499","C560"):
            date="2026-12-17" if code=="R499" and authority=="manufacturer" else "2026-12-23"
            if authority=="supplier":
                revision="Owner listing checked "+date
        if code == "dual" and authority == "supplier":
            # Identity only, from the selected JLCPCB record and its identity fact.
            date = "2026-12-23"
            revision = "live listing read 2026-12-23"
            locator = "Section: own record of C139363 in the part detail page"
        return dict(id="measure-"+code+"-"+authority, authority=authority, date=date,
                    url=address, revision=revision, locator=locator, verdict=verdict,
                    conditions=" · ".join(k+"="+fields[k] for k in keys.split())+" · Identification and listed limits only")
    return fields, [
        cite("manufacturer", pdf, rev, loc, "manufacturer mpn package suffix value_spec tolerance rating",
             "PASS - primary-source confirmed"),
        cite("supplier", url, "Listing checked 2026-12-27", "Manufacturer part number, package and order number",
             "manufacturer mpn package supplier order_code", "CONFIRMED - distributor identity only")]


def dual_device(code):
    return code, "8 VCC 4 VEE, OUT/−/+", "1/2/3 7/6/5", "Ground +, unity feedback, output isolated"


DEVICES = dict(DEV, dual=dual_device("dual"), fet=dual_device("fet"),
               low=("nand", "14 3V2 7 GND, A/B/Y", DEV["nand"][2], DEV["nand"][3]))


SUPPLIES = {
    "low": ("3V2",), "cmp": ("VCC",), "time": ("5V",), "nand": ("5V",), "ff": ("5V",),
    **{name: ("VCC","VEE") for name in ("amp","dual","fet","quad","mux")},
}


class Study(Voice):
    def timing_cap(self, key, block, terminals, volts):
        self.part(key,block,"laneStore","passive","100 nF timing",terminals,limits={"V":50},stress=volts)

    def part(self, key, block, code, kind, role, terminals, **params):
        selection, sources = candidate(code, key)
        self.plan["local"].append(dict(id=key, reason=role+" requires "+terminals,
            test="Verify "+key+" stress, transfer and recovery at both extremes of "+block,
            selection=selection, sources=sources,
            need=dict(id=key, block=block, role=role, kind=kind, terminals=terminals), **params))

    def pack(self):
        for (block, family), jobs in self.jobs.items():
            code, pins, labels, park = DEVICES[family]
            slots = labels.split()
            for pos in range(0, len(jobs), len(slots)):
                ref = block+family+str(1+pos//len(slots))
                supplies = SUPPLIES[family]
                rails = {r:self.rc(ref+r,"C100",ref+" "+r+" to ground",12 if r.startswith("V") else 5.3,block)
                         for r in supplies}
                used = [dict(slot=s,function=f) for s,f in zip(slots,jobs[pos:])]
                rest = [dict(slot=s,function=park) for s in slots[len(used):]]
                alloc = dict(instance=ref,capacity=len(slots),used=used,unused=rest,bypass=list(rails.values()))
                self.part(ref,block,code,"ic",family+" sections",pins,rails=rails,allocation=alloc,programming=None)

    def half(self, name, src, block="path", bias=None):
        """An inverting half-wave stage, negative output for positive input."""
        self.rc(name+"in","R10",src+" to "+name+" virtual ground",12,block)
        if bias:
            self.rc(name+"bias","R10",bias+" to "+name+" virtual ground",6,block)
        self.rc(name+"fb","R10",name+" diode node to "+name+" virtual ground",12,block)
        self.part(name+"pair",block,"C2500","discrete","Rectification and standby feedback",
                  "1 "+name+" diode node, 3 "+name+" drive, 2 "+name+" virtual ground")
        self.amp(name+" drive","GND",name+" virtual ground",block)
        return self.amp(name,name+" diode node",block=block)

    def tia(self, name):
        self.rc(name+"fb","R51",name+" summing node to "+name,12)
        self.rc(name+"cf","C22p",name+" summing node to "+name,12)
        self.amp(name,"GND",name+" summing node")

    def local_input(self, name):
        self.part("jack"+name,"hands","C56407603","front","input","T "+name+", TN and S ground",
                  control="i"+name,normal="0 V")

    def audio_slider(self, name, src):
        self.front("s"+name,"C17590043","1 ground, 2 "+name+" wiper, 3 "+src+", B anode, E cathode, L free")
        self.amp(name,name+" wiper",block="hands")
        self.amp(name+" B",name,name+" E","hands")
        self.rc(name+"sense","R2",name+" E to ground",10,"hands")
        self.part(name+"reverse","hands","C2500","discrete","Negative lamp feedback",
                  "1 "+name+" E, 3 "+name+" B, 2 isolated")

    def variable(self, name, src, dest, clockwise_more_r=True):
        high, low = ("1","2+3") if clockwise_more_r else ("3","1+2")
        self.front("k"+name,"C5830005",high+" "+src+", "+low+" "+dest)

    def switch(self, name, lo, hi, dest):
        self.front("t"+name,"C908280","2 "+dest+", 3 "+lo+", 1 "+hi)
        self.rc(name+"bias","R1M",dest+" to ground during transition",12,"hands")

    def rear(self, a, z, kind, signals):
        for j in range(0,len(signals),2):
            self.cross(a,z,kind,signals[j:j+2]+["GND"])
