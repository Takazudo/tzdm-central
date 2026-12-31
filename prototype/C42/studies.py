"""Changing topology, arrival time and band-dependent spill."""
COUNT=131
STUDIES={
206:(
"Can a gate let a short room breathe into a longer one?",
"Send a clap to IN, hold GATE, NEAR .3, FAR .7. Raise OPEN while comparing L to R.",
"Inject only the near bank. Return near on L and far on R. Gate high permits coupling c=.5 OPEN between unequal delay banks before their decay multipliers. Gate low closes the feed both ways but leaves each room ringing.",
"P095 ducks a late field. P210 changes a band. These two whole rooms exchange tails.",
"Close and reopen over a two-burst decay. Reject a growing combined peak envelope or far onset before the crossing delay.",
("Alternate OPENV ±5 V and send BACK to another channel.","Add V/5 to OPEN with clamp. BACK takes the far bank before MIX.","At MIX zero reject silent BACK after positive CV or leakage on the first closed impulse."),
("Choose LOCK and lift LEAK before releasing GATE.","LOCK samples OPEN on each rise and maintains it through release. FREE follows the gate. LEAK sets a minimum c up to .10.","Reject drift after locking or a silent far bank with maximum leak.")),
207:(
"Can the late room interrupt the last early flash without jumping in level?",
"Strike IN over CLK at 120 BPM. Use SIZE halfway, DEC .55. Push EXIT up and compare OUT.",
"Three early taps enter a moving splice. EXIT moves late onset from 1.25 to .65 of the last arrival. Complementary cosine weights trade early reflections for a primed diffuse bank with feedback DEC.",
"P139 divides a rumble grid. P208 moves a roof. Here the last early event can disappear altogether.",
"Compare matched constant fields and a unit impulse. Reject a seam above .01 on equal fields or an unchanged last tap.",
("Sweep EXITV from −5 to +5 V and patch LATE to a spare fader.","Offset EXIT by V/5, clamp. LATE reads the emerging late field after splice weight before MIX.","Reject a shifted first reflection or an early tap in LATE."),
("Select FREE and lengthen FADE.","FREE sets a fixed 100 ms time base in place of a quarter. FADE widens the splice symmetrically.","Reject tempo following in FREE or a narrower transition at longer FADE.")),
208:(
"Can I lift a ceiling while keeping my feet in the same place?",
"Pulse IN, set SIZE .5 and ABS .4. Raise ROOF with HEIGHT at zero. Compare L and R.",
"Keep floor taps fixed for each SIZE. Add 8…80 ms to the last floor arrival from clipped ROOF + HEIGHT/5, feed two differently damped ceiling taps, attenuate brightness with ABS. No feedback.",
"P094 sweeps a cancellation. P207 cuts a tap. Here both banks survive at every height.",
"Reject movement of the floor peak, reversal of overhead timing or a vanished ceiling at full lift.",
("Patch a slow ±5 V sweep to SWAY and monitor MONO.","Apply opposite ±3 ms ceiling offsets. MONO takes half the wet sum before MIX.","Reject floor motion or a MONO polarity mismatch at zero SWAY."),
("Select OPEN and turn WIND up.","OPEN attenuates ceiling to .4 and gives its lag a 0.3 Hz sinusoidal wander, WIND sets depth. SHUT fixes it.","Reject modulation on the floor or any residual wander after settling SHUT.")),
209:(
"Can I swell into a future strike without moving the dry attack when I disarm?",
"Raise ARM before a knock on IN. WAIT 200 ms, TAIL .4. Lift RISE at OUT.",
"Always delay dry by WAIT. On an armed .1 crossing capture a short prefix and read backwards under a rising cosine ending at the delayed attack. Wet includes the delayed strike and decaying echoes. Disarm retires the swell but keeps the aligned strike.",
"P093 freezes a window. P225 brightens a leading interval. Here the wet prefix runs backwards once.",
"Reject an advanced dry edge on disarm or a pre-echo that starts before the prefix was recorded.",
("Send RST between strikes and time CUE against OUT.","Clear pending captures on RST. CUE marks swell onset, inhibited on the reset frame. Arm again only after low.","Reject a stale CUE or an omitted first valid post-reset event."),
("Choose MUTE and set TRIM to .3.","MUTE removes the delayed strike from the wet sum only. KEEP scales that wet strike by TRIM. Dry still follows MIX.","Reject change to dry timing or to the reverse interval when muting the wet strike.")),
210:(
"Can a sidechain let consonants through a wall while bass still leaks?",
"Feed a sustained full-band source to IN and irregular accents to SIDE. ROOM .4 and DEC .5. Raise POROS while watching OUT.",
"Split IN at 800 Hz. Low spill survives. The SIDE peak follower opens a complementary high send by POROS. Diffuse both in separate short banks with high decay shorter than low. Never sum SIDE audio.",
"P044 imprints several envelopes. P206 links whole rooms. Only one band crosses a keyed boundary here.",
"Reject a changed low command during a key or audio at OUT with SIDE alone.",
("Close POR with −5 V and compare WALL to OUT.","Offset POROS by V/5 and clamp. WALL takes blocked high energy before diffusion, independent of MIX.","Reject loss of WALL when the wall closes or low content in the rejected branch."),
("Select HIGH detection and increase AIR.","HIGH uses the SIDE high residual instead of full SIDE. AIR shortens high recovery without touching the low loop.","Reject equal openings for bass and treble keys or AIR moving the low decay."))}
PARAMS={
206:"GATE=Permit exchange|NEAR=Near feedback;0…0.8|FAR=Far feedback;0…0.85|OPEN=Increase exchange;0…50%|OPENV=Offset opening;±5 V|BACK=Far before blend|LOCK=Hold exchange;FREE/LOCK|LEAK=Minimum exchange;0…10%",
207:"CLK=Set quarter|SIZE=Scale last tap;0.10…0.25 base|EXIT=Advance splice;0…1|DEC=Late gain;0…0.75|EXITV=Offset transition;±5 V|LATE=Weighted late only|FADE=Widen transition;1…8 ms|SYNC=Select time base;SYNC/FREE",
208:"HEIGHT=Offset roof;±5 V|SIZE=Floor spread;10…30 ms|ROOF=Add flight;8…80 ms|ABS=Absorb highs;0…80%|SWAY=Tilt roof;±5 V|MONO=Wet half sum|OPEN=Vent ceiling;SHUT/OPEN|WIND=Increase wander;0…3 ms",
209:"ARM=Arm next strike|WAIT=Set lookahead;100…300 ms|RISE=Stretch reverse rise;20…80 ms|TAIL=Echo gain;0…0.65|RST=Discard pending|CUE=Mark onset;0…5 V, 10 ms|DRY=Wet strike;KEEP/MUTE|TRIM=Scale wet strike;0…1",
210:"SIDE=Open wall with peak|ROOM=Bank spacing;12…40 ms|POROS=Admit highs;0…1|DEC=Low feedback;0…0.80|POR=Offset aperture;±5 V|WALL=Blocked high residual|BAND=Choose key band;FULL/HIGH|AIR=Reduce recovery;120…20 ms"}
RESOURCES={206:(12000,1900),207:(30000,1550),208:(7000,1840),209:(32000,1220),210:(12000,1680)}
RISKS={206:"Coupling can pump energy.",207:"Moving a splice can make a click.",208:"The roof can cross the floor.",209:"A causal preview can read future data.",210:"A common gain can accidentally key the bass."}
