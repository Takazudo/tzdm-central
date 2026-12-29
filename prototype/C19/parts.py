"""Population helpers for two-board time effects, with local evidence."""
from pathlib import Path
from prototype.C01.parts import Build, API, REG
from prototype.C09.parts import Circuit as Analog

ROOT = Path(__file__).resolve().parent
NEW = {
    "delay": ("Princeton Technology", "PT2399S", "SOP-16 300 mil", "44 kbit echo",
              "4.5…5.5 V, recommended clock ≤5 MHz", "V1.9 March 2022", "pp 2–5 surround, pins, Table 1 and AC at 4 MHz",
              "https://www.princeton.com.tw/Portals/0/activeforums_Attach/PT2399.pdf?ver=PZ_kutpQgkUU_Pub3D3xbQ%3D%3D",
              "LCSC", "C85146", "https://www.lcsc.com/product-detail/audio-interface-ics_ptc-princeton-tech-pt2399s_C85146.html",
              "Confirm wide body and V1.9 time curve at both limits, including hot restart."),
    "drive": ("Texas Instruments", "OPA551UA", "D SOIC-8 tube", "Unity stable power amplifier",
              "±4…30 V", "SBOS100B", "§5, §6 supply and package addendum, D package",
              "https://www.ti.com/lit/ds/symlink/opa551.pdf", "DigiKey", "OPA551UA-ND",
              "https://www.digikey.com/en/products/detail/texas-instruments/OPA551UA/295613",
              "Prove short, coil kickback and thermal margin on an isolated dummy load before attaching the tank."),
    "pickup": ("Texas Instruments", "OPA1652AIDR", "D SOIC-8 reel", "Dual FET input recovery",
               "±2.25…18 V", "SBOS477B", "§5 dual D pinout, electrical characteristics and package addendum",
               "https://www.ti.com/lit/ds/symlink/opa1652.pdf","LCSC","C30025",
               "https://www.lcsc.com/product-detail/Audio-OpAmps_TI_OPA1652AIDR_OPA1652AIDR_C30025.html",
               "Measure hum and gain with actual output-coil impedance and long pickup cable."),
    "codec": ("Texas Instruments","PCM3060PWR","PW TSSOP-28 reel","Stereo 24-bit ADC and DAC",
              "Analog 4.5…5.5 V, digital 2.7…3.6 V", "SLAS533B","pp 2–9, 15–16, 23–25 and package addendum",
              "https://www.ti.com/lit/ds/symlink/pcm3060.pdf","DigiKey","296-38201-2-ND",
              "https://www.digikey.com/en/products/detail/texas-instruments/PCM3060PWR/1900019",
              "Measure filter rejection, converter loading and rail current at 256 fs and 46.875 kHz."),
}


def choice(code):
    maker, mpn, package, spec, rating, revision, loc, url, supplier, order, listing, test = NEW[code]
    fields = dict(manufacturer=maker, mpn=mpn, suffix=mpn, package=package, value_spec=spec,
                  tolerance="Parameter limits in cited tables", rating=rating, supplier=supplier,
                  order_code=order, assembly="unresolved", rationale=spec+" in the time path",
                  gaps=[dict(field="assembly", consequence="No process acceptance",
                             resolve="Check JLCPCB, then Global Sourcing, then consignment for "+mpn),
                        dict(field="application", consequence="Transfer at design extremes uncertain", resolve=test)])
    evidence = []
    for auth, link, rev, where, keys, verdict in [
        ("manufacturer",url,revision,loc,"manufacturer mpn package suffix value_spec tolerance rating",
         "PASS - primary-source confirmed"),
        ("supplier",listing,"Listing read 2026-12-27","Maker, model, packing and part number",
         "manufacturer mpn package supplier order_code","CONFIRMED - distributor identity only")]:
        evidence.append(dict(id=code+"-"+auth, authority=auth, url=link, revision=rev, locator=where,
                             date="2026-12-27", conditions=" · ".join(k+"="+fields[k] for k in keys.split()),
                             verdict=verdict))
    return fields, evidence


class Instrument(Analog):
    def __init__(self, identity):
        Build.__init__(self)
        self.ident = identity
        self.idx = int(identity["key"][1:4])
        self.v = identity["key"].split("-")[1]
        self.digital = self.idx >= 93
        self.math, self.special = [], {"cell":[]}
        self.block("rack","engine","power","Limit rack faults and isolate bias",
                   "Feed front and processing from protected rails","Keyed bus, PTCs, series diodes and REF5050 with inverse")
        self.block("hands","front","mixed","Sense patch and travel",
                   "Terminate normals and read wipers locally","Tip protection, followers, lamp servos and maintained contacts")
        self.block("send","front","analog","Separate cable loads","Each send has an independent limit",
                   "Unity before 1.5 kΩ except dedicated spring ballast")
        self.call("power","rack","rack")
        self.call("reference","rack","ref")
        self.cross("rack","hands","supply",["VCC","VEE","GND","+REF","-REF","GND"])
        self.edge("hands","send","VCC VEE GND","power")
        self.edge("rack","path","VCC VEE GND ±REF","power")
        if self.digital:
            self.call("processor","clock","cpu")
            self.block("clock","engine","logic","Service synchronous audio and control",
                       "Timestamp gates, double buffer samples and keep volatile state in SRAM",
                       "RP2354B with integral flash, crystal, converters, RUN, BOOT and SWD")
            self.edge("rack","clock","VCC GND","power")
            self.edge("clock","path","3V2 RESET MCLK BCLK LRCK DAC","power and 3V2 I²S")
            self.edge("path","clock","ADC and scan bank","I²S and 0…3 V")
            self.cross("clock","hands","digital supply",["3V2","GND"])
        else:
            self.block("time","engine","logic","Suppress power-on events",
                       "Qualify contact and gate transitions","5 V Schmitt logic and RC release")
            self.call("logic","rack","logic")
            self.edge("rack","time","5V GND","supply")
            self.edge("time","path","RUN and qualified commands","5 V logic")
            self.cross("rack","hands","logic bias",["5V","GND"])
            self.run()
        if self.idx != 92:
            self.converter()
        if self.idx in (91,92,93):
            self.part("railCatch","rack","C47460","discrete","Reverse rail guard","Anode VEE, cathode GND")

    def raw(self,key,code,ends,stress,block="path"):
        self.part(key,block,code,"passive",ends,ends,limits=REG[code]["limits"],stress=stress)
        return key

    def chip(self,key,code,pins,jobs,rails,block="path"):
        bypass={r:self.rc(key+"dec"+str(i),"C100",r+" to GND",12,block) for i,r in enumerate(rails)}
        allocation=dict(instance=key,capacity=len(jobs),used=[dict(slot=s,function=f) for s,f in jobs],
                        unused=[],bypass=list(bypass.values()))
        params=dict(rails=bypass,allocation=allocation,programming=None)
        if code not in NEW:
            self.part(key,block,code,"ic",jobs[0][1],pins,**params)
            return
        fields, sources=choice(code)
        self.plan["local"].append(dict(id=key,need=dict(id=key,block=block,role=fields["value_spec"],
            kind="ic",terminals=pins),reason=jobs[0][1],test=NEW[code][-1],selection=fields,sources=sources,**params))

    def converter(self):
        self.block("local","engine","power","Keep converter clocks off the reference",
                   "Dedicated nominal 5 V for audio ICs","TPS562208 synchronous buck")
        self.edge("rack","local","VCC GND","supply")
        self.edge("local","path","VA GND","5 V analog power")
        self.chip("supply","C91301","1 GND 2 SW 3 VIN from VCC 4 FB 5 EN 6 BST",
                  [("1","Regulate VA")],["VIN"],"local")
        for k,c,t,v in [
            ("enable","C14675","VCC to EN",12),("bias","C114065","EN to ground",3),
            ("bulk","C13585","VCC to ground at VIN",12),("boot","C14663","BST to SW",6),
            ("energy","C167874","SW to VA",[1.2,2.1]),("upper","C861458","VA to tap",6),
            ("middle","C99782","tap to FB",6),("foot","C98220","FB to ground",1)]:
            self.raw("va"+k,c,t,v,"local")
        # Five 10 µF reservoirs total, including the ones at the audio packages.
        for i in range(4 if self.digital else 3):
            self.raw("vaout"+str(i),"C13585","VA to GND",6,"local")
        bypass = 1 if self.digital else 2
        high = (50 + .1*bypass)*1.10*1.15
        self.number("Audio rail",".768 × (1 + 55.7/10)",.768*6.57,"V",
                    "TPS562208 SLVSD91D §§5.5, 7.2.2. Calculated 4.866…5.229 V corners. Require ≤5.30 V including ripple.")
        self.number("VA nominal",f"5 × 10 + {bypass} × .1",50+.1*bypass,"µF",
                    "Entire direct rail including pin bypass. Verify 20…68 µF effective under bias and temperature.")
        self.number("VA lower screen","50 × .90 × .85 × .60",50*.9*.85*.6,"µF",
                    "Exclude bypass credit. Require ≥60% combined retention after initial tolerance and temperature.")
        self.number("VA upper screen",f"(50 + .1 × {bypass}) × 1.10 × 1.15",high,"µF",
                    "No loss assumed. Recheck effective LC, load steps and start-up before accepting the reduced reservoirs.")
        ripple=3/(3.3*.45)
        charge=high*.006
        self.number("VA charging current",f"{high:.5f} µF × 6 V/ms",charge,"A",
                    "Conditional ramp ceiling. Allow another 0.65 A for all indirect loads including bias charging.")
        self.number("Buck ripple","(12/4)/(3.3 × .45)",ripple,"A pp",
                    "Upper envelope over the ramp. Require effective L ≥3.3 µH and switching ≥450 kHz in this model.")
        self.number("Start peak","charging + .65 + ripple/2",charge+.65+ripple/2,"A",
                    "Screen at 2.10 A peak against 2.32 A derated. Check actual waveform and hot saturation.")
        self.number("Start RMS","sqrt((charging + .65)² + ripple²/12)",((charge+.65)**2+ripple**2/12)**.5,"A",
                    "Triangular envelope. Screen at 1.20 A RMS against 1.60 A derated. Inrush excluded from continuous rail budget.")

    def lowpass(self,key,src,r=10,c="C1"):
        self.resistor(key+"R",r,src,key+"pole")
        self.rc(key+"C",c,key+"pole to GND",12)
        return self.amp(key,key+"pole")

    def low_current(self,block):
        # Extend the pilot's follower allocation to the low-current rear stages.
        jobs=self.jobs[block,"amp"]
        for i in range(0,len(jobs),4):
            key=block+"low"+str(i//4+1)
            pins="1/2/3 7/6/5 8/9/10 14/13/12".split()
            used=[dict(slot=p,function=f) for p,f in zip(pins,jobs[i:i+4])]
            spare=[dict(slot=p,function="Ground +, feedback −, isolate output") for p in pins[len(used):]]
            caps={r:self.rc(key+r,"C100",key+" "+r+" to ground",12,block) for r in ("VCC","VEE")}
            self.part(key,block,"quiet","ic","Signal and control processing","OUT/−/+, 4 VCC 11 VEE",
                      allocation=dict(instance=key,capacity=4,used=used,unused=spare,bypass=list(caps.values())),
                      rails=caps,programming=None)
        jobs.clear()
    def pack(self):
        for block in ("send","path"):
            self.low_current(block)
        super().pack()
