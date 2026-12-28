# Comparing the playing hands

Writer review by Codex of the drawings at `583920bb3977b035c9039b728f13da9f3398023b` against [C20](../C20/README.md) and the shared tools at `cf03d1a6b58d65e5eadc7d44d7202f1c303af93c`. Independent review remains open. No real hand, print, patch, mechanical or electrical test has run.

## Parts and artwork

The fifteen versions together describe 164 control positions across alternatives. Each has one exact proposed part. Counts here compare choices. Use the linked population for a single version.

| Role | Candidate | Reference | Occurrences |
| --- | --- | --- | ---: |
| Socket | HOAUC HYCW-PJ301CM-146B | C56407603 | 82 |
| Lit track | Bourns PTL30-10R0-103B2 | C17590043 | 42 |
| Continuous knob | Bourns PTV09A-4025F-B104 | C5830005 | 22 |
| Signed FINE | Bourns PTV09A-4225F-B103 | C5440403 | 3 |
| Lever | Dailywell 2MS1T1B1M2QES-5 | C908280 | 15 |

The local test checks one control mapping per fitted instance, the extra knobs, black input nuts, red output nuts, silver jack washers, lever nuts, washers and spacers. Each drawing takes its labels and upper and lower states directly from its circuit. Only FINE has a centre click and signed correction. PHASE on Pedal Compass acts on the return. FLIP on Leak Finder acts on the adjusted B signal. NOR above each lever keeps polarity and INV below reverses it. Against the full lever sweep the ink clears by 0.11475 and 0.16475 mm respectively on all twelve affected fronts. The old upper sign left 0.046 mm. The threshold remains 0.05 mm.

All tracks increase upward. The circuit references use the upright convention. For an inverted body swap the functions of ends 1 and 3 while leaving 2 as the wiper. The middle tracks KNOCK, BACK, SPACE and CLOSE and the second track REF use this reversal. Keep B positive, E negative and dummy L free in both orientations. Check pointers, travel, brightness and orientation on samples.

Use the [shared geometry](../panel-tools/README.md) on grounded black anodised 1.5 mm aluminium, 128.5 mm high, with the jack shoulder setting a 10 mm setback. The trial support is 109.8 mm high. Only the panel and controls are studied. Jost Bold names normally use 2.4 mm type. Lever states use the standard smaller lettering. Check both positions with a 1.4 mm spacer. The full Ø6 screw sweep, all strokes, 9 mm pinch radii, 5.5 mm fader finger radii, 0.05 mm body registration, Ø10 plugs, Ø12 knob envelopes, ink margins and opening webs are included. The 28.7 mm small-shaft check has no exposed trim here. Odd widths use 5.08 mm pitch less 0.40 mm total and still require a strip test.

## What changed under cables

MIX4 suggests a continuous row for levels. Its 9.6 mm exception and Ø9 plug restriction are unsuitable here. SEL-V pairs a track and a nearby adjustment. Contact Split keeps PAD below GAIN for that reason. AR separates two opposing movements. Here the window edges belong together instead, with a separate reach to WAIT. VCF uses column alignment to explain a connection. Patch Beacon offsets the second jack row enough to preserve the words underneath. SH shows how a single column can work, but stacking two moving hands there would put a probe lead across the source settings.

* **P096 Core, A and B.** Follow PIEZO to the input pad, then to GAIN. Compact puts the pickup below both hands. Play lowers GAIN and carries its cable left. In A, BODY stays before the input pad and takes its own red nut. B has a black MUTE in that area instead. The contour to GATE takes the high band before KNOCK. GUARD beside SCRAPE leaves only 0.385 mm of modeled grip space on Compact. The 7 HP trial overlaps the SPLIT and GUARD grips by 0.877 mm.
* **P097 Core, A and B.** The extra space before THROW separates the live sweep from SEND and BACK. Play drops THROW and takes the pedal pair to the left. Core and A lose 1.286 mm to overlapping HPF and PHASE grips at 7 HP. On A, TAIL sits beneath THROW. CUT closes PED while forcing the return to MAIN. On B, CLEAN replaces only the comparison at CUE. Compact needs 9 HP to hold the fourth lower plug. MAIN and CUE fall from 10.30 to 9.16 mm apart at 8 HP. Play moves PHASE 5 mm right to (28, 92) mm under HPF. The MAIN name went from 0.0704 mm inside the hardware to 4.9296 mm clear against the 0.15 mm generator limit. Check the wet endpoint with CLEAN both inserted and removed.
* **P098 Core, A and B.** FLIP sits high on the right of Compact and across the monitor pair on Play, outside the FINE arc. Only FINE has the signed scale. The Core null depends on holding LEVEL still through the change. All three versions overlap the FINE and LEVEL grips by 0.551 mm at 7 HP. The extra PHASE knob on A acts before coarse and fine gain. It leaves 0.362 mm at FINE on Compact and moves under LEVEL on Play. Check the B input lead against that approach. On B the PEAK output reads the error before RESID and sits between NULL and MATCH in both patch orders.
* **P099 Core, A and B.** PROBE goes to LISTEN and the independent SEEN branch. THRU bypasses the injected tone. In A, EXT sits between THRU and PROBE on Compact and heads the Play stack. In B, two lower lever positions read GAP. Trace BURST from the timing section and SILENT from LISTEN before touching either. Play separates them more clearly. At the next smaller Compact width the FREQ and GATE grips overlap by 0.877 mm on Core and A, and 0.709 mm on B.
* **P100 Core, A and B.** START is a launch copy. The four red reports keep chronological order across Compact or down Play. A puts CV above that row or below that stack. B keeps CLEAR among black inputs. WAIT sits 20 mm to the right and 12 mm lower than CLOSE on Compact. LATE to MISS measures 10.25 mm centre to centre. Compressing to 8 HP gives about 9.11 mm, overlapping Ø10 plugs. The checker also treats horizontal differences below 9.5 mm as a shared column, hence its zero vertical pitch result.

## Screen evidence

For P096 through P100, Core, A and B, all 30 arrangements produced zero generator errors. Rebuilding the 120 SVGs reproduced the checked bytes. There are 53 narrower Compact trials and 98 narrower Play trials. No straight opaque Ø4 lead intersects a control legend on those fronts. Some leads cross the model name near the foot. Read the bare panel before tracing a cable. Compare grip margins and all trial widths on the [individual pages](README.md). Only the two proposed groupings were compared.

Chromium 156.0.8078.79 loaded the local comparison at `/compare/#key=P096-Core&view=plugged`. Checked both themes at 1440 × 900 and 390 × 844, changing all fifteen version keys through bare, cut, plugged and print. Compared against the fifteen checked-in 3U drawings at 4 px/mm. All panel heights were 514 CSS px. All sheets were 600 CSS px. The embedded print geometry gave 128.5 mm of metal and a 50 mm ruler at 96 CSS px/in within 0.1 px. Measure a real sheet at 100% before judging reach. The comparisons scrolled inside their frame. Keyboard focus, reload and return from `/docs/panels/` and `/docs/project/` retained the selected comparison.

A disposable Graphite build used the site compiler for the five instruments in this group. Its public drawings matched all 120 SVGs. The grouped lists and expanded downloads matched 1,650 lines and 2,097 fitted instances across the alternatives. This check covers only these fifteen versions.

Compared captures of `/docs/prototype/` and its `p096/` through `p100/` details with the project and panel routes above. At 390 × 844, 800 × 900, 801 × 900 and 1440 × 900 in both themes the four Graphite colour tokens matched. Text contrast exceeded 4.5 to 1 and page overflow was zero. Opening A in Play with the plugged overlay at 4 px/mm gave 514 px of panel height. At 800 px the report followed the drawings. At 801 px it moved alongside. The second candidate on mobile was reachable with a horizontal arrow key in the focused comparison.

Resetting an empty search returned the five choices. Replacing P096 Core with A and adding P100 B produced two items, 17 HP and 293 fitted parts. CSV and JSON retained both choices after reload. Also checked all three variants, front changes, cut views, the playing guide, unresolved part explanations and the jack link back to the filtered list. The mobile sidebar reached Pedal Compass. Simulated missing data on Leak Finder and on the index displayed separate detail and viewer errors.
