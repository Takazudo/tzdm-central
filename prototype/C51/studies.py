"""Patch, gesture, decision and technical limits for each alternative."""
from prototype.C47.studies import options, study

STUDIES = {
251: study("||CLK RST|TRIG EDGE",
"iSEED:Sample initial word on first edge:0…5 V DC;iCLK:Advance generation:0…5 V;kRULE:Select Wolfram number:0…255;sGROW:Enable updates from left:0…100%;kLENGTH:Set row size:3…12;oCV:Population fraction:0…5 V DC;oTRIG:Single birth:6.4 V for 1 ms;iRST:Rearm seed:0…5 V;oEDGE:End cell changed:6.4 V for 1 ms;tWRAP:Join boundaries:ZERO/RING;kBIAS:Add to sampled seed:0…5 steps",
"Will a single centre seed send a front to the boundary?",
"Clock at 3 Hz and set SEED to 4/31 of five volts, RULE 90, LENGTH five and GROW full. Read CV on a meter.",
"First clock samples min(2^N−1,round((2^N−1) × SEED/5)+round(BIAS)). Bits read MSB left. For the first round(GROW × N) cells set next = (RULE >> (4L+2C+R)) & 1 from the old row, copy the rest. Use zero beyond ends unless RING. CV = 5 × ones/N. TRIG for exactly one 0 to 1, EDGE if either end changes. High bit counts are sensitive to ADC noise. Restrict repeatable analog seed demos to five bits or fewer.",
"P018 accumulates analog charge and P243 voices counter changes. Here parallel local rules determine the voltage.",
options(
    Core="zero until seeded, retain population between clocks",
    A="zero until seeded, retain population between clocks with EDGE low outside a change",
    B="zero until seeded, retain population between clocks"),
options(
    Core="A LENGTH change clears both rows before CLK and suppresses TRIG.",
    A="RST or LENGTH change clears both rows before CLK and suppresses both pulses.",
    B="Apply BIAS when sampling the seed. Latch WRAP before the parallel row update. LENGTH change suppresses the clock."),
[("Sweep GROW to full after seeding.", "Prefer for visible local rules because the first three rows can be derived by hand.", "Sequential writes contaminate neighbours.", "Step rule 90 twice with full growth.", "00100 → 01010 → 10001 and CV 1, 2, 2 V."),
 ("Reset when a birth touches the edge.", "Choose for splitting phrases because EDGE can fire without TRIG.", "Reset makes a false edge.", "Reset twice on the second update.", "No EDGE or TRIG until reseeded."),
 ("Join the ends and add one seed step to zero.", "Reserve for circular patterns because the ends no longer die away.", "The first bit reads zero outside the last.", "Evolve 00001 once under rule 90.", "10010 on a ring and 00010 with zero ends.")],
(16, 16, 900, 12, "12 neighbourhoods × 48 plus 324 masks, counters and outputs", "edge queue and pulse expiry"), (4, 4)),

252: study("||CLK LEARN RESET|SEEN",
"iIN:Quantize training level:0…5 V DC;iCLK:Advance one state:0…5 V;iLEARN:Write while high:0…5 V;kBINS:Set state count:2…16;sMEM:Set history length:1…64 steps;kTEMP:Flatten weights:0…100%;oCV:Selected bin centre:0…5 V DC;iRESET:Forget and home:0…5 V;oSEEN:Report nonempty source row:0 or 6.4 V gate;tHOLD:Freeze transition counts:RUN/HOLD;kLEAP:Cap jump:0…15 bins",
"Can a short voltage walk keep recurring after the player stops teaching?",
"Send a stepped 0…5 V sequence into IN and clock CLK at 4 Hz. Hold LEARN high for ten edges, BINS four, MEM eight and TEMP zero.",
"Quantize to min(N−1,floor(N × V/5)). Store consecutive teaching pairs in a 64-entry circular queue. Evict before increment and trim on MEM changes. Use uint8 counts, zero on BINS edits. During recall from j choose among positive counts within LEAP, weight (1−TEMP) × count + TEMP. Draw by cumulative threshold using xorshift32/2^32. No eligible destination means stay. Output 5(j+0.5)/N. HOLD suppresses writes and queue edits. LEAP defaults to 15.",
"P008 chooses between two voltage branches and P239 sequences detected audio gaps. This predicts a voltage from an expiring pair ledger.",
"start in bin zero, no spontaneous steps without CLK",
options(
    Core="Release LEARN before CLK to break pair history while retaining counts.",
    A="RESET suppresses CLK and clears SEEN. Release LEARN breaks pair history while retaining counts.",
    B="HOLD blocks coincident training. Enforce LEAP before sampling eligible destinations."),
[("Teach alternating low and high bins then lower MEM.", "Prefer for finite recall because old edges truly disappear.", "A saturated count wraps to zero.", "Repeat one pair 300 times with length 64.", "Maximum count and total equal 64, unseen row stays put."),
 ("Reset on a transition and read SEEN.", "Choose for exposing training coverage because SEEN falls on erased rows.", "Counter survives a reset.", "Apply two resets after learning.", "All counts and SEEN zero."),
 ("Set HOLD during LEARN and reduce LEAP to zero.", "Reserve for fixed tonal centres because the allowed set shrinks.", "Sampling silently jumps outside the cap.", "Teach only transitions from zero to three.", "State zero remains zero, counts unchanged.")],
(16, 16, 2600, 12, "64 evictions × 20 plus 16 weights × 60 and 360 latch operations", "gate qualification and duty queue"), (4, 4)),

253: study("||REC CLK RST|HIT",
"iCV:Sample stroke level:0…5 V DC;iREC:Record a template:0…5 V;iCLK:Sample or end stroke:0…5 V;kSCALE:Set dead band:0.05…1 V;sMATCH:Require similarity:0…100%;kGAP:Finish after quiet:2…8 ticks;oCODE:Last direction:0, 2.5 or 5 V DC;oHIT:Accepted phrase:6.4 V for 1 ms;iRST:Forget template:0…5 V;oDIST:Edit cost fraction:0…5 V DC;tMIRROR:Reflect comparison:ASIS/FLIP;kSIZE:Limit stroke length:2…12 symbols",
"Can I repeat a learned bend more slowly and still trigger an answer?",
"Capture 1, 2, 2, 1 V at CLK with REC high. Release REC and repeat with an extra plateau. Set SCALE 0.2 V, MATCH two thirds and GAP three.",
"Differences above SCALE encode +1, below negative SCALE −1, others zero. Remove terminal GAP flats. Finish on REC fall, full SIZE or GAP. Use the last complete template against the completed query. Dynamic programming D(i,j) = min(delete+1, insert+1, diagonal + inequality), initial row and column are indices. DIST = 5D/max(lengths). Require two nonempty rows and similarity 1−DIST/5 ≥ MATCH. FLIP negates query directions. CODE = 2.5 × (direction+1). Default SIZE 12.",
"P024 tests an exact ordered gate key and P255 interpolates marks. This recognizes relative strokes regardless of their absolute voltage.",
"no match before recording, centre CODE without a direction",
options(
    Core="Commit on REC falling before sampling a query on CLK.",
    A="RST invalidates both rows first. On REC falling commit before the first query sample.",
    B="Latch SIZE at the start of each stroke. Apply MIRROR to the completed query before comparison."),
[("Repeat with one extra flat then one omitted flat.", "Prefer for forgiving motifs because a plateau costs one edit.", "Duration changes invert the verdict.", "Compare +0− to +00− and +−.", "Distances one each and both pass at two thirds."),
 ("Reset at the final clock and check DIST.", "Choose for grading rehearsal because normalized cost is visible.", "An empty template matches everything.", "Reset then complete a query.", "No HIT and DIST at five volts after the query."),
 ("Select FLIP and limit SIZE to three.", "Reserve for answering gestures because inversion is explicit.", "Mirroring also negates flat symbols.", "Compare −0+ with +0−.", "Zero reflected edits and two unreflected.")],
(16, 16, 4100, 16, "12 × 12 edit cells × 24 plus 644 for copies and thresholds", "record and quiet counters"), (4, 4)),

254: study("||TAP RST|A B LOCK",
"iTAP:Advance node zero by a quarter:0…5 V;iRST:Align all phases:0…5 V;kRATE:Set natural frequency:0.2…8 Hz;sLINK:Couple neighbours:0…12 per second;kDRAG:Set coupling smoothing:0…200 ms;kSPREAD:Detune nodes:0…0.1 Hz;oA:Node zero wrap:6.4 V for 2 ms;oB:Node two wrap:6.4 V for 2 ms;oCV:Coherence:0…5 V DC;iPULL:Increase coupling:0…5 V DC adds 0…6 per second;oLOCK:Report sustained coherence:0 or 6.4 V gate;tODD:Choose B source:EVEN/ODD;kSPLIT:Separate odd nodes:0…0.5 Hz",
"How quickly will two clocks agree after one takes a quarter-cycle knock?",
"Patch A and B to separate clocks and CV to a meter. Start RATE 2 Hz, SPREAD zero, DRAG zero and LINK six. Pulse TAP once.",
"At every service tick compute z = mean(exp(iθ)) for four nodes from the previous state. Euler increment = dt × (2πf_j + K Im(z exp(−iθ_j))). Set f_j = RATE + SPREAD × (2j−3)/3 plus SPLIT on odd indices. Use a DRAG pole for K targeting min(12,LINK+PULL). Only forward wraps pulse with 20 ms refractory time. ODD reads node three instead of two. CV = 5 abs(z), LOCK after 100 ms continuously above 0.98. TAP rotates without a pulse.",
"P012 forecasts from external pulses and P244 steers a single audio phase. Here four free phases negotiate clock timing.",
options(
    Core="start coherent and running from phase zero",
    A="start coherent, LOCK low until the dwell time expires",
    B="start coherent and running from phase zero"),
options(
    Core="RST clears wrap latches and suppresses TAP. Otherwise TAP precedes integration.",
    A="RST clears wrap latches, TAP and lock time. TAP otherwise precedes integration.",
    B="RST suppresses TAP and wrap pulses. A change of ODD chooses the next natural wrap without generating an edge."),
[("Kick once and raise LINK.", "Prefer for observable convergence because coherence has a defined target.", "Phase updates use newly written neighbours.", "Compare zero and six per second coupling after two seconds.", "Linked coherence >0.999 and uncoupled unchanged within 1e−9."),
 ("Apply 5 V PULL from LINK zero after TAP.", "Choose for remote relocking because LOCK includes dwell.", "A momentary coincidence qualifies.", "Interrupt the high interval at 99 ms.", "Require a full fresh 100 ms."),
 ("Choose ODD at zero LINK with SPLIT half a hertz.", "Reserve for drifting pairs because odd nodes run faster.", "Changing the tap generates a wrap.", "Count over four seconds from reset.", "B gains two wraps and switching alone gives no edge.")],
(16, 16, 1300, 12, "four forward and conjugate products × 220 plus 420 for poles and wrap arbitration", "event timestamp and GPIO holds"), (8, 4)),

255: study("||MARK CLK RST|END",
"iIN:Read landmark voltage:0…5 V DC;iMARK:Commit current value:0…5 V;iCLK:Advance unit interval:0…5 V;kLEN:Set loop length:2…16 ticks;sWARP:Redistribute time:1…3 exponent;kCURVE:Blend toward cubic:0…100%;oCV:Interpolated trajectory:0…5 V DC;oEND:End of pass:6.4 V for 1 ms;iRST:Home read phase:0…5 V;oSLOPE:Signed rate:0…5 V DC for ±5 V per tick;kBIAS:Move interior points:0…100%;tREV:Invert read direction:FWD/REV",
"Can a drawn envelope keep its flat top as I pull its timing forward?",
"Set LEN four, CURVE full and WARP one. Clock at 2 Hz and mark 0, 3, 3 and 1 V on successive ticks.",
"Within a loop use one mark per clock index, newest wins. Hold beyond first and last. Use adjacent secants, endpoint slope zero, interior harmonic mean if signs agree, else zero. For local t use cubic Hermite with slopes times segment width and blend with linear by CURVE. Read at u^WARP for normalized phase u inferred from last clock interval. BIAS blends toward 1−(1−u)^WARP. REV reflects u first. Clip SLOPE about 2.5 V. Freeze at next tick without an edge.",
"P005 addresses fixed levels and P253 classifies directions. Here order-preserving interpolation turns live landmarks into a continuous CV.",
options(
    Core="zero before first mark, constant for a single mark",
    A="zero CV before first mark, constant CV for one mark and SLOPE centred in either case",
    B="zero before first mark, constant for a single mark"),
options(
    Core="CLK advances before MARK. A length change clears landmarks first.",
    A="RST homes without erasing marks. Else CLK advances before MARK. Length changes clear.",
    B="Clear landmarks on length changes. Advance CLK before MARK and apply REV before calculating the BIAS blend."),
[("Move WARP to three over the plateau.", "Prefer for drawn envelopes because the interpolant cannot overshoot flat neighbours.", "A duplicate time creates division by zero.", "Replace one landmark twice and sample every span.", "Finite enclosed values and 3 V plateau within 1e−9."),
 ("Reset during the flat top and check SLOPE.", "Choose for coordinated motion because a stationary point gives midscale.", "A reset creates a false END.", "Home twice during a plateau.", "Zero END pulses and centred slope for a constant span."),
 ("Choose REV and maximum BIAS.", "Reserve for alternate phrasings because timing reverses before curvature.", "Time folds at an endpoint.", "Compare warped coordinates at 257 samples.", "Nonincreasing from one to zero.")],
(16, 16, 2400, 18, "16 slope updates × 92 plus 928 search, warp and evaluation operations", "clock estimator and gate timers"), (8, 4)),

}
