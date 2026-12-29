"""Local obligations and channel assignments for step memory."""
from collections import defaultdict
from pathlib import Path
from runpy import run_path
from prototype.shared.contract import ROLES

ROOT = Path(__file__).resolve().parent
API = run_path(str(ROOT.parent / "circuit-tools/validate.py"))
REG = API["recipes"]["PARTS"]
NEW = {
    "mux": ("TMUX6112PWR", "TSSOP-16 (PW)", "C2673384", "SCDS383F", "tmux6112",
            "Four active-high SPST", "Dual ±5 to ±17 V", "4–6, pin functions and logic limits"),
    "ota": ("LM13700MX/NOPB", "SOIC-16 (D)", "C174050", "SNOSBW2F", "lm13700",
            "Dual OTA", "Dual ±4.75 to ±16 V, 0 to 70 °C", "Pin functions and recommended operating conditions"),
    "nand": ("SN74HC132PWR", "TSSOP-14 (PW)", "C132995", "SCLS034H", "sn74hc132",
             "Quad Schmitt NAND", "2 to 6 V", "Pin functions, recommended conditions and truth table"),
    "ff": ("SN74HC74PWR", "TSSOP-14 (PW)", "C6761", "SCLS094F", "sn74hc74",
           "Dual positive-edge D register", "2 to 6 V", "Pin functions, recommended conditions and truth table"),
    "count": ("CD4017BM96", "SOIC-16 (D)", "C11349", "SCHS027C", "cd4017b",
              "Decoded decade counter", "5 V operating point", "Terminal diagram and 5 V electrical characteristics")
}
PINS = {
    "amp": ("C2057327", "4 VCC 11 VEE. OUT/−/+", "1/2/3 7/6/5 8/9/10 14/13/12", "Ground plus, feedback minus, output isolated"),
    "cmp": ("C2869777", "8 VCC 4 GND. collector/−/+", "1/2/3 7/6/5", "plus ground, minus +REF, output isolated"),
    "mux": ("mux", "13 VCC 4 VEE 5 GND 12 NC. S/SEL/D", "3/1/2 14/16/15 11/9/10 6/8/7", "S, SEL and D grounded"),
    "ota": ("ota", "11 VCC 6 VEE. bias/diode/+/−/I/buffer in/out", "1/2/3/4/5/7/8 16/15/14/13/12/10/9",
            "Inputs at ground, bias, diode, buffers and output open"),
    "nand": ("nand", "14 5V 7 GND. A/B/Y", "1/2/3 4/5/6 9/10/8 12/13/11", "Both inputs grounded, Y open"),
    "ff": ("ff", "14 5V 7 GND. /CLR/D/CLK//PRE/Q//Q", "1/2/3/4/5/6 13/12/11/10/9/8", "D and clock grounded, preset and clear high, outputs open"),
    "time": ("C133954", "16 5V 8 GND. Q/A/B/clear/CX/RXCX, inverse Q on 4 and 12", "13/1/2/3/14/15 5/9/10/11/6/7",
             "A, B, clear low. Outputs and RC pins isolated"),
    "count": ("count", "16 5V 8 GND. clock/inhibit/reset/Q0/Q1/Q2", "14/13/15/3/2/4", "")
}
VALUES = dict(R15="C4049550", R1="C110776", R2="C114662", R4="C99782", R10="C98220", R20="C105575",
              R22="C114065", R37="C163425", R51="C861458", R100="C122538", R1M="C105578",
              C22p="C105620", C1="C163508", C10="C85973", C100="C14663", C1u="C15849")


def lane_store():
    mpn = "CGA5L2C0G1H104J160AA"
    fields = dict(manufacturer="TDK", mpn=mpn, suffix=mpn, package="1206",
                  value_spec="100 nF C0G", tolerance="±5%", rating="50 VDC",
                  supplier="LCSC", order_code="C2167479", assembly="unresolved",
                  rationale="One 5 GΩ minimum part per lane avoids ten parallel leakage paths",
                  gaps=[dict(field="assembly", consequence="No process commitment",
                             resolve="Check exact JLCPCB acceptance then Global Sourcing and consignment"),
                        dict(field="warm insulation", consequence="Unqualified one-second hold",
                             resolve="Verify ≥5 GΩ at operating voltage and hot soak, including surface leakage")])
    def claim(keys):
        return " · ".join(k + "=" + fields[k] for k in keys.split())
    primary = dict(id="tdk-store", authority="manufacturer", date="2026-12-27",
        url="https://product.tdk.com/en/search/capacitor/ceramic/mlcc/info?part_no="+mpn,
        revision="Product Center listing read 2026-12-27, unnumbered",
        locator="Dimensions and Electrical Characteristics, including minimum insulation resistance",
        conditions=claim("manufacturer mpn package suffix value_spec tolerance rating")+
                   " · 5000 MΩ minimum listed. Temperature and bias transfer open",
        verdict="PASS - primary-source confirmed")
    order = dict(id="lcsc-store", authority="supplier", date="2026-12-27",
        url="https://www.lcsc.com/product-detail/C2167479.html", revision="Listing read 2026-12-27",
        locator="Product model, brand, package and part number",
        conditions=claim("manufacturer mpn package supplier order_code"),
        verdict="CONFIRMED - distributor identity only")
    return fields, [primary, order]


def select(code):
    if code == "laneStore":
        return lane_store()
    if code in REG:
        fields, sources, gaps = API["candidate"](code)
        return dict(**fields, gaps=gaps), sources
    mpn, package, order, rev, doc, spec, rating, locator = NEW[code]
    vendor = "JLCPCB" if code in ("ota", "mux") else "LCSC"
    fields = dict(manufacturer="Texas Instruments", mpn=mpn, package=package, suffix=mpn,
                  value_spec=spec, rating=rating, tolerance="IC limits by parameter", supplier=vendor,
                  order_code=order, assembly="unresolved", rationale="Screen exact JLCPCB assembly first, then Global Sourcing and consignment",
                  gaps=[dict(field="assembly", consequence="No demonstrated assembly route",
                             resolve="Verify process acceptance and full order suffix for " + mpn)])
    def claim(keys):
        return " · ".join(k + "=" + fields[k] for k in keys.split())
    primary = dict(id="ti-" + code, authority="manufacturer", url="https://www.ti.com/lit/ds/symlink/" + doc + ".pdf",
                   revision=rev, locator=locator + " and package option addendum", date="2026-12-27",
                   conditions=claim("manufacturer mpn package suffix value_spec tolerance rating") + " · Device identity and stated range only",
                   verdict="PASS - primary-source confirmed")
    url = "https://jlcpcb.com/partdetail/" + order if vendor == "JLCPCB" else "https://www.lcsc.com/product-detail/" + order + ".html"
    dated = "2026-12-23" if vendor == "JLCPCB" else "2026-12-27"
    secondary = dict(id="order-" + code, authority="supplier", url=url, revision="Listing dated " + dated,
                     locator="Product model, brand, package and code", date=dated,
                     conditions=claim("manufacturer mpn package supplier order_code") + " · Ordering identity only",
                     verdict="CONFIRMED - distributor identity only")
    return fields, [primary, secondary]


class Build:
    def __init__(self):
        self.plan = dict(version=1, calls=[], local=[], extras=[])
        self.blocks, self.edges, self.controls = [], [], []
        self.jobs = defaultdict(list)
        self.serial = 0
        self.inv = {}

    def block(self, key, board, domain, purpose, behavior, topology):
        self.blocks.append(dict(id=key, board=board, domain=domain, purpose=purpose,
                                behavior=behavior, topology=topology, instances=[]))

    def edge(self, a, b, signal, kind, link=None):
        self.edges.append(dict(source=a, destination=b, signal=signal, kind=kind, link=link,
                               output=a + "." + signal, input=b + "." + signal))

    def cross(self, a, b, kind, signals):
        for i in range(0, len(signals), 3):
            chunk = signals[i:i+3]
            link = "mate" + str(len(self.edges))
            self.call("stack", a, link, other=b, signals=chunk)
            for signal in chunk:
                self.edge(a, b, signal, kind, link)

    def call(self, recipe, block, key, **params):
        self.plan["calls"].append(dict(recipe=recipe, block=block, id=key, **params))

    def part(self, key, block, code, kind, role, terminals, **params):
        selection, sources = select(code)
        if key in ("triallimit","trialclear"):
            selection["gaps"].append(dict(field="repetitive pulse",
                consequence="Continuous power screening does not demonstrate cyclic drift or switch survival",
                resolve="Confirm RC1206FR-7W1K5L exponential pulse train at 100 Hz and hot TMUX current"))
        need = dict(id=key, block=block, role=role, kind=kind, terminals=terminals)
        self.plan["local"].append(dict(id=key, reason=role + " requires " + terminals,
            test="Verify " + key + " terminal function and stress during the stated transition and reset",
            need=need, selection=selection, sources=sources, **params))

    def rc(self, key, val, ends, v=5.3, block="path"):
        code = VALUES[val]
        self.part(key, block, code, "passive", ends, ends, stress=v, limits=REG[code]["limits"])
        return key

    def front(self, c, code, pins, block="hands"):
        self.part("part"+c, block, code, "front", ROLES[c[0]], pins, control=c)

    def job(self, family, desc, block="path"):
        self.jobs[block, family].append(desc)

    def pack(self):
        for (block, family), jobs in self.jobs.items():
            code, desc, pintext, park = PINS[family]
            pins = pintext.split()
            n = len(pins)
            for start in range(0, len(jobs), n):
                key = block + family + str(1 + start // n)
                labels = (["VCC", "VEE"] if family in ("mux", "ota", "amp") else
                          ["VCC"] if family == "cmp" else ["5V"])
                rails = {r:self.rc(key+r, "C100", key+" "+r+" bypass to GND",
                                   5.3 if r == "5V" else 12, block) for r in labels}
                used = [dict(slot=s, function=f) for s, f in zip(pins, jobs[start:start+n])]
                unused = [dict(slot=s, function=park) for s in pins[len(used):]]
                alloc = dict(instance=key, capacity=n, used=used, unused=unused, bypass=list(rails.values()))
                self.part(key, block, code, "ic", family + " sections", desc,
                          allocation=alloc, rails=rails, programming=None)

    def amp(self, name, plus, minus=None, block="path"):
        self.job("amp", name+" from + "+plus+" and − "+(minus or name+" unity feedback"), block)
        return name

    def invert(self, name, terms, feedback="R100"):
        for i,(src,val) in enumerate(terms):
            self.rc(name+"in"+str(i), val, src+" to "+name+" virtual ground", 12)
        self.rc(name+"fb", feedback, name+" to virtual ground", 12)
        self.rc(name+"comp","C22p",name+" across feedback",12)
        return self.amp(name,"GND",name+" virtual ground")

    def mux(self, src, enable, dest):
        self.job("mux", src+" through switch high on "+enable+" to "+dest)

    def comparator(self, key, plus, minus):
        self.job("cmp", key+" open collector, + "+plus+" and − "+minus)
        self.rc(key+"pull","R10","5V to "+key)
        return key

    def gate(self, a, b, out=None):
        self.serial += 1
        name = out or "N"+str(self.serial)
        self.job("nand", name+" = NAND("+a+", "+b+")", "time")
        return name

    def neg(self, a):
        if a not in self.inv:
            b = self.gate(a,a,"not"+a)
            self.inv[a], self.inv[b] = b,a
        return self.inv[a]

    def both(self, a, b):
        return self.neg(self.gate(a,b))

    def either(self, a, b):
        return self.gate(self.neg(a),self.neg(b))

    def reg(self, q, data, clk, clear="RUN"):
        self.job("ff", q+" samples "+data+" on "+clk+" rise. /CLR "+clear+", /PRE high, complement not"+q,"time")
        self.inv[q], self.inv["not"+q] = "not"+q,q
        return q

    def timer(self, q, trigger, r="R37", c="C10"):
        self.job("time", q+" on "+trigger+" rise at B, A low, /CLR RUN, inverse not"+q,"time")
        self.rc(q+"R",r,q+" RXCX to 5V",block="time")
        self.rc(q+"C",c,q+" CX to RXCX",block="time")
        self.inv[q],self.inv["not"+q]="not"+q,q
        return q

    def delay(self, src, name, r="R10", c="C1"):
        self.rc(name+"R",r,src+" to "+name+"RC",block="time")
        self.rc(name+"C",c,name+"RC to GND",block="time")
        self.gate(self.neg(name+"RC"),self.neg(name+"RC"),name)
        return name

    def run(self, reset=None):
        self.rc("por","R100","5V to POR",block="time")
        self.rc("porC","C1u","POR to ground",block="time")
        ready = self.neg(self.neg("POR"))
        stop = self.gate(ready,self.neg(reset) if reset else "5V","STOP")
        self.gate(stop,stop,"RUN")
        self.inv.update(STOP="RUN",RUN="STOP")

    def hold(self, name, src, track, clear="GND", *, trial=False, lane=False):
        resistor, peak = ("R15", 24) if trial else ("R1", 8)
        self.rc(name+"limit",resistor,src+" to "+name+" source",peak)
        self.mux(name+" source", track, name+" memory")
        if lane:
            self.part(name+"cap","path","laneStore","passive","Lane memory",
                      name+" memory to GND",limits={"V":50},stress=8)
        else:
            self.rc(name+"cap","C10",name+" memory to GND",12 if trial else 8)
        self.rc(name+"clear",resistor,clear+" to "+name+" initial source",peak)
        self.mux(name+" initial source","STOP",name+" memory")
        return self.amp(name,name+" memory")
