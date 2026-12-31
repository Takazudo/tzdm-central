"""Phase relationships tested with signed offsets, nulls and seam witnesses."""
COUNT=134
STUDIES={
211:(
"Can I revolve two equal Hertz offsets while leaving the original pitch centre in place?",
"Patch a 440 Hz test signal to IN. Centre SHIFT and set FB to zero, RATE open. Raise SPIN after checking L and R with SHIFT at +10 Hz.",
"Form analytic I and Q. Multiply by opposite signed oscillators to get upper and lower. SPIN circulates their stereo assignment with complementary cosinusoidal crossfeed. Return the mean through one bounded delay and FB into the analytic input.",
"P042 exposes two static sidebands. P215 changes phase only at each dwell. Here a signed translation keeps sounding through the crossfeed.",
"Freeze SPIN and cross zero. Reject reversed 450 and 430 Hz order at +10 or residual offset at detent.",
("Trigger RST near a circulation crossing. Patch UP to a third strip.","Reset the circulation phase through a short dissolve without resetting the shift oscillator. UP is the positive signed branch before circulation.","Reject an interrupted UP phase or leakage of the circulating blend onto UP."),
("Toggle SWAP then halve DEEP.","Reverse the two routed outputs with SWAP. DEEP scales the circulation excursion around the starting assignment.","Reject a moving assignment at zero depth or a pitch change from SWAP.")),
212:(
"Can the next pulse restore a low notch without announcing the top of the sweep?",
"Feed bright noise to IN, CLK at 150 BPM. Set RATE at 2, PEAK halfway. Advance STEP on OUT.",
"Two staggered all-pass banks move in log frequency. On each quarter pulse advance by STEP times RATE. A bank leaving the top fades to zero before reseeding low. Wet combines the two phase paths and an aligned reference for cancellation.",
"P043 chooses simultaneous stage taps. P215 holds polarity. This wraps a moving cancellation with a hidden replacement.",
"Compare energy at a phase wrap with neighbouring steps. Reject a reset impulse or an exposed low bank before the previous one fades.",
("Pulse HOME mid-cycle. Use WRAP as an external clock.","HOME outranks CLK and dissolves to origin without WRAP. A natural positive crossing emits WRAP once.","Reject a wrap on HOME or a missing pulse on an actual top crossing."),
("Select DOWN and increase GLIDE.","Reverse phase increments and stretch the sample-by-sample coefficient ramp. Seed at the high end on downward wrap.","Reject an upward first step or a glide longer than the next clock interval.")),
213:(
"Can a single tone cluster lean both ways across a movable split?",
"Feed a two-band burst to IN, RATE open, SPLIT 800 Hz. Set HIGH and LOW to zero then raise both to half on OUT.",
"Separate a low-pass and its exact residual. Two delay readers traverse opposite sinusoidal excursions about a shared 6 ms reference. HIGH sets upper travel, LOW lower. RATE offsets the free 2 Hz motion. No recirculation.",
"P082 changes stereo width. P214 moves three full-range heads. This split changes instantaneous pitch in opposite directions.",
"At rest subtract the delayed dry leg. Reject any residual or common bend direction at equal depths.",
("Sweep XCV slowly and route TOP separately.","XCV shifts SPLIT by one octave each way. TOP exports the moving high residual before summing.","Reject full-band TOP or a failed zero-travel null during a split sweep."),
("Select LOCK and turn LAG up.","LOCK unifies motion direction. LAG adds a 0…90° upper phase offset in either mode.","Reject unequal directions at LOCK with zero LAG or unchanged relative extrema at full LAG.")),
214:(
"Can three heads start in unison and separate between irregular accents?",
"Send a sustained note to IN. RATE .5 Hz, SIZE 2 ms. Raise DRIFT, then pulse SYNC into the stereo tail.",
"Use three fractional taps about 10 ms. Outer rates are 1±.3 DRIFT times RATE, centre stays fixed. L averages first and centre. R averages centre and last. SYNC gently pulls outer phase back to centre.",
"P094 moves a single cancellation. P213 splits frequency. This uses elapsed time since a reset to control stereo spread.",
"Reject a nonzero stereo difference at a completed reset, or a step in stored distance exceeding the slew limit.",
("Hold PUSH at +5 V and listen separately to DIFF.","PUSH adds ±.2 to the clipped rate separation. DIFF is half the signed wet difference before MIX.","Reject a nonzero DIFF in unison or failure to reverse it when exchanging channels."),
("Set PHASE halfway and switch to PAIR.","PAIR omits the shared centre from both sums. After each reset PHASE ramps an extra relative angle onto the last head.","Reject a centre contribution in PAIR or a sudden phase jump on release.")),
215:(
"Can I hold a quadrature colour, then change polarity exactly on a clock?",
"Feed a steady sine to IN. Patch CLK at 120 BPM, RATE one, BEND halfway. Increase DWELL while monitoring L and R.",
"Cycle I, Q, −I, −Q with R one step ahead. Each quarter pulse starts a transition after the dwell fraction. Warp interpolation time with BEND, keeping unit vector length. No feedback.",
"P042 shifts frequency continuously. P211 translates both branches. Each plateau here returns to the input frequency.",
"Compare four settled RMS levels and phase continuity across the fourth seam. Reject a magnitude jump or a skipped quadrant.",
("Hold HOLD across the fourth edge. Watch TURN.","HOLD freezes after the current interpolation. TURN marks each completed full lap, never a suppressed step.","Reject a pulse while parked or a second lap after release."),
("Choose REV and increase SMEAR.","Reverse the next signed increment. SMEAR shortens dwell by up to half, widening the transition without reversing the current arc.","Reject a sign reversal before the current transition ends or a narrower arc at full SMEAR."))}
PARAMS={
211:"RATE=Offset translation;±5 V to ±10 Hz|SHIFT=Signed displacement;−20…+20 Hz|SPIN=Circulation rate;0…2 Hz|FB=Return mean;0…0.2|RST=Reorient orbit|UP=Positive branch|SWAP=Route sides;LR/RL|DEEP=Pan extent;0…1",
212:"CLK=Advance one notch|RATE=Step multiplier;1…3 integer|STEP=Set increment;1/32…1/8 lap|PEAK=Set cancellation;0…1|HOME=Return to origin|WRAP=Notify crossing;0…5 V, 10 ms|DOWN=Select direction;UP/DOWN|GLIDE=Extend slew;5…100 ms",
213:"RATE=Offset motion;±5 V to ±1 Hz|SPLIT=Crossover;200…2400 Hz|HIGH=Upper travel;0…2 ms|LOW=Lower travel;0…2 ms|XCV=Move crossover;±5 V|TOP=Upper band only|LOCK=Coordinate motion;OPP/LOCK|LAG=Upper offset;0…90°",
214:"SYNC=Align heads|RATE=Central speed;0.2…1 Hz|DRIFT=Detune outer speeds;0…30%|SIZE=Travel;0…3 ms|PUSH=Offset divergence;±5 V|DIFF=Wet half difference|PHASE=Offset third;0…90°|PAIR=Remove centre;TRIO/PAIR",
215:"CLK=Step quadrature|RATE=Pulse divider;1…4 integer|DWELL=Hold at phase;0…90%|BEND=Time exponent;1…3|HOLD=Inhibit next step|TURN=Mark lap;0…5 V, 10 ms|REV=Choose direction;FWD/REV|SMEAR=Shorten hold;0…50%"}
RESOURCES={211:(5000,1990),212:(1000,1620),213:(2000,1340),214:(1200,1950),215:(1500,1420)}
RISKS={211:"Imperfect quadrature leaves a wrong-side image.",212:"A reseeded all-pass can expose stored state.",213:"Split reconstruction can fail at zero travel.",214:"Instant realignment can tear the waveform.",215:"A phase seam can step the envelope."}
