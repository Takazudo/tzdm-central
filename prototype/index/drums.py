"""Public study notes distilled from C27/history.md and C28/traces.md."""
from prototype.site.compiler import BASE

REHEARSAL = f"""## From a dry hit to a delayed swell

These are original tzdm studies on physical hold. The 808 and 909 names identify reference circuits. Roland did not make these proposals. Each study opens with its sources and separates the proposed controls from the historical ones.

1. Draw four beats at **150 BPM**, 400 ms apart. Mark the dry hit at zero. Compare [P131 Kick Bloom]({BASE}p131/) ringing under TAIL with [P132 Kick Drop]({BASE}p132/) bending down under FALL. Hold the final pitch steady. [Heel & Toe]({BASE}p076/) adds a release answer. Neither kick does.
2. Take either OUT to KICK on [P139 Rumble Grid]({BASE}p139/) and [P140 Rumble Press]({BASE}p140/) in separate passes. Sketch one CLK pulse per beat, DIV at 1/8, MIX at 35% and ORDER at delay first. Mark the delay at 200 ms, then draw the room swelling **after** that mark. Swap ORDER between phrases. The old field clears on a switch.
3. Trace the whole wet return dipping under KEY at KICK. Repeat with KEY at EXT twice. Select SC and draw an offbeat mono hit through the follower. Select CV and draw a 0–5 V rise independent of REL. At full key and half DUCK mark −12 dB on both early and late sound. Keep the dry stroke unchanged before COMP.

Compare [P091]({BASE}p091/) steering repeats, [P092]({BASE}p092/) cutting spring wash and [P095]({BASE}p095/) reducing only early taps. For a different accent, compare [P133]({BASE}p133/) and [P134]({BASE}p134/) starting the wires at the hit with [P077]({BASE}p077/) responding to shell crests. Try [the bell]({BASE}p135/), [running hats]({BASE}p136/), [windowed hats]({BASE}p137/) and [ride]({BASE}p138/) on the offbeat."""

S808 = "[TR-808 Service Notes, 15 June 1981](https://el34world.com/charts/Schematics/files/Roland/Roland_tr_808_service_manual.pdf)"
S909 = "[TR-909 Service Notes, 15 June 1984](https://www.polynominal.com/site/studio/gear/drum/roland-tr909/roland-tr909-service-manual.pdf)"
LIST808 = "[TR-808 controls](https://support.roland.com/hc/en-us/articles/201963539-TR-808-Technical-Specifications)"
LIST909 = "[TR-909 controls](https://support.roland.com/hc/en-us/articles/201921899-TR-909-Technical-Specifications)"
MANUAL = "[TR-909 Owner’s Manual](https://cdn.roland.com/assets/media/pdf/TR-909_OM.pdf), Sound Check p. 7 (5) and Sound Section p. 8 (6)"
MOD = "[Robin Whittle, 10 October 2018](https://www.firstpr.com.au/rwi/tr-909/TR-909-Sound-Mods.pdf), pp. 3 and 12 (2 and 11)"
METAL = f"{S909}, p. 4 (3) Hi-Hat and Crash/Ride blocks, pp. 5–6 (4–5) Digital Voice Generators, address table and reset, p. 11 (10) VG 73133090 lower row"
RUMBLE = """[Underdog, Techno Rumble Mastery](https://www.youtube.com/watch?v=oUbACkekJZ8), 24 May 2021. Indexed chapter metadata only, checked 29 December 2026. Parallel foundation at 1:14, shaping and dynamics at 4:42 and texture at 8:16 are rehearsal prompts. Direct retrieval was blocked. No playback or circuit claim."""

# Keep a reader-facing locator, the historical function and our departures together.
NOTES = {
    "P131": (f"{S808}, pp. 5–7 (4–6) Fig. 11 and BD, p. 9 (8) F–K/28–37. {LIST808}, BD.",
             "Q39/Q40 excite the IC12 bridge. VR6 changes damping. Q41–43 briefly bypass R165 and C39/R161 excite the bridge again at release. The panel offers Level, Tone and Decay.",
             "TAIL controls feedback, BASE sets the resting pole and PUNCH changes the opening 4 ms. TONE colours a parallel strike. Gain is fixed and there is no internal release strike."),
    "P132": (f"{S909}, p. 4 (3) K–M, pp. 5–6 (4–5) Accent & Trig and Analog Voice Generators, p. 11 (10) VG 73133090 BD K–N/6–13. {LIST909}, Bass Drum. {MANUAL}.",
             f"ENV3 and Tune act through IC12 on IC13. D11/D10 shape the triangle. Q12 gates the body separately from Q6 attack. The manual describes pitch broadly. {MOD}, a secondary modification study, distinguishes stock sweep time from added pitch, depth and drive.",
             "FALL follows the sweep-time idea. BASE and BEND separate landing and excursion. DEC shapes body level, ATT adds pulse and filtered noise. No factory tuning law is assumed."),
    "P133": (f"{S808}, pp. 5–7 (4–6) Fig. 11 and SD, p. 9 (8) B–H/2–13. {LIST808}, SD.",
             "Q45/Q46 excite the two IC14 modes. VR8 blends the shells and VR9 controls the Q47 wire path. Level, Tone and Snappy were exposed.",
             "TONE blends the pair and SNAP raises the wires. TUNE and WIRE expose pole frequency and wire time. Both start at TRIG. Local noise replaces the shared feed."),
    "P134": (f"{S909}, p. 4 (3) K–M, pp. 5–6 (4–5) Snare Drum, Snappy and Noise, p. 11 (10) VG 73133090 O–R/1–13 and K/15. {LIST909}, Snare Drum. {MANUAL}.",
             "IC37/C69 and IC38/C71 restart together. Q50/Q51 bring shaped shells to IC40b alongside complementary IC39 noise paths. The factory controls include Tune, Tone and Snappy.",
             "TUNE sets pitch, TONE weights two wire bands and SNAP sets their level. BEND and DEC expose shell motion separately. The shift source is local."),
    "P135": (f"{S808}, pp. 6–7 (5–6) CB, CY and O–Q, p. 13 (12) VG 3116-140 COWBELL TP6/TP7. {LIST808}, Cow Bell.",
             "Two HD14584 sections feed separate Q15 and Q14 gates before IC2. They also feed the six-source bank. The panel offers Level alone.",
             "Two independent local phases replace shared oscillators. BASE transposes the pair, RATIO moves the interval, EDGE filters their sum and DEC sets the later drop. No universal factory interval is inferred."),
    "P136": (f"{S808}, p. 5 (4) figs. 10–12, p. 6 (5) CB/CY/OH/CH, p. 7 (6) Voicing Board, p. 13 (12) VG 3116-140 lower left and upper right. {LIST808}, OH and CH.",
             "Six HD14584 sections feed IC3. Its high band goes to Q27/Q26 and Q30/Q31. CH drives Q23 to end OH while the source runs. VR3 controls OH decay. CH has level only.",
             "METAL and SPREAD tune six local phases. CUT precedes both gates. CHD adds closed decay beside OHD. No cymbal or bell bus is required."),
    "P137": (f"{METAL}. {MANUAL}. {LIST909}, Hi-Hat.",
             "IC70/71 count through the IC69 windows. IC68 and RA9 feed Q85. VR21 and VR23 shape separate decays. The manual says decay while the list says Tune. The board does not establish a factory hat pitch knob.",
             "Separate events use closed priority. RATE and START move through two disjoint slices of an original buffer. TONE filters both. The buffer is empty pending original material."),
    "P138": (f"{METAL}. {MANUAL}. {LIST909}, Ride Cymbal.",
             "Ride uses IC54, IC53, RA12 and Q69, with address-derived gain via RA13 and Q68. The IC62 example on p. 5 describes crash. Playback rate has a tuning precedent.",
             "BELL blends aligned bell and bow reads. DEC sets the low decay while DAMP shortens only the highs. Both original buffers remain empty."),
}

KEY = """**Key path** · KEY chooses KICK or EXT. EXT chooses mono SC or unipolar CV. Either audio key goes through a high-pass, full-wave rectifier and attack/REL envelope follower. CV goes directly through protection, 0–5 V clamping and smoothing, bypassing rectification and REL. SC never enters the mix.

**Wet path** · ORDER chooses clocked delay (DIV, FB) → soft drive → ROOM or ROOM → soft drive → clocked delay. The combined return passes a 25 Hz high-pass and LOW. Rotary DUCK acts on that entire wet path alone. At full key, zero, half and full depth give 0, −12 and −24 dB. MIX blends dry and reduced wet before final compression."""

for study, architecture in (("P139", "Grid converts KICK once and keeps dry, wet and compression on one digital timeline."),
                            ("P140", "Press keeps dry analog. Only the field crosses the codec. Separate analog cells control wet loss and master compression. Check the phase offset when both paths meet.")):
    NOTES[study] = (RUMBLE, "Use either [Kick Bloom](/docs/prototype/p131/) or [Kick Drop](/docs/prototype/p132/) as an external source. These studies accept mono kicks and generate none.",
                    architecture + "\n\n" + KEY)


def introduction(study):
    refs, history, proposal = NOTES[study]
    label = "External input" if study in ("P139", "P140") else "Roland reference"
    return f"""## Source and proposed controls

**{label}** · {history}

**tzdm study** · {proposal}

{refs}

[Rehearse at 150 BPM]({BASE}#from-a-dry-hit-to-a-delayed-swell)"""


# One audible route per version. The electrical graph below it retains all terminals.
STAGES = {
    "P131": ("TRIG + ACC → bridge ↺ TAIL → sum with TONE strike → OUT", "PITCH × SPAN → latched BASE", "DAMP → bridge brake · tank follower → ENV"),
    "P132": ("TRIG + ACC → reset triangle → shaper → DEC → sum with ATT → OUT", "DRIVE → shaper · body before sum → BODY", "BENDCV → sweep depth · attack → CLICK"),
    "P133": ("TRIG + ACC → two bridges → TONE → sum with SNAP × WIRE noise → OUT", "RATIO → upper mode · shell blend → SKIN", "NOISE replaces local noise → HP → wire gate"),
    "P134": ("TRIG + ACC → reset shells → DEC → sum with two TONE bands × SNAP → OUT", "SPLIT → filter spacing · weighted bands → WIRE", "ACC2 replaces wire accent · GRAIN → shift clock"),
    "P135": ("BASE and RATIO → two squares → TRIG + ACC gates → sum → EDGE → OUT", "RATIOCV → upper phase · running squares → PAIR", "ATT → first drop · CHOKE → both gates and filter"),
    "P136": ("Six phases → CUT → CH or OH contour × ACC → OUT", "METALCV → common pitch · running mix → RAW", "CH or CHOKE → SOFT → fade"),
    "P137": ("CH or OH → START → RATE reader → TONE → accented gate → OUT", "RATECV → increment · tapered gain → ENV", "END → slice limit · CHOKE → veto"),
    "P138": ("TRIG + ACC → bell and bow → BELL → low and damped high → DEC → OUT", "Late mask → TAIL · CHOKE → both gains", "REV latched at strike + RATECV → bounded address"),
}


def stages(key):
    study, variant = key.split("-")
    if study in STAGES:
        path, a, b = STAGES[study]
        return "**Voice** · " + path + ("" if variant == "Core" else "\n\n**Branch** · " + (a if variant == "A" else b))
    grid = study == "P139"
    send = "(KICK + SEND × TEXT) → limiter" if key == "P139-B" else "KICK"
    insert = " → SEND → normal or RET → TRIM → guard" if key == "P140-B" else ""
    tap = {"P139-A": "DRIVE sets the middle stage. Ducked return → WET before MIX and COMP.",
           "P140-A": "RELCV → audio release only. Smoothed key → ENV before depth."}.get(key)
    dry = "Converted dry" if grid else "Analog dry"
    result = [f"**Field** · {send} → ORDER pair around soft drive → high-pass → LOW" +
              ("" if grid else " → DAC") + insert + " → DUCK",
              f"**Output** · {dry} KICK + ducked field → MIX → COMP → " + ("DAC → " if grid else "") + "OUT"]
    if tap:
        result.append("**Branch** · " + tap)
    return "\n\n".join(result)
