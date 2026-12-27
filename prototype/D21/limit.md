# Relay B · setting a deadline

[Compact sector proof](P101-B/Compact-limit.svg) · [Play sector proof](P101-B/Play-limit.svg) · [Patch](P101-B/README.md) · [Timing and circuit](../C21/P101-B.md)

Turn clockwise for more time. Aim at the middle of a number, wait for a steady setting, then enter the patched step. The step remembers that setting. Count clock rises **after** entry. A fresh cue or NEXT can leave earlier. Without CLK there is no deadline. Check by repeating the count with a quiet cue.

| Clocks | Nominal code band | Centre, clockwise from top |
| --- | --- | --- |
| 1 | 0–511 | −122.5° |
| 2 | 512–1023 | −87.5° |
| 3 | 1024–1535 | −52.5° |
| 4 | 1536–2047 | −17.5° |
| 5 | 2048–2559 | 17.5° |
| 6 | 2560–3071 | 52.5° |
| 7 | 3072–3583 | 87.5° |
| 8 | 3584–4095 | 122.5° |

The proposed readout holds the old choice within 32 ADC codes of a boundary. It reads every 4 ms and requires two matching readings. Move from both directions when checking a sector. The [continuous Bourns PTV09A-4025F-B104 record](../../.claude/skills/component-bourns-ptv09a-pots/facts.json) gives 280° mechanical travel, linear taper, no detent. The table assumes the useful range spans all of that travel, centred at twelve o’clock. Verify the electrical endpoints, shaft indexing and knob line before fixing angles. The numbers remain provisional.

The standard viewer draws the name and continuous knob. Its only indexed rotary scale describes a different six-position part. The two additional full-size studies reserve a clear circle for Jost Bold numbers on the same 8.75 mm radius around each LIMIT shaft. They retain both original cutouts and signal contours outside that area. Check the standard 0.6 mm edge and 0.15 mm feature limits plus clearance to names, logo, sweeps and the Ø12 knob. The fingers will briefly cover the scale while pinching. Read after releasing.

**Open for the panel tool owner.** Support an optional calibrated eight-sector overlay on this unipolar control and validate both layouts before promoting those marks into all standard and site drawings. Keep the control ID, physical profile and centre marking policy unchanged.
