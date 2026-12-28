"""Settled-state screens on the expanded circuit, independent of the ideal motion models."""
from functools import lru_cache
from itertools import product
from math import exp
import re
from . import spring

HI = (4.98, 5.02)
COLLECTOR = ((0., .55), (4.6, 5.25))
OFFSET = (-.004, .004)
BIAS = (-100e-9, 100e-9)


def resistor(parts, name, terminals=None):
    p = parts[name]
    if terminals:
        assert p["need"]["terminals"] == terminals, name
    r = p["limits"]["ohm"]
    tol = p["limits"]["pct"] / 100
    margin = .001 if tol <= .001 else .005
    return r * (1 - tol - margin), r * (1 + tol + margin)


def divider(parts, name):
    top = resistor(parts, name+"top", f"hi to {name} tap")
    foot = resistor(parts, name+"foot", f"{name} tap to GND")
    return (HI[0]*foot[0]/(top[1]+foot[0]) - .002,
            HI[1]*foot[1]/(top[0]+foot[1]) + .002)


def brake_floor(parts, bottom):
    # Sweep both gain stages and include a slightly negative buffer residual.
    values = [(x/r + y/s)*f*g/h + e for x,r,y,s,f,g,h,e in product(
        bottom, resistor(parts, "bandMinusin0", "bottom to bandMinus virtual ground"),
        (-.002,.015), resistor(parts, "bandMinusin1", "BRAKE to bandMinus virtual ground"),
        resistor(parts, "bandMinusfb"), resistor(parts, "bandfb"),
        resistor(parts, "bandin0"), (-.005,.005))]
    return min(values), max(values)


def trip(pa, pb, ma, mb, h, hi, c, offset, ip, im, ref, reverse=False):
    gp = 1/pa + 1/pb + 1/h
    gm = 1/ma + 1/mb
    if reverse:  # Solve for falling state on the minus input.
        vp = (ref/pa + hi/pb + c/h + ip)/gp
        return ma*((vp-offset)*gm - hi/mb - im)
    vm = (ref/ma + hi/mb + im)/gm
    return pa*((vm+offset)*gp - hi/pb - c/h - ip)


@lru_cache(None)
def limits(arms, ref, reverse):
    # Parallel pairs and the series chain each have monotone end limits.
    result = []
    for collector in COLLECTOR:
        seen = [trip(*corner, reverse=reverse) for corner in product(
            *arms, HI, collector, OFFSET, BIAS, BIAS, ref)]
        result.append((min(seen), max(seen)))
    print("trip mV, collector low then high", "minus" if reverse else "plus",
          [[round(v*1000, 3) for v in pair] for pair in result])
    return result


def network(parts, channels, name, a, z, *, nominal=False):
    def arm(label, terminals):
        ends = resistor(parts, label, terminals)
        return (parts[label]["limits"]["ohm"],) if nominal else ends

    assert f"{name} open collector, + {name}P and − {name}M" in channels
    assert resistor(parts, name+"pull", "5V to "+name)[1] < 10200
    arms = []
    for side, source in (("P", a), ("M", z)):
        node = name+side
        arms.append(arm(node+"a", source+" to "+node))
        b,c = [arm(node+i, "hi to "+node) for i in "bc"]
        bias = tuple(x*y/(x+y) for x,y in zip(b,c))
        if name=="inbound" and side=="M":
            d = arm(node+"d", "hi to "+node)
            bias = tuple(x*y/(x+y) for x,y in zip(bias,d))
        arms.append(bias)
    count = 5 if name=="inbound" else 3
    nodes = [name] + [name+"fb"+str(i) for i in range(1,count)] + [name+"P"]
    series = [arm(name+"hys"+str(i), src+" to "+dst)
              for i,(src,dst) in enumerate(zip(nodes, nodes[1:]))]
    arms.append(tuple(map(sum, zip(*series))))
    return tuple(a[0] for a in arms) if nominal else tuple(arms)


def window(parts, channels, name, a, z, ref, reverse=False):
    return limits(network(parts,channels,name,a,z), ref, reverse)


class Logic:
    """Read actual assigned sections. An externally committed owner/direction breaks latch loops."""
    def __init__(self, channels):
        self.nand = {}
        self.switch = {}
        self.ff = {}
        for line in channels.splitlines():
            m = re.fullmatch(r"(\w+) = NAND\((\w+), (\w+)\)", line)
            if m:
                self.nand[m[1]] = m[2], m[3]
            m = re.fullmatch(r"(.+) through switch high on (\w+) to (.+)", line)
            if m:
                self.switch[m[1],m[3]] = m[2]
            m = re.fullmatch(r"(\w+) samples (\w+) on (\w+) rise. /CLR (\w+), /PRE high, complement (\w+)", line)
            if m:
                self.ff[m[1]] = m[2], m[3], m[4], m[5]
        self.state = {"5V":True, "GND":False, "POR":True}
        self.last = {}
        for q,(_,_,_,nq) in self.ff.items():
            self.state[q], self.state[nq] = False, True
            self.last[q] = False

    def value(self, name):
        if name in self.state:
            return self.state[name]
        a,b = self.nand[name]
        return not (self.value(a) and self.value(b))

    def on(self, path, dest):
        return self.value(self.switch[path,dest])

    def step(self, **inputs):
        self.state.update(inputs)
        for _ in range(5):
            changes = {}
            for q,(data,clk,clr,nq) in self.ff.items():
                edge = self.value(clk) and not self.last[q]
                self.last[q] = self.value(clk)
                bit = self.value(clr) and (self.value(data) if edge else self.value(q))
                if bit != self.value(q):
                    changes.update({q:bit,nq:not bit})
            if not changes:
                return
            self.state.update(changes)
        raise AssertionError("Unsettled register")


def release(g):
    def event(audible=False, fade=False, progress=False, **inputs):
        g.step(**inputs)
        assert g.on("VIB high branch","VIB tap") == audible
        assert g.on("VIB low branch","VIB tap") != audible
        for name,start in (("waitLevel", audible), ("fade",fade), ("RAMP",progress)):
            assert g.on(name+"clear switch",name+" VG") != start
            assert g.on(name+"drive switch",name+" VG") == (start and not g.value(name+"Full"))
    event(POR=False,GATE=False,OFF=False,fadeFull=False,waitLevelFull=False,RAMPFull=False)
    event(POR=True)
    event(True,GATE=True)
    event(GATE=False)
    event(OFF=True)  # A past ON note cannot qualify.
    event(OFF=False)
    event(True,GATE=True)
    event(OFF=True)  # Changing mode during an ON note cannot arm either.
    event(GATE=False)
    for launched in (False, True):
        event(GATE=True)
        event(True,True,GATE=False)
        if launched:
            event(True,True,True,waitLevelFull=True)
        event(fadeFull=True)  # Expiry before progress has completed.
        event(fadeFull=False,waitLevelFull=False)
    event(GATE=True)
    event(True,True,GATE=False)
    event(GATE=True)
    event(True,True,GATE=False)
    event(OFF=False)
    event(OFF=True)
    event(GATE=True)
    event(True,True,GATE=False)
    event(POR=False)
    event(POR=True)


def swept(w):
    start, stop = w
    assert min(stop) > .04 and max(start) < .26
    for rise, fall in product(start, stop):
        bit = False
        for v in (1., .3, .015, 0.):
            bit = v > (fall if bit else rise)
            assert bit == (v >= .3)
            yield bit


def relay(g, w):
    # Both elapsed capacitors discharged. Leave the extra requests high even
    # as OVER returns to its mechanical stop, then commit either handoff.
    for owner_b in (False, True):
        for enabled in swept(w):
            g.state.update(RESET=False, PLAY=True, ownsB=owner_b, notownsB=not owner_b,
                           fromA=owner_b, fromB=not owner_b, Aextra=True, Bextra=True,
                           overOpen=enabled)
            for tag,owner in (("A",not owner_b),("B",owner_b)):
                assert g.on(tag+" current","raw"+tag+" VG") == (owner or enabled)
                assert g.on(tag+" current","GND") != (owner or enabled)


def direction_checks(parts, positive, negative, foot):
    # An ideal exponential, plus the required residual budget at HOME.
    r = resistor(parts, "POSclearR", "POS to POSclear switch")[1]
    for i in (0,1):
        cap = parts["POSmem"+str(i)]["selection"]
        assert cap["order_code"] == "C2167479"
    assert 5 * exp(-.010 / ((r+210)*210e-9)) < .00036 < .005 < min(foot)
    inputs = resistor(parts, "negativein0", "demand to negative virtual ground")
    feedback = resistor(parts, "negativefb", "negative to virtual ground")
    for rp,fp,rn,fn,ri,rf,error in product(*positive,*negative,inputs,feedback,(-.005,.005)):
        # Decreasing through the window and returning from the other side.
        pos = neg = False
        for d in (.5,.1,.005,0.,-.005,-.1,-.5,-.1,-.005,0.,.005,.1,.5):
            pos = d > (fp if pos else rp)
            neg = -d*rf/ri + error > (fn if neg else rn)
            assert not (pos and neg)
            if abs(d) <= .005:
                assert not (pos or neg)
            if abs(d) == .5:
                assert (pos, neg) == (d > 0, d < 0)


def contour(g, w, high, low):
    for turn, sign in product((False,True), (-1,1)):
        g.state.update(HOME=False, TURN=turn, POSDown=False, notPOSDown=True,
                       positive=sign>0, negativeGo=sign<0)
        g.state.update({high:False,low:False})
        for enabled in swept(w):
            g.state["speedOpen"] = enabled
            assert g.on("advance switch","POS VG") == enabled
        g.state.update(speedOpen=True,positive=False,negativeGo=False)
        assert not g.on("advance switch","POS VG")
        g.state.update(HOME=True,positive=True)
        g.state[low] = True
        assert g.value("END") and g.on("POSclear switch","POS VG")
        assert not g.on("advance switch","POS VG")


def check(key, plan, pop):
    parts = {p["id"]:p for p in plan["local"]}
    channels = "\n".join(s["function"] for p in pop["channels"] for s in p["used"])
    g = Logic(channels)
    if key.startswith("P057-"):
        spring.motion(g,key.split("-")[1])
        if key=="P057-B":
            spring.rebound(g,parts,channels,network,limits,trip)
    if key == "P059-A":
        release(g)
    if not key.startswith(("P058","P059","P060")):
        return
    bottom = divider(parts,"bottom")
    top = divider(parts,"top")
    stems = ("rawA","rawB") if key.startswith("P058") else ("wave",) if key.startswith("P059") else ("POS",)
    for node in stems:
        high,low = ("endHi","endLo") if node=="POS" and key!="P060-B" else (node+"High",node+"Low")
        foot,back = window(parts,channels,low,"bottom",node,bottom,True)
        crest,down = window(parts,channels,high,node,"top",top)
        assert min(foot) > .005 and max(back) < .26
        assert min(down) > 4.8 and max(crest) < 5.1
    if key.startswith("P058"):
        relay(g,window(parts,channels,"overOpen","OVER","bottom",bottom))
    if key.startswith("P060"):
        band = brake_floor(parts,bottom)
        signs = []
        for name,source in (("positive","demand"), ("negativeGo","negative")):
            start,stop = window(parts,channels,name,source,"band",band)
            signs.append((start,stop))
            assert min(stop) > .04 and max(start) < .26
        direction_checks(parts,*signs,foot)
        contour(g,window(parts,channels,"speedOpen","SPEED","bottom",bottom),high,low)


def reject_faults(plans, rows):
    """Reproduce the old trips and prove the relevant obligations fail independently."""
    from copy import deepcopy
    old = (20200,9900,19800,10100,1010000,5,0,0,0,0)
    assert trip(*old, 5/101) < -.017 and trip(*old, 0) < -.068
    assert trip(20000,10000,20000,10000,1000000,5,5,0,0,0,0) < -.033
    pops = {r["key"]:r["population"] for r in rows}

    def reject(key, change):
        parts = deepcopy(plans[key]["local"])
        pop = deepcopy(pops[key])
        slots = [s for p in pop["channels"] for s in p["used"]]
        assert change({p["id"]:p for p in parts}, slots)
        try:
            check(key, {"local":parts}, pop)
        except AssertionError:
            return
        raise AssertionError("Accepted fault in "+key)

    def replace(before, after):
        def apply(parts, slots):
            found = False
            for s in slots:
                if before in s["function"]:
                    s["function"] = s["function"].replace(before, after)
                    found = True
            return found
        return apply

    def loose(parts, slots):
        for label in ("Pa","Pb","Pc","Ma","Mb","Mc"):
            parts["positive"+label]["limits"]["pct"] = 1
        return True

    def grounded(parts, slots):
        parts["speedOpenMa"]["need"]["terminals"] = "GND to speedOpenM"
        return True

    def stale(parts, slots):
        for s in slots:
            if s["function"].startswith("played samples"):
                s["function"] = "played samples 5V on noteEdge rise. /CLR RUN, /PRE high, complement notplayed"
                return True

    print("Fault injection, out-of-window results expected")
    def open_bias(parts, slots):
        parts["inboundMd"]["limits"]["ohm"] = 1e12
        return True

    reject("P057-B", open_bias)
    reject("P057-B", replace("collision, inbound)", "collision, 5V)"))
    reject("P060-Core", loose)
    reject("P060-A", grounded)
    reject("P060-B", replace("RUN, speedOpen)", "RUN, 5V)"))
    reject("P058-A", replace("NAND(overOpen,", "NAND(5V,"))
    reject("P059-A", stale)
    reject("P059-A", replace(", notexpired)", ", 5V)"))
    print("Rejected open approach bias, missing inbound gate, loose arms, grounded threshold, bypassed speed and overlap guards, stale arming and ignored expiry")
