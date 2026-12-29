"""Local analog primitives built on the accepted channel and sourcing conventions."""
from prototype.C07.parts import Voice


# The published owner listings corroborate these LCSC identities. Keep the
# local selections, supplier claims and evidence IDs from Voice unchanged.
PUBLIC_ORDERS = {
    "R499k": ("C131054", "RC0603FR-07499KL", "499000 Ω"),
    "R499": ("C137714", "RC0603FR-07499RL", "499 Ω"),
    "C560": ("C107054", "CC0603JRNPO9BN561", "560 pF NP0"),
}


def cite_order(local, code):
    part = local["selection"]
    order, mpn, value = PUBLIC_ORDERS[code]
    if (part["supplier"], part["order_code"], part["manufacturer"], part["mpn"],
            part["package"], part["value_spec"]) != ("LCSC", order, "YAGEO", mpn, "0603", value):
        raise ValueError("Recheck the public listing for "+code)
    ref, = (s for s in local["sources"] if s["id"]=="voice-"+code+"order" and s["authority"]=="supplier")
    ref.update(url="https://jlcpcb.com/partdetail/"+order, date="2026-12-23",
               revision="live listing read 2026-12-23",
               locator=f"Section: own record of {order} in the part detail page, fields componentModelEn, "
                       "componentBrandEn, componentSpecificationEn, componentLibraryType, overseasStockCount")


class Motion(Voice):
    def __init__(self, study):
        super().__init__()
        self.study=study
        self.inv.update(GND="5V", **{"5V":"GND"})

    def both(self,a,b):
        if "GND" in (a,b):
            return "GND"
        if "5V" in (a,b):
            return b if a=="5V" else a
        return super().both(a,b)

    def either(self,a,b):
        if "GND" in (a,b):
            return b if a=="GND" else a
        return super().either(a,b)

    def pack(self):
        # Complement folding can leave internal NAND outputs with no sink.
        # Preserve intentional feedback loops and connector outputs.
        import re
        while True:
            consumers=set()
            for channels in self.jobs.values():
                for text in channels:
                    consumers.update(re.findall(r"[a-zA-Z][a-zA-Z0-9]*",text.split(" = NAND(")[-1]))
            gates=self.jobs["time","nand"]
            keep=[g for g in gates if g.split()[0] in consumers or g.split()[0] in ("END","PASS")]
            if len(keep)==len(gates):
                break
            self.jobs["time","nand"]=keep
        super().pack()
        for item in self.plan["local"]:
            if item["need"]["id"]=="pathota1" and self.study==59:
                item["allocation"]["unused"][0]["function"]=(
                    "IABC to VEE, diode open, both inputs, current output and buffer input grounded, buffer output open")

    def inv1(self, name, src):
        return self.invert(name, [(src,"R100")])

    def add(self, name, *args):
        return self.inv1(name,self.invert(name+"Minus",[(a,"R100") if isinstance(a,str) else a for a in args]))

    def knee(self, name, src, dst, r="R100"):
        self.rc(name+"feed",r,src+" to "+name+" junction",12)
        self.part(name+"pair","path","C2500","discrete","Opposed junction knee",
                  "1 and 2 "+name+" junction, 3 "+dst)

    def compare(self, name, a, z, *, approach=False):
        # Independent precision arms, including a second bias path for
        # common-mode headroom at -5 V. Count the two parallel parts separately.
        for side,signal in (("P",a),("M",z)):
            node=name+side
            self.rc(node+"a","R51",signal+" to "+node,15)
            self.rc(node+"b","R51","hi to "+node,15)
            self.rc(node+"c","R100","hi to "+node,15)
        # The spring must revoke inbound permission while VEL is still
        # positive. Bias only the minus input and reduce the hysteresis.
        if approach:
            self.rc(name+"Md","R1M","hi to "+name+"M",8)
        count=5 if approach else 3
        for i in range(count):
            src=name if i==0 else name+"fb"+str(i)
            dst=name+"P" if i==count-1 else name+"fb"+str(i+1)
            self.rc(name+"hys"+str(i),"R1M",src+" to "+dst,8)
        return self.comparator(name,name+"P",name+"M")

    def store(self, name, n, init="GND", clear="STOP"):
        for i in range(n):
            self.part(name+"mem"+str(i),"path","laneStore","passive","Integration dielectric",
                      name+" to "+name+" VG",limits={"V":50},stress=12)
        self.feed(name+"clear",name,name,clear,"R4")
        if init!="GND":
            self.feed(name+"seed",init,name,clear,"R4")
        return self.amp(name,"GND",name+" VG")

    def feed(self, tag, src, dest, enable, r):
        self.rc(tag+"R",r,src+" to "+tag+" switch",12)
        self.mux(tag+" switch",enable,dest+" VG")

    def clean_edge(self, name, src):
        first=self.gate(src,src)
        return self.gate(first,first,name)

    def latch(self, name, set_high, set_low):
        self.gate(self.neg(set_high),"not"+name,name)
        self.gate(self.neg(set_low),name,"not"+name)
        self.inv[name], self.inv["not"+name] = "not"+name,name
        return name

    def bias(self, name, rate, cv=None):
        self.div(name+"Half","lo","R100","R100")
        return self.add(name,(rate,"R51"),"lo",name+"Half",*([cv] if cv else []))

    def ota(self, tag, drive, bias, dest, run="RUN"):
        self.rc(tag+"Iset","R100",bias+" to "+tag+" IABC",22)
        self.rc(tag+"sense","R499k",drive+" to "+tag+" plus",12)
        self.rc(tag+"scale","R1",tag+" plus to ground",1)
        self.rc(tag+"trim","T20","1 lo, 3 hi, 2 "+tag+" null wiper",10.2)
        self.rc(tag+"null","R499k",tag+" null wiper to "+tag+" minus",6)
        self.rc(tag+"balance","R1",tag+" minus to ground",1)
        self.job("ota",tag+" IABC, diode open, "+tag+" plus and minus, "+tag+" current, buffer in ground and out open")
        self.mux(tag+" current",run,dest+" VG")
        self.mux(tag+" current",self.neg(run),"GND")

    def ramp(self,name,start,slope,limit="hi",r="R1M",n=1):
        self.store(name,n,clear=self.neg(start))
        full=self.compare(name+"Full",name,limit)
        self.feed(name+"drive",slope,name,self.both(start,self.neg(full)),r)
        return full

    def blend(self, name, a, z, amount):
        return self.product(name,z,amount,a,x2=a)

    def part(self,key,block,code,kind,role,terminals,**params):
        # Preserve recipe gain and cable stages. The low-current exception
        # concerns only separately allocated local quads, including park slots.
        super().part(key,block,code,kind,role,terminals,**params)
        if code in PUBLIC_ORDERS:
            cite_order(self.plan["local"][-1], code)
        if code in ("R499k","R499"):
            local=self.plan["local"][-1]
            part=local["selection"]
            fields="manufacturer mpn package suffix value_spec tolerance rating"
            local["sources"].append(dict(id="motion-"+code,authority="manufacturer",
                url="https://www.yageogroup.com/content/datasheet/asset/file/pyu-rc_group_51_rohs_l",
                revision="PYu-RC_Group_51_RoHS_L V.14", date="2026-12-17",
                locator="Ordering scheme p 2, Table 2 RC0603 standard power p 5",
                conditions=" · ".join(f+"="+part[f] for f in fields.split())+" · 07 normal power, F tolerance, 70 °C max before derating",
                verdict="PASS - primary-source confirmed"))
            part["gaps"]=[g for g in part["gaps"] if g["field"]!="manufacturer evidence"]
        if code!="C2057327" or (key=="pathamp1" and self.study!=59):
            return
        local=self.plan["local"][-1]
        sel=dict(manufacturer="Texas Instruments", mpn="OPA4196ID", suffix="ID",
                 package="SOIC-14 (D)", supplier="LCSC", order_code="C2865003",
                 value_spec="Quad rail-to-rail op amp, 2.5 MHz typical",
                 tolerance="±100 µV maximum offset at 25 °C under specified conditions",
                 rating="4.5 to 36 V, 250 µA per channel maximum quiescent over temperature",
                 assembly="unresolved", rationale="Save 5 mA per rail per local quad against the 1.5 mA/channel screen",
                 gaps=[dict(field="assembly",consequence="Tube handling and assembly price tier unconfirmed",
                            resolve="Check JLCPCB acceptance of D tube suffix, Global Sourcing then consignment"),
                       dict(field="closed-loop response",consequence="Reduced bandwidth can change transient recovery",
                            resolve="Verify actual load and stability on reset, full drive and short removal")])
        def claim(fields):
            return " · ".join(f+"="+sel[f] for f in fields.split())
        refs=[dict(id="motion-196", authority="manufacturer",date="2026-12-27",
            url="https://www.ti.com/lit/ds/symlink/opa4196.pdf",revision="SBOS869 July 2017",
            locator="pp 4–8 pin functions, ratings and electrical characteristics, D tube ordering addendum",
            conditions=claim("manufacturer mpn package suffix value_spec tolerance rating")+" · No load for IQ, VS = ±4 to ±18 V table",
            verdict="PASS - primary-source confirmed"),
            dict(id="motion-order",authority="supplier",date="2026-12-27",
            url="https://www.lcsc.com/product-detail/C2865003.html",revision="Listing read 2026-12-27",
            locator="TI, part number, model and SOIC-14",
            conditions=claim("manufacturer mpn package supplier order_code"),
            verdict="CONFIRMED - distributor identity only")]
        local.update(selection=sel,sources=refs)
