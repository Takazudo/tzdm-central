# Choosing what to keep from a note

Start with the [15 comparisons](choices.md). Each links a playing patch, a test with both hands, bare artwork, openings, a plugged view and a sheet with a 50 mm reference. The [drawing review](review.md) records what the screen can and cannot tell us. **Proposals only. Physical development on hold.** No hand, print, hardware or bench qualification.

| Listen for | Core | A | B |
| --- | --- | --- | --- |
| Which accents get through? | [Keep the middle](P086-Core/README.md) | [Hear both extremes](P086-A/README.md) | [Move both limits](P086-B/README.md) |
| Which part gets the echo? | [Send the attack](P087-Core/README.md) | [Send the release](P087-A/README.md) | [Clock another drum](P087-B/README.md) |
| When does the bass come back? | [Accumulate reduction](P088-Core/README.md) | [Clear the tail](P088-A/README.md) | [Ignore bass in the key](P088-B/README.md) |
| Which band leads? | [Follow the vote](P089-Core/README.md) | [Extract a middle voice](P089-A/README.md) | [Hold the pair](P089-B/README.md) |
| Which crossing counts? | [Separate echoes](P090-Core/README.md) | [Modulate the interval](P090-A/README.md) | [Change direction](P090-B/README.md) |

## Two ways to make room

Compact keeps the performance pair above a shallow bank of plugs. This spends vertical travel on a clear route to the lower stop. Play gives cables their own left edge, usually moves a setting out of the performance bank and leaves a larger gap for the second hand. Follow the printed names when switching layouts. On Cycle Evidence, for example, BLANK moves from left to right. Each pair keeps the [same proposed circuit and parts](../C18/README.md). An A change is independent of B.

Compare MIX4's adjacent level controls with the EDGE and BODY returns. MIX4's 9.6 mm fader spacing leaves zero tolerance room and its Ø9 plug limit would invalidate this comparison. Here all vertical tracks are at least 14.1 mm apart. SEL-V pairs a secondary adjustment with each lane. Tide Compressor instead pairs SLOW with MEMORY and deliberately separates MAKE on Play. AR gives opposing motions their own sides, as do FLOOR and ROOF. VCF aligns each depth with its own CV. Spectral Balance A makes a similar association between CENTRE and MID, while keeping the voting pair apart. The SH stack is useful for Play's cables. Extending that stack through the moving bank would bring cords back over the fingers.

## Width evidence

Every [record](records.json) carries the selected trials and both layouts. The [shared screen](../panel-tools/README.md) packs nominal rear rectangles without spacing for an optimistic lower bound. This gives 4 HP except Attack Share B at 5 HP. From there all whole widths through the selected candidate were checked, including 7 and 9 HP where applicable. There are 75 narrower rejections. We keep the height, y positions and hardware fixed and contract x centres. When two jack positions fall less than 9.5 mm apart horizontally the screen reports the failed 13.68 mm vertical pitch. The underlying body conflict also follows from the row calculation below. A failure rules out one trial. No width is a proven minimum.

The extra sweep in [test.py](test.py) repeats the search for Play from the same bound, preserving label offsets and fader direction. The following narrower Play pitches also passed the preliminary envelope and lead screen. None matches the selected HP. These are spacing probes only. Play deliberately retains more hand room at the reviewed size. For example, dropping P089-Core from 13 to 12 HP would put the centre of TILT about 9.8 mm from the seam instead of 10.64 mm, leaving less than 1 mm beyond the 9 mm pinch radius.

| Instrument | Extra Play screen passes in HP | Why keep more room in Play? |
| --- | --- | --- |
| Ghost Window | 13 | Distinguish the lower SOFT slot from the closing pair |
| Attack Share | 13, 14 | Preserve both grips beside the detector column |
| Tide Compressor | 13, 14 for Core and A, 14, 15 for B | Approach the makeup knob from the outside |
| Spectral Balance | 12 for Core and B, 14 for A | Return to the right-hand index without grazing the neighbour |
| Cycle Evidence | 13, 14 | Bring the hand down from the outer edge |

### A rule for a shallow row

When the stagger is only 3–4 mm the rear jack rectangles overlap vertically. Budget at least 9.5 + 2 × 0.05 = 9.6 mm horizontally per interval, plus a 5.05 mm seam reserve at each end. This already requires 38.9 mm for four jacks or 48.5 mm for five. Check diagonal plug distance separately against 10.1 mm including registration. At 3 mm stagger even a 9.6 mm pitch gives only 10.058 mm, a failure. Cycle Evidence uses 9.8 mm at 8 HP, yielding 10.249 mm. The larger 5 mm stagger tried first let the EXTRA plug mask ACTIVE despite clearing the plugs. Reducing it to 3 mm leaves 0.265 mm from the legend to the plug. Do not apply this rule to a deep two-row bank or a bent cable. Repeat with actual leads and nearby modules.

## Construction assumptions and holds

Use the [panel guide](../../doc/src/content/docs/architecture/panels.mdx), [dimensions](../../doc/src/content/docs/architecture/dimensions.mdx) and [holds](../../doc/src/content/docs/verification/holds.mdx). A grounded 1.5 mm black anodized plate stands 10 mm above a proposed 109.8 mm support. Isolate all other nets. Single white print uses the central logo, functional contours and Jost Bold with normal 2.4 mm names, smaller switch ends and signs. Keep 0.6 mm clear of edges and test the 0.15 mm print threshold. Use the project table for 8, 10 and 14 HP and the referenced actual width for 16 HP. Verify provisional 13 and 15 HP at 5.08 × HP less 0.40 mm total relief on a threaded strip.

| Front item | Exact reference in the circuit study | Check on a sample |
| --- | --- | --- |
| Vertical slider | Bourns PTL30-10R0-103B2 · C17590043 | 3 × 38 rounded opening, 30.5 maximum travel, foot at both ends, red brightness and polarity |
| Plain and signed knobs | Bourns PTV09A-4025F-B104 · C5830005 and PTV09A-4225F-B103 · C5440403 | Ø7 bore, Ø10 nominal cap, 4.5 × 6 flat, full rotation inside Ø12, pointer and click offset |
| Maintained switch | Dailywell 2MS1T1B1M2QES-5 · C908280 | Ø5.8 bore, Ø7.87 washer, 1.4 spacer, throw and state order |
| Mono switched jack | HOAUC HYCW-PJ301CM-146B · C56407603 | Ø7 bore with 6 × 9 × 0.5 washer, shoulder, sleeve and normal, thread engagement and support stiffness. Black nuts in, red out |

Only BIAS and TILT have signed zero and centre ticks. All secondary adjustments keep full knobs, including THR. No bare trim or added indicator is assumed. No pair crosses the 14 mm inversion threshold. Keep the four-terminal end down, 3 high, 1 low, 2 wiper, B positive, E negative, L open. A later inversion requires exchanging 1 and 3 and checking direction again. No small shaft sits under a slot, so the 28.7 mm lower-shaft rule is unused. Allow 0.05 mm registration per body and check the asymmetric extents in the [screen](../panel-tools/geometry.py). The Ø6 screw sweep includes both ends of each slot. A 9 mm knob grip, 5.5 mm fader finger, 4.5 mm switch finger at ±3.2 mm, Ø10 plugs and Ø4 straight leads are assumptions. A real washer, bent cord, gloved hand or dense patch can defeat them. Read the labels with hands released.

No sourcing, substitution, thermal, assembly, manufacturing or electrical clearance follows. In particular keep the [Tide Compressor B ceiling](P088-B/README.md) conditional on the actual resistor tolerances, reference, amplifier errors and overshoot. The 20 kΩ series part is 1%. Applying 0.1% to all three would overstate margin. The 3 V target remains a rejection criterion.

## Reproduce

With the pinned [panel dependencies](../panel-tools/README.md), run from the root. The first command regenerates this group's records, sheets, guides and ledger from [coordinates](fronts.py), [playing notes](notes.py) and the accepted circuit. The remaining checks are read-only.

```sh
python3 -B -m prototype.D18.build
python3 -B -m prototype.D18.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D18
```
