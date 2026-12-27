"""Quantity-one obligations. Use reviewed pilot conventions for named subcircuits."""
from pathlib import Path
from prototype.C01.parts import API, Build, PINS, VALUES, REG, select
from prototype.C01.interface import finish

ROOT = Path(__file__).resolve().parent
DATE = "2026-12-27"
OSC = "2e0950b3a1c04dd80961a5caf01032ab18595d7f"
MIX = "a24906b5b331c93e070d04627c90f950235e4f4f"
NOISE = "f4365593945ff5dc57469019b675503bef7e31ef"
TI = "Texas Instruments"
SSI = "Sound Semiconductor"
DOCS = {
    "reg": ("https://www.ti.com/lit/ds/symlink/mc79l.pdf","SLVS011D","D package, p 3 electrical conditions, package addendum"),
    "binary": ("https://www.ti.com/lit/ds/symlink/sn74hc161.pdf","SCLS297D","Pin diagram, synchronous load and functional table"),
    "mul": ("https://www.analog.com/media/en/technical-documentation/data-sheets/ad633.pdf","K","pp 3,5 Fig 3 SOIC, ordering guide"),
    "quad": ("https://www.soundsemiconductor.com/downloads/ssi2164datasheet.pdf","3.4","pp 2–4 ordering, current direction, RC and parking"),
    "tz": ("https://www.soundsemiconductor.com/downloads/ssi2130datasheet.pdf","2.4","pp 2–5, 14–15, 19–20, Fig 18"),
    "noise": ("https://electricdruid.net/datasheets/NOISE2Datasheet.pdf","NOISE2 retrieved "+DATE,"pp 1–3 outputs, pin functions and circuit"),
}
CHIPS = {
    "binary": (TI,"SN74HC161PWR","TSSOP-16","C543083","Synchronous 4-bit counter","2…6 V"),
    "mul": ("Analog Devices","AD633ARZ-R7","SOIC_N-8 R-8","C77810","XY/10 V + Z","±8…18 V operating, rated at ±15 V"),
    "quad": (SSI,"SSI2164S-TU","16-lead SOP 150 mil","41019303","Quad exponential VCA","±4…18 V"),
    "tz": (SSI,"SSI2130Q-RT","QFN-32 4×4","41019298","Triangle oscillator","4.75…5.25 V and −4.75…−18 V"),
    "as": ("ALFA RPAR","AS3340AD","SOIC-16","C9900110722","Pulse oscillator","Proposed +11.3/−5 V, confirm AD limits"),
    "reg": (TI,"MC79L05ACDR","SOIC-8","C7374","−5 V regulator","100 mA, screen −7…−20 V at 1…40 mA"),
    "noise": ("Electric Druid","NOISE2","DIP-8","NOISE2","Fixed white and pink generator","5 V application"),
    "socket": ("CONNFLY","DS1001-01-08BT1NSF6X-JKB","DIP-8 2.54 mm","C72129","Machined contact socket","5 V application, contact limit open")
}
R = {
    "R499": ("RC0603FR-07499RL","C137714",499,1),
    "R270": ("RC0603FR-07270RL","C137754",270,1),
    "R470": ("RC0603FR-07470RL","C114669",470,1),
    "R24": ("RC0603FR-0724KL","C137760",24000,1),
    "R576": ("RT0603BRD075K76L","C861489",5760,.1),
    "R1500": ("RT0603BRD071K5L","C705741",1500,.1),
    "R499k": ("RC0603FR-07499KL","C131054",499000,1),
    "T500": ("TC33X-2-501E","C720649",500,25),
    "T10": ("TC33X-2-103E","C719176",10000,25),
    "T20": ("TC33X-2-203E","C720648",20000,25)
}
LIMITS = {"C560":dict(V=50)}
CHIPS["C560"]=("YAGEO","CC0603JRNPO9BN561","0603","C107054","560 pF NP0","50 V")
for key,(mpn,order,ohms,pct) in R.items():
    trim=key.startswith("T")
    LIMITS[key]=dict(ohm=ohms,pct=pct,V=25 if trim else 75,W=.1)
    CHIPS[key]=("Bourns" if trim else "YAGEO",mpn,"SMD-3 3.8×3.6 mm" if trim else "0603",
                order,str(ohms)+" Ω","100 mW, "+("25 V design ceiling, verify wiper" if trim else "75 V"))
V = dict(VALUES, Cbulk="C13585", R100r="C105588",R3="C705772",R8="C114637")
def choose(k):
    if k not in CHIPS:
        return select(k)
    maker,mpn,package,code,spec,limit=CHIPS[k]
    supplier,url={
        "quad":("Electrokit","https://www.electrokit.com/en/ssi2164-sop-16-quad-voltage-controlled-amplifier"),
        "tz":("Electrokit","https://www.electrokit.com/en/ssi2130-qfn-32-voltage-controlled-oscillator"),
        "as":("JLCPCB","https://jlcpcb.com/partdetail/C9900110722"),
        "noise":("Electric Druid","https://electricdruid.net/product/noise2-white-pink-generator/")
    }.get(k,("LCSC","https://www.lcsc.com/product-detail/"+code+".html"))
    tol="±"+str(R[k][-1])+"%" if k in R else "±5%" if k=="C560" else "Parameter limits, see cited conditions"
    gaps=[dict(field="assembly",consequence="Process unqualified",
               resolve="Check standard, Global Sourcing, then consignment for "+mpn+
               (". Insert in socket after 5 V verification" if k=="noise" else ""))]
    sel=dict(manufacturer=maker,mpn=mpn,suffix=mpn,package=package,supplier=supplier,order_code=code,
             value_spec=spec,tolerance=tol,rating=limit,assembly="unresolved",gaps=gaps,
             rationale="Evaluate "+spec+" at stated terminal conditions before qualifying assembly")
    def claim(keys):
        return " · ".join(a+"="+sel[a] for a in keys.split())
    def source(tag,auth,link,rev,locator,cond,verdict):
        return dict(id="voice-"+k+tag,authority=auth,url=link,revision=rev,locator=locator,
                    conditions=cond,date=DATE,verdict=verdict)
    refs=[]
    if k in DOCS:
        refs.append(source("spec","manufacturer",*DOCS[k],
                    claim("manufacturer mpn package suffix value_spec tolerance rating")+" · Nominal application only",
                    "PASS - primary-source confirmed"))
    else:
        module,sha=("mix4",MIX) if k in ("C560","R499") else ("noise",NOISE) if k=="socket" else ("osc",OSC)
        if k=="R270":
            refs.append(source("use","manufacturer",DOCS["tz"][0],"2.4","p 4, BW COMP",
                               "270 Ω in series with 10 nF. Resistor identity remains open","NEEDS BENCH"))
        else:
            refs.append(source("use","project",f"https://github.com/Takazudo/tzdm-{module}/blob/{sha}/hardware/shared/gen/spec.py",
                sha,mpn if not k.startswith("T") else "_trim and "+code,
                "Design precedent, verify electrical limits separately","NEEDS BENCH"))
        gaps.append(dict(field="manufacturer evidence",consequence="Package or stress approval outstanding",
                         resolve="Confirm "+mpn+" drawing, ratings and "+("wiper current over travel" if k.startswith("T") else "limits at design temperature against manufacturer sheet")))
    if k.startswith("T"):
        refs.append(source("track","manufacturer","https://www.bourns.com/docs/product-datasheets/tc33.pdf",
            "08/19","p 1 electrical characteristics, p 2 processing",
            "TC33 family 150 mW at 70 °C, 50 V maximum. Conservative screen at 100 mW and 25 V. Verify exact suffix and wiper.","NEEDS BENCH"))
        gaps.append(dict(field="track rating",consequence="Listing and family ratings differ across values",
                         resolve="Check exact 2-series track and wiper limits under reflow and at minimum setting"))
    if k=="as":
        refs.append(source("backup","supplier","https://www.thonk.co.uk/shop/alpha-as-series-smd/",
            "Listing review "+DATE,"ALFA SMD variants, AS3340AD",
            "SOIC-16 variant corroborated. No mapping to the JLCPCB order code","NEEDS BENCH"))
    uncertain=k in ("as","noise")
    if uncertain:
        detail={"as":"Pinned code lacks current LCSC corroboration","noise":"Store uses product name without independent order suffix"}[k]
        gaps.append(dict(field="supplier suffix",consequence=detail,resolve="Obtain exact pack and order cross-reference for "+mpn))
    refs.append(source("order","supplier",url,"Listing review "+DATE,"Product name and package or unresolved code",
                detail if uncertain else claim("manufacturer mpn package supplier order_code"),
                "UNSOURCED" if uncertain else "CONFIRMED - distributor identity only"))
    return sel,refs

# Pins are section functions. An open section is always explicitly parked.
DEV=dict(PINS,
    binary=("binary","16 5V 8 GND, 2 CLK, 7/10 high, 3–6 low, 15 unused, 14…11 QA…QD, 1 /CLR 9 /LOAD","counter",""),
    mul=("mul","6 VCC 3 VEE, 7/8 X, 1/2 Y, 4 Z, 5 W","product",""),
    quad=("quad","16 VCC 9 VEE 8 GND 1 open AB, input/control/output","2/3/4 7/6/5 10/11/12 15/14/13","All three pins grounded"),
    tz=("tz","27 5V, 8 VEE, 15/16 ground, 23 midpoint. See terminal schedule","oscillator",""),
    reg=("reg","2/3/6/7 VEE, 5 ground, 1 −5 V, 4/8 open","regulator",""),
    noise=("noise","1 5V 8 GND, 2/4/5/6 grounded, 3 white, 7 pink open","source",""),
    **{"as":("as","16 VCC 3 NEG5 12 GND, pin functions in oscillator ledger","oscillator","")})
DUAL=("amp","mux","ota","mul","quad")
class Voice(Build):
    def part(self,key,block,code,kind,role,terminals,**params):
        sel,refs=choose(code)
        need=dict(id=key,block=block,kind=kind,role=role,terminals=terminals)
        self.plan["local"].append(dict(id=key,reason=role+" requires "+terminals,
            test="Check "+key+" stress and response against "+block+" operating limits at both extremes",
            need=need,selection=sel,sources=refs,**params))

    def rc(self,key,val,ends,v=5.3,block="path"):
        code=V.get(val,val)
        limits=LIMITS[code] if code in LIMITS else REG[code]["limits"]
        self.part(key,block,code,"passive",ends,ends,limits=limits,stress=v)
        return key

    def pack(self):
        for (block,family),jobs in self.jobs.items():
            code,desc,pintext,park=DEV[family]
            slots=pintext.split()
            for i in range(0,len(jobs),len(slots)):
                key=block+family+str(1+i//len(slots))
                labels=("VCC","VEE") if family in DUAL else {
                    "cmp":["VCC"],"tz":["5V","VEE"],"as":["VCC","NEG5"],"reg":["VEE"]}.get(family,["5V"])
                rails={r:self.rc(key+r,"C1u" if family=="reg" else "C100",key+" "+r+" bypass to GND",
                                 5.3 if r in ("5V","NEG5") else 12,block) for r in labels}
                used=[dict(slot=s,function=j) for s,j in zip(slots,jobs[i:i+len(slots)])]
                unused=[dict(slot=s,function=park) for s in slots[len(used):]]
                a=dict(instance=key,capacity=len(slots),used=used,unused=unused,bypass=list(rails.values()))
                self.part(key,block,code,"ic",family+" function",desc,rails=rails,allocation=a,programming=None)

    def gain(self,name,src,fb="R10",foot="R10"):
        self.rc(name+"fb",fb,name+" to minus",12)
        self.rc(name+"ground",foot,name+" minus to ground",6)
        return self.amp(name,src,name+" feedback divider")

    def div(self,name,src,r1,r2,base="GND"):
        self.rc(name+"top",r1,src+" to "+name+" tap",10)
        self.rc(name+"foot",r2,name+" tap to "+base,6)
        return self.amp(name,name+" tap")

    def product(self,out,x,y,z="GND",x2="GND",y2="GND"):
        self.job("mul",out+" = ("+x+" − "+x2+") × ("+y+" − "+y2+") / 10 V + "+z)
        return out

    def cell(self,tag,src,cv,dest,r="R51"):
        self.rc(tag+"in",r,src+" to "+tag+" current input",12)
        self.rc(tag+"z","R499",tag+" input to "+tag+" stability tap",1)
        self.rc(tag+"cap","C560",tag+" stability tap to GND")
        self.job("quad",tag+" current input, VC "+cv+", current into "+dest)

    def filter(self,name,src,r,c,high=False):
        self.rc(name+"series",c if high else r,src+" to "+name+" tap",5.3 if name=="envelope" else 12)
        self.rc(name+"return",r if high else c,name+" tap to GND",12)
        return self.amp(name,name+" tap")

    def swap(self,name,a,b,enable):
        self.rc(name+"lo","R15",a+" to "+name+" low branch",20)
        self.rc(name+"hi","R15",b+" to "+name+" high branch",20)
        self.mux(name+" low branch",self.neg(enable),name+" tap")
        self.mux(name+" high branch",enable,name+" tap")
        self.rc(name+"bias","R1M",name+" tap to GND",12)
        return self.amp(name,name+" tap")
