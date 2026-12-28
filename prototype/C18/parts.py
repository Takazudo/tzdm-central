"""Extend the reviewed analog helpers with front RC networks and bounded detectors."""
from pathlib import Path
from prototype.C01.parts import Build, API
from prototype.C09.parts import Circuit as Analog

ROOT = Path(__file__).resolve().parent


class Circuit(Analog):
    def __init__(self, identity):
        Build.__init__(self)
        self.ident = identity
        self.idx = int(identity["key"][1:4])
        self.v = identity["key"].split("-")[1]
        self.math, self.special = [], {"cell": []}
        self.logic = self.idx in (86, 89, 90) or self.idx == 87 and self.v == "B" or self.idx == 88 and self.v == "A"
        self.gated = any(x in identity["controls"] for x in ("iCLEAR", "iLATCH"))
        self.block("rack","engine","power","Protect and condition rack power",
                   "Feed both boards from the same protected rails",
                   "Keyed entry, series Schottkys, PTCs, reservoirs, REF5050 and inverter" +
                   (", UA78L05" if self.logic else ""))
        self.block("hands","front","mixed","Read the playing controls and tips",
                   "Terminate raw patches, timing tracks and lamp feedback locally",
                   "Switched inputs, clamps, RC networks and wiper followers")
        self.block("send","front","analog","Drive each cable independently",
                   "Preserve internal levels if a cable is shorted",
                   "1.5 kΩ isolation with remote DC feedback on contour outputs")
        self.call("power","rack","bus")
        self.call("reference","rack","bias")
        if self.logic:
            self.call("logic","rack","five")
        if self.gated:
            self.call("threshold","rack","gateRef")
        pins = ["VCC","VEE","GND","+REF","-REF","GND"]
        if self.gated:
            pins += ["5V","CREF","GND"]
        self.cross("rack","hands","supply",pins)
        self.edge("hands","send","VCC VEE GND","supply")
        self.edge("rack","path","VCC VEE GND ±REF"+(" 5V" if self.logic else ""),"supply")
        if self.idx in (86,89,90):
            self.block("time","engine","logic","Qualify changes before sending gates",
                       "RUN follows delayed supply, STOP wins over events",
                       "Schmitt NAND logic and RC start inhibit"+(", D registers and dual one-shot" if self.idx==90 else ""))
            self.edge("rack","time","5V GND","supply")
            self.rc("por","R100","5V to POR",block="time")
            self.rc("porC","C1u","POR to ground",block="time")
            self.gate("POR","POR","STOP")
            self.gate("STOP","STOP","RUN")
            self.inv.update(STOP="RUN",RUN="STOP")

    def low(self, key, src, dest, value, cap):
        # CCW pin 1. Tie wiper to the far end so an open brush leaves full R.
        self.front("k"+key,"C5830005",f"1 {key}In, 2+3 {key}RC")
        self.resistor(key+"stop",value,src,key+"In",6,"hands")
        self.rc(key+"cap",cap,key+"RC to GND",10,"hands")
        if key=="SLOW":
            self.plan["local"][-1]["selection"]["gaps"].append(dict(field="effective capacitance",
                consequence="Timing order may reverse below minimum capacitance",
                resolve="Check at least 90 nF across 0…3 V and operating temperature"))
        return self.amp(dest,key+"RC",block="hands")

    def high(self, key, src, dest, cap):
        self.front("k"+key,"C5830005",f"3 {key}In, 2+1 {key}RC")
        self.rc(key+"cap",cap,src+" to "+key+"In",12,"hands")
        self.resistor(key+"stop",4,key+"RC","GND",10,"hands")
        return self.amp(dest,key+"In",block="hands")

    def negative(self, name, src):
        self.resistor(name+"rin",51,src,name+"null")
        self.resistor(name+"rf",51,name,name+"null")
        return self.amp(name,"GND",name+"null")

    def maximum(self, key, a, b, block="path"):
        for suffix, src in zip("AB",[a,b]):
            n = key+suffix
            self.amp(n,src,n+"sense",block)
            self.part(n+"pair",block,"C2500","discrete","Precision steering",
                      f"1 {n}sense, 3 {n}, 2 {key}bus")
            self.resistor(n+"return",22,key+"bus",n+"sense",12,block)
            for i in "12":
                self.rc(n+"comp"+i,"C22p",n+" to "+n+"sense",12,block)
        self.resistor(key+"pull",22,key+"bus","VEE",20,block)
        return self.amp(key,key+"bus",block=block)

    def minimum_front(self,key,a,b):
        """Dual of the maximum. The lower input sinks the positive pull current."""
        for suffix,src in zip("AB",[a,b]):
            n=key+suffix
            self.amp(n,src,n+"sense","hands")
            self.part(n+"pair","hands","C2500","discrete","Precision minimum",
                      f"1 {key}bus, 3 {n}, 2 {n}sense")
            self.resistor(n+"return",22,key+"bus",n+"sense",12,"hands")
            for i in "12":
                self.rc(n+"comp"+i,"C22p",n+" to "+n+"sense",12,"hands")
        self.resistor(key+"pull",22,key+"bus","VCC",12,"hands")
        return self.amp(key,key+"bus",block="hands")

    def absolute(self,key,src):
        return self.maximum(key,src,self.negative(key+"inv",src))

    def compare(self,key,a,b,feedback=True):
        # Equal lift arms, plus Schmitt feedback. Match its conductance on minus.
        for side, src in zip("PM",[a,b]):
            self.resistor(key+side+"in",4,src,key+side)
            self.resistor(key+side+"up",4,"lift",key+side)
            for item in self.plan["local"][-2:]:
                item["selection"]["gaps"].append(dict(field="divider ratio",
                    consequence="1% arms alone can reverse a small decision",
                    resolve=f"Screen {key}Pin/Pup and {key}Min/Mup ratios within 0.1% of unity, then check both trips"))
                item["test"] = "Measure the qualified pair ratio and verify input-referred trip error below 10 mV"
        if feedback:
            self.resistor(key+"hys","1M",key,key+"P")
            self.resistor(key+"bias","1M","half",key+"M")
        return self.comparator(key,key+"P",key+"M")

    def comparison_supply(self):
        self.amp("lift","+REF")
        self.scale("half","+REF",51,51)

    def line(self, key, level):
        self.negative(key+"inv","IN")
        self.cell(key+"vca",key+"inv",level,key+"sum")
        self.transimpedance(key)

    def decay(self,name,src,rin,release,count,clear=False):
        store = name+"cap"
        self.amp(name,store,block="hands")
        self.maximum(name+"peak",src,name,"hands")
        self.resistor(name+"feed",rin,name+"peak",name+"in" if clear else store,6,"hands")
        if clear:
            self.job("mux",name+"in to "+store+" while TRACK high","hands")
            self.job("mux","clearLimit to "+store+" while CLEAR high","hands")
            self.resistor("clearStop",1,"GND","clearLimit",6,"hands")
            self.job("nand","TRACK = NAND(CLEAR,CLEAR)","hands")
        for i in range(count):
            self.rc(name+"C"+str(i),"C1u",store+" to GND",6,"hands")
        self.resistor(name+"base",release,store,name+"tail",6,"hands")
        self.front("k"+name,"C5830005",f"1 {name}tail, 2+3 ground")

    def pack(self):
        # Keep slow contour buffers off the wideband rectifier quads.
        if self.idx == 89:
            jobs = self.jobs["path","amp"]
            slow = [x for x in jobs if x.split()[0] in {"lift","half","third","twoThird","HIGH","LOW","MID","minimum","HIGHlive","LOWlive"}]
            jobs[:] = [x for x in jobs if x not in slow]
            for i in range(0,len(slow),4):
                key = "levels"+str(i//4+1)
                rails = {r:self.rc(key+r,"C100",key+" "+r+" bypass to GND",12) for r in ("VCC","VEE")}
                slots = ["1/2/3","7/6/5","8/9/10","14/13/12"]
                used = [dict(slot=s,function=f) for s,f in zip(slots,slow[i:i+4])]
                parked = [dict(slot=s,function="Ground +, local unity feedback, output isolated") for s in slots[len(used):]]
                self.part(key,"path","quiet","ic","Contour buffers","OUT/−/+, 4 VCC 11 VEE",
                          rails=rails,programming=None,allocation=dict(instance=key,capacity=4,used=used,
                          unused=parked,bypass=list(rails.values())))
        super().pack()
