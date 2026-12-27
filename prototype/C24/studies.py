"""Playing requirements and conditional calculations. Durations are targets."""
from math import exp, log

NAMES = ["Afterglow","Needlework","Bowline","Letterpress","Heelprint"]
FRONT = [
    "Run all six ENV cables. Slide DEC3 to both stops between a high DEC1 and low DEC2. Reject a snag, a shifted neighbour or a hand covering MIX.",
    "Mark the five REP sectors. Rest REP4 beside a boundary and mute twice with ON4. Reject a changed strike count or hidden sector mark.",
    "Cable all three outputs. At maximum V2, trim GL2 across the missed-bell boundary. Reject any change to V2.",
    "Read W as width. With TEXT, PASS and GAP cabled, close W4 on cue. Reject if the player has to count from the end or moves W3.",
    "Hold the third press. Retune REL3 without shifting V3 or reaching into REL4. Reject ambiguity about which pair owns the release."]
PATCH = {
116:("Run the odd envelopes to separate noise gates. Let the first voice ring through a short second voice and use MIX for the filter.",
     "Put a long decay on six and lift CUT1. Listen across the seam with voices five and six still ringing.",
     "Alternate soft and loud accents into PEAK. Leave the second voice high and lower the next first voice without touching its slider."),
117:("Play the hat from HIT with ACC controlling level. Mute groups two and four and let END play a different drum.",
     "Set five hits on the first group. Sweep LEAN around the centre mark and compare the inner strokes against a steady kick.",
     "Reverse the fifth group with FLIP5. Keep a falling accent on four to hear the two groups turn around at the join."),
118:("Patch NEAR to a bell. Raise GL3 until a distant third note becomes a passing bend between two equal notes and a fourth.",
     "Interrupt a slow third glide with SNAP. Strike the bell there, then send another SNAP within the same visit.",
     "Shorten the beat until the bell drops out. Open BAND until it returns while monitoring the moving pitch separately."),
119:("Route a busy TEXT pattern to bright and dark hats via PASS and GAP. Shut W4 completely for one beat in five.",
     "Give the third hat only the last quarter of its beat. Compare BACK3 up and down against CLK.",
     "Hold one long strike through an inversion. Release it and play a second strike with SWAP still high."),
120:("Play CLK by hand. Patch bass to A and DOWN, ping to B and UP. Retune the third answer during its press.",
     "Omit the answer on three. Retune REL3 while holding the gate and listen for the still independent third bass note.",
     "Play two releases into a patched low DEFER. Send one delayed pulse and listen for the second answer alone.")}
CPU = """Rack only. RP2354B GP4 CLK and GP5 RST, 12 MHz crystal, proposed 48 MHz system and 1 MHz timestamps. Allow 480 cycles per 10 µs event service and reject jitter over 10 µs. Reserve ≤256 KiB of 2 MB stacked flash and ≤16 KiB of 520 kB SRAM including 16 × 16-byte event records. Power via 4.49 V buck and 3.208 V LDO, filtered ADC and internal core supply. Scan 12-bit ADC at 24 ksamples/s aggregate, discard first after each change. Retain ≥2 kHz/channel. Sample contacts at 1 kHz, require eight matching scans. Unused inputs get defined pulls. RUN resets, BOOT held on reset enters recovery. Verify image over target-compatible SWD. No USB power or firmware here."""
TIMING = {
116:"10 ms minimum period. Hold both clock levels ≥2 ms. A 262 µs nominal guard precedes a 1.40 ms write. HIT lasts about 700 µs from write start.",
117:"20 ms…4 s measured periods, high and low ≥1 ms. Start a frame at each deadline. HIT and final END rise 200 µs later for 500 µs unless cancelled.",
118:"Period ≥5 ms, both levels ≥1 ms. Select after decode settles. Enable band test about 10 µs after the 262 µs guard. NEAR nominally 700 µs. A new guard truncates an unfinished pulse to rearm the timer.",
119:"20 ms…4 s periods. CLK high and low ≥1 ms. TEXT levels ≥200 µs. Quantize boundaries to 1 µs with ≤10 µs service allowance.",
120:"High and low ≥6 ms each. Pick for 1.40 ms after the guard, capture the answer for 1.40 ms from fall. Each 262 µs nominal trigger starts at store closure."}
RESET = {116:"Discharge all six stores and clear phase. No tails survive.",
117:"Invalidate the period and event generation. Force HIT and END low and command ACC zero.",
118:"Disconnect both banks, drain ramp, clear arrival memory and inhibit NEAR.",
119:"Clear both routes, width deadline and period. Wait for TEXT low before accepting another strike.",
120:"Drain A and B, clear release permission and discard any queued answer. A held CLK falling after reset is inert."}
INACTIVE = {116:"Tails continue to decay between visits. No clocks means no new peak.",
117:"Muted entries still advance. After the final group event wait without repeating and hold ACC until mute, reset or the next strike.",
118:"Both outputs start low. Between clocks track changes to the selected controls. A visit already marked cannot emit again.",
119:"Before first clock or after an interval expires, GATE is low. A latched strike still owns its output until falling.",
120:"A and B retain charge independently. Waiting indefinitely loses voltage. Pulses rest low."}

def calc(subject, formula, result, units, assumptions):
    return dict(subject=subject,formula=formula,result=round(result,6),units=units,assumptions=assumptions)


def witness(s,v):
    a, b = v=="A", v=="B"
    if s==116:
        rows = [("CLK ↑","Advance and open guard. "+("Latch the six CUT flags." if a else "Track PEAK on a separate 10 nF store." if b else "Prepare the fixed peak.")),
                ("Guard ends","Charge only the addressed store and fire HIT. "+("Dump predecessor modulo six if flagged." if a else "Other stores are untouched.")),
                ("Write ends","Release the switch. Live DEC scales the return voltage while the independent follower feeds ENV and MIX.")]
        text = """Charge or discharge through 1 kΩ into 100 nF, so a revisit overwrites residual charge. Each ENV follower excites its own track through 1 kΩ. The buffered wiper returns a fraction f = travel × Rtrack/(Rtrack+1k) through 1 MΩ to the memory. Thus dV/dt = −(1−f)V/RC. At full travel, 8…12 kΩ tracks, 1% R and 5% C give about 0.84…1.38 s. A stalled or overshooting return can defeat decay. Test at maximum cable pickup. Six independent 100 kΩ 0.1% arms into one non-inverting follower give a positive weighted mean. Even the heaviest weight is only 1001/(1001+5×999) ≈ 0.16695. Reject a raw sum because coincident tails would clip."""
        if b:
            text += " PEAK is a 1 MΩ input normalled through 10 kΩ to +REF, about 4.95 V open. Capture the final guard value before writing. Keep it stable through the guard. At 1 nA total leakage and 9.5 nF, 1.4 ms costs 0.147 mV. Do not interpret a patched zero as empty."
        if a:
            text += " A separate grounded 1 kΩ switch on each predecessor permits simultaneous charge and dump without sharing the reset path. Set CUT ≥50 ms before CLK for the 10–11 ms nominal contact filter."
        results=[calc("Full decay","1 MΩ × 100 nF × (10+1)",1.1,"s","Linear track, unity buffers, nominal"),
                 calc("Overwrite residue","5000 exp(−1000/(1.401×105))",5000*exp(-1000/(1.401*105)),"mV","≥1 ms closure, RON ≤400 Ω, R in kΩ and C in nF. Excludes continuing discharge"),
                 calc("Mean after entry","(4+0+1)/6" if a else "(4+3+1)/6" if b else "(4+5+1)/6",
                      (5 if a else 8 if b else 10)/6,"V","Three contributors, three silent. "+("Second voice cut by third." if a else "Illustrative buffered levels."))]
        return rows,text,results
    if s==117:
        rows=[("CLK ↑","Cancel outstanding events and lower old gates. Snapshot latest stable controls. Advance through all five groups including muted ones."),
              ("Entry","Mute suppresses the whole group. Otherwise emit one strike on an unmeasured first beat, then N strikes from the last measured period."),
              ("Deadline","Set ACC first. Only a still-current event may fire HIT. Assert END with the final HIT, including a singleton.")]
        text = """Normalize calibrated endpoints, split travel at 20, 40, 60 and 80%, and retain the previous sector within ±32 ADC codes of each boundary. Require four matching ADC observations to cross a boundary. Keep updating each count while muted. Latch ON and REP at entry. For N>1 number strikes j from zero. Use ACC = 4.5 − 3j/(N−1) V, with a single stroke always at 4.5 V. Generation-tag every DAC start, trigger and clear. A new clock invalidates all three, including a preloaded strike. Reject free-running subdivisions because an accelerated beat would inherit them."""
        if a:
            text += " With u=j/(N−1), L twice normalized LEAN minus one, t = T(N−1)/N × [u + 0.6L u(1−u)]. The derivative stays ≥0.4. First and last retain their ordinary deadlines, with no inner change below three hits."
        else:
            text += " Place deadlines at jT/N."
        if b:
            text += " Latch FLIP independently per group. Up selects 1.5 + 3j/(N−1) V for N>1. Timing and END are unchanged."
        results=[calc("Played count","1+0+3+0+5",9,"hits/lap","Measured tempo, second and fourth muted"),
                 calc("Spacing floor","0.4 × 20/5" if a else "20/5",1.6 if a else 4,"ms","Shortest supported beat, five events"),
                 calc("Accent code","round(V × 65536/5)",round((1.5 if b else 4.5)*65536/5),"codes","First of five, "+("FLIP up" if b else "ordinary order")+", ideal gain two")]
        if a: results.append(calc("Middle deadline","100 × 4/5 × (0.5+0.6×0.25)",52,"ms","Five hits, LEAN fully late, before fixed lead"))
        return rows,text,results
    if s==118:
        rows=[("CLK ↑","Clear arrived and blank both four-way banks while the address changes."),
              ("Decoded","Enable matching V and GL. RAW jumps and the integrator follows. Defer comparison through the guard."),
              ("Inside band","Set arrived once, including equality at rearm. Subsequent entries cannot fire before the next clock.")]
        text = """GL sees 1 kΩ plus the switch into 1 MΩ, losing ≤7.0 mV at 5 V for RON ≤400 Ω. A 10 nF target store bridges the decode break instead of dropping RAW to zero. Allow 102 µs for 0.1% acquisition at 1.401 kΩ and 10.5 nF. A grounded reset switch drains it. The command inverter multiplies GL by −151/100. Assume the OTA bias terminal at VEE+1.4 V, then Iabc ≈ (9.9−1.51 GL)/37.4k. Steering compares RAW to MOVE, divides ±10 V by 101, and drives the OTA into 2.2 kΩ then 200 nF. Feedback before the resistor provides damping. At 63 µA the final IR region spans about 139 mV with a 440 µs time constant. Check saturation recovery and phase margin. Expect downward motion to mirror upward motion. Two comparators test (BOW+r)/2 > RAW/2 and (RAW+r)/2 > BOW/2 with equal 51 kΩ arms. The latch prevents chatter from counting twice. A low unmasked comparator alone would miss equal neighbours."""
        if a:
            rows.append(("SNAP ↑","Disconnect bias during the 2.8 ms fast track. RAW overwrites the ramp through 1 kΩ. Keep the existing arrived flag."))
            text += " SNAP high and low ≥4 ms each. Avoid a second clock during acquisition. A simultaneous new selection takes precedence and the remaining fast interval applies to that target. A pulse before a visit has no effect once expired."
        if b:
            rows.append(("BAND changes","Update both thresholds live. Expansion across the current error can trigger a first arrival without changing BOW."))
            text += " Sum +5 through 1 MΩ and BAND through 100 kΩ against 10 kΩ, so r=(5+10 BAND)/111 V."
        else:
            text += " The 1 MΩ and 10 kΩ divider gives r=5/101 V."
        results=[calc("Slow current","(9.9−1.51×5)/37.4k",2350/37.4,"µA","Nominal full GL, neglect switch loss"),
                 calc("Minimum slow crossing time","200 nF × 5 V / 62.83 µA",200*5/62.83,"ms","Ideal current ceiling, far step, before tail"),
                 calc("Arrival radius","55/111" if b else "5/101",55/111 if b else 5/101,"V","Nominal, widest control if present")]
        if a: results.append(calc("Forced residual","5000 exp(−2000/(1.401×210))",5000*exp(-2000/(1.401*210)),"mV","Require 2 ms settled fast connection after blanking"))
        return rows,text,results
    if s==119:
        rows=[("CLK ↑","Latch calibrated width and replace the prior deadline. First estimate 500 ms, subsequently last complete interval."),
              ("Window edge","Change GATE only. Early CLK truncates prediction. Late CLK leaves the expired window closed."),
              ("TEXT ↑","Latch "+("open XOR SWAP" if b else "open")+" to choose PASS, otherwise GAP. Ignore further routing changes until TEXT falls."),
              ("TEXT ↓","Lower both outputs and release route ownership.")]
        text = """Use the calibrated fraction x. Force w=0 at x≤0.025 and w=1 at x≥0.975, otherwise w=(x−0.025)/0.95. Use half-open intervals, counting the start and excluding the end. Zero remains shut and full spans the predicted interval. Direct AND gates would split a long strike. Use one route bit and one high flag, even across new clocks."""
        text += (" BACK up uses [T−wT,T), down [0,wT). Capture polarity with the width." if a else " Use [0,wT).")
        if b: text += " SWAP is a live level sampled only on TEXT rise. Inverting a shut window accepts a new strike without lighting GATE."
        return rows,text,[calc("Open span","0.25 × 400",100,"ms","Quantized w=0.25 at 400 ms period"),
                          calc("PASS example","360…440" if a else "130…210" if b else "60…140",80,"ms",
                               "Rise inside trailing window" if a else "Rise outside with SWAP high" if b else "Rise before closure. Route sticks"),
                          calc("Width uncertainty","20 ms × 32/(3200×0.95)",20*32/(3200*.95),"ms","Example 32-code calibration error, inside linear region")]
    rows=[("CLK ↑","Arm release and advance. After decode, acquire V into A then pulse DOWN."),
          ("Held","A no longer tracks. Edit the selected REL live."),
          ("Armed fall","Capture REL. "+("MUTE up leaves B and UP alone." if a else "Update pending storage first." if b else "Close B then send UP."))]
    text = """Two independent four-way banks select V and REL, each through 1 kΩ into a 1 MΩ return and a separate buffer. Hold an adjusted REL steady from fall through 2 ms. A and B each have independent 100 nF storage, read follower and reset switch. A shared capacitor would erase the question while tuning its answer. Use the unscaled 1 V/oct convention with no guaranteed pitch precision. At 5 V, 1.401 kΩ into 1 MΩ costs 7 mV before offsets. Measure end-to-end flatness."""
    if a:
        text += " Gate the falling-edge register with the inverse of the selected MUTE. Allow ≥50 ms switch setup. Even a muted fall cannot retrigger on the low level. The next press refreshes permission."
    if b:
        rows.extend([("Store closes","After the commit delay, alternate banks, mark the new one latest. Unpatched copies immediately. Patched replaces pending, leaving B intact."),
                     ("DEFER ↑","If pending, freeze the completed bank index and copy through a buffer to B, consume once and pulse UP after closure.")])
        text += """ TN drives −5 V through 10 kΩ into 1 MΩ only when empty. Shift the buffered tip with +5 V through equal 51 kΩ arms. A loaded 10 kΩ ladder gives 1 V for presence. Empty at −4.95 V shifts to ≈25 mV, external ground to ≈2.44 V including feedback. The second comparator sees 3.333 V, hence thresholds ≈1.84/1.58 V with 1 MΩ positive feedback. Use 0/5 V pulses. Keep the cable fixed from reset. Unplug discards pending and a hot insertion can look like an edge. Alternate L/R stores write the opposite of latest. Read through a guarded 1 kΩ pair, 1 MΩ return, follower and separate B store. The second selection costs another ≤7 mV. The short consumed acknowledgement clears pending even if DEFER stays high. Require ≥5 ms between pulses and exclude ±100 µs about store closure until asynchronous priority is measured."""
    return rows,text,[calc("Acquisition to 0.1%","ln(1000) × 1.401 kΩ × 105 nF",log(1000)*1.401*105,"µs","RON ≤400 Ω, 1 kΩ ±0.1%, 100 nF ±5%"),
                      calc("Drift example","2 nA × 0.5 s / 95 nF",1000/95,"mV","Per holding interval, room leakage assumption only"),
                      calc("Delivered answer","3" if b else "1" if a else "2",3 if b else 1 if a else 2,"V",
                           "2 then 3 V queued before DEFER" if b else "B held at 1 V through muted 2 V release" if a else "REL set to 2 V before fall, ideal")]


TESTS = {
116:[
("Peak stacking on a revisit","Run two laps at 50 ms with every DEC high and record all tips.","After settling, repeat peaks within 25 mV and MIX within 10 mV of the mean, never above the largest by over 10 mV."),
("Wrong neighbour killed at wrap","Set all tails long, only CUT1 up and scope visits six to one.","ENV6 below 30 mV after 2 ms, ENV5 continues its prior exponential within 2% and ENV1 restarts."),
("Peak feedthrough into old tails","Alternate 1 and 4 V at PEAK, change it again 1 ms after each edge and revisit at 0 V.","Each new settled crest within 40 mV of the sampled level, other tails change by less than 20 mV beyond normal decay.")],
117:[
("An obsolete hit escapes cancellation","After warm-up use 1…5, mute 2 and 4, then halve the period during five.","Nine HIT and three END per steady lap. No event of the cancelled generation after the new edge."),
("Warp bunches hits","Use five strikes at 100 ms. Compare both LEAN stops and interrupt at 50 ms.","Inner middle deadlines 28 and 52 ms, first 0 and last 80 ms before latency. Cancel all old deadlines ≥50 ms on interruption."),
("Accent reversal also changes timing","Alternate FLIP between two five-strike groups at 100 ms and mute the next.","1.5→4.5 and 4.5→1.5 V ramps within 0.1 V at 100 kΩ. Both end at 80 ms plus lead, then silence.")],
118:[
("Equality fails to rearm","Use two 0 V steps followed by 5 V at full GL3 and 5 ms beats.","One NEAR on each equal visit and none at the distant third step."),
("A forced arrival retriggers","Start a 5 V slow glide. SNAP at 2 and 12 ms of a 30 ms visit.","Reach within 40 mV by 3.5 ms after first SNAP and count one NEAR total."),
("Band adjustment changes the glide","Compare trajectories at BAND ends while passing through 250 mV error.","Wider arm triggers before 250 mV error, narrow after. BOW difference below 10 mV at equal times.")],
119:[
("Split strikes at closure","At 400 ms set 25% open. Hold TEXT from 60 to 140 ms. Repeat at 0 and 100%.","One complete PASS at quarter and full, one complete GAP at zero, never both."),
("Pickup moves a held strike","Raise BACK3 at quarter width and 400 ms period. Apply TEXT at 260…340 and 360…440 ms.","GATE high only at 300…400 ms on three. First strike wholly GAP and second wholly PASS across wrap."),
("Live inversion steals an active route","Open fully, raise TEXT, raise SWAP while held, release TEXT then strike again.","First stays PASS and second stays GAP. GATE unchanged by inversion.")],
120:[
("An orphan release follows reset","Assert RST on press three. Release RST, then CLK. Play one complete gate.","No UP from the abandoned press. Next outputs follow V1 then REL1 with one DOWN and one UP."),
("Mute alters the bass or clears B","Hold a third press with MUTE3 up. Change REL3 before release, then play step four.","DOWN3 still sounds. No UP3 and B retains its old value within drift allowance. Four responds normally."),
("A replacement leaks before delivery","Patch low, release at 2 then 3 V, pulse twice. Repeat with reset during third press.","One UP at the first pulse only with B within 50 mV of 3 V for waits ≤0.5 s. No response from reset release.")]}
TIES = {
116:"RST wins, then latch flags or track PEAK during guard. CUT acts on the previous index even at wrap.",
117:"RST, new CLK, deadline, then scans. Entry sees last stable snapshot. A new clock may truncate an already high pulse.",
118:"RST wins, then address blanking, then any fast track, then compare. Clear old arrival even if the target is unchanged.",
119:"RST wins. Recompute CLK and half-open timer boundaries first, then read live inputs and process TEXT. Ignore changes to a latched route until fall.",
120:"RST wins over either edge. A fall needs a prior press. Discard invalid pairs and rearm from low after reset."}
LIMITS = {
116:"Use 0…5 V peaks. Overdrive can charge beyond range, reverse the lamp path or saturate the buffer. No precision limiter.",
117:"Clamp travel to 1…5 strikes and accent to 1.5…4.5 V on hits. Invalid periods lose prediction and restart as unmeasured.",
118:"Track endpoints bound the target. The steering amplifier deliberately limits in flight. Check recovery and reject a stuck rail.",
119:"Clip width to [0,1]. Out-of-range periods restart at the initial estimate. Inputs above 5 V can exceed comparator common mode.",
120:"Track endpoints define the usable span. Negative external pulses are invalid. A rail fault can leave a saturated held voltage."}
def processing(s,v):
    if s==117:
        return CPU+" GP40…44 REP1…5, GP8…12 ON1…5, GP6 HIT, GP7 END. GP18 SCLK, GP19 SDIN and GP17 SYNC. "+(
            "GP45 LEAN." if v=="A" else "GP20…24 FLIP1…5." if v=="B" else "Use only five ADC inputs.")+" DAC on 3V2, internal 2.5 V with REF-DIV and gain two, external gain two. At 4 MHz allow 6 µs per 24-bit frame plus settling. One update per strike, at most 625/s at minimum warped spacing."
    if s==119:
        return CPU+" GP40…44 W1…5, GP6 TEXT, GP8 GATE, GP9 PASS, GP10 GAP. "+(
            "GP11…15 BACK1…5." if v=="A" else "GP7 SWAP." if v=="B" else "No mode inputs.")+" One interval, two deadlines and one route. No DAC."
    return None
