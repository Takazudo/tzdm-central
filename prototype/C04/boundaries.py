"""Calculated regression cases for the loaded boundary and the two analog timers."""
import json
import math
import re
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parent
ROWS={r["key"]:r for r in json.loads((ROOT/"records.json").read_text())}


def slots(r):
    return [j["function"] for ic in r["population"]["channels"] for j in ic["used"]]


def reset_time(r):
    """Return conservative post-release time in ms. A level-only reset has no extension."""
    jobs=slots(r)
    if "STOP = NAND(POR, notRESET)" in jobs:
        return 0.
    need={n["id"]:n["terminals"] for n in r["population"]["needs"]}
    parts={id:l["order_code"] for l in r["population"]["lines"] for id in l["instances"]}
    for k,code in {"releaseR":"C105578","releaseC":"C85973","resetLimit":"C110776",
                   "midTop":"C122538","midFoot":"C122538","readypull":"C98220"}.items():
        assert parts[k]==code and need[k]
    assert all(need[k].startswith(ends) for k,ends in {
        "releaseR":"+REF to release","releaseC":"release to GND","resetLimit":"GND to resetSink",
        "midTop":"+REF to mid","midFoot":"mid to GND","readypull":"5V to ready"}.items())
    assert "resetSink through switch high on RESET to release" in jobs
    assert "ready open collector, + release and − mid" in jobs
    assert "resetHold = NAND(notRESET, ready)" in jobs
    assert "STOP = NAND(POR, notresetHold)" in jobs
    assert "RUN = NAND(STOP, STOP)" in jobs
    # Upper bound on voltage left after 400 µs of the allowed 500 µs input.
    vmax=5.01
    start=vmax*math.exp(-400e-6/(1351*10.5e-9))+1351*(vmax/990000+50e-9)
    assert start<.010
    fast=vmax+50e-9*1010000
    low=4.99*.4995-.010
    slow=4.99-50e-9*1010000
    high=5.01*.5005+.010
    assert -1010000*10.5e-6*math.log(1-high/slow)<8
    return 990000*9.5e-6*math.log((fast-.010)/(fast-low))


def tip(us):
    r=1500
    load=100000
    tau=(r*load/(r+load))*10e-9
    return 3.2*load/(r+load)*(1-math.exp(-us*1e-6/tau))


def deadline(r,due,bar,width=10000):
    """Same-bin BAR wins. Times in µs, rounded onto the arbitration grid."""
    onset=10*((due+5)//10)
    if onset>=bar:
        return None
    policy=r["behavior"]["clipping"]
    if "even during an output high" in policy:
        minimum=0
    else:
        minimum=int(re.search(r"minimum high (\d+) µs",policy)[1])
    return onset,max(onset+minimum,min(onset+width,bar))


class Boundaries(unittest.TestCase):
    def test_external_reset(self):
        for v in ("Core","A","B"):
            with self.subTest(version=v):
                r=ROWS["P018-"+v]
                blank=reset_time(r)
                residual=2.45*math.exp(-(.5+blank)/(1351*105e-6))
                self.assertLess(residual+2*1.225,2.5,
                    f"external 500 µs leaves {residual*1000:.2f} mV before two packets")
                self.assertGreaterEqual(blank,5)
                self.assertLess(blank,8)
                self.assertLess(2.45*math.exp(-blank/(1351*105e-6)),.010)
                # A second pulse before rearm can only reduce the starting
                # voltage of the delay capacitor relative to a full 5.01 V.
                cap=5.01*(1-math.exp(-blank/2/9.405))
                residual_cap=cap*math.exp(-400e-6/(1351*10.5e-9))+.007
                self.assertLess(residual_cap,.010)
                restart=9.405*math.log((5.0605-residual_cap)/(5.0605-2.482505))
                self.assertGreaterEqual(restart,blank)
                self.assertIn("0.5 ms",r["behavior"]["reset"])
                self.assertIn("1.225",r["experiment"]["procedure"])

    def test_fill_phase(self):
        r=ROWS["P019-A"]
        self.assertTrue(any("reload on oscTripClean" in j for j in slots(r)))
        period=100.
        reload_ms=.7*100000*100e-9*1000
        first=200+period-reload_ms
        targets=list(map(float,re.search(r"(\d+) and (\d+) ms",r["experiment"]["criterion"]).groups()))
        self.assertEqual(len(targets),2)
        for expected,onset in zip(targets,(first,first+period)):
            self.assertAlmostEqual(onset,expected,delta=5)
        self.assertGreater(first+2*period,455)
        self.assertAlmostEqual((period-reload_ms)*4.4/400,1.023)

    def test_adjacent_bar(self):
        for v in ("Core","A","B"):
            with self.subTest(version=v):
                r=ROWS["P020-"+v]
                due=1000000-250010
                bar=750000
                start,end=deadline(r,due,bar)
                self.assertEqual(start,749990)
                self.assertGreater(tip(end-start),2.2,
                    f"BAR after {bar-start} µs leaves {tip(end-start):.3f} V")
                self.assertEqual(end,750990)
                self.assertLess(tip(10),2.2)
                self.assertIsNone(deadline(r,bar,bar))
                self.assertIsNone(deadline(r,bar+10,bar))
                self.assertEqual(deadline(r,bar-2000,bar)[1],bar)
                self.assertEqual(deadline(r,bar-2000,bar,1000)[1],bar-1000)
                # Immediate new attack needs a full preceding low interval.
                next_attack=max(end+1000,bar)
                self.assertEqual(next_attack,751990)
                self.assertIsNone(deadline(r,next_attack,next_attack))
                # FIRST shares the first actual launch. No pulse for a cancelled start.
                requests=[749990,750000,750010]
                admitted=[span for t in requests if (span:=deadline(r,t,bar))]
                self.assertEqual(admitted,[(749990,750990)])
                self.assertEqual(admitted[:1],[(start,end)])
                # Under the stated 2 ms input period the 65th strike can land
                # one bin before BAR. A same-bin hit becomes capture number one.
                capture=[bar-10-2000*j for j in reversed(range(65))]
                excess=[t for t in capture if t<bar][64:]
                self.assertEqual(deadline(r,excess[0],bar),(749990,750990))
                capture[-1]=bar
                self.assertFalse([t for t in capture if t<bar][64:])
                self.assertEqual([t-bar for t in capture if t>=bar],[0])
                self.assertIn("FIRST",r["behavior"]["clipping"])
                self.assertIn("FULL",r["behavior"]["clipping"])
                self.assertIn("749.990",r["experiment"]["procedure"])

    def test_mirror_identity(self):
        for v in ("Core","A","B"):
            with self.subTest(version=v):
                r=ROWS["P019-"+v]
                sources={s["id"]:s for s in r["sources"]}
                for l in r["population"]["lines"]:
                    if l["order_code"]!="C105887":continue
                    self.assertEqual(l["mpn"],"BCM857BS,115")
                    self.assertIn("SOT363-3",l["package"])
                    self.assertIn("934058729115",str([sources[i] for i in l["evidence"]]))
                    self.assertEqual({g["field"] for g in l["gaps"]},{"low-current matching","assembly"})


if __name__=="__main__":
    unittest.main()
