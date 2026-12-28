"""Independent timing witnesses and circuit obligations. Run as a module."""
from copy import deepcopy
import json
from math import log, exp, expm1
from pathlib import Path
from itertools import permutations, product

if __package__:
    from .engines import completion, retired, value_selection
else:
    from engines import completion, retired, value_selection

ROOT = Path(__file__).resolve().parent


def obligations(rows):
    failures = []
    for row in rows:
        key = row["key"]
        parts = {i:l for l in row["population"]["lines"] for i in l["instances"]}
        slots = " ".join(x["function"] for a in row["population"]["channels"] for x in a["used"])
        if key.startswith("P011"):
            if not {"held2","held3"} <= parts.keys():
                failures.append(key+" insufficient warm retention")
            if key=="P011-B" and not {"divider","height5","elapsedzero","localRampzero"}<=parts.keys():
                failures.append(key+" 8 V/s × 0.3 s = 2.4 V before blanking, versus 3.75 V")
            if key=="P011-B" and ("expired samples 5V on timeout" not in slots or "eraseTrailC" not in parts):
                failures.append(key+" timeout can fall before period acquisition")
        if key.startswith("P012") and ("lead" not in parts or parts["lead"]["order_code"]!="C99782"):
            failures.append(key+" undamped loop")
        if key.startswith("P013"):
            if "active samples quiescent on notreload rise" not in slots:
                failures.append(key+" missing retirement check")
            if "finishDelay on finishDelayReq rising" not in slots or "finishC" in parts:
                failures.append(key+" stale completion path")
            if "ENDReq samples 5V on notfinishDelay rise" not in slots:
                failures.append(key+" END needs a new timer edge")
            expected = {"retireR":"C861458","retireC":"C163508","finishDelayR":"C98220",
                        "finishDelayC":"C85973","reloadR":"C114065","reloadC":"C85973",
                        "ENDR":"C122538","ENDC":"C85973"}
            if key=="P013-A":
                if any(f"before{i}{j} samples early{j} on done{i} rise" not in slots
                       for i in range(1,4) for j in range(i+1,5)):
                    failures.append(key+" missing pair comparison")
                expected.update(freezeR="C110776",freezeC="C163508")
                for i in range(1,5):
                    expected[f"done{i}OldR"] = "C99782"
                    expected[f"done{i}OldC"] = "C163508"
                    if i>1:
                        expected[f"early{i}R"] = "C99782"
                        expected[f"early{i}C"] = "C105620"
            for name,code in expected.items():
                if parts.get(name,{}).get("order_code")!=code:
                    failures.append(key+" wrong timing part "+name)
        if key.startswith("P014"):
            if parts["attackR"]["order_code"]!="C114065":
                failures.append(key+" 1.3167 ms < 1.3527 ms erase")
            if "capped samples" not in slots:
                failures.append(key+" charging can resume on CEIL movement")
        if key.startswith("P015") and "boot stress" not in str(row["calculations"]):
            failures.append(key+" startup budget absent")
    if failures:
        raise ValueError("\n".join(failures))


def elastic():
    # Independent voltage-domain model. Time in seconds.
    dead = .00154*2 + .000007
    slope = 5/11/2e6/100e-9
    initial = 5*22/122
    assert abs(.75*8*(.4-.002947)-2.382318)<1e-6
    def clock(last, interval, fraction):
        # Clamp the numerator only. The period integrator continues beyond it.
        end = max(0,interval-dead)*slope
        target = min(5*100/104.7,max(5*4.7/104.7,5*fraction))
        phase = lambda t: 5*min(1,max(0,t-dead)*slope/last)
        crossing = dead+last*target/5/slope
        pulses = [crossing] if crossing<interval else []
        if pulses:
            assert abs(phase(crossing)-target)<1e-10
        return end if 5*4.7/104.7<end<5 else last, pulses, phase(interval)
    h,_,_ = clock(initial,.400,.75)
    for p in (.25,.5,.75):
        following,edges,level = clock(h,.5,p)
        assert len(edges)==1 and abs(edges[0]-(dead+p*(.4-dead)))<1e-9
        assert level==5
    short,edges,level = clock(following,.2,.75)
    assert not edges and 1.9<level<2.1
    retained,edges,level = clock(short,3,.75)
    assert retained==short and len(edges)==1 and level==5
    assert clock(retained,.4,.75)[0]==h
    # The elapsed integrator stops at timeout. A downward drift during DOWN
    # can reopen the live comparator even after a fully observed timeout.
    # Model both elapsed and height leakage signs separately. Times in s.
    def boundary(v,height,expired,drift,storage,latched):
        writes = 0
        # 1540 µs read, 7 µs isolation and 1540 µs discharge.
        for us in range(3087):
            down = us<1540
            erase = us>=1547
            timeout = v>=5
            expired |= timeout
            if down and .22445<v and not timeout and not (latched and expired):
                height += (v-height)*(1-exp(-1/195.825))
                writes += 1
            else:
                height += storage*1e-6
            v = v*exp(-1/195.825) if erase else v+drift*1e-6
        # The trailing edge starts the asynchronous clear after transfer.
        return height,writes,expired,v
    for direction,bias in product((-1,1),repeat=2):
        # Timeout had already asserted while the clock was absent. Allow a
        # 1 µV overrun at DOWN, and a ±0.1 V/s integrator stress example.
        leak = bias*21.04/475
        before = h+leak*(3-.4)
        args = (5.000001,before,True,direction*.1,leak)
        old,writes,_,_ = boundary(*args,False)
        assert (writes>0)==(direction<0)
        if writes:
            assert old>4.99
        after,writes,expired,residual = boundary(*args,True)
        assert expired and not writes and residual<.005
        assert abs(after-before-leak*dead)<1e-9
        # Re-arm on erase fall. No timeout on the following 400 ms sample.
        new,writes,expired,_ = boundary(h,after,False,direction*.1,leak,True)
        assert not expired and writes==1540 and abs(new-h)<.001
    print("Gap: rejected expired period for four leakage pairs, next valid period acquired")
    # Reset clears elapsed time, reloads the initial denominator and needs a new edge.
    assert clock(initial,0,.75)==(initial,[],0)
    assert abs(clock(initial,.5,.75)[1][0]-.300628)<1e-5
    def extremes(leak,cap):
        return [1.54+3750/(5/.49846+sign*leak/cap) for sign in (1,-1)]
    old = extremes(16.4,95)
    now = extremes(3*1.02+4*.14+15+.1,285)
    assert old[0]<370<now[0]<now[1]<380<old[1]
    # Solve the coupled timing equation with opposing and aligned leakage.
    def timing(period,sign_h,sign_p):
        v = (period-dead)*slope
        u = (5*1.02+6*.14+15+.1)/475
        r = (3*1.02+4*.14+15+.1)/285
        t = period*.75
        for _ in range(20):
            t = (v+sign_h*u*(t+.001547))*(3.75+sign_p*r*t)/(5*slope)
        return 1000*(t+dead)
    for period in (.4,.5):
        times = [timing(period,a,b) for a,b in product((-1,1),repeat=2)]
        print("Two-store drift ms",period,min(times),max(times))
        if period==.4:
            assert min(times)>292 and max(times)<308
        else:
            assert min(times)<370 and max(times)>380
    print("Warm UP ms, one and three capacitors",old,now)


def tailor():
    # kOhm × uF = ms. Distinguish erase, track and save paths.
    erase = log(1000)*(1.5*1.01+.350)*.105
    save = log(1000)*(1.001+.350)*.105
    assert save < 1.4*.99*.95 < erase < 1.54*.99*.95
    assert 5-2*1.4*1.01*1.05-.2 > erase
    assert log(1000)*1.865*.525 < 10
    # Per ms charge until the first excursion reaches the limit.
    capped = False
    record = 0
    samples = []
    for high,ceiling,count in [(True,40,60),(True,120,30),(False,0,10),(True,120,80)]:
        for _ in range(count):
            if not high:
                record,capped = 0,False
            elif not capped:
                record += 1
                capped = record>=ceiling
        samples.append(record)
    assert samples==[40,40,0,80]
    def cuts(highs,rises):
        assert all(b-a-h>=5 for a,b,h in zip(rises,rises[1:],highs))
        return [t for t,prev,width in zip(rises[1:],rises,[60]+highs) if t<prev+1.54+width]
    assert not cuts([40,120,80],[0,300,600])
    assert cuts([40,120,20,40],[0,300,600,630])==[630]
    print("Erase and save ms",erase,save,"minimum attack",1.54*.99*.95)


def fan_negatives(rows):
    """One defect per copy. Bypass unrelated schema checks and require the right diagnostic."""
    rejected = 0
    for row in rows:
        key = row["key"]
        if not key.startswith("P013"):
            continue
        changes = [
            ("active samples quiescent","active samples 5V","missing retirement check"),
            ("ENDReq samples 5V on notfinishDelay","ENDReq samples 5V on notreload","END needs a new timer edge"),
            ("finishDelay on finishDelayReq","finishDelay on reloadReq","stale completion path")]
        names = ["retireR","retireC","finishDelayR","finishDelayC","reloadR","reloadC","ENDR","ENDC"]
        if key=="P013-A":
            changes.append(("before12 samples early2","before12 samples done2","missing pair comparison"))
            names += ["early2R","early3C","freezeR","freezeC","done4OldR","done1OldC"]
        for old,new,message in changes+[(n,None,"wrong timing part "+n) for n in names]:
            bad = deepcopy(row)
            pop = bad["population"]
            if new is None:
                line = next(l for l in pop["lines"] if old in l["instances"])
                line["order_code"] = "C122538" if old!="ENDR" else "C861458"
            else:
                item = next(x for a in pop["channels"] for x in a["used"] if old in x["function"])
                item["function"] = item["function"].replace(old,new)
            try:
                obligations([bad])
            except ValueError as error:
                assert key+" "+message in str(error).splitlines(),(key,old,error)
                rejected += 1
            else:
                raise AssertionError((key,"accepted",old))
    assert rejected==40
    print("Rejected independent Fan defects",rejected)


class BooleanProbe:
    """Check the same decisions used by the proposal with settled logic levels."""
    def __init__(self,high=()):
        self.high = high
        self.timers = {}

    def read(self,x):
        return x in self.high if isinstance(x,str) else x

    def neg(self,x):
        return not self.read(x)

    def both(self,x,y):
        return self.read(x) and self.read(y)

    def either(self,x,y):
        return self.read(x) or self.read(y)

    def shot(self,name,edge,r,c,clear):
        self.timers[name] = (edge,clear)
        return name


def fan_logic():
    for version in ("Core","A","B"):
        flags = ["done"+str(i) for i in range(1,5)]
        other = ["old1","old2","old3","old4","early2","early3","early4","pending","freeze"] if version=="A" else []
        assert retired(BooleanProbe(),flags,other)
        for stale in flags+other+["finishDelayReq","finishDelay","ENDReq","END"]:
            assert not retired(BooleanProbe({stale}),flags,other)
    for state in product((False,True),repeat=6):
        play,delay,*flags = state
        probe = BooleanProbe({"finishDelay"} if delay else set())
        completion(probe,play,flags)
        assert probe.timers["finishDelay"]==(all(flags),play)
        assert probe.timers["END"]==(not delay,play and all(flags))

    # Independent reference chooses a finalist by index, never by ANDing
    # all three comparisons. Exercise even inconsistent pair orderings.
    pairs = [(i,j) for i in range(4) for j in range(i+1,4)]
    for flags in product((False,True),repeat=4):
        for bits in product((False,True),repeat=6):
            after = dict(zip(pairs,bits))
            def later(i,j):
                if i is None or not flags[i]:
                    return j
                if j is None or not flags[j]:
                    return i
                return i if after[i,j] else j
            index = later(later(0,1),later(2,3))
            result = value_selection(BooleanProbe(),flags,after)
            assert sum(result)==int(any(flags)) and all(not x or flags[i] for i,x in enumerate(result))
            if any(flags):
                assert result[index]
    print("Fan decisions: 33 stale inputs, 64 timer states, 1024 arbitration states")


def decision_bound():
    # Conditional owner proposal only. Times in ns. Even grant arbitrary
    # comparison bits inside ±400 ns, while requiring correct order outside.
    pairs = [(i,j) for i in range(4) for j in range(i+1,4)]
    count = worst = 0
    for times in product((0,50,400,401,800,801),repeat=4):
        choices = [(False,True) if abs(times[i]-times[j])<=400 else (times[i]>times[j],)
                   for i,j in pairs]
        for bits in product(*choices):
            result = value_selection(BooleanProbe(),[True]*4,dict(zip(pairs,bits)))
            lag = max(times)-times[result.index(True)]
            assert lag<=800
            worst = max(worst,lag)
            count += 1
    assert worst==800
    print("Conditional comparison cases",count,"worst lag ns",worst)


def fan():
    # Times in µs. Use the commercial 4.5 V Schmitt limits as a screen.
    rise = [1.55/4.5,3.15/4.5]
    fall = [.90/4.5,2.45/4.5]
    def up(tau,trip):
        return -tau*log(1-trip)
    def down(tau,trip):
        return -tau*log(trip)
    # Previous circuit. After all voices, both old RC delays can outlast reload.
    retired = up(100,.5)
    stale_until = retired+down(100,fall[0])
    assert retired<154<stale_until
    # Even immediate flag clearing in Core/B left a charged completion
    # input high at play release. This old level gate fires with no voices.
    core_until = down(100,fall[0])
    assert 154<core_until
    def legacy_end(clear_time,reload,threshold):
        # Full old capacitor discharges once flags clear. The old request
        # sees the rising level of play AND delayed completion at release.
        previous = False
        events = []
        for t in (0,reload,reload+100):
            level = exp(-max(t-clear_time,0)/100)
            request = t>=reload and level>threshold
            if request and not previous:
                events.append(t)
            previous = request
        return events
    assert legacy_end(0,154,fall[0])==[154]
    assert legacy_end(retired,154,fall[0])==[154]
    assert not legacy_end(0,154,fall[1])

    # Old completion request, pulse and trailing edge are cleared by play low.
    # Sweep independent threshold and component endpoints including a strike
    # just after the last event, during the delay, during END and after END.
    def rearm(stale,kill=False):
        return not kill and not any(stale)
    assert not rearm([],True)
    trials = 0
    slack = []
    for tr,tw,tf,rr,rw,rf,reload in product(rise,rise,fall,(.999*.95,1.001*1.05),
            (.99*.95,1.01*1.05),(.999*.95,1.001*1.05),(154*.99*.95,154*1.01*1.05)):
        # Allow 1 µs each for asynchronous control, sample settling and
        # retirement logic. Old flag RC discharges from a full rail.
        guard = up(51*rr,tr)
        latest_sample = up(4.7*rw,tw)+down(rf,tf)+1
        quiet = guard+1+down(4.7*rw,tf)+1
        slack.append((guard-latest_sample,reload-quiet))
        assert latest_sample<guard<quiet<reload
        for age,clear_delay in product((-1,0,1,35,69,70,71,300,800),(.08,.16)):
            # Relative to reload rise. Exercise both delay-clear orders around
            # END clear at 120 ns. Do not assume the outputs fall together.
            flags = {1,2,3,4} if age>=0 else {1,2,3}
            delay = 0<=age<70
            end = 70<=age<770
            end_enabled = len(flags)==4
            active = False
            events = []
            actions = [(clear_delay,"drop"),(.12,"inhibit"),(guard+1,"retire"),
                       (reload,"sample"),(reload+100,1),(reload+200,3),
                       (reload+300,2),(reload+400,4),(reload+470,"drop")]
            for t,action in sorted(actions):
                if action=="drop":
                    if delay and end_enabled:
                        end = True
                        events.append(t)
                    delay = False
                elif action=="inhibit":
                    end_enabled = end = False
                elif action=="retire":
                    flags.clear()
                elif action=="sample":
                    active = rearm([bool(flags),delay,end,t<quiet])
                    assert active and not end_enabled
                elif active:
                    flags.add(action)
                    if len(flags)==4:
                        end_enabled = delay = True
            # Earlier inverse-Q rise can request a runt until clear. Neither
            # order leaves anything at rearm, and a new completion fires once.
            assert [t for t in events if t>=reload]==[reload+470]
            assert [t for t in events if t<reload]==([.08] if 0<=age<70 and clear_delay<.12 else [])
            trials += 1
    print("Old Core/B and A END high until µs",core_until,stale_until,"retirement trials",trials,
          "minimum sample and rearm slack µs",*[min(x) for x in zip(*slack)])

    def run(hits,reload=None,kill=None,delay=4.7*.022*log(2),legacy=False):
        arrivals = {i:t for t,i in hits if (reload is None or t<reload) and (kill is None or t<kill)}
        winners = []
        for t in sorted(set(arrivals.values())):
            if any(t<u<t+4.7*log(2) for u in arrivals.values()):
                continue
            sample = t+5.7*log(2)
            if kill is not None and sample>=kill:
                continue
            assert reload is None or sample<reload+51*log(2)
            present = [i for i,u in arrivals.items() if u<=t]
            def beats(i,j):
                lo,hi = sorted((i,j))
                return (i==lo)==(arrivals[hi]+delay<arrivals[lo])
            if legacy:
                winners.append([i for i in present if all(beats(i,j) for j in present if i!=j)])
            else:
                flags = [i in present for i in range(1,5)]
                after = {(i,j): flags[i] and flags[j] and beats(i+1,j+1)
                         for i in range(4) for j in range(i+1,4)}
                chosen = value_selection(BooleanProbe(),flags,after)
                winners.append([i+1 for i,active in enumerate(chosen) if active])
        if kill is not None:
            winners.append([])
        return winners

    reverse = [(0,4),(.5,3)]
    chain = reverse+[(1,2)]
    assert run(reverse,delay=log(2),legacy=True)==[[4]]
    assert run(chain,delay=log(2),legacy=True)==[[]]
    # Include 0…20 pF load beyond the 22 pF part, 2×31 ns gate delays,
    # 25 ns setup and 50 ns relative timing allowance on distinct events.
    bound = up(4.7*1.01*(.022*1.05+.020),max(rise))+.062+.025+.050
    assert bound<.4
    for size in range(2,5):
        for order in permutations(range(1,5),size):
            for gap in (500,250,100,20,2,.5):
                hits = [(i*gap,voice) for i,voice in enumerate(order)]
                assert run(hits,delay=bound)[-1]==[order[-1]]
    assert run(reverse)==[[3]] and run(chain)==[[2]]
    assert run([(0,3),(0,4)])==[[4]]
    assert run([(0,4),(2,3),(20,1)],reload=3)==[[3]]
    assert run([(0,4),(2,3)],kill=3)==[[]]
    assert run([(0,4),(2,3)],kill=30)==[[3],[]]
    # The physical latest-distinct criterion still fails in close groups.
    groups = [o for n in range(2,5) for o in permutations(range(1,5),n)]
    old_empty = old_wrong = wrong = 0
    for order in groups:
        hits = [(i*.05,voice) for i,voice in enumerate(order)]
        old = run(hits,legacy=True)[-1]
        old_empty += not old
        old_wrong += bool(old) and old!=[order[-1]]
        current = run(hits)[-1]
        assert len(current)==1 and current[0] in order
        wrong += current!=[order[-1]]
        assert run([(0,voice) for voice in order])[-1]==[max(order)]
    assert (old_empty,old_wrong)==(8,22)
    assert run([(0,4),(.05,3)])==[[4]]
    assert run([(0,4),(.05,3),(.1,2)])==[[2]]
    assert wrong==26
    print("VALUE screen µs",bound,"at 0.05 µs old empty/wrong",old_empty,old_wrong,
          "new empty/wrong",0,wrong)


def loop(n,r,d,c=40,k=200,phi=0,initial=4,ref=5,stop=15,pfd=0):
    """Event model, frequency in Hz, ohms, µF, V, s. Edges at t=0 coincide for a step."""
    kv = k/n
    vc = initial/kv
    assert 0<=vc<=5
    phase = phi
    feedback, local = [0.], [0.]
    t = 0.
    rtime = 1/ref
    tau = (r+d)*c*1e-6
    alpha = r/(r+d)
    trace = []
    while t<stop-1e-8:
        step = min(rtime,stop)-t
        drive = 5 if pfd==1 else 0

        def cycles(dt):
            if not pfd:
                return kv*vc*dt
            return kv*(drive*dt+(drive-vc)*alpha*tau*expm1(-dt/tau))

        # Locate LOCAL as well as feedback edges in DOUBLE mode.
        target = .5 if n==128 and phase<.5 else 1.
        edge = phase+cycles(step)>=target-1e-12
        if edge:
            lo,hi = 0.,step
            for _ in range(40):
                mid = (hi+lo)/2
                if phase+cycles(mid)>=target:
                    hi = mid
                else:
                    lo = mid
            step = hi
        fb = edge and target==1.
        phase = target%1 if edge else phase+cycles(step)
        if pfd:
            vc = drive+(vc-drive)*exp(-step/tau)
        t += step
        refedge = abs(t-rtime)<1e-10
        if edge:
            local.append(t)
        if fb:
            feedback.append(t)
        if refedge:
            rtime += 1/ref
        pfd = max(-1,min(1,pfd+int(refedge)-int(fb)))
        if fb or refedge:
            trace.append((round(t,6),pfd,round(vc,6)))
    errors = [abs((b-a)*ref-1) for a,b in zip(feedback,feedback[1:])]
    local_errors = [abs((b-a)*ref*n/64-1) for a,b in zip(local,local[1:])]
    windows = [max(errors[i:i+8]) for i in range(len(errors)-7)]
    first = next((feedback[i+8] for i,e in enumerate(windows) if e<=.01),None)
    return (round(min(windows)*100,4),round(first or 99,3),round(max(errors[-8:])*100,4),
            round(vc,4),round(max(local_errors[-8*(n//64):])*100,4),trace)


def flywheel():
    modes = list(product((64,128),(5050,15050)))
    red = [loop(n,r,0)[0] for n,r in modes]
    green = [loop(n,r,4700) for n,r in modes]
    print("Best undamped %",red)
    assert all(x>1 for x in red)
    for mode,(best,first,last,cap,local,trace) in zip(modes,green):
        print(mode,"best %, first s, final %, V, LOCAL %",best,first,last,cap,local,trace[:4])
        assert best<=1 and first<=15 and last<=1 and local<=1
    assert green[0][1]<green[1][1] and green[2][1]<green[3][1]
    cold = [loop(n,r,4700,phi=.5,initial=v*200/n,ref=4)
            for (n,r),v in product(modes,(.5,2.5,4.5))]
    print("Startup latest first window s",max(x[1] for x in cold))
    assert all(x[1]<=15 and x[4]<=1 for x in cold)
    passed,impossible,unsettled = [],0,0
    for n,k,knob,rf,inert,rs,d,c in product((64,128),(100,150,200,250,300),(0,1),
            (4653,4747),(8000,12000),(100,1350),(4653,4747),(20,44)):
        if 5*n/k>5:
            impossible += 1
            continue
        result = loop(n,rf+knob*inert+rs,d,c,k)
        if result[1]<=15:
            passed.append(result[1])
        if max(result[2],result[4])>1:
            unsettled += 1
    print("First windows, worst s, unreachable, final failures",len(passed),max(passed),impossible,unsettled)
    assert len(passed)==576 and impossible==64
    # Holding a settled capacitor for 1 s, with total leakage of 1 µA.
    assert 1/20*200/256<.05<1/20*300/256
    # COAST disconnects PC2 electrically. After one second without REF, PC2
    # is sinking. Restore REF at t=1, one edge removes that pending request.
    returns = []
    for (n,r),sign in product(modes,(-1,1)):
        dv = sign*1/20
        phase = (4+200/n*dv/2)%1
        freq = 4+200/n*dv
        result = loop(n,r,4700,c=20,phi=phase,initial=freq,ref=4,pfd=0)
        assert result[1]<=15 and max(result[2],result[4])<=1
        returns.append(result[1])
    print("Settled COAST return latest first window s",max(returns))


def audit(rows):
    obligations(rows)
    fan_negatives(rows)
    fan_logic()
    decision_bound()
    elastic()
    flywheel()
    fan()
    tailor()
    for row in rows:
        if row["key"].startswith("P015"):
            stress = row["calculations"][-6]["result"]
            assert abs(stress-row["calculations"][-2]["result"]-42)<1e-6 and stress>96


if __name__=="__main__":
    audit(json.loads((ROOT/"records.json").read_text()))
