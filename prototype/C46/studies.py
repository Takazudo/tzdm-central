"""Live actions with bounded storage, motion and send paths."""
COUNT=131
STUDIES={
226:(
"Can I replace just the last hit on a loop without erasing its pickup?",
"Patch IN and quarter pulses to CLK at 150 BPM. Set LEN two, gate PUNCH over the last eighth and lift OVER on pass two. Monitor OUT.",
"Read the old loop before writing. Fade the punch weight inside high gates. OVER interpolates old and new only there. Preserve every other word. Latch length on wrap and retire a changed length into an empty epoch.",
"P091 relays echoes. P204 leaves holes in fresh recording. Here unpunched cells survive each revolution exactly.",
"Reject changed words outside two disjoint punches or a period other than 800 ms at the starting tempo.",
("Send RST with a punch and check END against CLK.","Reset cancels writes and clears the epoch. END marks completed wraps, suppressed on reset.","Reject a stale hit or a spurious END at reset."),
("Select HALF and stretch SEAM.","HALF halves the clocked length. SEAM extends a playback taper at both ends without editing memory.","Reject a second subdivision, changed stored samples after a fade or a step at wrap.")),
227:(
"How long can I drag a held note to a stop before I have to abandon its history?",
"Feed an irregular phrase to IN. Set DOWN 100 ms, UP 200 ms and STOP full. Hold BRAKE for half a second, release and follow OUT.",
"Record continuously. Ramp the fractional reader from live to 1−STOP speed. Recover to 1.5× on release and pay down the gap before easing to unity. Fade to silent park if history runs short.",
"P092 brakes a spring response. P202 slows writing. Here the read cursor repays the distance to an uninterrupted live writer.",
"Reject a forward jump to an unwritten cell, stuck DC at rest or recovery beyond 2.5 s.",
("Patch a positive TIME step before braking and check STILL.","TIME scales DOWN by up to two. STILL goes high when stopped or parked.","Reject unchanged stop time or STILL high during the moving recovery."),
("Select BACK and raise FLUT.","BACK moves the full-stop target to −.25×. FLUT modulates moving brake speed at 4 Hz within guard limits.","Reject a wrap into a new epoch or reverse motion continuing after catch-up.")),
228:(
"Can I throw a narrow moving colour while keeping the rest of a chord steady?",
"Feed a broadband burst to IN. Set LO 400 Hz and HI 2 kHz. Gate THROW while raising SEND, then cross the frequency controls. Monitor OUT.",
"Subtract two parallel low passes to extract a band. Subtract the gated fraction from the direct centre and put it through unequal taps with .35 recirculation. Feed the diffuser only during the throw. Keep the dry remainder in the wet mix.",
"P089 reports balance. P210 opens a wall from a detector. Here only the manually chosen slice leaves the direct path.",
"Reject discontinuous inversion on crossed boundaries, a vanished remainder or a tail with SEND always zero.",
("Sweep MID and patch BAND to a second insert.","MID translates both cutoffs by ±1 octave. BAND exports the gated send before diffusion and MIX.","Reject a moving span away from the clamps or a tail in BAND."),
("Choose CUT then increase FB.","CUT retires the field at gate release. FB adjusts the internal return multiplier within the stable range.","Reject surviving delayed repeats in CUT or growth at maximum FB.")),
229:(
"Can I widen a sequence of stereo positions without moving its pulse count?",
"Feed IN and quarter edges to STEP. Set COUNT five and SLEW 10 ms. Increase ARC over one revolution while monitoring L and R.",
"Index the wet pan angle from left to right on accepted edges. Slew angle, then take cosine and sine. Latch a requested new count only on the next lap. Dry remains centred.",
"P082 changes stereo width. P201 routes a repeat. This counts positions of a continuous source with equal wet power.",
"Reject gain-square sum outside 1±.001 at a dwell or an early wrap after reducing COUNT.",
("Send RST one edge before wrap. Read LAP.","RST restores position zero, cancels the step and suppresses LAP. LAP marks completed journeys.","Reject a LAP at reset or failure to start on the leftmost active spoke."),
("Select BACK and raise SKIP to two.","BACK reflects the index at each end. SKIP advances one to three places per pulse on a circular or reflected path.","Reject a repeated endpoint with unit steps or an index outside COUNT after a stride.")),
230:(
"Can I let an external effect answer in the next bar while returning to fresh dry sound?",
"Feed IN, patch SEND through an external processor at unity to RET, clock TAKE at 150 BPM. DELAY zero, FADE 80 ms. Compare OUT through two bars.",
"Feed SEND from IN only at .25 before MIX. Capture qualified RET during four quarter intervals with OUT dry. In the next bar fade the insert toward a held return at .25 and back to live dry. Inhibit capture throughout release. Silence at capture end, a bad clock or overload cancels release.",
"P095 stores ambience. P226 edits a loop. This alternates capture and release of an external return with no internal return-to-send path.",
"Reject recapture during release, a send dependent on RET, a stale playback after disconnected capture or a release outside the next bar.",
("Pulse SWAP before the next downbeat and monitor GATE.","SWAP queues the second half of the held bar first. GATE marks the active release window before MIX.","Reject a change during the current read, a missed seam fade or GATE on an aborted bar."),
("Select TRAIL and lower LIMIT.","TRAIL reserves a longer fade at the end of the same bar. LIMIT lowers the return multiplier before blending.","Reject a tail crossing into capture or a multiplier beyond LIMIT."))}
PARAMS={
226:"PUNCH=Enable overdub|CLK=Quarter edge|LEN=Loop quarters;1…4|OVER=New fraction;0…1|RST=Cancel loop|END=Wrap cue;0…5 V, 10 ms|HALF=Length ratio;FULL/HALF|SEAM=Playback taper;1…10 ms",
227:"BRAKE=Brake while high|DOWN=Deceleration;20…150 ms|UP=Recovery ramp;20…300 ms|STOP=Speed loss;0…1|TIME=Deceleration scale;±5 V|STILL=Stopped state;0…5 V|BACK=End direction;STOP/BACK|FLUT=Flutter depth;0…0.05×",
228:"THROW=Launch band|LO=First pole;100…4000 Hz|HI=Second pole;300…8000 Hz|SEND=Band weight;0…1|MID=Translate edges;±5 V|BAND=Raw gated band|TAIL=End diffusion;RING/CUT|FB=Field feedback;0…0.7",
229:"STEP=Advance position|COUNT=Positions;2…8|ARC=Spread;0…1|SLEW=Angular travel;5…100 ms|RST=Home on low index|LAP=Wrap cue;0…5 V, 10 ms|BOUNCE=Traversal;WRAP/BACK|SKIP=Stride;1…3",
230:"RET=External answer|TAKE=Quarter clock|DELAY=Release offset;0…125 ms|FADE=Handover;5…200 ms|SEND=Quarter gain from IN|SWAP=Exchange halves|GATE=Release window;0…5 V|TRAIL=Release length;NORM/TRAIL|LIMIT=Return ceiling;0…0.25×|MIX=Dry to timed insert;0…1 wet"}
RESOURCES={226:(145000,1140),227:(48000,1930),228:(6000,1630),229:(512,1210),230:(145000,1480)}
RISKS={226:"Overdub can erase unselected cells.",227:"The lag can exceed retained history.",228:"A crossed band can invert a send.",229:"Count changes can strand the index.",230:"An external positive loop can accumulate across bars."}
