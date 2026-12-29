"""Engineering arguments and independent, falsifiable playing cases."""
from math import pi, log, cosh, sqrt

# Key, patch, risk, procedure, criterion, state change and simultaneous case.
CASES={
"46Core":("Loop STRIKE with HARD up. Listen to TOP while sliding POS through the centre and opening SPREAD.",
          "The middle node also silences the fundamental or gates a stored tail.",
          "Use equal 5 V hits at POS 1, 2.5 and 4.8 V. Move POS after the first pulse. Repeat with SPREAD at both stops.",
          "Middle component falls ≥20 dB in the centre. Fundamental changes <2 dB. No late cut. Upper frequency rises and every envelope loses 40 dB within 1 s.",
          "A new hit samples the active current paths for its duration. The ringing state then evolves independently of POS.",
          "EXC sums with the pulse. A simultaneous movement can split the pulse between zones."),
"46A":("Let the bar ring, tap DAMP during the tail, then strike again immediately.",
       "Stored brake time steals the next attack.",
       "Compare dry with DAMP at +20 ms and STRIKE 5 ms later. Hold DAMP across two further strikes and the 26 ms timeout. Sweep DAMP through both STRIKE edges, including coincidence and ±1, ±10 and ±100 µs. Repeat with DAMP entirely inside STRIKE, release in either order and try a fresh DAMP after idle. Probe pins 2, 3, 13 and 5 through startup too.",
       "See ≥20 dB decay within 2 ms of a free brake and the next peak within 2 dB of dry. Pin 13 must clear within 20 µs of STRIKE at the collector, stay low through overlap and release, then fire once per eligible new edge. No second hit on release.",
       "When armed, a fresh DAMP rise starts about 26 ms of 22 kΩ shunts across all six states. STRIKE cancels the window. The interlock holds clear low through any overlap until both gates are low.",
       "STRIKE wins simultaneous rises after propagation. Holding DAMP through STRIKE release cannot request another brake. Check the release aperture separately."),
"46B":("Strike near one end. Keep POS fixed while moving PICK through the centre and back.",
       "A pickup switch unloads a resonator or substitutes for strike weighting.",
       "Track midX and BODY simultaneously on an end strike. Move PICK during decay. Repeat an actual centre strike.",
       "Centre pickup cuts the middle band ≥20 dB at BODY, leaves midX within 1 dB of dry decay and restores it on return. A centre strike cannot restore missing energy.",
       "PICK below 1.67 V passes midX. Between 1.67 and 3.33 V it rejects midX. Above 3.33 V it restores midX and doubles the TOP contribution.",
       "POS acts on new energy while PICK acts immediately on stored energy. Switching during a pulse can click."),
"47Core":("Pluck with noise, leave LOSS low and shorten LENGTH while listening first to RAW and then STRING.",
          "Phase loss or clock bleed hides the return and spoils pitch.",
          "Set measured CP to 50 kHz, raise LOSS and correlate a short EXC burst to RAW. Sweep clock and lower LOSS. Compare spectra at the BRIGHT stops.",
          "After de-embedding filters, first return is within 0.3 ms of 10.24 ms. Shortening raises pitch. Each successive peak decreases and treble falls faster at dark.",
          "PLUCK opens the finite burst. RAW precedes colour and STRING follows it. Feedback continues after excitation stops.",
          "EXC and white noise mix only during the window. A new pulse refreshes the envelope after one-shot lockout."),
"47A":("Hold LENGTH, send a short pluck in POS, then repeat in NEG without changing BRIGHT.",
       "A polarity change alters gain or selects both branches for too long.",
       "Measure signed cross-correlation of first and second returns with each throw. Sweep through the toggle during a low note.",
       "Opposite correlation signs, repeat magnitudes within 2 dB, a half-spacing shift of peaks to within 15% after phase correction and no growing tail.",
       "POS closes the straight branch. NEG uses an additional inversion. Two current legs sum independently so a contact overlap cancels rather than shorts drivers.",
       "A pluck during bounce keeps its polarity. Only recirculation changes, and brief mute or phase transients can occur."),
"47B":("Pluck a sustained low string, hold TOUCH partway through the note, then release before the next pluck.",
       "A delayed packet survives damping and restarts the note.",
       "After BURST expires hold TOUCH for three measured round trips. Check RAW and the first packet of the next pluck.",
       "After one in-flight return, subsequent peak falls ≥40 dB relative to free decay. A fresh packet is within 2 dB of the original.",
       "TOUCH raises a second feedback EC to about 2.5 V. Stored charge still exits. Release restores the previous loop factor.",
       "A fresh pluck while touched remains audible once. The damping cell sits outside the injection branch."),
"48Core":("Listen separately to A and B. Pulse HIT once with BRIDGE down, then repeat at full BRIDGE and long tails.",
          "Wrong difference polarity adds energy or synchronizes the bodies without exchange.",
          "Ground B-IN, match pitch, record the two decays and MIX. Repeat with B detuned and with BRIDGE down.",
          "Uncoupled B stays ≥40 dB below A. Coupled B peaks after A, above −20 dB relative to its peak. Total energy decays and detuning changes the exchange.",
          "Contact opens near zero. With contact, two opposite spring forces act continuously. Detuning B changes the beat period.",
          "HIT adds only to A-IN. B-IN remains independent. Equal in-phase displacements give zero bridge force."),
"48A":("Match both bodies. Add WEIGHT and compare the first transfer after identical hits on alternate sides.",
       "A nominally reciprocal control changes both gains in the same direction.",
       "Hold LINK and BRIDGE fixed. Inject equal and opposite test displacements, record forceA and forceB at both WEIGHT stops.",
       "At maximum, A force grows and B force shrinks by about 6 dB each, product within 15% of baseline. Both tails decay.",
       "Turning WEIGHT up subtracts from A control voltage and adds to B. The same displacement then accelerates B less.",
       "Detuning changes the free modes independently. A moving weight can do work, so compare decay only at fixed settings."),
"48B":("Raise BRIDGE, strike A and hold LIFT as B approaches its first peak. Listen for two independent tails.",
       "One transfer direction remains connected during lift.",
       "Keep LINK high. Lift mid-note, then force A alone and B alone. Release LIFT without another hit.",
       "Opposite forced response falls ≥40 dB in each direction. Neither state resets. Exchange resumes on release.",
       "LIFT high opens both force paths via the down comparator. Tail controls continue acting on their own states.",
       "LIFT dominates LINK and BRIDGE. HIT and local inputs still excite their assigned bodies."),
"49Core":("Set SPEED just above zero, raise PRESS and nudge EXC. Monitor SLIP alongside BODY while easing off pressure.",
          "The friction slope never overcomes loss, or the body sticks against a limit.",
          "At low LOSS sweep speed and pressure in 0.1 V steps with a 2 ms seed. Remove EXC, then PRESS and P-CV.",
          "Find a bounded periodic trace for ≥1 s with <10% cycle variation. Dropping pressure reduces BODY by ≥40 dB in 1 s.",
          "Low slip gives restoring friction. In a falling region the feedback can supply energy. The two state limiters catch large excursions.",
          "EXC adds after friction and can ring the body at zero pressure. Pressure CV remains effective with the fader down."),
"49A":("Find a ringing bow setting. Flip REV at constant PRESS, first slowly and then on consecutive attacks.",
       "A direction change steps pressure or latches the nonlinear loop.",
       "Record signed relative velocity, pressure EC and both outputs through ten reversals. Include zero SPEED.",
       "Velocity command reverses at fixed magnitude within 5%, EC changes <20 mV at fixed pressure, no latch and decay resumes on release.",
       "FWD selects positive bow speed after summation. REV selects negative speed. Both paths have separate input resistors.",
       "Switch bounce can briefly cancel the command. An incoming EXC still adds force during reversal."),
"49B":("Hold a note near onset and raise ROSIN. Compare the texture at SLIP with the pitch of BODY.",
       "Wideband grain or logic feedthrough overwhelms the velocity signal.",
       "Compare slip spectra at fixed speed and pressure with ROSIN at both stops. Repeat with PRESS and P-CV grounded.",
       "A 1–5 kHz noise band rises ≥12 dB, a periodic region remains, and pressure release suppresses sustained BODY by ≥40 dB.",
       "Filtered white noise enters the relative velocity summer before grip. ROSIN controls the injection cell only.",
       "SLIP can carry grain even at rest. Zero pressure strongly attenuates its path to BODY. Check residual separately from a self-sustained note."),
"50Core":("Set AIR at 40% and VENT low. Ramp BREATH up and back while listening to PIPE and WIND.",
          "The thresholds collapse or the two registers continue together.",
          "Sweep BREATH 0…5…0 V in 5 s with AIR 2 V and VENT 2 V, V-CV grounded. Then ground both wind commands.",
          "Two distinct switch points separated by 0.8…1.2 V at BREATH. Dominant peaks approach 2:1 within 10%. No sustained output at zero.",
          "The high comparator remembers the register inside its dead band. The selected mode receives the jet, while the opposite mode gains damping.",
          "Vent movement moves both thresholds. AIR and BREATH average even when one input is grounded."),
"50A":("Overblow into the high register and move BORE between 2 and 3. Repeat in the low register.",
       "Only one upper integrator changes rate and the interval lands near √6.",
       "Use the same slow pressure ramp in both throws. Record both upper states, the low peak and the register break.",
       "Steady ratios lie within 10% of 2 and 3. Low pitch moves <2%, break moves <0.1 V, and both modes decay at rest.",
       "Position 2 uses two equal parallel feed legs on each upper cell. Position 3 closes a third on both, with finite switch resistance.",
       "BORE acts on residual upper energy even during a low note. Changing it at the break may cause a transient."),
"50B":("Hold the upper register, close TONGUE mid-breath and change VENT during the gap. Release into the new register.",
       "The interruption discharges the pipe or freezes the threshold state.",
       "Scope WIND, PIPE and high while toggling TONGUE on a steady note. Ramp BREATH during closure.",
       "WIND drops ≥40 dB in 2 ms, PIPE continues for at least one cycle, and reopening excites the current register without a pressure reset.",
       "High TONGUE opens the jet switch ahead of WIND. Both integrators and the pressure comparator continue.",
       "TONGUE dominates the jet only. With air at zero, lowering TONGUE cannot create an attack.")
}

DETAIL={
46:("""The mallet summer gives −0.1 × (Q + EXC). With a 5 V pulse and no EXC the result is −0.5 V. The two position thresholds are 5/3 and 10/3 V against (5 POS + P-CV)/6. At zero modulation the three zones span 0…2, 2…4 and 4…5 V of POS. Low, middle and high drive weights before the common ×0.51 acceleration input are respectively (1, 1, 0.2g), (1, 0, 0.2g) and (1, 1, 0.592g), g = G[10(5−HARD)/51]. The high path has two inversions. A switched-off 1 MΩ bleed has no drive. Neither window contains hysteresis, so reject chatter at an edge or audible switching with no EXC.

For R = 100, 51 and 22 kΩ, the first two cells use E and the third uses 50/61 − FREQ/10 − TUNE/100 − SPREAD/20 V. With dials at 2.5 V and TUNE centred, modal targets are 44.19, 86.65 and 153.34 Hz. Full SPREAD raises the last to 237.16 Hz. RING/3 drives the damping cells. TOP is −100/51 times the weighted high state. BODY sums low and middle with gain −100/22 each and TOP with −100/51. In-phase large states can clip the mixer before the tip. Keep only one mode near the diode knee when checking rejection.""",
    "Strike envelope and zone selection","Pulse plus live EXC, two threshold arms and a hardness VCA",
    "Three damped modes and listening taps","Three paired integrators, separate loss currents and two listening sums",
    "hit, malletMiddle, topDrive, edge","262 µs estimated strike, allow ≥2 ms between rising edges. Weight changes remain live throughout the pulse.",
    "Start with STRIKE low. Ignore any startup click and wait for all three states to decay.",
    "Remove drive and allow passive leakage to clear both states of each mode."),
47:("""The detector charges through 1 kΩ and a diode during the 262 µs pulse. With a 0.65 V diode model and 100 nF, the peak is about 4 V. It falls with τ = 10 ms. The threshold 2.55 − 0.425 BURST spans 2.55…0.425 V, giving about 4.5…22.4 ms after charging. PICK sets E = 20(5−PICK)/51 V. For open burst and an empty line, pluck = −(10/100)(noiseAC + EXC). The switched signal sees 51 kΩ in parallel with 1 MΩ. With 350 Ω assumed on, transfer L ≈ 0.99284. The picked cell produces −(51/51)G(E) times burst. The send summer uses 10 kΩ feedback and two independent 20 kΩ inputs. Injection is therefore **−0.05 L G(E)** per source. The return leg still contributes −0.5 times its signed signal. Closing the window leaves a 1 MΩ pull to ground.

With noiseAC alone at ±2.5 V and full PICK the prefilter target is 125 mV peak ideally, about 124 mV with that switch. Resistor corners alone scale the ideal result by 0.9675…1.0335 using 1% on 10 and 20 kΩ and 0.1% on 51 and 100 kΩ. Verify gain and EC error separately. A same-sign 5 V EXC gives 0.75 V at pluck, 14.7 µA into the cell and up to 375 mV nominal injection before return. The delay sheet gives 0.36 V at 2.5% THD, 40 kHz clock and 1 kHz input with unclear swing convention. Its 0.25 Vrms distortion example cannot establish a peak limit for this bias or waveform.

Use 200 mV peak as a provisional screening target at pin 3 around bias. Even white alone can request 330 mV with coherent repeats at the estimated loop maximum. Start coincident plucks at PICK = 3 V and high LOSS. Recheck with low LOSS. The coherent estimate then reaches 64 mV at maximum loop, before switching, gain spread, bias error and filter transients. Measure actual clipping and reduce PICK on distortion. Check the first packet separately with high LOSS and known noiseAC and EXC steps, one at a time. Require inverted gain within 10% of −0.05 at full PICK before the filters, including both INVERT states or TOUCH levels where present. Reject clipping at the reduced starting drive.

The timer demand H = (50 + 5 LENGTH + L-CV)/21 V settles through 4.76 kΩ and 100 nF. Assume thresholds H and H/2. In µs, T = 9.4 ln[(5−H/2)/(5−H)] + 4.7 ln 2. Predicted CP = 500/T kHz after division, 40.85…79.98 kHz. Delay is 512/CP ms with CP in kHz. This spans 6.40…12.53 ms. Clock range, duty, non-overlap and VGG remain gating questions. Check both phases at load before evaluating pitch.

Two buffered 51 kΩ/1 nF input poles and one return pole give 3.12 kHz each. Two 10 kΩ reads average into 10 nF near 3.18 kHz assuming stiff outputs. Together at 40.85 kHz the four ideal poles give roughly 89 dB rejection for a signal at the input, but clock leaking directly into the read sees only two poles. Bias input at 2.5 V through 51 kΩ each way. The 1 µF input coupling pole is 6.24 Hz and the 100 kΩ return about 1.6 Hz. Confirm DC bias and rejection at both stops.

RAW = −10r, where r is the reconstructed return. Colour = (20/51)(LP159(r) + G[10(5−BRIGHT)/51]r). STRING = −10 colour. Feedback magnitude is 0.5 G(LOSS/3) times colour. At +4 dB insertion, maximum ideal loop is 0.622 before tolerances. This uses a single 40 kHz characterization point, so measure the whole passband. Phase from the extra filters shifts pitch. Reject a loop reaching unity at any setting.""",
    "Window the pick","Diode envelope, comparator and noise or EXC summer",
    "Clock, delay and spectral return","Controlled timer, two-phase driver, biased charge line, low passes and lossy VCA loop",
    "burst, pickGain","Allow 3 ms for LENGTH settling and ≥2 ms between trigger edges. Replucks refresh a decaying window.",
    "Keep PLUCK low, LOSS high. Ignore at least ten round trips after stable clock and bias.",
    "Ground excitation and raise LOSS. Wait for charge to flush and verify the clock after any interruption."),
48:("""A receives −0.051(Q + A-IN) and B receives −0.051 B-IN as drive terms. The signed difference BA = xB − xA feeds an inverting cell for A. Its opposite drives B. Thus the extra acceleration terms are kA(xA−xB) and kB(xB−xA) in the v equation. Swapping these signs lowers the split instead of raising it. The two contact switches open below link = 5/101 V, with link = (5 BRIDGE + LINK)/6. Above contact the common voltage is 100/71 − 0.2 link V. Nominal k = (10/51) G(common). Both 51 kΩ pairs tune from FREQ. Only B subtracts DETUNE/100 V from E. TAILA/3 and TAILB/3 independently reduce loss.

For matched bodies and fixed gains the common mode remains at f. The other mode approaches f√(1+kA+kB). With both coupling commands at 5 V, k ≈ 0.0471. At 86.65 Hz the split is about 4 Hz. The first exchange peak lies near 125 ms before damping. For positive fixed coupling a weighted spring energy uses inverse k on each oscillator and a positive squared displacement difference. Active changes of the coupling can add energy. Each output scales its X by −5. MIX = −0.51(A+B), so an opposite displacement can disappear from MIX while both outputs remain strong.""",
    "Independent forces","Pulse plus A input and a separate B inverter",
    "Exchange and two listening paths","Opposed displacement VCAs, paired states per body and isolated mix",
    "attackA, attackB","HIT uses a 262 µs window. Allow ≥2 ms edge separation. LINK and both force jacks are continuous.",
    "Start with LINK and BRIDGE down, HIT low, then check both quiet outputs.",
    "Open contact and remove all drives. Both bodies retain their own decay constants."),
49:("""Let u = (5 SPEED + S-CV)/30 and P = (5 PRESS + P-CV)/6 in volts. Relative velocity z = u − v, before any grain. SLIP reads −5z. Bases see approximately z/5.7 differential. A 22 kΩ tail to −11.3 V gives about 0.484 mA for −0.65 V emitters. Two 10 kΩ loads convert imbalance into C2−C1, buffered before subtraction. With 26 mV thermal voltage, grip ≈ 4.84 tanh(z/0.2964) V. The second branch feeds a diode pair through 10 kΩ. The force request is 0.1 grip − 0.51 slide(z). Model slide as z before its knee. The curve first rises, then falls. A real diode rounds the knee and can erase the useful interval.

Traction = G[20(5−P)/51] × force. Independent EXC adds 0.051 EXC to acceleration. LOSS gives E = 10(5−LOSS)/51 on the damping cell. With z = 0.45 V and slide slope one, force slope is about −0.224. Negative slope can overcome damping plus 2λ/ω. Recheck with actual diode slope, VBE spread, base current and tail variation. The −5 displacement output is separate from SLIP. This is a bounded research oscillator, with no assumption that a periodic region exists.""",
    "Compare velocity and shape friction","Precision subtractor, matched pair and diode-limited sliding branch",
    "Return velocity to contact","Pressure cell driving one lossy state pair and a displacement output",
    "force, ec","Continuous contact. After each speed step allow at least 100 cycles to judge onset.",
    "Begin at zero PRESS with pressure CV grounded. Apply a small EXC seed before a sustained-motion trial.",
    "Lower pressure and remove both CV and EXC. Residual force and offset must not maintain a note."),
50:("""A = (AIR + BREATH)/2 and V = (VENT + V-CV)/2 in volts. White noise is filtered at 7.23 kHz. A 159 Hz branch and an inverted wideband term G[10(5−HISS)/51] are differenced at gain 0.22. The resulting colour can exhibit a notch. Gain G[20(5−A)/51] meters air. Below 5/101 V a switch stops the jet. WIND = −5 times the gated jet. Above the gate a selected mode receives 0.051 WIND. The other has no jet and its damping control drops toward zero through the complementary collector. This deliberate cross-control never feeds the pipe signal back to the air source.

Threshold D = (2/3)(100 V + 51 × 5)/151, where V denotes the vent command. A 100 kΩ sense leg and 1 MΩ feedback set rising A ≈ 1.1 D, falling A ≈ 1.1 D − 0.5 V. At V = 1 V and AIR = 2.5 V this gives BREATH about 0.95 V rising and −0.05 V falling, so a positive-only ramp could miss the return. Use AIR = 2 V for a complete sweep. At either extreme a grounded jack may intentionally prevent a transition. Check actual VOL and pull-up voltage.

The 100 kΩ lower pair and doubled upper feed target f and 2f. At mid FREQ, centred TUNE these are 44.19 and 88.38 Hz. The selected tail has EC near 0.98 V and the opposite tail near zero. PIPE sums displacements with −5 each. At the break both paths may briefly overlap. Separate input resistors and positive loss on each mode bound the transition. Test clicks at maximum HISS.""",
    "Air and register memory","Filtered noise and variable colour into a pressure cell, comparator and jet gate",
    "Cross-control the two registers","Complementary switches and two damped state pairs",
    "WIND, high, low","Comparator switching is asynchronous. Test ramps over ≥1 s and short gates down to 1 ms.",
    "Ground BREATH, set AIR low and let the register fall before raising pressure.",
    "Bring both pressure sources to zero. Drive ceases and the low register is selected.")
}


def numbers(n,v):
    result=[]
    def add(subject,formula,value,units,assumption):
        result.append(dict(subject=subject,formula=formula,result=round(value,6),units=units,assumptions=assumption))
    def gain(e):
        return 10**(-e/.66)
    if n!=47:
        r=100 if n in (46,50) else 51
        f=1e5/(2*pi*r)*gain(50/81-.25)
        add("First mode","G(50/81 − 0.25)/(2π R × 10 nF)",f,"Hz",f"{r} kΩ, mid FREQ, signed control centred")
        add("Leak-only 60 dB decay","ln(1000) × 10 MΩ × 10 nF",log(1000)*.1,"s","Ideal undriven system with additional damping set to zero")
    if n==46:
        add("Middle drive outside node","5 × 0.1 × 0.51",.255,"V","Magnitude of a lone hit at the acceleration sum")
        add("Highest upper frequency","G(50/61−0.5−0.05−0.25)/(2π × 22 kΩ × 10 nF)",1e5*gain(50/61-.8)/(2*pi*22),"Hz","Nominal extreme controls, check adverse EC sign")
        if v=="A":
            add("Clear assertion RC estimate","−ln(0.30) × (4.7 + 2.2 + 2.2) × 1.01 × 1.05",
                -log(.3)*9.1*1.01*1.05,"µs","1 nF each, 70% rising threshold model. Verify propagation separately")
            add("Guard discharge estimate","−ln(0.20) × 2.2 × 1.01 × 1.05",
                -log(.2)*2.2*1.01*1.05,"µs","20% falling threshold model, starting with guard fully charged")
            add("Brake residual time to −20 dB","ln(10) × (22000 + 350) × 10 nF",log(10)*.2235,"ms","350 Ω assumed on resistance on both states")
        if v=="B":
            add("End pickup boost","20 log10(2)",6.0206,"dB","Two equal legs, no clipping")
    if n==47:
        loop=10**.2*20/51
        add("Open injection","(−10/100) × (−51/51) × (−10/20)",-.05,"V/V","Per input, G = 1, ideal switch, ignore compensation poles")
        add("Noise alone","2500 × 0.05",125,"mV peak","Full PICK, empty line, ideal switch")
        add("Loaded injection","125 / (1 + 350 × (1/51000 + 1/1000000))",125/(1+350*(1/51000+1/1e6)),
            "mV peak","Full PICK, noise alone, assumed switch resistance")
        add("Coherent overlap","375 / (1 − loop)",375/(1-loop),"mV peak","Full pick plus EXC, ideal linear estimate exceeds screening target")
        add("Reduced overlap","375 G(40/51) / (1 − loop)",375*gain(40/51)/(1-loop),"mV peak","3 V PICK, ideal switch, steady coherent stress scenario")
        add("First packet","1024/(2 × 50000)",.01024,"s","50 kHz per phase before group delay")
        add("Worst nominal recirculation","10^(4/20) × 20/51",10**.2*20/51,"V/V","Both branches coherent, unity loss cell and +4 dB insertion")
        if v=="A":
            add("First inverted resonance","500/10.24",500/10.24,"Hz","Negative polarity, filter lag omitted")
        if v=="B":
            add("Extra attenuation","−2500/33",-2500/33,"dB","Held at 5 V before divide by two")
    if n==48:
        k=10/51*gain(100/71-1)
        ka,kb=(k*gain(-.2),k*gain(.2)) if v=="A" else (k,k)
        add("Differential split","f(√(1+kA+kB)−1)",f*(sqrt(1+ka+kb)-1),"Hz",f"kA={ka:.5f}, kB={kb:.5f}, maximum controls before disengaging")
        if v=="A":
            add("Reciprocal factor","10^(0.2/0.66)",gain(-.2),"ratio","WEIGHT 5 V, EC changes by 20/500 × 5 V")
        if v=="B":
            add("Residual with two closed contacts","51000/(51000+700)",51000/51700,"ratio","Two 350 Ω switches, before lift")
    if n==49:
        add("Friction derivative","0.484/0.2964 sech²(0.45/0.2964) − 0.51",.484/.2964/cosh(.45/.2964)**2-.51,"V/V","Unclipped sliding term, illustrative only")
        if v=="A":
            add("Reversal step","2 × (5 × 3 + 0)/30",1,"V","SPEED at 3 V and S-CV grounded, body continuous")
        if v=="B":
            add("Peak grain at slip summer","2.5 × 51/1000",.1275,"V","Centred white stream and unity noise cell")
    if n==50:
        add("Rising breath","2 × 1.1 × (2/3) × 355/151 − 2",2*1.1*2/3*355/151-2,"V","AIR 2 V, VENT 2 V, V-CV 0 V")
        add("Fall relative to rise","−2 × 5 × 100k/1M",-1,"V","Ideal collector swing")
        if v=="A":
            add("Third partial","f × (2 + 100000/100350)",f*(2+100000/100350),"Hz","350 Ω assumed switch")
        if v=="B":
            add("Jet gate insertion","20000/(20000+700)",20000/20700,"ratio","Both contacts assumed 350 Ω before closure")
    return result


# Short paths complement the connector-level Mermaid view.
PATHS={
    46: "STRIKE → one-shot Q ─┐\nEXC ────────────────┴→ hit → POS window → low / mid / HARD-weighted high\n                        → three state pairs → pickup → BODY and TOP",
    47: "PLUCK → detector ← BURST\nNOISE2 + EXC → window → PICK → send → two poles → delay → read → RAW\n                               ↑                    ↑       └→ colour → STRING\n                               └──── LOSS ← colour  CP1/2 ← clock ← LENGTH + L-CV",
    48: "HIT + A-IN → state A → A ─┐\nB-IN ──────→ state B → B ─┴→ MIX\nXA − XB → gain A → force on A\nXB − XA → gain B → force on B",
    49: "SPEED + S-CV → relative velocity ← V ─┐\n                   ├→ SLIP           │\n                   └→ grip − slide → PRESS cell → state pair → BODY\n                                         EXC ──→ force sum",
    50: "AIR + BREATH → air ─┬→ hysteresis ← VENT + V-CV\n                    │      └→ complementary jet switches and losses\nNOISE2 → HISS → air gain → WIND → selected mode → PIPE"
}
EXTRA={
    "46A":"DAMP → B of timer → BRAKE → six shunts. STRIKE and DAMP → NAND interlock → guarded timer clear.",
    "46B":"PICK → window → mid and high pickup legs after storage.",
    "47A":"INVERT → parallel signed current legs between feedback and send.",
    "47B":"TOUCH → second loss cell between feedback and send.",
    "48A":"WEIGHT → opposite EC offsets on the two bridge cells.",
    "48B":"LIFT → down comparator → both bridge disconnects.",
    "49A":"REV → signed speed selection before relative velocity.",
    "49B":"NOISE2 → filter → ROSIN cell → relative velocity.",
    "50A":"BORE → paired additional current legs on the upper mode.",
    "50B":"TONGUE → unblocked comparator → series break before WIND."
}

INTERLOCK = """The CD74HC221 can fire on clear release with A low and B high. The two middle Schmitt NANDs remember a strike. Once settled, LOCK(next) = sensed STRIKE OR (LOCK AND DAMP). The last gate inverts the filtered LOCK to drive active-low clear. STRIKE also drives the independent hit half directly.

| Condition | Pin 3 and brake response |
|---|---|
| Both low after startup or cancelled window | After the guard, clear high with B low. Wait for a new rise |
| Armed, DAMP rises alone | Pin 13 rises once. DAMP falling does not shorten the pulse. Further rises during the pulse are ignored |
| Timeout with DAMP still high | Pin 13 stays low until DAMP falls and rises again |
| STRIKE high, including simultaneous rises | LOCK sets, pin 3 falls and cancels any transient brake. The hit proceeds independently |
| STRIKE falls first, DAMP high | Feedback keeps LOCK high. Repeated hits leave the brake off |
| DAMP falls first or pulses during STRIKE | STRIKE still holds clear low. With both low the guard discharges and B is already low on rearm |

The 2.2 kΩ and 1 nF sense branch delays a falling STRIKE so a coincident rising DAMP can reach the hold gate. The second 2.2 kΩ and 1 nF guard delays clear release past the falling B edge. Estimate τ = 6.9 µs for sensed rise including the 4.7 kΩ pull-up, 2.2 µs for sensed fall and each guard edge. A 20 µs brake overlap costs about 0.78 dB at 22.35 kΩ and 10 nF. Check the real peak including switching. Treat skew near STRIKE release as an asynchronous arbitration risk. A genuinely new DAMP after both have gone low may brake the new note. Reject a second or delayed window from an overlapping gate, including a glitch at clear release. Verify thresholds, loading, comparator recovery and propagation on both sides of coincidence."""
