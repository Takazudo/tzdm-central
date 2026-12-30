"""Run with python3 -B -m prototype.C28.test. Pure desk checks."""
from cmath import exp
from copy import deepcopy
import importlib
from itertools import product
from math import ceil, log10, pi, sqrt
import sys
import unittest
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog, decode, digest, require
from . import audit as a
from .build import API, ROOT
from .front import CONTACTS

PROFILES = dict(i="HYCW-PJ301CM-146B",o="HYCW-PJ301CM-146B",s="PTL30-10R0-103B2",
                k="PTV09A-4025F-B104",t="2MS1T1B1M2QES-5")
ADAPTER = importlib.import_module("prototype.panel-tools.adapter") if "--panel" in sys.argv else None


def read(file):
    return decode((ROOT/(file+".json")).read_text(encoding="utf8"))


def legends(row, manifest):
    for c,item in zip(row["controls"],manifest,strict=True):
        k=c["id"]
        require(c["label"]==k[1:] and c["states"]==CONTACTS.get(k[1:],[]),"print mismatch")
        require(all(len(s)<=7 for s in c["states"]),"long throw")
        require(all(item[f]==v for f,v in c.items()),"stale interface")
        require(item["mpn"]==PROFILES[k[0]],"profile mismatch")
        if k[0]=="s":
            require(c["normal"]=="Up increases" and "B+ E− L free" in c["lamp"],"polarity")
        if ADAPTER:
            ADAPTER.check_profile(k,ADAPTER.KINDS[c["role"]],item["mpn"],c["centre_zero"])
            if k[0]=="s":
                for angle,high in [(0,3),(180,1)]:
                    track=ADAPTER.tracks([dict(control=k,rotation=angle)])[0]
                    require(track==dict(control=k,high=high,low=4-high,positive="B",negative="E",dummy="L"),"adapter")


class Identity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows={r["key"]:r for r in read("records")}
        cls.plans=read("recipes")
        cls.front=read("interfaces")
        cls.ids={k:v for k,v in catalog()[1].items() if v["circuit_group"]=="C28"}

    def test_complete(self):
        self.assertEqual(list(self.rows),list(self.ids))
        self.assertEqual(read("digests"),{k:digest(r) for k,r in self.rows.items()})
        self.assertEqual(sum(len(i["controls"]) for i in self.ids.values()),192)
        for k,r in self.rows.items():
            legends(r,self.front[k])
            self.assertEqual([c["id"] for c in r["controls"]],self.ids[k]["controls"])
            self.assertGreater(r["calculations"][-1]["result"],0)
            self.assertTrue(r["hold"] and r["tests"]=="NOT RUN")
            self.assertEqual(len([x for x in r["population"]["channels"] if x["instance"]=="pair"]),1)
            self.assertTrue(all(l["assembly"]=="unresolved" for l in r["population"]["lines"]))

    def test_wrong_data(self):
        key="P140-B"
        r=deepcopy(self.rows[key])
        c=next(x for x in r["controls"] if x["id"]=="tORDER")
        c["states"].reverse()
        self.assertNotEqual(digest(r),read("digests")[key])
        with self.assertRaisesRegex(ValueError,"print mismatch"):
            legends(r,self.front[key])
        r=deepcopy(self.rows[key])
        r["population"]["links"].pop()
        with self.assertRaisesRegex(ValueError,"connector"):
            check_circuit(r,self.ids[key])
        r=deepcopy(self.rows[key])
        r["population"]["channels"][0]["bypass"].clear()
        with self.assertRaisesRegex(ValueError,"bypass"):
            check_circuit(r,self.ids[key])
        plan=deepcopy(self.plans[key])
        plan["local"]=[x for x in plan["local"] if x["id"]!="hotPair"]
        with self.assertRaises(ValueError):
            API["reconcile"](self.rows[key],plan)

    def test_paths(self):
        for k,r in self.rows.items():
            signals={e["signal"] for e in r["diagram"]["edges"]}
            group=k[:4]
            pair=next(x for x in r["population"]["channels"] if x["instance"]=="pair")
            used={x["slot"]:x["function"] for x in pair["used"]}
            self.assertEqual(used.get("26"),"TEXT" if k=="P139-B" else None)
            self.assertEqual(used.get("25"),"KICK" if group>="P139" else None)
            self.assertEqual(used.get("18"),{"P136-A":"RAW","P138-A":"TAIL","P139-A":"WET"}.get(k))
            if group>="P139":
                self.assertTrue({"ORDER","KEY","EXT","CLKQ"}<=signals)
                self.assertIn("GP20…23 DIV FB ROOM LOW",signals)
                self.assertEqual("GP12 LOSS" in signals,group=="P140")
            if k=="P140-B":
                self.assertIn("SEND before output limit",signals)
                self.assertEqual(next(c["normal"] for c in r["controls"] if c["id"]=="iRET"),"SEND before output limit")
            adc=next(c for c in r["calculations"] if c["subject"]=="External ADC reserve")
            self.assertGreaterEqual(adc["result"],0)


class Conversion(unittest.TestCase):
    def test_signed_fittings(self):
        expected = {"P136-A": ("METALCV", "GP46"), "P137-A": ("RATECV", "GP46"),
                    "P138-B": ("RATECV", "GP45"), "P140-A": ("RELCV", "GP45")}
        plans = read("recipes")
        for row in read("records"):
            key = row["key"]
            parts = {p["id"]: p for p in plans[key]["local"]}
            signed = [c["id"][1:] for c in row["controls"] if c["range"].startswith("±5 V")]
            guards = [n for n in parts if n.startswith("GP") and n.endswith("guard")]
            if key not in expected:
                self.assertFalse(signed or guards)
                continue
            name, pin = expected[key]
            self.assertEqual(signed, [name])
            self.assertEqual(guards, [pin+"guard"])
            nets = {"feed": ("RC0603FR-0720KL", name, pin),
                    "bias": ("RC0603FR-0720KL", "+REF", pin),
                    "guard": ("RT0603BRD07100KL", "+REF", pin),
                    "load": ("RC0603FR-0710KL", pin, "GND")}
            for suffix, (mpn, src, dst) in nets.items():
                item = parts[pin+suffix]
                self.assertEqual(item["need"]["terminals"], src+" to "+dst)
                self.assertEqual(item["selection"]["mpn"], mpn)
                line, = [r for r in row["population"]["lines"] if pin+suffix in r["instances"]]
                self.assertEqual(line["mpn"], mpn)
            self.assertEqual(parts[pin+"guard"]["selection"]["order_code"], "C122538")
            self.assertAlmostEqual(next(x["result"] for x in row["calculations"]
                                        if x["subject"] == name+" guarded zero"), 6/4.2, places=5)

    def test_signed_range(self):
        # kΩ, V. Preserve the old negative example, including lost input information.
        old = lambda v: (v/19.8+5/20.2)/(1/19.8+1/20.2+1/10.1)
        self.assertAlmostEqual(old(-5), -.02512562814)
        self.assertAlmostEqual(-5*19.8/20.2, -4.900990099)
        self.assertEqual(max(0, old(-5)), max(0, old(-4.91)))
        corners = product((19.8,20.2), (19.8,20.2), (9.9,10.1), (99.9,100.1), (4.99,5.01))
        for feed, bias, load, guard, ref in corners:
            b = 1/bias + 1/guard
            self.assertLess(ref*b, .304)
            self.assertLess(feed*b, 1.22241)
            for shunt, rail in ((0,0),(.01,0),(.01,3.35)):
                r = 1/(1/feed+b+1/load+shunt)
                self.assertLess(r, 4.808)
                def node(x, delta=0):
                    return r*(x/feed + (ref+delta)*b + shunt*rail)
                lo, mid, hi = map(node, (-5,0,5))
                self.assertTrue(.20069 < lo < mid < hi < 2.67785)
                self.assertGreater(hi-lo, 2.23973)
                self.assertLess((5+lo)/feed, .28)
                if not shunt:
                    self.assertTrue(.21020 < lo < .26626 and 1.40694 < mid < 1.45042
                                    and 2.59227 < hi < 2.64584)
                for supply in (3.10,3.35):
                    q = supply/4096
                    low, high = round(lo/q), round(hi/q)
                    for change in (-.004,.004):
                        codes = [round(node(j/100,change)/q) for j in range(-500,501)]
                        self.assertTrue(0 < codes[0] < codes[-1] < 4095)
                        self.assertTrue(all(x < y for x,y in zip(codes,codes[1:])))
                        for j,c in enumerate(codes):
                            self.assertLess(abs(10*(c-low)/(high-low)-j/100), .00855)
        q = 3.35/4096
        self.assertLess((10*q+2.23973*1.22241*.004)/(2.23973-q), .00855)

    def test_dac_gain(self):
        # SLAS533B p4. Conditional linear slope screen away from the table point.
        def peaks(rails):
            return [.4*v*(1+error)*22*fb/(10*arm)
                    for v,error,fb,arm in product(rails,(-.06,.06),(.99,1.01),(.99,1.01))]
        rated = peaks([5])
        self.assertAlmostEqual(min(rated)*15/22, 2.764158416)
        self.assertAlmostEqual(max(rated)*15/22, 3.244242424)
        self.assertGreater(max(rated)*15/22, 3*1.02)
        screen = peaks([4.5,5.30])
        self.assertAlmostEqual(min(screen)*15/22, 2.487742574)
        self.assertAlmostEqual(max(screen)*15/22, 3.438896970)
        for peak in screen:
            self.assertTrue(.594 < 3/peak < .823)
            self.assertGreater(-20*log10(3/peak), 1.7)
        # Fixed calibration at the nominal point cannot track rail movement.
        self.assertLess(3*4.5/5, 3*.98)


class Voice(unittest.TestCase):
    def test_takeover(self):
        for ch in (0,1):
            for oh in (0,1):
                self.assertEqual(a.event(ch,oh,True),"kill")
        self.assertEqual([a.event(*x) for x in [(0,1,0),(1,1,0),(0,0,0)]],["OH","CH","rest"])
        for s in (0,.5,1):
            f=a.ratios(.5,s)
            self.assertEqual(f,sorted(set(f)))
            self.assertEqual(len(f),6)
        self.assertLess(a.ratios(.5,0)[-1],a.ratios(.5,1)[-1])
        self.assertAlmostEqual(a.ratios(1,1,5)[-1]/a.ratios(0,1,-5)[-1],4)

    def test_window(self):
        for n in (12000,60000,150000):
            for trim,end in [(1,0),(0,1),(3,-4)]:
                lo,hi,*_=a.addresses(n,trim,end,0)
                for rev in (True,False):
                    for phase in (0,.25,hi-lo-1,hi-lo-.01):
                        _,_,i,j,q=a.addresses(n,trim,end,phase,rev)
                        self.assertTrue(lo<=i<=j<hi and 0<=q<1)
                        self.assertTrue(all(lo<=k<hi for k in a.footprint(lo,hi,i)))
                        self.assertLessEqual(abs(a.vector(i)),1)
                    self.assertIsNone(a.addresses(n,trim,end,hi-lo,rev))
                    self.assertEqual(a.addresses(n,trim,end,0,rev)[2],hi-1 if rev else lo)
        with self.assertRaises(ValueError):
            a.addresses(1,1,1,0)
        with self.assertRaises(ValueError):
            a.footprint(0,12,12)
        self.assertEqual([a.pitch(0,-10),a.pitch(1,10)],[.5,1.5])

    def test_interpolation(self):
        for q in range(256):
            h=a.kernel(q/256)
            self.assertAlmostEqual(sum(h),1)
            self.assertLess(sum(map(abs,h)),1.82)
            for f,ref in ((.256,1),(.45,0),(.49,0)):
                response=abs(sum(v*exp(-2j*pi*f*i) for i,v in enumerate(h)))
                self.assertLess(abs(response-ref),.0003)


class Field(unittest.TestCase):
    def test_sync(self):
        for bpm in (80,120,150,200):
            c=a.Clock()
            self.assertEqual(c.times(),[100,200,300])
            t=60000/bpm
            for now in (0,5,t,t+30,2*t):
                c.edge(now)
            self.assertEqual(c.times(),[t/4,t/2,.75*t])
            c.edge(5000)
            self.assertEqual(c.period,t)
            c.edge(5300)
            c.edge(5600)
            self.assertEqual(c.period,300)
        c=a.Clock()
        for now in (0,401,804):
            c.edge(now)
        self.assertEqual(c.period,400.25)
        self.assertEqual([a.division(x,1) for x in (.30,.32,.68,.69)],[0,1,1,2])
        self.assertEqual(ceil(.5625*a.FS),26368)
        self.assertLess(26368+2,32768)

    def test_endpoint_jitter(self):
        for t in (300,750):
            for sign in (-1,1):
                for errors in ((0,sign*.125),(-sign*.125,sign*.125)):
                    c=a.Clock()
                    for i in range(8):
                        c.edge(i*t+errors[i%2])
                        self.assertEqual(c.period,400 if i<2 else t)
                        self.assertTrue(75<=min(c.times())<=max(c.times())<=562.5)
                    # Hold through a gap, then require two fresh intervals at the other stop.
                    restart=12*t
                    self.assertTrue(c.missing(restart))
                    c.edge(restart)
                    self.assertIsNone(c.candidate)
                    self.assertFalse(c.missing(restart))
                    after=1050-t
                    c.edge(restart+after+sign*.125)
                    self.assertEqual(c.period,t)
                    c.edge(restart+2*after)
                    self.assertEqual(c.period,after)
        c=a.Clock()
        for now in (0,299.75,599.5,899.25):
            c.edge(now)
        self.assertEqual(c.period,300)
        c.edge(899.25+750.375)
        self.assertIsNone(c.candidate)
        self.assertEqual(c.period,300)
        for _ in range(2):
            c.edge(c.last+750.25)
        self.assertEqual(c.period,750)

    def test_adc_recovery(self):
        self.assertEqual((a.ADC_MHZ,a.CONVERSION_US),(48,2))
        self.assertAlmostEqual(a.memory_codes(2,5.3,1),2.189,places=3)
        self.assertGreater(a.memory_codes(2,5.3,1),1)
        self.assertLess(a.memory_codes(a.RECOVERY_US,5.3,1),.157)
        self.assertEqual(a.scan_us(7,4),548)
        self.assertLess(a.scan_us(8,0),1000)
        for r,lo,hi in ((5.3,.95,1.1),(5.05,9.5,10.5)):
            # Bound the initial kick and slowest recovery independently at full scale.
            error=a.memory_codes(a.RECOVERY_US,r,hi,3.208)*hi/lo
            self.assertLess(error,.33)
        self.assertGreater(a.memory_codes(a.RECOVERY_US,5.3,1.1,3.208,5),1)

    def test_press_return(self):
        work=a.transition(press=True)
        self.assertEqual(work,[("down",0)]*36+[("settle",0)]*18+
                         [("clear",256)]*256+[("up",0)]*36)
        self.assertLess(17*a.BLOCK_S,.006)
        self.assertGreaterEqual(18*a.BLOCK_S,.006)
        for tau in (.00047,.00060):
            for ret in (-1,1):
                for m in (0,.35,1):
                    rows=list(a.press_witness(ret,.6,m,tau))
                    self.assertEqual(rows[0][-1],m*ret)
                    self.assertLess(rows[36][1],3.098)
                    self.assertEqual(rows[54][0],"clear")
                    for stage,vc,dry,wet in rows:
                        self.assertEqual(dry,(1-m)*.6)
                        if stage=="clear":
                            self.assertGreater(vc,3.098)
                            self.assertLess(abs(wet),10**(-50/20))
                    self.assertGreaterEqual(abs(rows[-1][-1]),.60*m)

    def test_transitions(self):
        workload=a.transition()
        self.assertEqual(sum(n for stage,n in workload),65536)
        self.assertLessEqual(max(n for stage,n in workload),256)
        self.assertEqual([stage for stage,n in workload][35:37],["down","clear"])
        for u in range(101):
            old,new=a.crossfade(u/100)
            self.assertTrue(0<=old<=1 and 0<=new<=1)
            self.assertAlmostEqual(old+new,1)
            self.assertLessEqual(.8*(old+new),.8)
            self.assertEqual(a.mix(.4,.9*old,0,.1),.4)
        for room in (.25,.9,2.5):
            for n,g in zip(a.LENGTHS,a.feedback(room)):
                self.assertLess(g,.884)
                self.assertAlmostEqual(20*log10(g)*room*a.FS/n,-60)

    def test_isolation(self):
        for tex in (-1,0,.5,1):
            dry,wet,key=a.split(0,tex,.75)
            self.assertEqual((dry,key),(0,0))
            self.assertEqual(wet,.75*tex)
        for ext in (0,1):
            self.assertEqual(a.selection(0,ext,.3,1,5),.3)
            self.assertEqual(a.selection(1,ext,1,None,None),0)
        self.assertEqual([a.selection(1,1,1,.3,v) for v in (-9,0,2.5,9)],[0,0,.5,1])
        self.assertEqual(a.selection(1,0,1,.3,5),.3)
        for d in (0,.5,1):
            g=a.duck(d,1)
            self.assertAlmostEqual(20*log10(g),-24*d)
            self.assertAlmostEqual(10**(-.792*d/.66),g)
            self.assertEqual(a.duck(d,0),1)
            self.assertEqual(a.mix(.4,.9,0,g),.4)
            self.assertEqual(a.mix(.4,.9,1,g),.9*g)
            self.assertAlmostEqual(a.mix(.4,.9,.35,g)-.35*.9*g,.65*.4)
        for peak in (1,2,3):
            servo=.66*log10(peak/.5)
            self.assertAlmostEqual(peak*10**(-servo/1.32),sqrt(peak*.5))

    def test_order(self):
        for drive,expected in [(0,0),(1,.04576),(2,.15239),(4,.35179)]:
            gain,err,clips=a.residual(drive)
            self.assertEqual(clips,[0,0])
            self.assertAlmostEqual(err,expected,delta=.00001 if drive else 1e-9)
            print(f"drive {drive} · match {gain:.6f} · residual {err:.6g}")
        gain,err,clips=a.residual(2,.8,2.5,26368)
        self.assertEqual(clips,[0,0])
        self.assertAlmostEqual(err,.01491,places=5)


if __name__=="__main__":
    unittest.main(argv=[arg for arg in sys.argv if arg!="--panel"])
