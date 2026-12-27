"""C11 analog and logic building blocks. No generation outside this directory."""
from pathlib import Path
from prototype.C01.parts import API, Build
from prototype.C09.parts import Circuit
from .bias import bias_source

ROOT = Path(__file__).resolve().parent


def check_passives(needs):
    """Reject named two-terminal passives with the same node on both sides."""
    for item in needs:
        if item["kind"]!="passive":
            continue
        ends=item["terminals"].partition(" · ")[0]
        left,sep,right=ends.partition(" to ")
        if sep and left.strip()==right.strip():
            raise ValueError(f"{item['id']} has identical terminals at {left}")


class Contour(Circuit):
    def __init__(self, identity):
        Build.__init__(self)
        # Reserve feedback complements before building combinational expressions.
        for name in ("START","DELAYED","armed","atLow"):
            self.inv[name]="not"+name
            self.inv["not"+name]=name
        self.ident = identity
        self.idx = int(identity["key"][1:4])
        self.v = identity["key"].split("-")[1]
        self.math, self.bias = [], []
        self.special = {"cell": [], "product": []}
        self.block("rack","engine","power","Protect the bus and make two separate 5 V domains",
                   "SS14 then PTC and reservoir per rail. Keep analog references separate from logic.",
                   "Shrouded 10-pin entry, REF5050 and inverter, filtered UA78L05 and gate threshold")
        self.block("hands","front","mixed","Read the gesture and patch",
                   "Ground empty tips. Follow each wiper separately from its integral red lamp.",
                   "Gate hysteresis, CV clamps, buffered dividers and local indicator loops")
        self.block("send","front","analog","Drive the cable",
                   "Each return names the signal at its own driver plus input.",
                   "OPA4197 with 1.5 kΩ isolation, tip feedback via 100 kΩ and 1 nF local feedback")
        for recipe in ("power","logic","reference","threshold"):
            self.call(recipe,"rack","bus"+recipe)
        self.cross("rack","hands","supply",["VCC","VEE","GND","+REF","-REF","GND","5V","CREF","GND"])
        self.edge("hands","send","VCC VEE GND","supply")
        self.edge("rack","path","VCC VEE GND +REF -REF 5V","supply")
        self.edge("rack","time","5V GND","supply")

    def start(self, reset=None):
        # Schmitt inputs must actually be buffered twice. neg(neg(x)) is optimized away.
        self.rc("por","R100","5V to POR",block="time")
        self.rc("porC","C1u","POR to ground",block="time")
        self.part("emptyPOR","time","C2500","discrete","Discharge reset store",
                  "1 POR, 3 and 2 5V. Require complete discharge after brownout")
        self.gate("POR", self.neg(reset) if reset else "5V","STOP")
        self.gate("STOP","STOP","RUN")
        self.inv.update(STOP="RUN",RUN="STOP")

    def timer(self,q,trigger,r,c):
        self.job("time",q+" on "+trigger+" rise at B, A low, /CLR RUN, inverse not"+q,"time")
        self.rc(q+"R",r,q+" RXCX to 5V",block="time")
        for i in range({"C100":1,"C1u":10}[c]):
            self.part(q+"Timing"+str(i),"time","laneStore","passive","Pulse dielectric",
                      q+" CX to RXCX",limits={"V":50},stress=12)
        self.inv[q],self.inv["not"+q]="not"+q,q
        return q

    def clock(self):
        self.gate("tickRC","tickRC","osc")
        self.gate("osc","osc","tick")
        self.rc("oscR","R37","osc to tickRC",block="time")
        self.rc("oscC","C10","tickRC to GND",block="time")
        self.number("State clock","1 / (2 ln(2) × 37.4 kΩ × 10 nF)",1928.8,"Hz",
                    "Example Schmitt trip points 1/3 and 2/3 supply. Qualify 1…5 kHz over parts and temperature")

    def sync(self, name, sig):
        return self.reg(name,self.reg(name+"Meta",sig,"tick"),"tick")

    def alias(self, name, sig):
        self.gate(self.neg(sig),"5V",name)
        return name

    def select(self, name, choices):
        for i,(signal,enable) in enumerate(choices):
            leg = name+"leg"+str(i)
            self.resistor(leg,15,signal,leg,12)
            self.mux(leg,enable,name+"tap")
        self.resistor(name+"bleed","1M",name+"tap","GND")
        return self.amp(name,name+"tap")

    def mix(self, name, *terms):
        for i,(signal,r) in enumerate(terms):
            self.resistor(name+str(i),r,signal,name+"tap",6 if r==1 else 12)
        return self.amp(name,name+"tap")

    def compare(self, name, a, b):
        # Match both source impedances and keep LM393B common mode above ground.
        for leg,sig in (("A",a),("B",b)):
            self.resistor(name+leg+"src",51,sig,name+leg)
            self.resistor(name+leg+"lift",51,"+REF",name+leg)
        return self.comparator(name,name+"A",name+"B")

    def storecap(self, name, node, count=1):
        for i in range(count):
            self.part(name+"C"+str(i),"path","laneStore","passive","Timing dielectric",
                      node+" to ground",limits={"V":50},stress=12)

    def drain(self, name, node, clear):
        self.resistor(name+"empty",15,node,name+"dump",12)
        self.mux(name+"dump",clear,"GND")

    def rc_time(self, name, clear, count=10):
        node = name+"cap"
        self.resistor(name+"feed","1M","+REF",node)
        self.storecap(name,node,count)
        self.drain(name,node,clear)
        return self.amp(name,node)

    def current(self, name, control):
        # Error amp raises the PNP base when its emitter is too low.
        self.resistor(name+"sense",100,"+REF",name+"E")
        self.amp(name+"drive",control,name+"E")
        self.resistor(name+"stop",10,name+"drive",name+"B")
        self.rc(name+"fast","C22p",name+"drive to "+name+"E",12)
        self.bias.append(name)
        return name+"I"

    def ramp(self, name, target, speed, clear="STOP", mod="GND"):
        cmd=self.mix(name+"cmd",(speed,100),(mod,"1M"),("GND","1M"))
        bias=self.current(name,cmd)
        for key,sig in (("goal",target),("sense",name)):
            self.resistor(name+key+"in",10,sig,name+key)
            self.resistor(name+key+"foot",10,name+key,"GND")
        self.job("ota",f"{bias}, diode open, + {name}goal, − {name}sense, I to {name}cap, buffer input grounded, output open")
        self.storecap(name,name+"cap",10)
        self.drain(name,name+"cap",clear)
        return self.amp(name,name+"cap")

    def pack(self):
        for i in range(0,len(self.bias),2):
            tag = "pnp"+str(i//2+1)
            pins = []
            for j,slot in enumerate(("1/2/6","4/5/3")):
                n = self.bias[i+j] if i+j<len(self.bias) else None
                pins.append(slot+" "+(f"{n}E {n}B {n}I" if n else "GND GND open"))
            choice,sources=bias_source()
            self.plan["local"].append(dict(id=tag,reason="Supply a floating OTA bias per servo",
                test="Measure both collector currents with one target at each extreme",
                need=dict(id=tag,block="path",kind="discrete",role="Independent PNP sources",terminals="E/B/C "+", ".join(pins)),
                selection=choice,sources=sources))
        # Keep signal conditioning on the quiet quad. Reserve the fast part for the VCA and its outputs.
        jobs=self.jobs["path","amp"]
        rapid = [j for j in jobs if j.split()[0] in ("firstdrive","seconddrive","negFirst","negSecond")]
        slow = [j for j in jobs if j not in rapid]
        self.jobs["path","amp"]=rapid
        for i in range(0,len(slow),4):
            key="rearSlow"+str(i//4+1)
            pins=["1/2/3","7/6/5","8/9/10","14/13/12"]
            used=[dict(slot=s,function=f) for s,f in zip(pins,slow[i:i+4])]
            unused=[dict(slot=s,function="Ground plus, minus follows isolated output") for s in pins[len(used):]]
            rails={r:self.rc(key+r,"C100",key+" "+r+" bypass to GND",12) for r in ("VCC","VEE")}
            self.part(key,"path","quiet","ic","Timing and level servos","OUT/−/+, 4 VCC 11 VEE",rails=rails,
                      programming=None,allocation=dict(instance=key,capacity=4,used=used,unused=unused,bypass=list(rails.values())))
        super().pack()
