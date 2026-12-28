"""Use the pilot logic library and the reviewed analog voice and low-current candidates."""
import re
from prototype.C07.parts import Voice, API, DEV
from prototype.C09.parts import choose
from .front import panel

PATHS={
76:("Turn elapsed gate time into a second pitch","Start the age ramp and ring the low mode. Capture the ramp before sounding the softer reply.",
    "Saturated OTA current, stopped memory, quadrature integrators, noise gate","Arm one reply per rise","heel, reply, STOP, secondary mode","full"),
77:("Separate shell motion from wire threshold","Ring once, detect positive crests, reopen only the noise path.",
    "Damped two-integrator mode, buffered, level-shifted crest detector, VCA returns","Qualify hits and threshold crossings","kick, bend enable, wire pulse, STOP","above"),
78:("Convert collisions into a coloured pulse train","Smooth the PWM stream, reject DC and translate TICK to a patch pulse.",
    "Two buffered poles, active high-pass and gain","Schedule a bounded independent lifetime per grain","GP8 PWM, GP9 marker","none"),
79:("Excite edge and body modes","Measure the delay then route two independent strikes.",
    "Current ramp and comparator, two bootstrapped twin tees and exponential gain cells","Choose the first voice and latch the outstanding strike","first, second, reset, early and late enables","due"),
80:("Colour one source and sum independent contours","Compare the charging clock against the spacing command. Sample each fader on its own tap.",
    "Shared filter, four fast gain cells, fifth room contour and weighted buses","Decode the four taps and cancel in flight","start, clear, dump, tap strobes, tail strobe","cross")
}


class Drum(Voice):
    def __init__(self,identity):
        super().__init__()
        self.s=int(identity["key"][1:4])
        self.v=identity["key"].split("-")[1]
        self.ids=identity["controls"]
        self.math=[]
        self.fast=set()
        self.digital=self.s==78
        purpose,action,core,events,forward,back=PATHS[self.s]
        if self.s==79 and self.v=="B":
            core+=", plug selection and a filtered external gain window"
            forward+=", plugged, notwindow"
        self.block("rack","engine","power","Protect both rails and establish local references",
            "Provide ±11.3 V assumed, ±5 V references and regulated logic","Keyed feed, separate fuses and diodes, reservoirs and filtered supplies")
        self.block("hands","front","mixed","Read the playing surface","Preserve the listed normals on unpatched tips",
            "Hysteretic gate receiver, protected followers, lamp feedback and wiper buffers")
        self.block("time","engine","mixed",events,forward,
            "Embedded flash controller, ADC dividers, service and reset" if self.digital else "Schmitt qualification, fixed logic and timed windows")
        self.block("path","engine","mixed",purpose,action,core)
        self.block("send","front","analog","Drive each cable independently","Unused output normals open",
            "Unity feedback before each series limit")
        for op in ("power","reference","logic","threshold"):
            self.call(op,"hands" if op=="reference" else "rack",op)
        # Parallel feed and minimum load for the local logic regulator.
        self.rc("assist","R100r","VCC to UA78L05 input parallel to logic.filter",2,"rack")
        self.rc("preload1","R2","5V to bleed centre",3,"rack")
        self.rc("preload2","R2","bleed centre to ground",3,"rack")
        self.cross("rack","hands","supply",["VCC","VEE","GND","5V","CREF","GND"])
        self.edge("hands","send","VCC VEE GND","supply")
        self.cross("hands","path","reference",["+REF","-REF","GND"])
        for block in ("path","time"):
            self.edge("rack",block,"VCC VEE GND 5V CREF","supply")
        self.edge("time","path",forward,"digital 3V2" if self.digital else "5 V controls")
        if self.digital:
            self.call("processor","time","cpu")
            if self.v=="A":
                self.cross("time","hands","supply",["3V2","GND"])
        else:
            self.edge("path","time",back,"5 V comparator")
            self.run()
            self.part("porDrain","time","C2500","discrete","Reset discharge","1 POR, 3 and 2 5V")
        panel(self)

    def number(self,title,formula,result,units,condition):
        self.math.append(dict(subject=title,formula=formula,result=round(result,6),units=units,assumptions=condition))

    def park_logic(self):
        # Collect actual consumers. A timer's own timing components do not load Q.
        uses={"UP"}
        for (block,family),jobs in self.jobs.items():
            for desc in jobs:
                if family in ("time","ff","nand"):
                    desc=desc.split(" ",1)[1].split(", inverse ")[0].split(", complement ")[0]
                uses.update(re.findall(r"\w+",desc))
        for x in self.plan["local"]:
            ends=x["need"]["terminals"]
            if "RXCX" not in ends:
                uses.update(re.findall(r"\w+",ends))
        # Let the package allocator ground the inputs of wholly unneeded gates.
        gates=self.jobs["time","nand"]
        gates[:]=[g for g in gates if g.split()[0] in uses]
        for family in ("time","ff"):
            jobs=self.jobs["time",family]
            for idx,desc in enumerate(jobs):
                q,bar=desc.split()[0],desc.split()[-1]
                if q not in uses:
                    desc+=", Q open"
                if bar not in uses:
                    desc+=", /Q open"
                jobs[idx]=desc

    def pack(self):
        if self.s in (76,77,79):
            self.park_logic()
        # Isolate slow buffers from the resonator quad. Never mutate the common pin table.
        for block in ("hands","path","time"):
            jobs=self.jobs.pop((block,"amp"),[])
            slow=[j for j in jobs if j.split()[0] not in self.fast]
            self.jobs[block,"amp"]=[j for j in jobs if j.split()[0] in self.fast]
            _,terminals,pins,park=DEV["amp"]
            for i in range(0,len(slow),4):
                key=block+"buffer"+str(i//4+1)
                rails={r:self.rc(key+r,"C100",key+" "+r+" bypass to ground",12,block) for r in ("VCC","VEE")}
                used=[dict(slot=p,function=j) for p,j in zip(pins.split(),slow[i:i+4])]
                unused=[dict(slot=p,function=park) for p in pins.split()[len(used):]]
                sel,src=choose("quiet")
                self.plan["local"].append(dict(id=key,need=dict(id=key,kind="ic",block=block,
                    role="Low current followers and conditioning",terminals=terminals),
                    reason="Reserve high bandwidth packages for feedback loops and loaded patch drivers",
                    test="Check "+key+" large-signal recovery and closed-loop response at full load",
                    selection=sel,sources=src,programming=None,rails=rails,
                    allocation=dict(instance=key,capacity=4,used=used,unused=unused,bypass=list(rails.values()))))
        super().pack()
        for x in self.plan["local"]:
            code=x["selection"]["order_code"]
            if code in ("C137714","C107054"):
                x["selection"],x["sources"]=choose("snub" if code=="C137714" else "shunt")
            if code=="41019303":
                x["sources"][1]["locator"]="SOP-16 product title and Technical data, SKU 4101 9303, MPN SSI2164S-TU"
            if code=="NOISE2":
                x["selection"]["rationale"]="Socket insertion after verifying supply and orientation. Socket itself is an assembly candidate."
                x["selection"]["gaps"][-1]=dict(field="programmed device identity",
                    consequence="Product SKU is explicit but the shop brand differs from the generator author",
                    resolve="Confirm programmed DIP-8 label, version and current with Electric Druid before insertion")
                x["sources"][1].update(locator="SKU and Brand beside description",conditions="SKU NOISE2, brand Microchip. Programmed product offered by Electric Druid, verify physical marking.",verdict="NEEDS BENCH")

    def diff(self,name,a,b,r="R51",fb="R51"):
        for tag,val,ends in (("a",r,a+" to positive tap"),("g",fb,"positive tap to GND"),
                             ("b",r,b+" to negative tap"),("f",fb,"negative tap to output")):
            self.rc(name+tag,val,name+" "+ends,12)
        return self.amp(name,name+" positive tap",name+" negative tap")

    def tia(self,name,r="R51"):
        self.rc(name+"Rf",r,name+" to "+name+" sum",12)
        self.rc(name+"Cf","C22p",name+" to "+name+" sum",12)
        self.amp(name,"GND",name+" sum")

    def noise(self):
        self.job("noise","White pulse stream to anti-alias filter, pink isolated")
        self.part("seat","path","socket","socket","Removable noise generator","Straight 1…8, verify key",installed="pathnoise1")
        self.filter("raw","pin 3 white","R10","C1")
        self.filter("white","raw","R100","C100",True)

    def gate_signal(self,name,src,enable,r="R15",pull="R100"):
        self.rc(name+"feed",r,src+" to "+name+" switch feed",12)
        self.mux(name+" switch feed",enable,name+" node")
        self.rc(name+"return",pull,name+" node to GND",12)
        return self.amp(name,name+" node")

    def store(self,name,src,enable,c="C10",release=None,reset="STOP"):
        self.rc(name+"feed","R15",src+" to "+name+" charge",12)
        self.mux(name+" charge",enable,name+" node")
        self.rc(name+"dump","R15",name+" sink to GND",12)
        self.mux(name+" node",reset,name+" sink")
        if c=="precision":
            self.part(name+"C","path","laneStore","passive","Time constant",name+" node to GND",limits={"V":50},stress=12)
        else:
            self.rc(name+"C",c,name+" node to GND",12)
        if release:
            self.rc(name+"decay",release,name+" node to GND",12)
        return self.amp(name,name+" node")

    def ramp(self,name,clear,bias,ceiling,cmp,cap="precision"):
        # Positive saturated differential. Divert the source to ground when the timed window closes.
        self.job("ota",name+" bias from "+name+" bias chain, diode open, + CREF, − GND, I to "+name+" source, buffer in GND out open")
        last="GND"
        for i,val in enumerate(bias):
            dest=name+" bias"+str(i) if i<len(bias)-1 else name+" bias chain"
            self.rc(name+"bias"+str(i),val,last+" to "+dest,12)
            last=dest
        switch="stopped" if name=="age" else cmp
        self.mux(name+" source",self.neg(switch),name+" node")
        self.mux(name+" source",switch,"GND")
        if name=="age":
            for branch in ("A","B","C"):
                self.rc("ageDump"+branch,"R1","age clear "+branch+" to ground",5.25)
                self.mux("age node",clear,"age clear "+branch)
        else:
            self.rc(name+"discharge","R15",name+" clear to ground",12)
            self.mux(name+" node",clear,name+" clear")
        if cap=="precision":
            self.part(name+"C","path","laneStore","passive","Elapsed time",name+" node to ground",limits={"V":50},stress=12)
        else:
            self.rc(name+"C",cap,name+" node to ground",12)
        self.amp(name,name+" node")
        self.comparator(cmp,name,ceiling)
