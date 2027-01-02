"""The audible path is separate from every detector."""
COUNT=128
STUDIES={
221:(
"Can a second key edge cut a short hole without making the first edge disappear?",
"Feed a held tone to IN, two uneven bursts to KEY. THR .15, FADE 4 ms. Raise GAP while listening to OUT.",
"Rectify KEY, accept crossings through a hysteresis band and a 20 ms refractory interval. Alternate the edge counter. On even crossings attenuate wet, hold closed for GAP and reopen. New accepted closes extend the timer from the current gain.",
"P086 qualifies a window. P204 masks a recording. This counts attacks and mutes only the live output.",
"Reject any mute on edge one or a discontinuity when an even retrigger lands during recovery.",
("Send RST before a pair and patch OPEN to a meter.","RST returns to the first edge, reopens over FADE and vetoes a simultaneous event. OPEN exports current gate gain.","Reject closure on the first fresh crossing or a still-high OPEN at minimum gain."),
("Select ODD and bring MIN up.","ODD exchanges the closing parity. MIN sets the gain floor without changing the counter.","Reject missing first closure or silence when MIN is above zero.")),
222:(
"Can I make a notch listen for only the ringing part of an external snare?",
"Feed a broad signal into IN and isolated narrow bursts to SC. CENTER 1 kHz, REL 100 ms. Raise PINCH at OUT.",
"Band-pass SC around CENTER. If the band peak exceeds .1, subtract the matching filtered band of IN. PINCH both deepens and shifts the cancellation as the key rings. Release returns to unity. No SC waveform enters the sum.",
"P044 transfers many bands. P210 opens a wall. This detector cuts one moving band.",
"Reject a dip from an equal-level key two octaves away or a changed bypass when SC is silent.",
("Sweep FREQ ±5 V and watch DIP.","Offset the detection and removal centres by ±1 octave together. DIP follows the amount removed before MIX.","Reject divergent centres or DIP driven by an IN burst with silent SC."),
("Select WIDE and trim DEP.","WIDE broadens only the removal filter. DEP caps its subtraction.","Reject extra triggering by off-band keys or more attenuation than DEP permits.")),
223:(
"Can I bring up the body between strikes without lifting the empty space?",
"Patch a decaying note to IN. Pulse TRIG with each onset. FLOOR .03 and HOLD 80 ms. Raise LIFT on OUT.",
"Measure IN peak, close upward gain on every TRIG and maintain unity through HOLD. Below .25 and above FLOOR increase gain toward a capped target. Ramp to unity again as the note dies. Never add an independent signal.",
"P088 compresses peaks. P221 mutes alternate keys. This increases only eligible sustain.",
"Reject any residual under digital silence, a lifted leading edge or a gain above four.",
("Sweep GAIN ±5 V and drive a second envelope from QUIET.","Offset gain cap by ±1 before clamping. QUIET high identifies eligible sustain after hold.","Reject a high QUIET on a trigger or a change to attack gain under GAIN."),
("Select SAFE and lower CAP.","SAFE clamps the boost against .8 peak. CAP further reduces the permitted ratio.","Reject gain past CAP or a boosted peak above .8 on an eligible sample.")),
224:(
"Can one hand bring two independent tremolo patterns into alignment only when both players answer?",
"Feed uneven attacks to IN and AUX. Set RATE 2 Hz and CURVE one. Increase LOCK while monitoring L and R.",
"Independent peak followers pull a pair of initially opposite phase accumulators toward coincidence in proportion to their minimum. When either falls quiet return toward opposition. Apply each positive tremolo gain only to its own audio.",
"P082 sets width. P220 shares overload. This coupling changes phase, never the audio routing.",
"Reject lock after an isolated hit, an unchanged phase gap under sustained competition or an audible unplugged side.",
("Set CLK to 120 BPM. Read PHASE while the sources overlap.","One cycle per quarter replaces free RATE with a bounded frequency offset. PHASE gives the relative gap before either gain.","Reject an instantaneous phase reset on a short doublet or incorrect PHASE at coincidence."),
("Choose SWAP and increase LAG.","SWAP exchanges only the two modulation gains. LAG slows the relative phase response.","Reject swapped programmes or unchanged time to lock at maximum LAG.")),
225:(
"Can an EQ lift start before the strike it belongs to?",
"Feed two unequal attacks to IN. LOOK 40 ms, THR .2. Increase FLASH and monitor OUT.",
"Always delay both paths by LOOK. Detect IN before delay. Raise a high shelf before the matched strike and release it afterwards. SYNC clears pending windows and rearms after low. It never clears the aligned programme.",
"P087 separates attacks. P209 plays a reverse prefix. Here the original preceding audio brightens in place.",
"Reject an early dry peak, a missing lead on a qualifying second event or an advanced output when no threshold is crossed.",
("Patch DUR at +5 V and use FIRE to cue a light.","Offset the preview lead by ±10 ms within LOOK. FIRE marks each window onset.","Reject FIRE at the delayed peak or a lead outside the buffer."),
("Choose ONCE and increase REL. Reset with SYNC.","ONCE ignores further attacks until SYNC. REL extends shelf recovery without moving the dry strike.","Reject a second flash before reset or a displaced peak after changing REL."))}
PARAMS={
221:"KEY=Crossing input|THR=Trigger amplitude;0.05…0.8 peak|GAP=Closed duration;5…200 ms|FADE=Gain ramp;1…30 ms|RST=Restore count|OPEN=Gate gain;0…5 V|ALT=Closing parity;EVEN/ODD|MIN=Minimum gain;0…0.8",
222:"SC=Band key|CENTER=Key band;400…3200 Hz|PINCH=Removal fraction;0…1|REL=Recover;20…300 ms|FREQ=Tune both filters;±5 V|DIP=Subtraction;0…5 V|DEP=Depth ceiling;0…1|WIDE=Removal width;NAR/WIDE",
223:"TRIG=Inhibit boost|FLOOR=Close threshold;0.01…0.10 peak|LIFT=Boost cap;1…4×|HOLD=Unity duration;10…200 ms|GAIN=Offset cap;±5 V|QUIET=Sustain valid;0…5 V|SAFE=Clip reserve;FREE/SAFE|CAP=Maximum ratio;1…4×",
224:"AUX=Right programme|RATE=Free rate;0.5…4 Hz|LOCK=Coupling;0…1|CURVE=Envelope exponent;1…3|CLK=Synchronize|PHASE=Gap over half lap;0…5 V|SWAP=Exchange gains;OWN/SWAP|LAG=Pull time;30…300 ms",
225:"SYNC=Rearm and clear windows|LOOK=Delay both legs;20…80 ms|FLASH=Boost shelf;0…6 dB|THR=Strike threshold;0.05…0.8 peak|DUR=Lead offset;±5 V|FIRE=Window cue;0…5 V, 10 ms|ONCE=Repeat policy;ALL/ONCE|REL=Close window;5…100 ms"}
RESOURCES={221:(512,840),222:(1100,1490),223:(512,960),224:(512,1240),225:(5000,1380)}
RISKS={221:"Chatter can reverse the intended parity.",222:"Broad detection can notch unrelated material.",223:"A stale envelope can raise noise or retriggers.",224:"Competing phases can click or swap signals.",225:"A live lookahead change may move onset alignment."}
