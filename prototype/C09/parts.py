"""Local analog functions on top of the accepted v1 calls and C01 package helpers."""
import json
from pathlib import Path

from prototype.C01.parts import Build, API, REG, select
from prototype.C01.interface import finish
from prototype.shared.contract import ROLES

ROOT = Path(__file__).resolve().parent
OWNER = ROOT.parents[1] / ".claude/skills"
NEW = {
    "quiet": ("Texas Instruments", "OPA4191IPWR", "TSSOP-14 PW", "Quad low-current amplifier",
              "4.5…36 V total", "250 µA/channel maximum unloaded", "LCSC", "C5214822", None),
    "cell": ("Sound Semiconductor", "SSI2164S-TU", "SOP-16 tube", "Quad exponential VCA",
             "±4…18 V", "−33 mV/dB nominal", "Thonk", "Ecomp_Chip_SSI_2164_Red", "soundsemi-ssi2164s-tu"),
    "product": ("Analog Devices", "AD633ARZ", "SOIC_N R-8", "Four-quadrant multiplier",
                "±8…18 V", "2% FS total error at rated conditions", "DigiKey", "505-AD633ARZ-ND", None),
    "snub": ("YAGEO", "RC0603FR-07499RL", "0603", "499 Ω", "75 V 0.1 W", "±1%",
             "JLCPCB", "C137714", "yageo-rc-l-resistors"),
    "shunt": ("YAGEO", "CC0603JRNPO9BN561", "0603", "560 pF C0G", "50 V", "±5%",
              "JLCPCB", "C107054", "yageo-cc0603-capacitors"),
}


def choose(code):
    if code not in NEW:
        return select(code)
    maker, mpn, package, spec, rating, tol, vendor, order, owner = NEW[code]
    gaps = [dict(field="assembly", consequence="No qualified process or delivery",
                 resolve="Confirm JLCPCB assembly, then Global Sourcing, then consignment for " + mpn)]
    fields = dict(manufacturer=maker, mpn=mpn, suffix=mpn, package=package, value_spec=spec,
                  rating=rating, tolerance=tol, supplier=vendor, order_code=order, assembly="unresolved",
                  rationale="Exact operating role pending assembly review", gaps=gaps)
    sources = []

    def evidence(authority, url, revision, locator, date="2026-12-27", uncertain=False):
        keys = ("manufacturer mpn package suffix value_spec tolerance rating" if authority == "manufacturer"
                else "manufacturer mpn package supplier order_code")
        verdict = ("PASS - primary-source confirmed" if authority == "manufacturer"
                   else "CONFIRMED - distributor identity only")
        claim = " · ".join(k + "=" + fields[k] for k in keys.split())
        sources.append(dict(id="band-" + code + authority, authority=authority, url=url, revision=revision,
                            locator=locator, date=date, verdict="NEEDS BENCH" if uncertain else verdict,
                            conditions="SKU covers SSI2164 SOP only. Tube suffix unconfirmed." if uncertain else claim))

    if owner:
        file = OWNER / ("component-" + owner) / "sources.json"
        for item in json.loads(file.read_text())["sources"]:
            if item["source_id"].startswith("src-" + mpn.lower() + "-"):
                evidence("manufacturer" if item["authority_class"] == "MANUFACTURER_PRIMARY" else "supplier",
                         item["authoritative_url"], item["revision"], item["locator"], item["retrieval_date"])
    if code == "quiet":
        evidence("manufacturer", "https://www.ti.com/lit/ds/symlink/opa191.pdf",
                 "SBOS701D", "PW pin table pp4–5, recommended supply and IQ at full temperature, ordering addendum")
        evidence("supplier", "https://www.lcsc.com/es/product-detail/Precision-Op-Amps_Texas-Instruments-OPA4191IPWR_C5214822.html",
                 "Catalog view 2026-12-27", "Model and order code, TSSOP-14")
        gaps.append(dict(field="loop stability", consequence="2.5 MHz typical bandwidth changes loop phase",
                         resolve="Measure settling and peaking at maximum pole frequency and cable capacitance"))
    if code == "product":
        evidence("manufacturer", "https://www.analog.com/media/en/technical-documentation/data-sheets/AD633.pdf",
                 "Rev K, D00786-0-3/15(K)", "Tables 1 and 5, Figure 3 and ordering guide p20. Rated at ±15 V")
        evidence("supplier", "https://www.digikey.com/en/products/detail/analog-devices-inc/AD633ARZ/617826",
                 "Catalog view 2026-12-27", "Manufacturer, number, 8-SOIC, tube and DigiKey part number")
        gaps.append(dict(field="rail transfer", consequence="Carrier residual and DC terms uncertain at ±11.3 V",
                         resolve="Check all quadrants, feedthrough and swing on protected rails"))
    if code == "cell":
        evidence("supplier", "https://www.thonk.co.uk/shop/ssi2164/", "Catalog view 2026-12-27",
                 "SOP/SOIC-16 listing and SKU", uncertain=True)
        gaps.append(dict(field="order_code", consequence="Listing does not distinguish TU from RT",
                         resolve="Match sealed packing label and exact tube suffix before consignment"))
    assert len(sources) == 2, (code, sources)
    return fields, sources


class Circuit(Build):
    def __init__(self, identity):
        super().__init__()
        self.ident = identity
        self.idx = int(identity["key"][1:4])
        self.v = identity["key"].split("-")[1]
        self.math = []
        self.special = {"cell": [], "product": []}
        self.logic = self.idx in (41, 44, 45) or self.idx == 43 and self.v == "A"
        self.block("rack", "engine", "power", "Limit rail faults and supply both boards",
                   "Protected ±12 V and filtered ±5 V reference" + (" plus 5 V logic" if self.logic else ""),
                   "Shrouded bus, Schottkys, PTCs, reservoirs, REF5050 and precision inverter" +
                   (", UA78L05" if self.logic else ""))
        self.block("hands", "front", "mixed", "Read the patch and playing surface",
                   "Keep wipers and tip clamps local. See the control table for switched contacts.",
                   "Protected followers, buffered tracks and independent red lamp returns")
        self.block("send", "front", "analog", "Isolate patch cables",
                   "Use a separate driver for every tip", "Local feedback before each 1.5 kΩ limit")
        self.call("power", "rack", "rack")
        self.call("reference", "rack", "ref")
        if self.logic:
            self.call("logic", "rack", "regulator")
        if self.idx == 44 and self.v == "B":
            self.call("threshold", "rack", "triple")
        self.cross("rack", "hands", "supply", ["VCC", "VEE", "GND", "+REF", "-REF", "GND"])
        # Give the reference and analog rails separate return contacts.
        self.edge("hands", "send", "VCC VEE GND", "supply")
        self.edge("rack", "path", "VCC VEE GND ±REF" + (" 5V" if self.logic else ""), "supply")

    def part(self, key, block, code, kind, role, terminals, **params):
        if code not in NEW:
            return super().part(key, block, code, kind, role, terminals, **params)
        choice, sources = choose(code)
        need = dict(id=key, block=block, kind=kind, role=role, terminals=terminals)
        self.plan["local"].append(dict(id=key, reason=role + " needs " + terminals,
            test="Verify transfer, load and stability at the limits for " + key, need=need,
            selection=choice, sources=sources, **params))

    def number(self, subject, formula, result, units, assumptions):
        self.math.append(dict(subject=subject, formula=formula, result=round(result, 5),
                              units=units, assumptions=assumptions))

    def resistor(self, name, value, a, b, stress=12, block="path"):
        self.rc(name, "R" + str(value), a + " to " + b, stress, block)

    def scale(self, name, src, high, low, *, ref="GND"):
        self.resistor(name+"top", high, src, name+"tap")
        self.resistor(name+"foot", low, name+"tap", ref)
        return self.amp(name, name+"tap")

    def diff(self, name, a, b):
        self.resistor(name+"plus", 51, a, name+"half")
        self.resistor(name+"ground", 51, name+"half", "GND")
        self.resistor(name+"minus", 51, b, name+"sense")
        self.resistor(name+"feedback", 51, name, name+"sense")
        return self.amp(name, name+"half", name+"sense")

    def product(self, name, x, y, z="GND", xn="GND", yn="GND"):
        self.special["product"].append(f"{name} = ({x} − {xn}) × ({y} − {yn}) / 10 V + {z}")
        return name

    def cell(self, name, src, control, dest, other=None):
        self.resistor(name+"feed", 51, src, name+"I")
        if other:
            self.resistor(name+"return", 51, other, name+"I")
        self.part(name+"damp", "path", "snub", "passive", "VCA input damping", name+"I to "+name+"Z",
                  limits=dict(V=75, W=.1, pct=1, ohm=499), stress=1)
        self.part(name+"stable", "path", "shunt", "passive", "VCA stabilization", name+"Z to GND",
                  limits=dict(V=50), stress=12)
        self.special["cell"].append(f"{name}I, control {control}, current into {dest}")

    def diode(self, key, a, mid, k):
        self.part(key, "path", "C2500", "discrete", "Diode steering",
                  f"1 anode {a}, 3 junction {mid}, 2 cathode {k}")

    def linear(self, name, audio, command, dest):
        # The passive control port returns to 0 V as the servo releases it.
        self.resistor(name+"cmd", 51, command, name+"null")
        self.cell(name+"sense", "-REF", name+"vc", name+"null")
        self.amp(name+"drive", "GND", name+"null")
        self.rc(name+"lag", "C1", name+"drive to "+name+"null", 12)
        self.diode(name+"floor", name+"drive", name+"push", "open")
        self.resistor(name+"stop", 4, name+"push", name+"vc")
        self.diode(name+"bound", "GND", name+"null", "GND")
        self.cell(name+"voice", audio, name+"vc", dest)

    def transimpedance(self, name, value=51):
        self.resistor(name+"fb", value, name, name+"sum")
        self.rc(name+"pole", "C22p", name+" to "+name+"sum", 12)
        self.amp(name, "GND", name+"sum")

    def pack(self):
        for block in ("hands", "path"):
            jobs = self.jobs[block, "amp"]
            if block == "hands" or self.idx in (41,43,44):
                # Preserve the wideband rear quad for the last four splice functions.
                count = len(jobs) if self.idx!=41 or block=="hands" else len(jobs)-4
                for i in range(0,count,4):
                    key = block+"slow"+str(1+i//4)
                    slots = ["1/2/3","7/6/5","8/9/10","14/13/12"]
                    used = [dict(slot=s,function=f) for s,f in zip(slots,jobs[i:min(i+4,count)])]
                    unused = [dict(slot=s,function="Ground plus, minus follows isolated output") for s in slots[len(used):]]
                    rails = {r:self.rc(key+r,"C100",key+" "+r+" bypass to GND",12,block) for r in ("VCC","VEE")}
                    self.part(key,block,"quiet","ic","Local followers and processing","OUT/−/+, 4 VCC 11 VEE",
                              rails=rails,programming=None,allocation=dict(instance=key,capacity=4,used=used,
                              unused=unused,bypass=list(rails.values())))
                del jobs[:count]
        super().pack()
        for kind, jobs in self.special.items():
            pins, desc = (("2/3/4 7/6/5 10/11/12 15/14/13", "I/VC/O. 1 open Class AB, 8 GND, 9 VEE, 16 VCC")
                          if kind == "cell" else ("7/8/1/2/4/5", "X1/X2/Y1/Y2/Z/W. 6 VCC, 3 VEE"))
            slots = pins.split()
            size = len(slots)
            for i in range(0, len(jobs), size):
                key = kind + str(i//size + 1)
                rails = {r:self.rc(key+r, "C100", key+" "+r+" bypass to GND", 12) for r in ("VCC", "VEE")}
                used = [dict(slot=s, function=f) for s, f in zip(slots, jobs[i:i+size])]
                spare = [dict(slot=s, function="Ground I, VC and O") for s in slots[len(used):]]
                self.part(key, "path", kind, "ic", "Gain control" if kind == "cell" else "Analog product",
                          desc, rails=rails, programming=None, allocation=dict(instance=key, capacity=size,
                          used=used, unused=spare, bypass=list(rails.values())))
