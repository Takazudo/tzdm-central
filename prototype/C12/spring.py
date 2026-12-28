"""P057 analytical motion and the P057-B HIT edge, including the state before contact."""
from itertools import product
from math import isclose, exp
import re


def flight(v0, wall0, wall_rate=0., duration=18000):
    # One microsecond forward steps. RATE, DAMP and DRAG controls at zero,
    # grounded PUSH, no new impulse. The fixed 0.1 loss remains in circuit.
    x, v, k = 2., v0, 2.6*1.92
    for us in range(duration):
        yield us, x, v, wall0 + wall_rate*us*1e-6
        x, v = x + k*v*1e-6, v - k*(x+.1*v)*1e-6


def motion(g, variant):
    # All spring options have the same unloaded turning point. In B leave
    # WALL out of reach. Check the actual current steering in each option.
    g.state.update(BRAKE=False, HIT=False, notHIT=True, TRIG=False, strike=False)
    for brake in ((False,True) if variant=="A" else (False,)):
        g.state["BRAKE"] = brake
        for tag, dest in (("position","POS"),("velocity","VEL")):
            assert g.on(tag+" current", dest+" VG") != brake
            assert g.on(tag+" current", "GND") == brake
        assert g.on("VELclear switch","VEL VG") == brake
        assert not g.on("POSclear switch","POS VG")
    trace = list(flight(.1,5.))
    peak = max(range(len(trace)), key=lambda i:trace[i][1])
    assert 9900 < peak < 10100
    assert trace[peak-1][2] > 0 >= trace[peak][2]


def rebound(g, parts, channels, network, limits, trip):
    inbound = network(parts,channels,"inbound","VEL","GND")
    collision = network(parts,channels,"collision","POS","boundary",nominal=True)
    fitted = network(parts,channels,"inbound","VEL","GND",nominal=True)
    rise,fall = limits(inbound,(0.,0.),False)
    # Even 2,000 V/s falling throughout 10 us plus a 5 mV residual
    # must not consume the release margin before reversal.
    assert min(fall) > .030 > 2000*10e-6 + .005
    assert min(rise) > .03 and max(rise) < .18
    match = re.search(r"^HIT on (\w+) rise at B, A low, /CLR RUN, inverse notHIT$",channels,re.M)
    assert match

    def request(contact, approaching):
        g.state.update(collision=contact, inbound=approaching)
        return g.value(match[1]) and g.value("RUN")

    for contact,approaching in product((False,True), repeat=2):
        assert request(contact,approaching) == (contact and approaching)
    for on,off in product(rise,fall):
        # Force a real high history before slowing, cross the wall only
        # after release, then return through the same held contact.
        armed = False
        for v in (.3,.15,.1,.03,.005,0.,-.005,-.1,0.,.005,.03,.3):
            armed = v > (off if armed else on)
            if abs(v) <= .03 or v < 0:
                assert not request(True,armed)
            if v == .3:
                assert request(True,armed)

    def nominal(name):
        return parts[name]["limits"]["ohm"]

    def fraction(name):
        return nominal(name+"foot")/(nominal(name+"foot")+nominal(name+"top"))

    def threshold(arms,high,z):
        return trip(*arms,5.,5. if high else 0.,0.,0.,0.,z)

    old = collision  # Former unbiased inbound used the ordinary comparator.
    assert isclose(threshold(old,True,0.),-.03386454,abs_tol=1e-7)

    def contact_trace(trace, arms, armed):
        contact = prior = False
        first = released = None
        hits = []
        base, factor = 5*fraction("pedestal"), fraction("travel")
        trips = (threshold(arms,False,0.),threshold(arms,True,0.))
        for us,x,v,wall in trace:
            boundary = base + wall*factor
            contact = x > threshold(collision,contact,boundary)
            if contact and first is None:
                first = (us,v)
            before = armed
            armed = v > trips[armed]
            if before and not armed and released is None:
                released = (us,v)
            edge = request(contact, armed)
            if edge and not prior:
                hits.append((us,v))
            prior = edge
        assert first is not None
        return first, released, hits

    for history in (False,True):
        first,_,bad = contact_trace(flight(.1,1.90,-10),old,history)
        assert 11965 <= first[0] <= 11975 and -.021 < first[1] < -.019 and bad == [first]
        for wall in (1.878,1.90):  # Contact immediately before and after reversal.
            seen,released,hits = contact_trace(flight(.1,wall,-10),fitted,history)
            if history:
                assert released[0] < seen[0] and released[1] > .03
                assert 2027 <= released[0] <= 2031
            assert not hits
            if wall == 1.878:
                assert 0 < seen[1] < .015
            else:
                assert seen == first
        receding,_,hits = contact_trace(flight(-.1,1.90,-10),fitted,history)
        assert receding[1] < 0 and not hits
        approach,_,hits = contact_trace(flight(2.,1.90),fitted,history)
        assert approach[1] > 1.8 and hits == [approach]

    # Once accepted, the one-shot isolates both integrators from their OTAs,
    # opens the tracking path and applies the held sample with negative sign.
    for hit in (False,True):
        g.state.update(HIT=hit,notHIT=not hit)
        assert g.on("incoming source","incoming memory") != hit
        for path in ("reflect","replace"):
            assert g.on(path+" switch","VEL VG") == hit
        for tag,dest in (("position","POS"),("velocity","VEL")):
            assert g.on(tag+" current",dest+" VG") != hit
    assert nominal("reflectR") == nominal("replaceR") == 4700
    assert nominal("HITR") == 100000 and parts["HITC"]["selection"]["order_code"] == "C14663"
    v = approach[1]
    end = -v + 2*v*exp(-.007/((4700+210)*200e-9))
    assert end < 0 and abs(end+v) < .01
    print("P057-B contact",first,"old false edge rejected, true approach",approach,"rebound",round(end,4))
