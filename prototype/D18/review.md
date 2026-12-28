# Drawing review · dynamics and analysis

Writer inspection of the [fronts at 60bb591](https://github.com/Takazudo/tzdm-central/tree/60bb591ddc39b08943187aa0d964d388c323d7fc/prototype/D18) against [the accepted interfaces](https://github.com/Takazudo/tzdm-central/tree/5713485000c239fcc840f5c04e2589dc0b246020/prototype/C18). All 15 options retain their own C18 population, labels and signal directions. Each [comparison](choices.md) gives the exact limiting dimensions and a test to run on both fronts. Independent and physical review remain open.

## How to read the evidence

The central renderer checked all 30 panels, including the visible centre marks. Zero generator errors. The plugged drawing adds the full cap stroke, both lever positions, rear body reserves, fingers, screws and straight leads. I compared each bare, plugged, cut and scale pair. The Ø4 vertical cable screen flagged no covered control legends. Bottom cables do cross some module identifiers. Read the identifier above the picture when patched. On Play, upper leads project through the plugs below in the flat drawing. Real leads need bend room in front of those plugs. Fit the bottom plug first, bring the higher leads forward and check access to every nut. No three-dimensional cable fit is implied.

| Pair | Compact observation | Play observation | Proposed challenge |
| --- | --- | --- | --- |
| P086 Core | FLOOR and ROOF share an end line, SOFT starts 27 mm lower | SOFT drops another 7 mm relative to the pair | Locate both limits without looking |
| P086 A | BAND clears the lever sweep by 0.115 mm | OUT remains visible below the lower lever | Check both words past the installed washer |
| P086 B | FOLLOW sits between black KEY and red MASK | FOLLOW has just 0.198 mm to the plugged silhouette | Repatch the middle cable without brushing FLOOR |
| P087 Core | The timing knobs span 20 mm across | They span 24 mm down one column | Compare a horizontal grip with a vertical one |
| P087 A | ATK and REL flank the lower switch beside EDGE | The switch is below BIAS and clear of both strips | Follow a release without catching the left strip |
| P087 B | HIT leaves the row, its cable runs between IN and SENSE | HIT sits opposite the low THR knob | Displace the HIT lead slightly and read both inputs again |
| P088 Core | MAKE sits above SLOW | MAKE is alone below SQUASH | Try the release pair and read back both setup knobs |
| P088 A | CLEAR divides the inputs and outputs | CLEAR is third from the top | Reach CLEAR with the slow recovery hand parked |
| P088 B | FAST and LOWCUT leave 0.252 mm between grips | The corresponding knobs occupy separate heights | Repeat at low light and compare all five pointer positions |
| P089 Core | TILT shows its tick above both band jacks | Left leads stay away from the upper index | Return from both directions and read WIN |
| P089 A | CENTRE and MID share an axis | CENTRE sits outside the upper pair | Check that reaching in from the edge leaves TILT alone |
| P089 B | LATCH precedes the level outputs | LATCH reads beside the upper part of the bank | Hold a pair and reach the vote from above |
| P090 Core | ACTIVE clears the EXTRA plug after reducing the stagger | BLANK is exposed on the far right | Check the low stop with all plugs fitted |
| P090 A | LOCK lands below the left control column | The CV cable is several columns away from BLANK | Swing LOCK toward the slots at minimum time |
| P090 B | FALL sits between the starts of the two tracks | Both switch ends are below FLOOR | Distinguish the switch name from the lower FALL state |

Two discarded trials show why a straight-lead pass alone is weak. On P087-B the clock cable at x = 10.3 mm covered part of SENSE. Even x = 9.25 still failed. At x = 8.9 its edges at 6.9 and 10.9 clear the IN and SENSE ink by only 0.171 and 0.149 mm respectively. Reject that arrangement for a patch where the cable cannot stay in this lane. On P088-B the attempted 30 mm vertical offset from FAST to SQUASH left −0.6 mm between their rear rectangles. At 31 mm the rectangles clear by 0.4 mm against the 0.1 mm requirement. Both still need samples.

## Browser checks

Local Chromium 156.0.8078.79, light and dark. The unchanged Graphite references were the built /docs/panels/ and /docs/project/ pages. Captures stayed outside the project.

* At /compare/ each version switched through four views at 1440 × 900 and 390 × 844. Both candidates and all 15 existing 3U examples were 514 px high at 4 px/mm. Each print sheet was 600 px high with a 50 mm reference. Keyboard focus was visible, the selected fragment survived reload and the rail scrolled horizontally without page overflow. Checked both counterexamples beside the original bare views. The synthetic comparison run separately exposed its expected cable warnings for P001, P061, P106 and P130.
* A disposable two-group build used the existing compiler with D01 and D18 as its local input pair. The 10 study routes and 240 drawings passed the export check. On /docs/prototype/ and p086/ through p090/ underneath it, tested 1440 × 900, 390 × 844, 800 × 900 and 801 × 900. Loaded A on Play, moved through B and Core and reloaded B on Compact. The selected front comes first. Checking the image by its own layout name gave the expected width × 4 within 0.1 px and a height of 514 px throughout. No page overflow or script errors. Compared phone, desktop and breakpoint captures. The report moved below the rail at 800 px, beside it at 801 px. The phone rail preserved the scale and allowed the wider panel to scroll into view.
* An unchanged D01/D22 pilot build separately exercised the shared navigation, filters, no matches and reset, selected set, downloads, links, keyboard access, zoom, history, mobile layout and missing drawing behavior. Both disposable builds retained the two allowlisted R01 link findings. No live route change or deployment.

The paper test is still required. Print at 100% with fitting disabled, measure each reference, fit mock plugs and adjacent panels, then run the challenge for each pair. Check brightness, tilt, alignment and glare after releasing the controls. Discard a width if the grip changes a neighbouring setting, a cord hides a label or a terminal cannot be reached without unplugging another.
