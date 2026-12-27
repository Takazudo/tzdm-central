"""Playing events, boundary conditions and rejection criteria."""
PATH = {
86:("Admit a range of playing strengths",
    "Average the absolute key and require both threshold tests plus positive width. Slew gain after the decision.",
    "Precision maximum, biased Schmitt pair, independent width comparator, switched reference and exponential gain",
    "10…110 ms mean. MASK leads the 1…22 ms blend of two attack and release poles. Allow five longest time constants.",
    "Power inhibit forces MASK down. Wait 0.7 s on a quiet key for the detector to settle. No deliberate bypass.",
    "KEY plug replaces the IN normal. A closing width veto wins over either comparator and leaves only the release tail.",
    "Above 3 V peak the mean can exceed the set range. Guard and gate do not guarantee silence during rail faults.",
    "Below or above the accepted region the gain command relaxes toward mute. An unplugged IN cannot supply program audio."),
87:("Distribute an edge and its exact remainder",
    "Subtract two filtered copies of the rectified detector. Increase the share with BIAS, clamp negatives and subtract the actual extracted audio before either fader.",
    "Separated RC averages, precision floor, isolated reference transimpedance, anti-windup servo and differential return",
    "FAST resolves the tip before SLOW catches up. Both are symmetric averages. Servo stability and minimum reproducible pulse width need measurement.",
    "No digital memory. Mute downstream during power up. Leave SENSE quiet for 100 ms to settle the slow detector and check SUM.",
    "The detector plug takes precedence. A positive bias can sustain TIP through a steady note. Independent faders apply after subtraction.",
    "The servo limits near unity once the reference cell reaches 0 V control. Saturated extraction can spoil reconstruction through the summer.",
    "Zero difference at neutral BIAS sends about 99.97% to REST after settling. Lowering EDGE does not put its removed audio back into REST."),
88:("Transfer repeated accents into a longer memory",
    "Choose the larger of fast excess and a weighted long memory. Scale that winner once for both reduction and the meter.",
    "Steered RC stores, maximum follower, one exponential gain cell and buffered makeup",
    "Separate charging resistors set buildup. Release constants 10…110 and 300…600 ms nominal, no tempo clock.",
    "Allow 4 s of silence with both rails valid before setting MAKE. Discharge depends on both timing tracks.",
    "A KEY plug takes over detection. Equal contours share the transition. SQUASH at zero wins over either stored level.",
    "A full-scale 3 V program can reach 6 V after makeup. Reduce MAKE after overload, then let both stores decay.",
    "MEMORY down suppresses the slow contribution while keeping it updated. LOSS measures the command before makeup."),
89:("Compare relative energy without a false idle gate",
    "Derive a complementary pair before taking magnitudes. Tilt the comparison, keep both measurement outputs unweighted and veto small levels.",
    "Buffered high-pass and subtraction, independent precision rectifiers, common three-speed switches, weighted sign and veto tests",
    "SMOOTH crosses one-third and two-thirds of travel with hysteresis. Wait five averaging constants at each frequency.",
    "RUN inhibits WIN while the RC logic starts. Allow 0.7 s with an empty jack for both averaging stores to discharge.",
    "Veto wins over a positive tilt. At equality hysteresis retains the last sign. The click is an approximation to equal weighting.",
    "Out-of-range peaks may saturate a rectifier and misreport the ratio. Return to a known mid-band tone and wait for settling.",
    "WIN is low below the veto even when one rectifier has a residual DC error. No automatic level normalization."),
90:("Decide whether a crossing belongs to the current cycle",
    "Capture level qualification and the old busy state on the selected edge. Only after that decision can CLEAN discharge the timing ramp.",
    "Variable high-pass, absolute mean, Schmitt sign receiver, ramp comparator and discharge switch",
    "Require both edge phases ≥30 µs, arrivals ≥150 µs apart, ≤5 kHz. Avoid ±30 µs around timeout or level changes. No pitch guarantee.",
    "STOP clears both registers and timers and discharges the ramp. Keep input quiet for 0.4 s including initial ramp recovery.",
    "Sample ACTIVE and BUSY together. Ignore low activity, use captured BUSY for EXTRA. A rejected event cannot restart blanking.",
    "A clipped tone can generate extra crossings. Inside the timing aperture classification is uncertain, so reject that operating point.",
    "Low activity blocks fresh events. A running pulse finishes and the timing ramp continues to recover.")
}

CASES = {
"P086-Core":("Patch a sustained tone to IN. Strike KEY repeatedly and pinch FLOOR and ROOF around the weaker strikes with SOFT fixed.",
 "Only the interval is admitted, with a deliberate minimum width.",
 "Offsets or hysteresis might keep a backwards interval alive.",
 "Step KEY magnitude 0…3…0 V by 20 mV, waiting 0.7 s per step, with limits 0.8 and 2.2 V. Repeat with limits reversed.",
 "One connected pass band per direction and MASK low throughout reversal. After 150 ms at invalid width require PASS below 1% of the carrier."),
"P086-A":("Route the quietest and strongest key strokes to one effect. Flip OUTER between phrases to compare what remains in the middle.",
 "BAND keeps the interval. OUT complements the interval before the width guard. A quiet key including zero can open the carrier.",
 "An inverted veto could admit everything when the window collapses.",
 "With 2 V audio, try 0.2, 1.5 and 2.8 V steady key magnitudes in both positions at 0.8…2.2 V. Cross the limits next.",
 "BAND gives low/high/low and OUT high/low/high. Either gives low at crossed limits after settling. Reject unexpected repeated transitions."),
"P086-B":("Patch a slow control to FOLLOW while a repeating accent drives KEY. Translate the target without moving either cap.",
 "Subtract FOLLOW/6 from the detector before both tests. Preserve the manual gap even when the interval leaves the useful key range.",
 "Endpoint limiting or unequal summing could shrink the band.",
 "Measure same-direction trips at 0.8…2.2 V for −3, 0 and +3 V FOLLOW. Then sweep FOLLOW with FLOOR above ROOF.",
 "Both trips shift 0.50 ±0.06 V per 3 V step, width varies less than 60 mV and no inverted window opens."),
"P087-Core":("Feed a drum to IN, send TIP into a short effect and return REST dry. Extend SLOW without changing FAST, then move EDGE alone.",
 "At full faders the original is recovered by summing the two contributions.",
 "Phase lag in the subtraction path can leave a narrow spike at the split.",
 "At measured zero bias, compare TIP + REST and SUM with IN on 2 V impulses limited to 5 kHz, then 100 Hz and 1 kHz sines. Use equal 100 kΩ loads.",
 "Reject sustained oscillation at full faders."),
"P087-A":("Hold a chord, switch RELS to REL and send the tail to a delay. Restore ATK to compare the onset.",
 "ATK reads FAST minus SLOW. REL reads SLOW minus FAST. Both share one signed bias and servo.",
 "A switch transient may inject a false decay or one polarity may leak into the other.",
 "Drive a continuous carrier with a separate 2 V rectangular SENSE burst lasting 100 ms. Check both edges 1 ms later at mid times and neutral bias.",
 "Selected edge passes >75% of the carrier and opposite edge <10%."),
"P087-B":("Patch HIT to a clock input. Lower EDGE fully and adjust THR to clock only pronounced attacks while leaving the sustained return.",
 "HIT is a level gate before both faders. Its width follows the difference. Positive BIAS above THR can hold it high without an onset.",
 "Detector ripple near threshold could clock twice.",
 "At midpoint THR and neutral bias apply single 0.3 and 2 V rectangular detector steps with 100 ms gaps and mid times. Sweep both faders.",
 "Only the large step creates a rise, exactly once, independent of fader levels. Verify below 0.4 V low and above 4 V high at the tip."),
"P088-Core":("Send a bass line to IN and a burst of accents to KEY. Turn MEMORY up and compare how long the last strike holds down OUT.",
 "The slow store builds across the phrase without feeding itself once the key falls.",
 "Standby diode currents or offsets might extend the tail indefinitely.",
 "Set THRESH to 0.5 V, both times halfway and both faders full. Compare one 10 ms, 2.5 V key pulse to twelve at 50 ms intervals.",
 "At 250 ms after the last pulse require at least twice the single-pulse LOSS. By 4 s both must return within 0.03 V of zero and gain within 2% of idle."),
"P088-A":("Clock CLEAR between two phrases while a separate key drives SQUASH. Listen for the new phrase to start without the old long tail.",
 "High isolates slow charging and dumps its store. Low resumes from the residual. The fast path keeps working.",
 "Leakage during clear may reload the slow branch from a coincident accent.",
 "After twelve peaks, hold CLEAR high for 30 ms through a new 2 V excess. Observe both buffers, then release CLEAR under continuous drive.",
 "Slow falls below 10 mV while fast exceeds 1 V. Slow must rebuild progressively with no pre-clear step."),
"P088-B":("Raise LOWCUT on a bass-heavy sidechain until kick fundamentals stop ducking a sustained upper note. Compare with the normalled input.",
 "Filter only the selected detector source. Limit the larger memory to 2.924 V nominal before SQUASH. Makeup receives the full-band program.",
 "A shared coupling pole could remove bass even with compression defeated.",
 "At minimum LOWCUT and zero THRESH ramp KEY from settled −2 to +2 V in 0.2 ms, FAST halfway, MEMORY down and SQUASH full. Check FAST, LOSS and the gain command. At maximum LOWCUT compare 50 Hz and 1 kHz keys, each 2 V peak, THRESH 0.6 V. Repeat with SQUASH down on a 50 Hz program.",
 "Require LOSS ≤3 V throughout the ramp and a gain command near 0.527 V at peak. The bass key gives <50 mV LOSS while the higher key produces >0.3 V at full SQUASH. Defeated 50 Hz gain changes <1% across LOWCUT."),
"P089-Core":("Patch HIGH and LOW to two modulation depths. With WIN connected, centre TILT and sweep a sine across SPLIT.",
 "Both band averages stay continuous when the weighted winner changes.",
 "Click error and low-level hysteresis could overwhelm the intended frequency comparison.",
 "Set the electrical centre and slowest smoothing, maximum sensitivity. Sweep 0.5 and 2 V peak tones at 0.5…2 times SPLIT, then remove the tone.",
 "Require a single rising transition within 20% of SPLIT on both sweeps and WIN low within 0.7 s of silence. Repeat at the click and record drift."),
"P089-A":("Move CENTRE to follow a vowel while HIGH and LOW steer separate effects. Check the original WIN switching point again.",
 "MID takes a separate lower corner and fixed upper pole. It shares averaging speed and never votes in WIN.",
 "The extra rectifier might load IN or pull the other averages when its corner moves.",
 "At slow smoothing sweep a 2 V tone for both extremes of CENTRE. Repeat the two-level WIN test with the MID cable loaded.",
 "The MID peak moves upward by at least a factor of three. WIN trips shift under 5% at fixed level and WIN clears in silence."),
"P089-B":("Capture a bright vowel by raising LATCH. Change the sound to a dark one, then release to hear the new weighting.",
 "High freezes both measured outputs, including their vote. TILT and SENSE still act. Low tracks live averages. Startup forces track.",
 "Unequal charge injection might reverse a close decision or stale data might survive release.",
 "Hold a strong bright pair for 500 ms while muting IN. Check both levels and WIN, then release after the live stores settle.",
 "Each level drifts less than 10 mV over the hold. No false decision when initial margin exceeds 50 mV. Within 2 ms of release both levels follow live within 1% FS."),
"P090-Core":("Feed a buzzy tone to IN. Monitor CLEAN and EXTRA together, then lower BLANK with HYST halfway until the main cycles pass.",
 "Use rising crossings. The capture must precede any ramp discharge from that same event.",
 "The first pulse may reject itself, or a rejected spike may extend blanking.",
 "Precondition ACTIVE, set measured blank to 5 ms and insert a second rising edge 0.5 ms later. Repeat with the second at 6 ms.",
 "One CLEAN then one EXTRA in the first trial, two CLEAN in the second. A third edge at 5.3 ms from the first must pass despite the rejected event."),
"P090-A":("Sweep LOCK while holding BLANK halfway. Alternate a rough tone and paired test edges to hear when the second edge moves to EXTRA.",
 "Positive LOCK raises the timeout threshold. The comparison is live and can reassert BUSY if increased during recovery.",
 "A moving threshold can straddle the ramp and make timing nonmonotonic.",
 "Measure the 50% decision boundary with static −2, 0 and +2 V LOCK. Then sweep slowly with no crossings.",
 "Boundaries increase in order with at least 0.5 ms between neighbours. LOCK alone never starts a pulse."),
"P090-B":("Use a lopsided waveform. Select FALL in silence and compare the cleaned clock with the rising-edge version.",
 "RISE takes the positive transition and FALL its inverse. Switch only while ACTIVE is low, then wait for a stable state.",
 "Changing direction on a live waveform can look like a genuine edge.",
 "At minimum BLANK apply a 100 Hz square wave with a 3 ms high phase and both polarities above hysteresis. Repeat with a close falling echo.",
 "First CLEAN shifts by 3 ms ±50 µs between settings. Only the close same-direction echo inside BLANK appears at EXTRA.")
}


def path_view(k):
    n,v=k.split("-")
    a,b=v=="A",v=="B"
    if n=="P086":
        lines=["KEY (normal IN) → absolute value → HOLD mean"+(" − FOLLOW/6" if b else ""),
               "mean vs FLOOR and ROOF → inside"+(" or OUTER complement" if a else "")+" → width and RUN veto → MASK",
               "MASK → switched reference → quick/rounded blend SOFT → gain CV","IN → exponential gain → PASS"]
    elif n=="P087":
        lines=["SENSE (normal IN) → absolute value → FAST and SLOW → difference"+(" → RELS polarity" if a else ""),
               "difference + scaled BIAS → positive edge → servo with bleed and overload return → shared VC",
               "+REF → reference cell → refNull → refSense → negative servo feedback",
               "IN × gain → extracted → EDGE → TIP",
               "IN − extracted → BODY → REST","TIP + REST before limits → SUM"]
        if b: lines.append("positive edge vs THR → HIT")
    elif n=="P088":
        lines=["KEY (normal IN)"+(" → LOWCUT" if b else "")+" → absolute value − THRESH → positive excess",
               "excess → FAST and SLOW"+(" (CLEAR overrides SLOW)" if a else ""),
               "max(FAST, MEMORY × SLOW)"+(" → min with 2.924 V" if b else "")+" → SQUASH → LOSS → gain CV","IN → gain cell → MAKE → OUT"]
    elif n=="P089":
        lines=["IN → SPLIT high-pass and complementary subtraction → two rectifiers → SMOOTH",
               "band means"+(" → LATCH pair" if b else "")+" → HIGH and LOW",
               "weighted sign TILT and max level vs SENSE → RUN-qualified WIN"]
        if a: lines.append("IN → CENTRE high-pass → fixed low-pass → third rectifier → SMOOTH → MID")
    else:
        lines=["IN → LOWCUT → absolute mean vs FLOOR → ACTIVE","filtered audio → HYST crossing"+(" → FALL select" if b else ""),
               "edge samples ACTIVE and BUSY → delayed qualification → CLEAN or EXTRA",
               "CLEAN → discharge → rising ramp vs BLANK"+(" + LOCK" if a else "")+" → BUSY"]
    return "\n".join(["```text",*lines,"```"])


def transitions(key):
    n,v = key.split("-")
    a,b = v=="A",v=="B"
    if n=="P086":
        level="level − FOLLOW/6" if b else "level"
        return [
            ("STOP or invalid width","Any key and mode","MASK low, begin shaped close"),
            ("Valid, outside",level+" enters interval","BAND opens, OUT closes" if a else "MASK high, begin shaped opening"),
            ("Valid, inside",level+" leaves interval","BAND closes, OUT opens" if a else "MASK low, slew toward silence"),
            ("At either limit","No trip across hysteresis","Keep the prior comparator state")]
    if n=="P087":
        diff="FAST − SLOW in ATK or SLOW − FAST in REL" if a else "FAST − SLOW"
        result=[
            ("Quiet or opposite edge",diff+" + BIAS/11 ≤ 25 mV","Settled nominal extraction below 1%, remainder before BODY"),
            ("Partial share","25 mV to 1.024 V","Servo divides input. Recombine after both trims"),
            ("Large edge","Above 1.024 V","Unity ceiling, steering diode sinks surplus above 1.036 V")]
        if b:
            result.append(("Any audio setting","Command crosses THR up or down","HIT switches independently of both trims"))
        return result
    if n=="P088":
        result=[
            ("Below threshold","Both stores exceed excess","Release independently, larger weighted voltage sets loss"),
            ("First peak","Excess exceeds both stores","Charge both, FAST usually dominates"),
            ("Repeated peaks","Weighted SLOW overtakes FAST","Long release controls until FAST wins again")]
        if a:
            result.append(("Any phrase","CLEAR high","Disconnect long feed and drain it, leaving FAST active"))
        if b:
            result.append(("Large transient","Either weighted store above 2.924 V","Limit both destinations together, keep internal release history"))
            result.append(("Bass-heavy key","Raise LOWCUT","Smaller detector excursion. Program still reaches the gain cell"))
        return result
    if n=="P089":
        result=[
            ("STOP or both below veto","Any tilt","WIN low"),
            ("Audible","Weighted sign above positive trip","WIN high"),
            ("Audible","Weighted sign below negative trip","WIN low"),
            ("Audible","Between sign trips","Keep the prior sign")]
        if a:
            result.append(("Any vote","Move CENTRE","Change only MID response"))
        if b:
            result.extend([("RUN","LATCH high","Compare held levels, live stores continue"),
                           ("Held","LATCH low","Acquire both current levels")])
        return result
    edge = "Selected rising or falling edge" if b else "Rising crossing"
    result = [
        ("STOP","Any crossing","Hold both timers clear, discharge ramp"),
        ("ACTIVE low",edge,"No new pulse"),
        ("ACTIVE high, BUSY low",edge,"CLEAN, discharge ramp then recharge"),
        ("ACTIVE high, BUSY high",edge,"EXTRA, leave ramp alone"),
        ("Ramp crosses trip","No edge","Change BUSY only")]
    if a:
        result.append(("Timing in progress","LOCK rises above present ramp margin","BUSY can return high without any output pulse"))
    return result
