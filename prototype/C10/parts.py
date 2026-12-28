"""C10 building blocks. Input records stay in the reviewed v1 format."""
from collections import defaultdict
from pathlib import Path
from runpy import run_path
from prototype.shared.contract import ROLES
import json

ROOT = Path(__file__).resolve().parent
API = run_path(str(ROOT.parent / "circuit-tools/validate.py"))
REG = API["recipes"]["PARTS"]
HUB = ROOT.parents[1]
USAGE = json.loads((HUB / "catalog/usage.json").read_text())
BASE = "f4d617be44ae93662578301b24a5e621a1c5b227"
VALUES = {"100":"C105588", "100k1":"C14675", "1k":"C110776", "2k2":"C114662", "4k7":"C99782", "8k2":"C114637",
          "10k":"C98220", "20k":"C105575", "22k":"C114065", "37k4":"C163425",
          "51k":"C861458", "100k":"C122538", "1M":"C105578", "22p":"C105620",
          "1n":"C163508", "10n":"C85973", "100n":"C14663", "1u":"C15849", "10u":"C13585"}
LOCAL = {
    "499":("RC0603FR-07499RL","C137714","499 Ω", "±1%", dict(ohm=499,pct=1,W=.1,V=75)),
    "10M":("RC0603FR-0710ML","C114606","10 MΩ", "±1%",dict(ohm=1e7,pct=1,W=.1,V=75)),
    "560p":("CC0603JRNPO9BN561","C107054","560 pF C0G", "±5%",dict(V=50))
}
TI = "https://www.ti.com/lit/ds/symlink/"
DATA = {
    "lock": ("Texas Instruments","SN74HC132PWR","TSSOP-14 (PW)","quad Schmitt NAND","2–6 V",
             "C132995",TI+"sn74hc132.pdf","SCLS034H","PW pin functions, thresholds, truth table and orderable addendum"),
    "quad": ("Texas Instruments","OPA4991IPWR","TSSOP-14 PW","quad voltage amplifier","2.7–40 V total",
             "C2873620",TI+"opa4991.pdf","SBOS969F","PW pins, electrical characteristics IQ and package addendum"),
    "mux": ("Texas Instruments","TMUX6112PWR","TSSOP-16 PW","four high-true SPST","±5 to ±17 V",
            "C2673384",TI+"tmux6112.pdf","SCDS383F","Pin functions, logic levels, package option"),
    "osc": ("Texas Instruments","LMC555CMX/NOPB","SOIC-8 D","CMOS timer","1.5–15 V",
            "C90760",TI+"lmc555.pdf","SNAS558O","Pin functions, astable operation and packaging"),
    "cell": ("Sound Semiconductor","SSI2164S-TU","16-lead SOP","quad exponential current VCA","±4 to ±18 V",
             "Ecomp_Chip_SSI_2164_Red","https://www.soundsemiconductor.com/downloads/ssi2164datasheet.pdf",
             "Rev 3.4","pp 1–5, order, signal inputs and unused channels. src-ssi2164s-tu-ds"),
    "pair": ("Nexperia","BCM847BS,115","SOT363","matched dual NPN","45 V VCEO, 100 mA per transistor",
             "C396099","https://assets.nexperia.com/documents/data-sheet/BCM847BS.pdf",
             "v.8, 15 July 2026","pin table and limiting values"),
    "noise": ("Electric Druid","NOISE2","DIP-8","fixed white and pink noise source","5 V nominal",
              "NOISE2","https://electricdruid.net/datasheets/NOISE2Datasheet.pdf","Unnumbered datasheet","p2 pin functions and application notes"),
    "socket": ("CONNFLY","DS1001-01-08BT1NSF6X-JKB","DIP-8 socket","machined pin, 7.62 mm rows",
               "5 V application, contact rating pending","C72129","https://en.connfly.com/list_53/46.html",
               "Family page, undated","DS1001-01 family only, exact suffix pending")
}
for short, part, purpose in [("bbd","V3207","1024-stage delay"), ("driver","V3102","two-phase BBD driver")]:
    DATA[short] = ("Coolaudio",part+"D","DIL-8",purpose,"4–10 V" if short=="bbd" else "5 V test point",
                   part+"D","https://cabintechglobal.com/pdf/COOLAUDIO_"+part+"_DATASHEET.pdf",
                   "Rev 1.0 mirror","pp 1–3, pins, characterized conditions and application")
GAPS = {
    "cell": ("suffix","Shop SKU omits tube suffix","Match SSI2164S-TU packing and trace label before consignment"),
    "bbd": ("clock and bias","Mirror delay table conflicts with stage count","Get maker limits for bias, clock overlap and insertion loss at 5 V"),
    "driver": ("external excitation","Rev 1.0 table header gives 20 V above 12 V absolute maximum","Obtain corrected table and pin 7 input, division and dead time confirmation"),
    "noise": ("current and restart","Unknown load and brownout state","Measure supply draw and repeat 5 V dip recovery before insertion approval"),
    "socket": ("contacts","Lead seating and retention unqualified","Get full drawing and check actual programmed DIP"),
    "pair": ("matching","SOT363 listing differs from SOT363-3 revision, matching at chosen tail unknown","Check new package drawing, 115 packing and ΔVBE at 0.2 mA per side")
}


def choose(code):
    if code in REG:
        fields, refs, gaps = API["candidate"](code)
        return dict(**fields,gaps=gaps), refs
    refs = []
    def source(tag, authority, url, rev, loc, conditions, verdict, date="2026-12-27"):
        refs.append(dict(id="res-"+code+"-"+tag,authority=authority,url=url,revision=rev,
                         locator=loc,date=date,conditions=conditions,verdict=verdict))
    if code in LOCAL:
        mpn, order, spec, tol, limits = LOCAL[code]
        maker, package, supplier = "YAGEO", "0603", "JLCPCB"
        rating = "50 V" if code=="560p" else "75 V, 0.1 W at 70 °C"
        folder = "component-yageo-"+("cc0603-capacitors" if code=="560p" else "rc-l-resistors")
        db = json.loads((HUB/".claude/skills"/folder/"sources.json").read_text())["sources"]
        ds, dist = [next(s for s in db if s["source_id"]=="src-"+mpn.lower()+"-"+end)
                    for end in ("ds","jlcpcb")]
        url, rev, loc = ds["authoritative_url"],ds["revision"],ds["source_id"]+" "+ds["locator"]
    else:
        maker,mpn,package,spec,rating,order,url,rev,loc = DATA[code]
        supplier = {"mux":"JLCPCB","noise":"Electric Druid","cell":"Thonk","driver":"Cabintech","bbd":"Cabintech"}.get(code,"LCSC")
        tol = "Device limits by parameter"
    fields = dict(manufacturer=maker,mpn=mpn,suffix=mpn,package=package,value_spec=spec,tolerance=tol,
                  rating=rating,supplier=supplier,order_code=order,assembly="unresolved",
                  rationale="Qualify JLCPCB first, then Global Sourcing or consignment",
                  gaps=[dict(field="assembly",consequence="No process acceptance for "+mpn,
                             resolve="Check exact label, packing and process with assembler")])
    if code in GAPS:
        field, consequence, resolve = GAPS[code]
        fields["gaps"].append(dict(field=field,consequence=consequence,resolve=resolve))
    def tokens(keys):
        return " · ".join(k+"="+fields[k] for k in keys.split())
    if url:
        established = code not in ("driver","bbd","pair","noise","socket")
        source("data","manufacturer" if code not in ("driver","bbd") else "project",url,rev,loc,
               tokens("manufacturer mpn package suffix value_spec tolerance rating")+" · Identity and nominal envelope only",
               "PASS - primary-source confirmed" if established else "NEEDS BENCH",
               ds["retrieval_date"] if code in LOCAL else "2026-12-27")
    vendor_url = {"lock":"https://www.lcsc.com/product-detail/Gates_Texas-Instruments_C132995.html",
                  "mux":"https://jlcpcb.com/partdetail/C2673384","noise":"https://electricdruid.net/product/noise2-white-pink-generator/",
                  "cell":"https://www.thonk.co.uk/shop/ssi2164/",
                  "bbd":"https://www.cabintechglobal.com/prod-v3207d.html",
                  "driver":"https://www.cabintechglobal.com/v3102d"}.get(code,"https://www.lcsc.com/product-detail/"+order+".html")
    source("order","supplier",dist["authoritative_url"] if code in LOCAL else vendor_url,
           dist["revision"] if code in LOCAL else "Online listing, unnumbered",
           "Product name, package and code" if code not in LOCAL else dist["locator"],
           tokens("manufacturer mpn package supplier order_code") if code!="cell" else "SSI2164 SOP listing only, TU unconfirmed",
           "CONFIRMED - distributor identity only" if code!="cell" else "UNSOURCED",
           dist["retrieval_date"] if code in LOCAL else ("2026-12-23" if code=="mux" else "2026-12-27"))
    if code=="noise":
        fields.update(assembly="hand",rationale="Seat programmed device in soldered socket after empty-socket voltage check")
        fields["gaps"].pop(0)
    if code not in ("driver","bbd","osc"):
        row, = [p for p in USAGE["parts"] if p["mpn"]==mpn]
        assert row["lcsc"] in ("",None,order)
        source("hub","project",f"https://github.com/Takazudo/tzdm-central/blob/{BASE}/catalog/usage.json",
               BASE,mpn,"Reference use in "+", ".join(row["modules"]),"NEEDS BENCH")
    return fields, refs


AMP = ("4 VCC, 11 VEE. OUT/−/+", "1/2/3 7/6/5 8/9/10 14/13/12", "+ ground, unity feedback, output isolated")
PINS = {"quad":AMP,"C2057327":AMP,
    "cell":("16 VCC, 9 VEE, 8 ground, 1 open class AB. Iin/EC/Iout", "2/3/4 7/6/5 10/11/12 15/14/13","All three grounded"),
    "mux":("13 VCC, 4 VEE, 5 ground, 12 NC. S/SEL/D","3/1/2 14/16/15 11/9/10 6/8/7","Ground all three"),
    "C2869777":("8 VCC, 4 ground. collector/−/+","1/2/3 7/6/5","Collector open, − +REF, + ground")}


class Plan:
    def __init__(self):
        self.plan = dict(version=1,calls=[],local=[],extras=[])
        self.blocks, self.edges, self.controls = [], [], []
        self.jobs = defaultdict(list)
        self.home = "body"

    def block(self,key,board,domain,purpose,behavior,topology):
        self.blocks.append(dict(id=key,board=board,domain=domain,purpose=purpose,
                                behavior=behavior,topology=topology,instances=[]))

    def call(self,recipe,block,key,**kwargs):
        self.plan["calls"].append(dict(recipe=recipe,block=block,id=key,**kwargs))

    def edge(self,a,b,name,kind,link=None):
        self.edges.append(dict(source=a,destination=b,signal=name,kind=kind,link=link,
                               output=a+"."+name,input=b+"."+name))

    def cross(self,a,b,kind,signals):
        for i in range(0,len(signals),3):
            group=signals[i:i+3]
            link="link"+str(len(self.edges))
            self.call("stack",a,link,other=b,signals=group)
            for s in group:
                self.edge(a,b,s,kind,link)

    def part(self,key,code,kind,role,pins,**args):
        fields,sources=choose(code)
        need=dict(id=key,block=self.home,role=role,kind=kind,terminals=pins)
        self.plan["local"].append(dict(id=key,reason=role+" in "+self.home,
            test="Verify "+key+" voltage and polarity during "+role+" before the load trial",
            need=need,selection=fields,sources=sources,**args))

    def rc(self,key,value,ends,v=12):
        if value in LOCAL:
            code,limits=value,LOCAL[value][-1]
        else:
            code=VALUES[value]
            limits=REG[code]["limits"]
        self.part(key,code,"passive",ends,ends,limits=limits,stress=v)
        return key

    def job(self,code,pins):
        self.jobs[self.home,code].append(pins)

    def ic(self,key,code,pins,used,unused,labels):
        rails={l:self.rc(key+l,"100n",key+" "+l+" bypass to ground",5.3 if l=="5V" else 12) for l in labels}
        alloc=dict(instance=key,capacity=len(used)+len(unused),used=used,unused=unused,bypass=list(rails.values()))
        self.part(key,code,"ic",code+" functions",pins,rails=rails,allocation=alloc,programming=None)

    def single(self,key,code,pins,func):
        self.ic(key,code,pins,[dict(slot="1",function=func)],[],["5V"])

    def pack(self):
        # Give paired frequency cells adjacent slots on the same die.
        for (home,code),jobs in self.jobs.items():
            if code=="cell":
                pairs=[job for job in jobs if job.split()[0].endswith(("X","V"))]
                jobs[:]=pairs+[job for job in jobs if job not in pairs]
        for (self.home,code),jobs in self.jobs.items():
            desc,slots,park=PINS[code]
            slots=slots.split()
            for i in range(0,len(jobs),len(slots)):
                key=self.home+code+str(i//len(slots)+1)
                used=[dict(slot=s,function=f) for s,f in zip(slots,jobs[i:])]
                unused=[dict(slot=s,function=park) for s in slots[len(used):]]
                self.ic(key,code,desc,used,unused,["VCC"] if code=="C2869777" else ["VCC","VEE"])

    def amp(self,name,plus,minus=None,precision=False):
        self.job("C2057327" if precision else "quad",name+" from + "+plus+" and − "+(minus or name+" feedback"))
        return name

    def legs(self,name,terms):
        for i,(src,r) in enumerate(terms):
            node=src
            for j,val in enumerate(r.split("+")):
                dest=name+" virtual earth" if j+1==len(r.split("+")) else name+str(i)+" tap "+str(j)
                self.rc(name+"in"+str(i)+"r"+str(j),val,node+" to "+dest)
                node=dest

    def inv(self,name,*terms,fb="100k",cap="22p",precision=False):
        self.legs(name,terms)
        self.rc(name+"fb",fb,name+" to virtual earth of "+name)
        self.rc(name+"cf",cap,name+" feedback compensation")
        return self.amp(name,"GND",name+" virtual earth",precision)

    def tap(self,name,src,upper,lower):
        self.rc(name+"top",upper,src+" to "+name+" tap")
        self.rc(name+"foot",lower,name+" tap to ground",5.3 if lower=="1k" else 12)
        return self.amp(name,name+" tap")

    def lp(self,name,src,r="20k",c="1n"):
        self.rc(name+"pole",r,src+" to "+name+" filter")
        self.rc(name+"cap",c,name+" filter to ground")
        return self.amp(name,name+" filter")

    def switch(self,src,ctrl,dst):
        self.job("mux",src+" via "+ctrl+" high to "+dst)

    def cmp(self,name,plus,minus):
        self.job("C2869777",name+" from + "+plus+" and − "+minus)
        self.rc(name+"pull","4k7","5V to "+name+" collector",5.3)
        return name

    def cell(self,name,src,ctrl,r="51k",fb="51k",integrate=False,bore=False):
        self.rc(name+"feed",r,src+" to "+name+" Iin")
        if bore:
            self.rc(name+"branch",r,src+" to "+name+" extra")
            self.switch(name+" extra","BORE",name+" Iin")
        self.rc(name+"stable","499",name+" Iin to "+name+" Z",1)
        self.rc(name+"z","560p",name+" Z to GND")
        self.job("cell",name+" Iin via "+ctrl+" to "+name+" virtual earth")
        self.rc(name+"return","10M" if integrate else fb,name+" to "+name+" virtual earth")
        self.rc(name+"pole","10n" if integrate else "22p",name+" feedback capacitor")
        if integrate:
            self.part(name+"bound","C2500","discrete",name+" soft state limit",
                      "1 and 2 "+name+", 3 "+name+" virtual earth, antiparallel")
        return self.amp(name,"GND",name+" virtual earth",precision=integrate and name.startswith("bridge"))
