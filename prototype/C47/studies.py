"""Player cases and review thresholds for the first five digital voices."""
from types import SimpleNamespace

def options(*, Core, A, B):
    """Each value is complete. No inheritance between alternatives."""
    return {"Core": Core, "A": A, "B": B}


def study(ports, knobs, question, patch, algorithm, peer, idle, priority, cases, work, memory):
    if isinstance(idle, str):
        idle = options(Core=idle, A=idle, B=idle)
    if set(idle) != set(priority) or set(priority) != {"Core", "A", "B"}:
        raise ValueError("incomplete state table")
    ac, out, edges, pulses = [s.split() for s in ports.split("|")]
    roles = {f"i{x}": ("Analysis audio", "AC ±3 V peak") for x in ac}
    roles.update({f"o{x}": ("Resynthesized voice", "AC ±3 V peak") for x in out})
    for item in knobs.split(";"):
        name, action, span = item.strip().split(":")
        roles[name] = (action, span)
    return SimpleNamespace(audio_in=ac, audio_out=out, events=edges, gates=pulses, roles=roles,
        question=question, patch=patch, algorithm=algorithm, peer=peer, idle=idle, priority=priority,
        cases=dict(zip(("Core","A","B"),cases,strict=True)),work=work,memory=memory)


STUDIES = {
231: study("IN|OUT|PICK HOLD|",
"iPICK:Commit stable ranks on rise:0…5 V;kBASE:Transpose tracks:0.5…2×;sKEEP:Open more ranks:1…6;kFALL:Extend lost track decay:20…500 ms;iHOLD:Latch ranks while high:0…5 V;oCOUNT:Report occupied ranks:0…5 V DC for 0…6;kGLIDE:Smooth frequency:0…200 ms;tODD:Restrict rank set:ALL/ODD",
"Can a faint drone survive a louder passing hit?",
"Send a 440 Hz drone with a brief 1.3 kHz burst to IN. Monitor OUT. Start at BASE unity, one rank and 100 ms FALL.",
"Match at most 16 local maxima to the nearest previous bin within one bin, once each, lower bin first on ties. Score by consecutive frames then magnitude. PICK arms a new set of up to KEEP peaks after three consecutive sightings. Retain each phase accumulator when its frequency moves. Fade missing tracks exponentially with FALL. Odd ranks mean 1, 3, 5 before trimming. GLIDE uses one-pole frequency interpolation.",
"P036 separates driven harmonics. P234 collapses several tracks into a single inferred root. This one follows independent partial lifetimes.",
"silent until PICK accepts a mature rank", options(
    Core="Commit the latest mature ranks before PICK.",
    A="HOLD blocks PICK. Release needs a new PICK.",
    B="Latch ODD before PICK. GLIDE changes frequency without resetting phase."),
[("Pick after the third frame, raise KEEP through the burst.", "Prefer for isolating sustained lines because duration outranks amplitude.", "A one-hop transient steals the only rank.", "Insert one dominant remote peak in frame four.", "Keep 440 Hz within 3 Hz and never restart its phase."),
("Patch HOLD high as PICK arrives and route COUNT to a filter.", "Choose for orchestration because rank occupancy stays readable under hold.", "The capture edge leaks through HOLD.", "Present six new persistent ranks during HOLD.", "Count and identities remain latched within one command code."),
("Choose ODD and 100 ms GLIDE. Retune the input slightly.", "Reserve for slow clusters because rank thinning omits strong even ranks.", "Reordering retriggers the oscillator.", "Use four eligible ranks then detune the first by one bin.", "Only ranks 1 and 3 sound and the first step moves less than the full offset.")],
(2048,1024,180000,180,"11,264 FFT butterflies × 12, window and ranking ≤44,832 scalar operations", "6 interpolated sines × 24 plus 36 for gain and slew"),(48,32)),
232: study("IN|OUT|LOCK|",
"iVOCT:Set fundamental:0…5 V DC at 1 V/oct;kROOT:Tune base pitch:55…220 Hz;sVOWEL:Blend learned centres with open vowel:0…100%;kSMOOTH:Set pole time:10…500 ms;iLOCK:Freeze centres while high:0…5 V;oCONF:Live concentration:0…5 V DC;iBLEND:Offset vowel blend:0…5 V DC adds 0…50%;kAIR:Add breath above second peak:0…20%",
"Will a noisy consonant unseat a held vowel?",
"Feed voiced syllables into IN with VOCT grounded and ROOT 110 Hz. Start VOWEL at 25% and SMOOTH at 80 ms.",
"Find strongest smoothed peaks in 300…900 and 1100…3000 Hz. Confidence is the smaller fraction of band power within ±2 bins of its peak. Require 0.55 in both. Reject one poor update, then freeze centres on two failures. Resume after two good frames. Interpolate accepted centre frequencies toward 750 and 1250 Hz by clamped blend. Weight eight harmonics (the four closest to each target, combining duplicates) by the sum of two Gaussian envelopes of width 180 Hz, normalize to 0.8 peak and add band-limited AIR.",
"P044 imposes bands on a second signal. P257 transfers an all-pole envelope. Here two measured coordinates control a new pitched vowel.",
"silence before two valid frames, last centres sustain on loss", options(
    Core="Accept a reliable centre pair before applying VOWEL.",
    A="LOCK inhibits centre changes while CONF stays live.",
    B="Add BLEND to VOWEL and clamp before mixing AIR."),
[("Sweep VOWEL during a noisy gap.", "Prefer for vowel continuity because it separates loss from intentional colour.", "A hiss displaces the held pair.", "Follow two clean frames by two equal-energy noise frames.", "Both estimates retain the last valid targets during noise."),
("Drive LOCK from a rest gate and CONF into a depth input.", "Choose for exposed breathing because the confidence output keeps moving.", "The lock freezes the meter as well.", "Assert LOCK and replace the voice by silence.", "CONF reaches zero while the centre target stays fixed."),
("Raise BLEND from 0 to 5 V at 75% VOWEL and raise AIR.", "Reserve for airy transitions because the end zone saturates.", "High CV extrapolates beyond the preset.", "Sweep into the top quarter with AIR at 20%.", "Blend clamps to one and combined magnitude stays ≤1.")],
(2048,1024,183000,250,"11,264 butterflies × 12 plus ≤47,832 for band sums, LUT envelopes and window", "8 sines × 24 plus 58 for noise colour, mix and normalization"),(48,24)),
233: study("IN|OUT|TRIG HOLD|",
"iTRIG:Launch classified grain:0…5 V;kRATE:Noise refresh divisor:1…8 samples;sGRAIN:Extend burst:5…200 ms;kCOLOR:Open noise pole:200…8000 Hz;iHOLD:Latch classification:0…5 V;oFLAT:Latched flatness:0…5 V DC;tSEED:Restart or continue sequence:FIX/RUN;kTILT:Increase high shelf:0…6 dB",
"Can a breath trigger texture while a pitched tone of equal level stays quiet?",
"Alternate a sine and noise at 0.2 normalized RMS into IN. Pulse TRIG after each. Start divisor 1, GRAIN 50 ms and COLOR 3 kHz.",
"For nonzero frames divide geometric mean power by arithmetic mean over positive bins with a 1e−12 floor. Use zero for silence. Multiply RMS by clamp((flatness−0.1)/0.4,0,1). Gate a seeded xorshift32 noise burst with a Hann envelope, interpolate refresh values over RATE, then low-pass at COLOR. TILT adds a high-pass copy scaled by 10^(dB/20)−1 with compensating normalization.",
"P089 divides high and low energies. P249 emits category events. Here the output is new noise at the measured texture strength.",
"zero outside a triggered grain", options(
    Core="Commit the current estimate before TRIG and retire the old grain over 32 samples.",
    A="Latch HOLD before TRIG and retire any old grain over 32 samples.",
    B="Latch SEED and TILT before TRIG. Retire the old grain over 32 samples."),
[("Lengthen GRAIN over alternating triggers.", "Prefer as a breath instrument because equal energy alone cannot open it.", "A pure tone triggers the same amplitude.", "Match RMS within 1e−6.", "Sine flatness <0.01 and seeded noise >0.35."),
("Patch HOLD during noise and observe FLAT through the following sine.", "Choose for printing one texture onto multiple envelopes because its estimate is latched.", "A held estimate silently decays.", "Trigger twice during a high HOLD.", "FLAT changes by zero codes."),
("Switch FIX to RUN with TILT at 6 dB.", "Reserve for repeated grains because fixed seeds can expose periodicity.", "Both modes restart on every launch.", "Launch equal lengths twice in each mode.", "FIX words repeat exactly and RUN diverges by the second launch.")],
(1024,512,94000,120,"5,120 butterflies × 12 plus ≤32,560 for log LUT, RMS and classifier", "2 overlapping bursts × 52 plus 16 for shared filter"),(24,16)),
234: study("IN|TONE|GATE HOLD|LOCK",
"iGATE:Enable root on high:0…5 V;kRANGE:Raise lower search bound:55…220 Hz, upper 4×;sVOTE:Set support requirement:2…4 peaks;kSLEW:Glide accepted pitch:0…250 ms;oCV:Calibrated root:0…5 V DC at 1 V/oct from 55 Hz;iHOLD:Retain last valid pair:0…5 V;oLOCK:Indicate unique active root:0 or 6.4 V gate;tOCT:Transpose after inference:LOW/UP;kBIAS:Prefer lower candidate in audition:0…100%",
"Does the bass disappear at the right moment when the third harmonic drops out?",
"Send 440, 660 and 880 Hz to IN. Hold GATE high, RANGE 110 Hz, VOTE three and SLEW 20 ms. Compare TONE to CV through a calibrated oscillator.",
"Generate candidates from up to eight refined peaks divided by integers 1…6 in RANGE. Count distinct partial numbers within ±4 Hz. Merge roots within 4 Hz. Require VOTE, at least one odd and one even member and at least three hits for a unique solution. Equal best support or an all-even subset with a viable octave is ambiguous. On loss mute and clear lock. B may audition the lower member of the highest supported octave pair at BIAS above half with VOTE two. OCT doubles only after voting. Limit to 1760 Hz. CV = log2(f/55).",
"P090 separates cycle evidence. P248 reports relative tuning. This voice creates an absent subharmonic from joint support.",
options(
    Core="zero unless gated and valid",
    A="zero unless gated with a live or held valid estimate",
    B="zero unless GATE is high with a valid root or an explicit biased audition"), options(
    Core="GATE low mutes the voice and clears CV before any new vote.",
    A="GATE low mutes even a held root. HOLD captures only a valid estimate.",
    B="GATE low mutes even a biased audition. Apply OCT only after voting."),
[("Drop the 660 Hz component while leaving the gate high.", "Prefer for bass reinforcement because the octave test can withhold a wrong note.", "An even subset forces a confident octave.", "Restore the missing partial after three frames.", "Recover 220 ±2 Hz, declare ambiguity for the pair and send 2 V ±20 mV only when valid."),
("Use HOLD across the dropout and take LOCK to a switch.", "Choose for held bass because an operator can bridge weak evidence.", "A held note defeats gate mute.", "Lower GATE while HOLD stays high.", "TONE and LOCK go inactive within a 32-sample release."),
("At VOTE two raise BIAS above half with OCT UP.", "Limit to deliberate audition because a guessed octave can disagree with the source.", "Bias alters a clear three-part vote.", "Sweep BIAS with all partials before removing 660 Hz.", "Clear root stays 220 Hz before OCT. The ambiguous audition doubles 220 to 440 Hz.")],
(4096,2048,362000,90,"24,576 butterflies × 12 plus 48 × 8 × 32 vote operations and ≤54,800 for peak search and window", "two phase ramps × 30 plus 30 for CV and gates"),(96,56)),
235: study("IN|OUT|CAST CLEAR|FULL",
"iCAST:Latch top intervals:0…5 V;iVOCT:Transpose chord:0…5 V DC at 1 V/oct;kROOT:Select new fundamental:55…220 Hz;sAGE:Lengthen census:1…32 frames;kDET:Spread outer voices:0…20 cents;iCLEAR:Erase census:0…5 V;oFULL:Report complete census:0 or 6.4 V gate;tINVERT:Raise lowest voice:LOW/UP;kSPAN:Extend upper interval:0…12 st",
"Can the player keep a chord shape while changing its register?",
"Play three clean pitches into IN, VOCT zero, ROOT 110 Hz, AGE eight, DET zero. Monitor OUT.",
"Quantize up to eight peaks per hop to round(12 log2(f/55)) mod 12. Sum binary presence over AGE, retain the most frequent three occupied classes, lower class first on ties. CAST subtracts the winning class modulo 12 and retains the intervals. Apply VOCT and DET to the new root and outer voices. Raise the lowest an octave for UP and extend the highest by SPAN before detuning.",
"P006 sorts supplied voltages. P241 minimizes travel through preset destinations. CAST remembers interval populations from analysis.",
"no chord until a nonempty cast", options(
    Core="Update the census before CAST. Empty CAST keeps the previous chord.",
    A="CLEAR outranks CAST and zeros FULL. Empty CAST leaves the old chord alone.",
    B="CAST retains the previous chord on empty evidence. Apply INVERT then SPAN on recall."),
[("Pulse CAST and repeat two octaves higher.", "Prefer for reharmonization because octave displacement leaves the stored shape alone.", "Octave changes reorder a tied census.", "Repeat equal occurrences at 220, 275 and 330 Hz and four times each.", "Class bins and ordered intervals agree exactly."),
("Simultaneously CLEAR and CAST while FULL drives a clock enable.", "Choose for phrase capture because FULL marks the end of the observation span.", "A stale chord sneaks past CLEAR.", "Clear on the final valid frame.", "No latched intervals and FULL low."),
("Choose UP and turn SPAN to 12 semitones.", "Reserve for wide spacing because the upper voice can exceed the band guard.", "A raised interval folds back.", "Repeat at maximum VOCT.", "Suppress every oscillator above 16 kHz before summation.")],
(4096,2048,354000,200,"24,576 butterflies × 12 plus ≤59,088 for window, peak lookup and 32 × 12 census", "six voices including release × 30 plus 20 for final gain"),(96,48)),
}
