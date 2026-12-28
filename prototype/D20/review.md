# Comparing the playing hands

Writer review by Codex of the drawings at `0af576c6ddbde492a5b5d9b100ac0cf9a63f0503` against [C20](../C20/README.md) and the shared tools at `784d8e882f4c8097499024e942c46ffa8c9b87f3`. Independent review remains open. No real hand, print, patch, mechanical or electrical test has run.

## Parts and artwork

The fifteen versions together describe 164 control positions across alternatives. Each has one exact proposed part. Counts here compare choices. Use the linked population for a single version.

| Role | Candidate | Reference | Occurrences |
| --- | --- | --- | ---: |
| Socket | HOAUC HYCW-PJ301CM-146B | C56407603 | 82 |
| Lit track | Bourns PTL30-10R0-103B2 | C17590043 | 42 |
| Continuous knob | Bourns PTV09A-4025F-B104 | C5830005 | 22 |
| Signed FINE | Bourns PTV09A-4225F-B103 | C5440403 | 3 |
| Lever | Dailywell 2MS1T1B1M2QES-5 | C908280 | 15 |

The local test checks one control mapping per fitted instance, the extra knobs, black input nuts, red output nuts, silver jack washers, lever nuts, washers and spacers. Each drawing takes its labels and upper and lower states directly from its circuit. Only FINE has a centre click and signed correction. Switch polarity describes the test or return signal.

All tracks increase upward. The circuit references use the upright convention. For an inverted body swap the functions of ends 1 and 3 while leaving 2 as the wiper. The middle tracks KNOCK, BACK, SPACE and CLOSE and the second track REF use this reversal. Keep B positive, E negative and dummy L free in both orientations. Check pointers, travel, brightness and orientation on samples.

Use the [shared geometry](../panel-tools/README.md) on grounded black anodised 1.5 mm aluminium, 128.5 mm high, with the jack shoulder setting a 10 mm setback. The trial support is 109.8 mm high. Only the panel and controls are studied. Jost Bold names normally use 2.4 mm type. Lever states use the standard smaller lettering. Check both positions with a 1.4 mm spacer. The full Ø6 screw sweep, all strokes, 9 mm pinch radii, 5.5 mm fader finger radii, 0.05 mm body registration, Ø10 plugs, Ø12 knob envelopes, ink margins and opening webs are included. The 28.7 mm small-shaft check has no exposed trim here. Odd widths use 5.08 mm pitch less 0.40 mm total and still require a strip test.

## What changed under cables

MIX4 suggests a continuous row for levels. Its 9.6 mm exception and Ø9 plug restriction are unsuitable here. SEL-V pairs a track and a nearby adjustment. Contact Split keeps PAD below GAIN for that reason. AR separates two opposing movements. Here the window edges belong together instead, with a separate reach to WAIT. VCF uses column alignment to explain a connection. Patch Beacon offsets the second jack row enough to preserve the words underneath. SH shows how a single column can work, but stacking two moving hands there would put a probe lead across the source settings.

* **P096 Core, A and B.** Follow PIEZO to the input pad, then to GAIN. Compact puts the pickup below both hands. Play lowers GAIN and carries its cable left. In A, BODY stays before the input pad and takes its own red nut. B has a black MUTE in that area instead. The contour to GATE takes the high band before KNOCK. GUARD beside SCRAPE leaves only 0.385 mm of modeled grip space on Compact. The 7 HP trial overlaps the SPLIT and GUARD grips by 0.877 mm.
* **P099 Core, A and B.** PROBE goes to LISTEN and the independent SEEN branch. THRU bypasses the injected tone. In A, EXT sits between THRU and PROBE on Compact and heads the Play stack. In B, two lower lever positions read GAP. Trace BURST from the timing section and SILENT from LISTEN before touching either. Play separates them more clearly. At the next smaller Compact width the FREQ and GATE grips overlap by 0.877 mm on Core and A, and 0.709 mm on B.
* **P100 Core, A and B.** START is a launch copy. The four red reports keep chronological order across Compact or down Play. A puts CV above that row or below that stack. B keeps CLEAR among black inputs. WAIT sits 20 mm to the right and 12 mm lower than CLOSE on Compact. LATE to MISS measures 10.25 mm centre to centre. Compressing to 8 HP gives about 9.11 mm, overlapping Ø10 plugs. The checker also treats horizontal differences below 9.5 mm as a shared column, hence its zero vertical pitch result.
* **P097 and P098.** PHASE and FLIP use a fixed upper plus sign. Its own lever violates the minimum legend gap on both arrangements of all six versions. Moving the switch or its name moves neither state relative to the lever. A revised pair of polarity words needs circuit approval before generation. No geometric waiver, substituted interface or visual verdict applies here.

## Screen evidence

For P096, P099 and P100, Core, A and B, all 18 arrangements produced zero generator errors. Rebuilding the 72 SVGs reproduced the checked bytes. There are 31 narrower Compact trials and 58 narrower Play trials. No straight opaque Ø4 lead intersects a control legend on those fronts. Some leads cross the model name near the foot. Read the bare panel before tracing a cable. Compare grip margins and all trial widths on the [individual pages](README.md). Only the two proposed groupings were compared.

Chromium 156.0.8078.79 loaded the local comparison at `/compare/#key=P096-Core&view=plugged`. Checked both themes at 1440 × 900 and 390 × 844, changing all nine version keys through bare, cut, plugged and print. Compared against the fifteen checked-in 3U drawings at 4 px/mm. All panel heights were 514 CSS px. All sheets were 600 CSS px. The embedded print geometry gave 128.5 mm of metal and a 50 mm ruler at 96 CSS px/in within 0.1 px. Measure a real sheet at 100% before judging reach. The comparisons scrolled inside their frame. Keyboard focus, reload and return from `/docs/panels/` and `/docs/project/` retained the selected comparison.

A separate disposable Graphite build projected just these nine checked pairs using the site's per-version compiler. It exercises the content only. The complete collection check remains blocked. Checked `/docs/prototype/` and its `p096/`, `p099/` and `p100/` details at widths 390, 800, 801 and 1440 in both themes. At 4 px/mm both candidates stayed at 514 px. On mobile the other candidate continued within the horizontal rail and the report followed below. Compared light and dark captures with the project and panel routes. Filters reset after an empty search. Replacing one selection and adding another produced two items, 17 HP and 293 fitted parts. CSV and JSON contained both versions. Also checked reload, front changes, all three variants, drawings, the guide and the jack evidence link back to the filtered list. The separate standard pilot and synthetic comparisons exercised additional references and missing drawings.
