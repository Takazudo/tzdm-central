"""The numbers of each version. Note facts come from notes.py, so text and model cannot drift apart."""

from collections import Counter
from functools import lru_cache

from . import notes as N

CENT = 1e6 / 1200                 # µV
STEP = 10e6 / 65536               # µV at the tip for one converter step
CALIBRATION = 1000.0              # µV, assumed residual of a two-point calibration at both ends
AMP = 2.5 * 5                     # µV/K, OPA4197 offset drift, once times four and once as cable driver


def drift(volts, kelvin, common=True):
    """Linear worst-case sum in µV after a warm calibration. Without `common` the reference is left out."""
    parts = {
        "converter INL and rounding": 1.5 * STEP,
        "array tracking, 7.5 ppm/K": 7.5 * volts * kelvin,
        "converter offset and gain, typical": (4 + 10) * kelvin,
        "amplifier offsets": AMP * kelvin,
    }
    if common:
        parts["reference, 5 ppm/K"] = 5 * volts * kelvin
    return sum(parts.values())


@lru_cache(None)
def highest(key):
    """Highest and lowest note over every key, input note and dial position, in semitones."""
    study, version = key.split("-")
    found = set()
    for k in N.KEYS:
        roots = {N.root_note(x / 2, k) for x in range(121)}
        for r in roots:
            if study == "P151":
                for step in range(7 if version == "A" else 5):
                    found.update(N.open_triad(r, k, step, 4 if version == "A" else 3))
            elif study == "P152":
                found.update(N.melody(x, r, k, s) for x in (0, 1, 59, 60) for s in (0, .5, 1))
                found.update([r] + ([k.note(k.degree(r) + 2)] if version == "B" else []))
            elif study == "P153":
                centres = range(12, 61, 6) if version == "B" else [N.CENTRE]
                found.update(n for c in N.voicings(r, k) for m in centres if abs(sum(c) / 3 - m) <= N.REGISTER for n in c)
            elif study == "P154":
                for shift in range(-35, 36, 7) if version == "B" else [0]:
                    for a in range(10):
                        base, (v, *_), _ = N.parallel(r, k, [a] * 3, shift)
                        found.update((base, v))
            else:
                sides = (1, -1) if version == "A" else (0,)
                found.update(N.mate(x, r, k, level, side=s)[0] for x in (0, 30, 60) for level in range(5) for s in sides)
                found.update(roots)
    return min(found), max(found)


def pitch(b):
    low, high = highest(b.key)
    volts = high / 12
    assert low >= 0 and high <= 96, (b.key, low, high)
    b.number("Highest note", f"{high} / 12", volts, "V", "Largest output over all 24 keys, inputs and positions of the note model")
    total = drift(volts, 10) + CALIBRATION
    b.number("Pitch error at the highest note, ±10 K", f"({drift(volts, 10):.0f} + 1000) / 833.3", total / CENT, "cent",
             "Linear sum: converter, array, amplifiers, 5 ppm/K reference, and 1 mV left by a warm calibration. Array ageing excluded")
    pair = 2 * drift(volts, 10, common=False)
    b.number("Two outputs against each other, ±10 K", f"2 × {pair / 2:.0f} / 833.3", pair / CENT, "cent",
             "The reference moves both and drops out. Both outputs calibrated to the same meter reading")
    b.number("Converter step at the tip", "4 × 2.5 / 65536", STEP, "µV", "0…10 V range, 16 bits")
    b.number("Input reading error against half a semitone", "(2 × 1.8 + 5) / 41.67", (2 * 1.8 + 5) / 41.67, "of the way",
             "9.0 bit ENOB as 1.8 mV RMS at the pin, plus 5 mV allowed for ADC linearity, which its maker does not specify yet")
    b.number("Tip settling to 0.2 mV", "0.1 ms × ln(1 V / 0.2 mV)", .85172, "ms",
             "100 kΩ and 1 nF at the cable driver, 1 V step. The 2 ms wait before a pulse covers 10 V steps as well")


def movement(reach, chords=400):
    """Average total movement and share of chords with the root lowest, over a fixed walk through C major."""
    k = N.KEYS[0]
    now, seed, moved, rooted, worst, last = N.close_root(0, k), 7, 0, 0, 0, 0
    for _ in range(chords):
        seed = (seed * 1103515245 + 12345) % 2**31
        root = k.note((last + 1 + (seed >> 16) % 6) % 7)
        last = k.degree(root)
        new = N.short_steps(root, k, now, reach)
        jumps = [abs(a - b) for a, b in zip(new, now)]
        moved += sum(jumps)
        worst = max(worst, *jumps)
        rooted += new[0] % 12 == root % 12
        now = new
    return moved / chords, 100 * rooted / chords, worst


def special(b):
    add = b.number
    if b.study == "P151":
        n = 7 if b.v == "A" else 5
        add("Fader travel per zone", f"30 / {n}", 30 / n, "mm", "Equal zones")
        add("Overlap at a border", f"30 / {n} × 0.24", 30 / n * .24, "mm", "The zone in use reaches 12% of a zone past both borders")
        r, k = 24, N.KEYS[0]
        wide = N.open_triad(r, k, n - 1, 4 if b.v == "A" else 3)
        add("Span of the widest C chord", f"({max(wide)} − {r}) / 12", (max(wide) - r) / 12, "V", "Root on C at 2 V: " + ", ".join(map(str, wide)) + " semitones")
        add("Trigger to settled chord", "1 + 1 + 1 + 0.85", 3.85, "ms", "Edge to frame, wait, reading and choice, settling")
        if b.v == "B":
            add("S-CV per zone", "5 / 5", 1, "V", "5 V moves over the whole fader")
            add("S-CV overlap at a border", "1 × 0.24", .24, "V", "20 mV noise is 8% of it")
    elif b.study == "P152":
        add("Full price of a note", "2.5 against 2", 2.5, "semitone", "A scale note lies at most 2 semitones from a chord note, so the chord note then always wins")
        add("Travel between free and full price", "(0.46 − 0.04) × 30", 12.6, "mm", "Other scale notes over the lower half, the ninth over the upper half")
        add("Difference between rising and falling border", "2 × 0.1 / 12", 16.66667, "mV", "Credit of the held note, enough for the reading error above")
        add("NOTE step to MOVE", "1 + 2 + 2", 5, "ms", "Frame phase, two equal frames, settling wait")
        if b.v == "A":
            add("Distance that releases a landed note", "0.5 / 12", 41.66667, "mV", "Counted from NOTE at the fall of LAND")
        if b.v == "B":
            degrees = [N.KEYS[0].note(i + 2) - N.KEYS[0].note(i) for i in range(7)]
            add("Minor thirds in a major key", "count of 3 in " + ", ".join(map(str, degrees)), degrees.count(3), "of 7 degrees", "THIRD minus BASS in semitones")
    elif b.study == "P153":
        count = max(len(list(N.voicings(r, k))) for k in N.KEYS for r in k.between(0, 11))
        add("Voicings to compare", "V1 < V2 < V3, 0…84, span ≤ 16", count, "chords", "Largest count over all keys and degrees")
        for reach in (2, 5, 10):
            moved, rooted, worst = movement(reach)
            add(f"REACH {reach}: total movement per chord", "mean over 400 chords", moved, "semitone",
                f"Root in V1 for {rooted:.0f}% of the chords. Largest single jump {worst} semitones")
        add("Movement with the root rule left out", "same walk, REACH 4 to 10", free_movement(), "semitone",
            "Every REACH from 4 upward then gives the same chords. The fader would do nothing, so V1 now looks for the root")
        add("TRIG to MOVED", "1 + 1 + 1 + 2", 5, "ms", "Edge to frame, wait, reading and search, settling wait")
        if b.v == "A":
            shape = N.close_root(0, N.KEYS[0])
            add("RESET chord on C", " ".join(map(str, shape)), sum(shape) / 36, "V", "Mean of the three voices, centre 3 V")
        if b.v == "B":
            add("Triggers from one end of CENTER to the other", "(60 − 12) / 3", 16, "chords", "Three semitones per chord")
    elif b.study == "P154":
        k = N.KEYS[0]
        add("Fader travel per scale step", "30 / 10", 3, "mm", "Ten zones")
        add("Overlap at a border", "3 × 0.24", .72, "mm", "The zone in use reaches 12% of a zone past both borders")
        thirds = [k.note(i + 2) - k.note(i) for i in range(7)]
        add("Major thirds with ADD at 2", "count of 4 in " + ", ".join(map(str, thirds)), thirds.count(4), "of 7 degrees", "The chord changes its colour with the melody")
        add("Input step to four settled tips", "1 + 2 + 0.85", 3.85, "ms", "Frame phase, two equal frames, settling")
        if b.v == "A":
            add("LATCH edge to frozen chord", "0.1 + 1", 1.1, "ms", "Comparator and one frame")
        if b.v == "B":
            add("SHIFT per scale step", "1000 / 7", 1000 / 7, "mV", "One volt is seven steps, as one octave of the scale")
            add("SHIFT overlap at a border", "2 × 0.1 / 7", 200 / 7, "mV", "The step in use reaches 0.1 step past both borders")
    else:
        k = N.KEYS[0]
        sizes = [len({n % 12 for n in N.allowed(24, k, lv, 1)}) for lv in range(5)]
        add("Partners for C in each zone", " / ".join(map(str, sizes)), sizes[-1], "notes in the last zone", "Note names above C in C major")
        gap = max(min(abs(x / 4 - n) for n in N.allowed(24, k, 4)) for x in range(48, 193))
        add("Largest correction in the last zone", f"{gap} / 12", gap / 12, "V", "ONE on C at 2 V, MATE from 1 to 4 V")
        add("CLASH border", "(1 ± 0.1) / 12", 83.33333, "mV", "Rises at 91.7 mV, falls at 75 mV distance between MATE and TWO")
        add("Input step to CLASH", "1 + 2 + 2", 5, "ms", "Frame phase, two equal frames, settling wait")
        if b.v == "A":
            add("LEAD that leaves a full octave below", "12 / 12", 1, "V", "Under this BELOW has fewer partners, at 0 V only the unison")
        if b.v == "B":
            add("S-CV per zone", "5 / 5", 1, "V", "5 V moves over the whole fader")


@lru_cache(None)
def free_movement():
    k = N.KEYS[0]
    now, total = N.close_root(0, k), 0
    for i in range(400):
        root = k.note(i * 4 % 7)
        chords = {N.short_steps(root, k, now, reach, rooted=False) for reach in (4, 6, 8, 10)}
        assert len(chords) == 1
        new = chords.pop()
        total += sum(abs(a - b) for a, b in zip(new, now))
        now = new
    return total / 400


def rails(b, population):
    count = Counter()
    for line in population["lines"]:
        count[line["mpn"]] += line["qty"]
    quads = 6 * count["OPA4197IPWR"] + count["OPA4191IPWR"]
    faders, dials = count["PTL30-10R0-103B2"], count["PTV09A-4025F-B104"]
    lamps = 2.31 * faders
    ref = .625 * faders + .063 * dials + 1.7
    logic = 9 + 1.13 * len(b.gates) if b.logic else 0
    digital = 4.5 * 45 / (11.3 * .8) + 3
    dac = 3.6 if len(b.pitches) <= 4 else 5
    b.number("Quad amplifiers", f"{count['OPA4197IPWR']} × 6 + {count['OPA4191IPWR']} × 1", quads, "mA", "1.3 mA and 0.25 mA maximum per channel, rounded up per package, both rails")
    b.number("Lamps, tracks and reference", f"{lamps:.2f} + {ref:.2f}", lamps + ref, "mA", "5 V over 2178 Ω per lamp, 8 kΩ worst track, inverter, ADC networks and chip")
    if b.logic:
        b.number("5 V feed", f"9 + 1.13 × {len(b.gates)}", logic, "mA", "Regulator, threshold divider and one collector per gate")
    b.number("Processor and converter feed", "4.5 × 45 / (11.3 × 0.8) + 3", digital, "mA",
             f"45 mA at 4.5 V in total: up to {dac} mA for the pitch converter, the rest allowed for the processor. 80% efficiency assumed")
    comparators = count["LM393BIPWR"]
    plus = quads + lamps + ref + logic + digital + comparators + 8
    minus = quads + 10
    b.number("Positive rail", f"{quads} + {lamps:.2f} + {ref:.2f} + {logic:.2f} + {digital:.2f} + {comparators} + 8", plus, "mA",
             "Sum of the lines above, comparators and 8 mA for output loads")
    b.number("Negative rail", f"{quads} + 10", minus, "mA", "Quads and output loads")
    b.number("Hot margin", f"96 − {max(plus, minus):.2f}", 96 - max(plus, minus), "mA",
             "Rail fuse hold current at 50 °C with 20% reserve. Inrush not included")
    assert max(plus, minus) < 96 and ref < 10 and logic < 20, (b.key, plus, minus)
