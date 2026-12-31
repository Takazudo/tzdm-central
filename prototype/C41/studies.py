"""One record per gesture. Knob and fader spans are linear unless specified."""
STUDIES = {
201: (
"Can the third answer cross the room without slowing the other two?",
"Feed one short knock to IN, monitor L and R, clock 150 BPM into CLK, TIME at half a beat and FB at .5. Raise TURN from zero to full.",
"Three equal circular lines. Write IN + g·line3 to line1, g·line1 to line2 and g·line2 to line3, all reads first. Returns 1 and 2 hard left, 3 pans L→R with cos/sin of TURN × π/2, then start over. Crossfade the same delay tap change on all lines.",
"P091 crosses two echo paths. P203 removes a voice. Here the third has its own wall and remains in mono.",
"Follow six knocks across a change to 120 BPM. Reject a right arrival on 2 or 4 or loss of repeat 6.",
("Modulate TURNCV with alternating ±5 V. Trigger a counter from LAP.", "Clamp TURN + V/5. Pulse LAP at every third return above .02 with 30 ms inhibit, before pan.", "Check left versus right at opposite offsets. Reject LAP tracking pan instead of line 3."),
("Hold CUT through a third reply with SLOW halfway.", "Slew the third monitor to zero in SLOW and back on release. The line3 feedback tap precedes CUT.", "Reject loss of the fourth reply or an abrupt mute at long SLOW.")),
202: (
"Can I pull the recording behind the playback without winding the reader into live data?",
"Send two unequal swells into IN. Return OUT. Set TIME to 160 ms, FB to .3 and PULL high. Hold GRAB for a second.",
"Read at unity. Reduce write speed to 1 − .75 PULL while GRAB is high. A second head follows the slowdown before the guard band. Release accelerates the writer to at most 1.25 until target separation returns. Deposit interpolated input plus g·read at each crossed integer address.",
"P093 freezes a slice. P227 stops playback. Here fresh events still enter the slowing writer.",
"Track unwrapped write minus read at minimum TIME during a long hold and immediate release. Reject a gap below 64 frames or recovery beyond 3 s.",
("Sweep RATE ±5 V as GRAB falls and patch WET to a separate bus.", "RATE adds ±.25 to the brake depth before clipping it to 0… .75. Route interpolated read to WET before MIX.", "At dry MIX, reject a silent WET or identical cursor lag at both RATE extremes."),
("Select SLIP and drag the control clockwise at the brake point.", "SLIP holds the reached gap on release until RUN. DRAG extends the command slew. Equality of speeds still applies at a guard.", "Reject recovery while in SLIP or absence of a longer ramp at full DRAG.")),
203: (
"Can I remove bounce two while still throwing sound to bounce three?",
"Strike IN once and listen at OUT. Set CLK to 150 BPM, SPAN to half a beat, FB to .5 and SKIP to full.",
"Two equal delays alternate. Read odd and even before writing IN + g·even to odd and g·odd to even. Wet = odd + (1 − SKIP)·even. Neither feedback multiplier sees the monitor gate.",
"P091 trades destinations. P201 groups by three. Here a missing return leaves the loop gain invariant.",
"At wet MIX look at 200, 400 and 600 ms after converter delay. Reject audible bounce two or loss of three.",
("Pulse RESET before a new strike. Send TAP to a second channel.", "RESET wins over clock. Fade and invalidate both lines, restart odd. TAP exports ungated even before MIX.", "Reject residue after reset or a missing second TAP when OUT skips."),
("Set FILL halfway and toggle LATE during decay.", "Replace even monitor gain by 1 − SKIP × (1 − FILL). LATE delays only that monitor by 25 ms.", "Reject a change to odd timing or a late fill coincident with the original second.")),
204: (
"Will a hole in a held tone repeat even after I release the key?",
"Feed a sustained note to IN and a 5 ms pulse to KEY. TIME 250 ms, FB .5, WIDTH 60 ms. Compare OUT during the hit and one period later.",
"Start a WIDTH monostable on the key edge. Store masked IN + g·read. Dry bypasses the mask. Release cannot cancel an active hole. Retrigger extends it and never steps the 2 ms taper.",
"P086 windows the live path. P203 gates the readout. Here the absence enters memory once.",
"Isolate the first and second write generations with unequal bursts. Reject damage to the earlier circulating burst when KEY rises.",
("Move SHIFT to +5 V and scope MASK with KEY.", "Delay key action by 0…100 ms with SHIFT 0…5 V. Use one pending deadline, latest wins. MASK follows recording permission while IN is active.", "Reject movement of the previous stored gap or a shifted MASK with unshifted audio."),
("Assert INV before KEY with EDGE high.", "INV reverses permission, writing only inside each key window. EDGE extends each half-cosine ramp, limited to half WIDTH.", "Reject sound from fresh input outside inverted windows or a full step at the boundary.")),
205: (
"Can a single thrown attack lose brightness in countable stages and finish exactly?",
"Arm THROW, then send two unequal attacks to IN. TIME 120 ms, LIFE three, BITE halfway. Monitor OUT wet.",
"After a rising gate take the next crossing of .1 absolute, rearm detector below .04. Capture 40 ms once. Cascade up to six equal delays. Each stage passes through a unity DC one-pole at BITE and gain .7. Taper the last 5 ms of each 80 ms response and invalidate at its end. No recirculation.",
"P139 sustains a ducked field. P204 admits repeated writes. Here only one onset populates a finite chain.",
"Reject any second capture without another THROW or any nonzero generation after LIFE × TIME + 80 ms.",
("Set LIFECV to +5 V before the strike and use END to advance a gate.", "Latch LIFE plus rounded V, clamped 1…6 at capture. Emit END for 10 ms on the first invalid frame of the last response.", "Reject a moving deadline if CV drops mid-chain or an early END."),
("Select TAIL and raise FADE while preparing another THROW.", "TAIL ignores rearm until expiry. CUT retires the old train with FADE before accepting the next crossing. Disarm on capture.", "Reject insertion during TAIL or a hard cut when FADE is long."))}
PARAMS = {
201:"CLK=Set beat|TIME=Choose return spacing;¼, ½ or 1 quarter|TURN=Place every third return;0…90°|FB=Feed all lines;0…0.70|TURNCV=Offset angle;±5 V|LAP=Mark third return;0…5 V, 10 ms|CUT=Suppress third monitor|SLOW=Lengthen mute;5…100 ms",
202:"GRAB=Slow recording|TIME=Set target gap;80…400 ms|PULL=Increase braking;0…75%|FB=Feed read to record;0…0.70|RATE=Offset brake;±5 V|WET=Read before blend|SLIP=Choose release;RUN/SLIP|DRAG=Stretch speed slew;5…80 ms",
203:"CLK=Set beat|SPAN=Choose bounce interval;¼, ½ or 1 quarter|SKIP=Close even gate;0…1|FB=Feed both lines;0…0.70|RESET=Clear history|TAP=Even before gate|FILL=Restore even;0…1|LATE=Delay fill;NOW/LATE",
204:"KEY=Start hole|TIME=Set loop;90…500 ms|WIDTH=Lengthen gap;10…180 ms|FB=Reinject read;0…0.70|SHIFT=Offset key;0…5 V|MASK=Write permission;0…5 V|INV=Reverse window|EDGE=Soften edges;2…40 ms",
205:"THROW=Arm next onset|TIME=Set stage delay;90…250 ms|LIFE=Count responses;1…6 integer|BITE=Lower successive cutoff;12…1 kHz|LIFECV=Offset count;±5 V|END=Signal expiry;0…5 V, 10 ms|TAIL=Choose rearm;CUT/TAIL|FADE=Lengthen retirement;5…40 ms"}
# Maximum resident delay words, plus crossover and bookkeeping allowance specified separately.
RESOURCES = {201:(106000,1250),202:(32000,1560),203:(73000,1080),204:(24000,950),205:(72000,1540)}
COUNT = 128
RISKS = {
201:"Crossfade may confuse the three distinct repeat phases.",
202:"Writer recovery can erase live material if the reader catches it.",
203:"An even gate inside the loop would kill later replies.",
204:"Keying the combined write would cut existing material.",
205:"Filter history can outlive a nominal generation."}
