"""Version-specific playing cases, routing and rejection criteria."""
from .audit import FS, ratios

CASES = {
"P136-Core": (
    "Repeat OH and turn SPREAD up while lowering METAL. Interrupt with CH and shorten CHD.",
    "The shared oscillators run through both decays. CUT works upstream of both gates.",
    "A phase restart or stale open decay makes CH change the next onset.",
    "At both spread limits inject OH then CH 40 ms later. Repeat with coincident edges and log phase and gate traces.",
    "Six distinct phase increments, no phase reset, one CH on coincidence and extinct OH by 2 ms after arbitration."),
"P136-A": (
    "Take RAW separately, sweep METALCV across zero, then strike alternating closed and open hats.",
    "RAW branches before filtering and articulation. Pitch voltage moves both taps together.",
    "The free tap could bleed through the silent contour.",
    "Sweep ±5 V at 10 Hz, then hold each endpoint. Load RAW at 100 kΩ and check OUT with both triggers empty.",
    "A ten-semitone span within 0.2 st, RAW present without a hit and idle OUT below −60 dB relative to nominal."),
"P136-B": (
    "Hold a long OH, hit CH, then kill another OH with CHOKE. Repeat at each SOFT stop.",
    "SOFT sets both interruption ramps. A held kill vetoes both triggers.",
    "A third edge during a slow fade could restore an old contour.",
    "Send OH, CH, OH 3 ms apart. Repeat with CHOKE high over all three and release with triggers still high.",
    "Only the last accepted head survives. Kill reaches zero in 1…20 ms ±1 block, with no release trigger."),
"P137-Core": (
    "Compare the same onset trim on CH and OH. Lengthen OHD, leave CHD short and increase RATE.",
    "Disjoint slices of one proposed original buffer feed the same reconstruction stage.",
    "START might move the decay clock or let a fast open read enter the closed range.",
    "At both RATE extremes sweep START. Log first and last neighbors and the envelope before the edge taper.",
    "First offset 0…938 frames, no neighboring slice access. Untruncated decay τ within 2% independent of trim."),
"P137-A": (
    "Modulate RATECV from a slow bipolar source. Send ENV to an external level monitor and repeat CH over OH.",
    "The voltage affects increment. The positive tap reports the actual tapered gain after accent.",
    "A step may alias or leave a positive command after exhaustion.",
    "Apply ±5 V to both knob endpoints. Compare the gain log with ENV on 100 kΩ after compensating the two poles.",
    "Increment stays in 0.5…1.5 and ENV settles within 0.15 V of target. Require idle below 50 mV after 6 ms."),
"P137-B": (
    "Skip the initial transient with START. Pull END back on a short CH, then kill a long OH early.",
    "END uses the selected slice length. CHOKE wins even on its last address.",
    "Truncation may bypass the end taper.",
    "At maximum RATE, maximum START and minimum END trace both neighbors for CH. Assert all three events at the last frame.",
    "No out-of-window neighbor, no restart under kill and no terminal step above 0.02 normalized on a constant witness."),
"P138-Core": (
    "Alternate BELL endpoints on successive strikes. Hold DEC still while increasing DAMP.",
    "Time-aligned bell and bow share the address. DAMP accelerates only the high residual.",
    "Damping might actually shorten the low component.",
    "Compare low and high branch logs at one τ and both DAMP stops. Retrigger at half decay.",
    "Low multiplier stays at 0.368 ±0.01, high falls from 0.368 to below 0.003. No more than two heads."),
"P138-A": (
    "Send TAIL to a separate return. Strike, then close with CHOKE during both attack and wash.",
    "An independent DAC tap opens after the onset. The veto applies to both taps.",
    "A tail gate might stay open on restart.",
    "Strike twice 50 ms apart and then kill. Test TAIL with OUT open and loaded.",
    "New tail contribution zero for 30 ms, full by 40 ms. Both paths below −60 dB 5 ms after kill plus transport."),
"P138-B": (
    "Set REV before each hit. Sweep RATECV during a reverse pass and flip direction again mid-decay.",
    "The mode is sampled only on acceptance. The reverse reader begins on the last legal word.",
    "Unsigned wrap would put another excitation at the end.",
    "Trace forward and reverse at both rate limits, including a reset just before address zero.",
    "First reverse address N−1, final neighbors ≥0, no mid-hit sign change and no nonzero words after reset until a fresh trigger."),
"P139-Core": (
    "Patch KICK alone. Leave KEY on KICK. Turn DUCK up, then change ORDER during a ringing return.",
    "The full program, including compression, traverses one DSP timeline. The key uses a separate analog detector.",
    "An order swap could gap the dry timeline or duck only early energy.",
    "Capture tagged dry and complete wet taps at both MIX stops with an unequal pair, then sweep DUCK under 5 V CV.",
    "Dry bit-identical before COMP. Both early and late settled gains within 0.25 dB of target and no skipped dry frame."),
"P139-A": (
    "Monitor WET separately at dry MIX. Advance DRIVE and swap ORDER while holding ROOM fixed.",
    "DRIVE acts once between effects. WET follows duck independently of dry gain and COMP.",
    "A loudness difference may mask commuting effects.",
    "Run the two-level numerical witness and repeat on WET at unity key gain. Sweep COMP with WET loaded.",
    "Residual over 4% at drive 1, over 10% at 2, below 1e−9 in the linear reference. WET unchanged by COMP within 0.1 dB."),
"P139-B": (
    "Feed a texture into TEXT and leave KICK quiet. Raise SEND, then key the texture from an independent SC.",
    "Converter R joins only the wet excitation. KICK remains the sole dry source and internal detector feed.",
    "A mistaken sum before the split could self-duck or leak texture into dry.",
    "Clear history, ground KICK, exercise TEXT with KEY KICK. Inspect dry and e and repeat with selected SC alone.",
    "Digital dry zero for zero left codes, e zero on quiet KICK, wet responds to SEND. Analog crosstalk below −60 dB and no SC program."),
"P140-Core": (
    "Set dry MIX and strike KICK. Raise MIX to 35%, then turn COMP and DUCK independently.",
    "Only the field traverses the codec. The post-return gain cell and master cell are separate.",
    "A converter mute could silence dry or destabilize the master servo.",
    "At zero MIX compare SUM with wet DAC running and muted. Step COMP with a slow calibrated level ramp.",
    "Dry change below 0.2 dB, same polarity, master slope 0.45…0.55 dB/dB above knee without sustained hunting."),
"P140-A": (
    "Scope ENV. Vary RELCV on an audio key, then select CV and sweep REL again.",
    "RELCV offsets the discharge time only. ENV reports the dezippered key ahead of the depth product.",
    "The direct voltage might acquire audio release or negative polarity.",
    "Step RELCV ±5 V at REL midpoint with SC selected. Repeat with an external 0→5→0 V control.",
    "Audio 1/e times near 40 and 300 ms after calibration within 15%. Direct ENV reaches 95% by 12 ms at either setting."),
"P140-B": (
    "Monitor SEND with RET empty and TRIM full. Insert a return, lower TRIM, then duck the replacement.",
    "A dedicated SEND follower feeds TN. TRIM scales the normal or replacement before the protected wet cell.",
    "A hot patch can overload the multiplier or defeat the final reduction.",
    "Compare normal with a unity patch, then sweep ±3 V and briefly ±10 V at RET. Open the cable during duck.",
    "Normal and loop within 0.25 dB at 100 kΩ, protected node below 4 V, no persistent DC, full return loses 24 ±2 dB at room temperature.")
}


def flow(b):
    if b.idx < 139:
        source = {
            136:"6 free phases → square mean → shared CUT → CH or OH contour",
            137:"window select → START → fractional reader → TONE → CH or OH contour",
            138:"bell and bow readers → BELL → low and damped high → DEC"
        }[b.idx]
        tap = {
            "P136-A":"Square mean → independent R DAC → RAW",
            "P136-B":"CH takeover or CHOKE → SOFT → retirement",
            "P137-A":"RATECV → rate clamp. Contour → PWM → ENV",
            "P137-B":"END → window bound. CHOKE → inhibit",
            "P138-A":"CHOKE → both gains. Shaped ride → late mask → R DAC → TAIL",
            "P138-B":"REV latch + RATECV → bounded address"
        }.get(b.ident["key"],"")
        return (("TRIG" if b.idx==138 else "CH / OH")+
                " + ACC → arbitration → head and retirement weights\n"+source+" → L DAC → OUT\n"+tap).strip()
    grid = b.idx == 139
    key = "KICK or SC → HP → |x| → attack / REL → ADC ┐\nCV → protected ADC → clamp ────────────────┴→ select → e × DUCK → loss"
    wet = "KICK → ADC L"
    if grid and b.v == "B":
        wet = "(KICK → ADC L) + (TEXT → ADC R × SEND) → limiter"
    dry = "ADC L" if grid else "KICK analog"
    field = " → DAC L" if not grid else ""
    if not grid and b.v == "B":
        field += " → SEND → normal or RET → TRIM → guard"
    tap = " → WET via DAC R in parallel" if grid and b.v=="A" else ""
    if not grid and b.v=="A":
        key += "\nRELCV → REL. Selected e → PWM → ENV"
    return (key+"\n"+wet+" → excitation\n"
            "D>R   excitation → D ↺ FB → drive → R ↺ damped matrix ┐\n"
            "R>D   excitation → R ↺ damped matrix → drive → D ↺ FB ┴→ HP25 → LOW"+field+
            " → ducked W"+tap+"\n"+dry+" + W → MIX → COMP → "+("DAC L → " if grid else "")+"OUT")


def limits(b):
    b.number("Scheduling","120e6 × 16 / 46875",40960,"cycles","One core. Processing ceiling 30720, rest for service.")
    if b.idx == 136:
        b.number("Highest fundamental","440 × (863/440)^1.3 × 2^(semitones/12)",
                 ratios(1,1,5 if b.v=="A" else 0)[-1],"Hz","Full dispersion and transpose, including A modulation.")
        b.number("Pitch quantization","1e6 × 46875/2^32",1e6*FS/2**32,"µHz","One phase-increment step expressed in microhertz.")
    elif b.idx in (137,138):
        size = 12000+60000 if b.idx==137 else 2*150000
        b.number("Original PCM reservation",f"2 × {size}",2*size,"bytes","Future mono 16-bit frames in integral flash. Empty at present.")
        b.number("Passband ceiling","12000 × 1.5",18000,"Hz","Offline cutoff target. Test image rejection at fastest rate.")
        if b.idx==137:
            b.number("Shortest CH", "1000 × (3000 − 938)/(46875 × 1.5)" if b.v=="B" else "1000 × (12000 − 938)/(46875 × 1.5)",
                     1000*((3000 if b.v=="B" else 12000)-938)/(FS*1.5),"ms","Fast playback, late start. Window can truncate CHD.")
    else:
        b.number("Last tap","ceil(0.5625 × 46875)",26368,"frames","Two guards inside 32768. Never sum old and new without complementary weights.")
        b.number("Spare SRAM","520 × 1024 − 2 × 32768 × 4 − 196608",73728,"bytes","Before extra transition and control reserves.")
        b.number("Half depth","10^(−12/20)",10**(-.6),"gain","Full key, wet only.")
        b.number("Full depth","10^(−24/20)",10**(-1.2),"gain","Full key, wet only.")
        b.number("Period at start","60000/(150 × 2)",200,"ms","1/8. CLK governs taps only.")
