"""Patch, gesture, decision and technical limits for each alternative."""
from prototype.C47.studies import options, study

STUDIES = {
256: study("IN IR|OUT|TAKE NEXT|READY",
"iIR:Record impulse shape:AC ±3 V peak;iTAKE:Start one kernel:0…5 V;kLEN:Set kernel length:32…1024 samples;sMORPH:Blend A toward B:0…100%;kTAPER:Cosine fade on tail:0…50%;iNEXT:Choose other destination:0…5 V;oREADY:Both kernels complete:0 or 6.4 V gate;tNORM:Control kernel gain:RAW/NORM;kCUT:Remove weak taps:0…10% of peak",
"Can I play the difference between two recorded impacts without losing the last tap?",
"Pulse TAKE on two short sounds at IR. Excite IN with sparse impulses, LEN 513, TAPER zero and MORPH initially zero.",
"Alternate write slots after each complete take. Make NEXT toggle the next destination instead of automatic alternation. Capture from edge, reject busy requests. Apply half-cosine tail, zero taps below CUT and optionally divide by nonzero L1 norm. Pad each 256-tap partition to 512. For bank b sum X[n−p]H_b[p] for p=0…3. Transform back, add saved second halves per bank, then interpolate the two complete streams samplewise. Build one shadow partition per hop. Fade selected slot to zero before swapping, clear its overlap and fade back. Preserve the other tail.",
"P207 spreads reflections and P258 exchanges transform ages. This stores actual finite kernels as two separately playable objects.",
options(
    Core="missing kernel contributes zero",
    A="missing kernel contributes zero, READY low until both committed",
    B="missing or entirely trimmed kernel contributes zero"),
options(
    Core="Accept TAKE only while idle. Alternate destinations after successful commits.",
    A="NEXT before TAKE while idle. Ignore both during construction. READY drops on accepted replacement.",
    B="Latch CUT and NORM at TAKE. Reject busy requests. Trim before normalizing and alternate after each commit."),
[("Sweep MORPH across two captured impulses.", "Prefer for shape recall because endpoints can be compared tap by tap.", "Final partial block drops the tail.", "Compare an impulse and a longer probe with direct FIR at three mix positions.", "Complete aligned length N+L−1, maximum error below 1e−10 in float64."),
 ("Select NEXT and hit TAKE during the build.", "Choose for replacing one slot because the other bank is preserved.", "Busy edge overwrites a live partition.", "Assert NEXT and TAKE twice before READY.", "Exactly one change of destination, ready only after both valid."),
 ("Select NORM and CUT 10% with a silent kernel.", "Reserve for gain matching because many weak taps may vanish.", "Zero norm divides by zero.", "Compare zero and one dominant tap with weak followers.", "Silent bank finite zero, nonempty bank L1 unity within 1e−12.")],
(256, 256, 102000, 32, "four packed real transforms × 18000 plus 2056 complex MAC × 8 and 13552 taper, overlap and staging", "two ramps, two overlap queues and gain"), (48, 64)),

257: study("IN EXC|OUT ERR|HOLD|",
"iVOCT:Tune excitation:0…5 V DC at 1 V/oct;kORDER:Choose predictor length:2…8;sBREATH:Replace pitch with noise:0…100%;kROOT:Set pulse frequency:55…220 Hz;iHOLD:Retain reflection vector:0…5 V;oERR:Prediction residual:AC ±3 V peak;iEXC:External excitation:AC ±3 V peak;kBLEND:Replace local drive:0…100%",
"Can I keep a syllable’s resonance while moving its excitation from a pulse to breath?",
"Feed sustained vowels into IN, leave VOCT grounded, set ORDER six and ROOT 110 Hz. Start at 20% BREATH.",
"Subtract mean and form r[k] = sum x[n]x[n−k] for lags zero to ORDER. If RMS <0.01 clear target. Else start E=1.001r[0]. For each lag set reflection q=clamp(−(r[k]+sum a[j]r[k−j])/E,−0.92,0.92), update a by adding q times its reverse, append q and multiply E by 1−q². Freeze coefficients for a hop. Mix a 12-partial band-limited pulse and seeded noise then crossfade toward EXC. Excite 1/A(z). Fade between independent old and reset new filters for 64 frames. ERR uses the retained A(z) on current input. Inhibit and clear at any internal magnitude above eight.",
"P044 operates on bands and P232 uses two centres. This fits every coefficient jointly and exposes the unmodelled residual.",
options(
    Core="silence until a valid envelope, fade out on invalid frames",
    A="silence until a valid envelope, fade out on invalid frames unless held",
    B="silence until a valid envelope, fade out on invalid frames even with EXC"),
options(
    Core="An order change cancels the pending fit before committing coefficients.",
    A="HOLD precedes coefficient commit. Changing order cancels a pending update.",
    B="An order change cancels the pending fit. Apply BLEND to EXC before excitation of both fading filters."),
[("Raise BREATH through an abrupt vowel change.", "Prefer for voiced transitions because reflection bounds are explicit.", "Residual energy reaches zero during recursion.", "Change between resonant frames and silence at order eight.", "All reflections within 0.92 and every active pole below unity."),
 ("Latch a vowel then remove IN and inspect ERR.", "Choose for exposing the prediction error because the learner can pause.", "A silent frame wipes a held fit.", "Compare the same held vector through silence.", "Unchanged coefficients with zero steady residual."),
 ("Apply an impulse to EXC at full BLEND.", "Reserve for external articulation because excitation level needs control.", "A burst leaves nonfinite filter state.", "Test unity impulse and overload cutoff.", "First sample equals drive before scaling, overload clears state and mutes.")],
(1024, 512, 40000, 300, "9 lag products × 1024 × 2 plus 21568 Levinson, stability and transition operations", "two order-eight filters × 48 plus 32 residual, 144 packed pulse-table interpolation and 28 noise and safety"), (24, 24)),

258: study("IN|OUT|FREEZ RST|WRAP",
"iFREEZ:Stop writing frames:0…5 V;kSPAN:Choose age range:1…16 hops;sTILE:Separate three ages:0…100%;kRATE:Advance every selected interval:1…16 hops;iRST:Home read head:0…5 V;oWRAP:Age wrap:6.4 V for 2 ms;tBACK:Choose age direction:FWD/BACK;kSEED:Rotate group offsets:0…2 steps",
"Will a single attack return intact when the three spectral ages meet?",
"Send isolated clicks to IN. Set SPAN eight, RATE four and TILE zero. Compare OUT with an equally delayed copy.",
"Use a 512-point periodic square-root Hann, hop 256, same synthesis window. Save 16 complete complex spectra. Split after bins 10 and 54. Group g reads age (cursor + round(TILE × ((g+SEED) mod 3) × floor(SPAN/3))) modulo SPAN. Advance cursor every RATE hops only when TILE is positive, reverse on BACK. With TILE zero force constant age zero. Retain phase and conjugacy. FREEZ stops writes while cursor can cycle. Zero-fill missing history. Sum windowed inverse halves with one hop of overlap.",
"P204 stores echoes and P256 captures impulse responses. This stores separate short-time spectral slices whose phases can meet again.",
"zero before a full frame, frozen empty history stays silent",
options(
    Core="FREEZ takes effect before capture. TILE zero homes the age cursor.",
    A="RST homes cursor and cancels WRAP before any advance. FREEZ takes effect before capture.",
    B="Apply FREEZ before writing, BACK before advancing and SEED before assigning group ages."),
[("Close TILE while an impulse train plays.", "Prefer for returning to the original because squared windows add to one.", "Unaligned overlap changes level at the edges.", "Use padded finite vectors and identical constant ages.", "Float64 aligned max error below 1e−10 including first and final sample."),
 ("Pulse RST one hop before a wrap.", "Choose for bar-aligned restarts because wrap has a separate pulse.", "The cancelled wrap still clocks another device.", "Repeat RST on the advance hop.", "Zero cursor and no WRAP both times."),
 ("Select BACK and rotate SEED at full TILE.", "Reserve for rearrangement because mixed ages lose perfect reconstruction.", "A negative index escapes the ring.", "Use SPAN one then eight.", "All indices in range and three distinct ages at eight.")],
(512, 256, 73000, 44, "two 512-point transforms × 27648 plus 17704 window, mask and copy operations", "ring pointers, overlap sum and gain"), (32, 48)),

259: study("IN|OUT|REC NOTE CLR|",
"iREC:Arm cycle training:0…5 V;iNOTE:Recall nearest shape:0…5 V;kSIZE:Limit dictionary:1…8;sMATCH:Require shape similarity:0…100%;kDET:Set recall deviation:0…100 cents;iCLR:Forget dictionary:0…5 V;oID:Selected index:0…5 V DC for indices 0…7;tSTEP:Choose recall mode:NEAR/STEP;kLAG:Smooth recall:1…100 ms",
"Can I teach a family of single cycles and recall one without overwriting the sounding shape?",
"Patch periodic audio to IN, SIZE four, MATCH 80%, DET zero. Hold REC through several periods then pulse NOTE on the desired model.",
"Accept adjacent rising crossings 48…1024 samples apart with peak above 0.02. Resample one cycle to 128 points by linear interpolation, subtract mean and normalize by L2. Compare dot products against occupied slots, ties to lowest ID. In REC update a matched inactive centroid by renormalized mean or insert at first free then least-recently-used inactive slot. Refuse if the only slot is sounding. On NOTE retain previous voice if no match. STEP cycles occupied IDs instead. Set pitch from accepted period times 2^(DET/1200) in frequency. Reconstruct with at most 12 harmonics below 16 kHz. LAG crossfades old and new snapshots.",
"P028 draws a cycle and P235 memorizes intervals. This retrieves normalized cycle shapes by distance.",
options(
    Core="remain silent on empty NOTE",
    A="remain silent on empty NOTE, ID zero when empty",
    B="remain silent on empty NOTE even when stepping"),
options(
    Core="Resize clears the dictionary. Complete training before handling NOTE.",
    A="CLR clears active voice and inhibits NOTE. Otherwise finish training before recall. Resize clears dictionary.",
    B="Resize clears the dictionary. Complete training before NOTE. STEP advances only to occupied slots and LAG fades snapshots."),
[("Recall a quieter copy of the first shape.", "Prefer for timbre matching because amplitude cancels in the distance.", "A silent cycle becomes the nearest.", "Use equal shapes, equal scores and silence.", "Same unit vector within 1e−10, lowest slot wins and silence rejects."),
 ("Clear during NOTE and inspect ID.", "Choose for tracking clusters because the occupied index is visible.", "An old voice retains its slot after clear.", "Repeat CLR with all slots initially used.", "No output or ID until a new accepted note."),
 ("Select STEP with one slot busy and raise LAG.", "Reserve for ordered browsing because STEP ignores similarity.", "An incoming cycle tears the current voice.", "Fill every slot then train while stepping.", "Never replace the sounding slot, reject at capacity one.")],
(1024, 1024, 60000, 260, "8 × 128 dot products and normalization up to 10000 plus two 128 transforms and 39248 staging and search", "two band-limited wavetable reads and slew, peak guards, crossing queue"), (32, 24)),

260: study("A B|OUT|TAKE HOLD|READY",
"iTAKE:Learn aligned difference:0…5 V;kSPAN:Average learning frames:1…8;sDIFF:Raise mismatch gain:0…100%;kSMOOTH:Ease target levels:0…250 ms;oCV:Stored normalized distance:0…5 V DC;iHOLD:Inhibit recapture:0…5 V;oREADY:Valid completed pair:0 or 6.4 V gate;tSIGN:Select polarity:POS/NEG;kFLOOR:Reject weak bins:0…20%",
"Can I hear only the parts that a second source fails to match?",
"Split one wideband probe into A and B. Calibrate channels, then TAKE with SPAN four, DIFF full and SMOOTH zero. Add a single new partial to B and repeat.",
"Apply calibrated gain, offset and integer delay before framing. Average magnitudes over SPAN Hann spectra. For each bin compute d=abs(A)−abs(B), zero below FLOOR times joint peak or numerical floor 1e−7 of normalized FS. Sum abs(d) divided by sum of both magnitudes plus epsilon for CV × 5. Keep eight strongest mismatches. Synthesize continuous sines at bin centres below 16 kHz weighted by d over joint sum and DIFF. NEG reverses signed weights. Smooth each target, retire displaced voices. Store no playback waveform.",
"P089 compares low and high energy and P258 reassembles stored bins. This freezes only signed discrepancies as new voices.",
"zero until learning completes and on calibrated silence",
options(
    Core="Ignore overlapping TAKE edges. Commit only a complete aligned average.",
    A="HOLD inhibits TAKE and pauses an unfinished average. Ignore overlapping takes. Clear READY on new acquisition.",
    B="Ignore overlapping TAKE edges. Apply FLOOR before computing distance and SIGN only to oscillator weights."),
[("Compare identical channels then add one harmonic.", "Prefer for selective listening because matched content cancels.", "Level or delay errors masquerade as timbre.", "Fit gain, offset and delay on a known synthetic pair and align before measurement.", "Identical residual below 1e−7 FS and CV below 1e−6 V in the oracle. Added component yields a positive distance."),
 ("Raise HOLD as TAKE arrives and observe READY.", "Choose for retaining a comparison because a new pair cannot overwrite it.", "An aborted take shows valid data.", "Test first inhibited take and repeat during a valid hold.", "READY low before first commit, previous ready and CV retained thereafter."),
 ("Set NEG and raise FLOOR against one weak extra bin.", "Reserve for isolating large discrepancies because subtle changes disappear.", "Sign affects the distance meter.", "Compare signed weights above and below cutoff.", "Negation flips weights only, positive floor removes weak bin.")],
(512, 512, 80000, 260, "two transforms × 27648 plus 24704 ranking, alignment and averaging", "eight sine voices × 24 plus 68 for calibration, slew and output mix"), (32, 32)),

}
