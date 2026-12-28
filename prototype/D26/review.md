# Travel · reading the panels at scale

**Author review by Codex. Independent visual review pending.** The [ledger](choices.md) links every pair, patch and margin table. The original comparison used the drawings and records in `76913173959efc38f237d45a2c4584374273f763`, based on `2bd19e99f3d0ec2632e1fe96efbfa955e9a1c7c6`. Browser capture began with the proposed files in the working tree over `c9fe6355fc23376655dec215166b778ee13bce0a`. The proposal remains on physical hold.

## Numbered Remainder review

The revised drawings and records are in `673ae7faa2081a68f8a8248bbeeb7aa2ae9e178e` on integration base `db56421ca1c980e87956bc3c9cf3fe5285648fb7`. Both layouts now carry the shared STEP setting on Core, A and B. The title, STEP names, openings and control positions stay in place. Each dial gains 1 through 5 clockwise. Read the dial once the hand is clear.

The six fronts reproduce all 18 original numbered bare, plugged and print drawings byte for byte, including a single scale description per drawing. The seven numeric checks for each front match the separate proof measurements. Across Travel, all 30 cuts, proposed widths and 104 narrower rejections are unchanged. The 0.1 mm grip gap at CLK and RST on Compact A and B still warrants a stiff-lead trial.

The repeat build with D22 and D26 verified 240 drawings, including all 18 numbered Remainder files, against the authored sources. On `/docs/prototype/p129/`, the earlier A Compact and Play plugged capture showed a pointer without counts. At the same 4 px/mm the updated pair shows the five numbers around each pointer. The browser checks covered Core, A and B in both themes at 390, 800, 801 and 1440 px. The comparison rail scrolled inside the page with no page overflow. The bare and plugged images fetched by the built route matched their proof bytes. The stagger in Compact separates the dials vertically. Play gives the eye a straight row. Treat the displayed pointers as illustrations until the electrical span and hysteresis have been checked.

## Drawing review

At 4 px/mm, compare both banks against the same 15 reference fronts. Trace the lamp row first, then read the switch or dial in both directions. Check the command path again after fitting the simulated leads. Reset the view between instruments. These observations cover Core, A and B on both sides of each comparison.

| Pair | Expected | Observed on screen and remaining risk |
| --- | --- | --- |
| Pendulum | Identify the last direction while changing two stops | L and R stay between the bank and sockets in Compact and below the bank in Play. The KICK input and BOUNCE output stay on the correct side of the colour change. Compact's V and TURN names sit close together. Check on a real print before accepting a fast two-stop edit. |
| Bookmark | Read all six anchors with the command pair occupied | CALL and BACK stay together. AUTO takes the third upper socket and MAIN the far right lower socket on their respective Compact decks. Play gives the anchors a separate horizon. A bent upper cable could hide BACK. |
| Treadle | Keep WIDTH and V5 clear over the whole travel | The Compact FOOT lead falls below the row, with BRAKE or DRIVE starting the lower deck. Play takes the bundle to the left. Check the approach to the raised V5 with a real plug boot. |
| Remainder | Read all five settings after lifting the fingers | The standard numbered views keep STEP3 aligned with V3. The stagger requires a second glance between rows. Play separates the digits along one line. FILL and COUNT each bring Compact to seven plugs with only 0.1 mm nominal grip gap. Check the pointer against each number after releasing the knob. |
| Cut Map | Keep all seven breaks in gaps, including beside lowered V4 | The break sits between the slots on both fronts. SEL and LAST remain readable with ONCE added. REV sits below the gaps in B. Check the isolated Compact lever against the clock lead and the neighbouring module. |

The register, per-instance front ledgers and circuit controls agree on 277 roles. Both layouts keep every role. The drawings use the same functional paths and named finger pairs. The common screen reproduced all 120 standard SVGs, 104 narrower trials and zero generator errors. The straight-lead model flagged no obscured control legends. Some hanging cords cross the module name at the foot of Compact. A real lead can bend over a port name.

In the first numbered Remainder trial, clearing the contour field damaged a STEP legend. The revised proof checks coverage of the original glyphs as well as thin ink and cut margin. The 13 HP proof leaves 0.9922 mm to the closest existing legend and 1.6831 mm to the panel edge. The [Remainder comparison](P129-Core/README.md) uses the shared STEP renderer for all six layouts. Separate proofs retain the original drawing method for comparison.

## Browser checks

Chromium 151.0.7922.173 in both light and dark. Viewports were 1440 × 900, 390 × 844 and 800 and 801 × 900. Screenshots were compared locally. The routes below refer to disposable builds.

| Route and fixture | Check and result |
| --- | --- |
| `/compare/` with D26 | Both candidates and 15 references measured 514 px high at 4 px/mm. All 15 pairs loaded in bare, cut, plugged and print at desktop. P126-B, P127-A, P128-Core, P129-A and P130-B repeated at the smaller widths. Arrow scrolling moved the focused rail and the page stayed within the viewport. The original review loaded the supplemental Remainder proofs in the same desktop frames. The repeat uses the ordinary comparison controls to load the shared artwork directly. |
| `/compare/` with the synthetic set | At desktop and phone sizes P001-A, P061-Core, P106-Core and P130-B showed the expected warning text. P106's covered outputs make a useful negative control. The comparison can show a warning even when a cable is drawn translucent. |
| `/docs/panels/`, `/docs/project/`, `/docs/prototype/` | Compared the existing panel viewer and module index against the prototype index and detail. Matching Graphite tokens and text contrast above 4.5 to 1. Light foreground/background RGB 58,65,70 / 242,243,242. Dark 211,213,217 / 36,38,41. Filters stacked at phone width. No page overflow. |
| `/docs/prototype/p126/` through `/docs/prototype/p130/` | Local compiler sample with D22 and D26, 30 alternatives and 240 verified master drawings. At desktop, opened B Play with `?variant=B&layout=Play&compare=variants&scale=4&view=plugged`, then changed to A Compact paired layouts, reloaded and selected Core cutouts. Three, two and two drawings loaded at 514 px height respectively. Focus stayed on Front after changing it. Repeated P130 across the smaller widths. At 800 the report stacked below the rail and at 801 it sat beside it. Large plates scroll within the rail. No page errors. |
| Standard pilot build with D01 and D22 | Exercised keyboard and mobile navigation, filter reset and no matches, selection totals and changes, history, version and component links, downloads, open questions and missing drawings. The print probe measured 485.66 CSS px for 128.5 mm and 188.97 px for the 50 mm line. |

Print the linked sheets at 100% with fitting disabled. The sheet height was 600 px on the comparison screen and 566.93 CSS px under print emulation for 150 mm. Reject any physical print whose reference does not measure 50 mm. No printer, patch, switch, dial, finger or bench result has been observed.
