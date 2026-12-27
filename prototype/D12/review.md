# Following the hand across the drawings

Writer inspection of the artwork and guides at `84086026f07224cd098613183d98c18f449b3036` against the integration revision `8a2d0e810de7b4a03ea9c9b400cd2520347b48b8`. The [ledger](README.md) links each full set of margins and narrower trials. **Independent drawing review still required. Physical development on hold.** All references to grip, movement, light or sound describe a model or a proposed trial.

## At the same height

Open `/compare/#key=P056-Core&view=plugged` in the [local harness](../panel-tools/README.md#local-review). Substitute the version key from the first column. Look at Bare, Cutouts, Plugged and Scale print. Check each against the fifteen 3U fronts at 4 px/mm. The cutouts and bare views show the same placement and the plugged views show the C12 inputs and outputs in the order given in each guide. The local display shows 514 px of panel and 600 px of scale sheet. The observations below compare the actual rendered pairs. Test the same tasks again with opaque mock leads and both hands before choosing a physical width.

| Version | Look for | Observed on Compact and Play |
| --- | --- | --- |
| [P056-Core](P056-Core/README.md) | Find the two axes without taking RATE along | WIDTH and HEIGHT share their lower stop. RATE is just above the pair on Compact and well below on Play. The click stays over LEAN. |
| [P056-A](P056-A/README.md) | Distinguish a held reverse from a restart | The third black nut ends the upper row on Compact. On Play, REV sits immediately before the first red nut in the column. Both axis names remain visible. |
| [P056-B](P056-B/README.md) | Follow the extra mix without losing Y | DIAG ends the red row below SYNC on Compact. The last two names are offset to the right of the Play leads. Trace the short Y mark before pulling a cable. |
| [P057-Core](P057-Core/README.md) | Find signed zero with PUSH and VEL fitted | FORCE reads below the rightmost track in both. The PUSH cord starts below the signs on Compact and runs on the opposite side on Play. |
| [P057-A](P057-A/README.md) | Separate BRAKE from the continuous PUSH | Compact has three upper plugs. The BRAKE name sits above the right one. The Play stack leaves both FORCE and DAMP on the right. |
| [P057-B](P057-B/README.md) | Move the stop while striking | WALL ends the Compact row above HIT. Play puts it next to KICK. With the 11.2 mm Compact pitch the closest fingers have just 0.10 mm extra after tolerance. |
| [P058-Core](P058-Core/README.md) | Tell overlap from a third rate | The Compact short step and wider gap after RATEB break the row. The lower right Play slot is visually separate. PASS ends each output bank. |
| [P058-A](P058-A/README.md) | Read A above B at the lever | Both show LEAD above the two positions. The A legend is 0.05 mm from the swept silhouette, exactly the criterion in either arrangement. Check both lever extremes under side light. |
| [P058-B](P058-B/README.md) | Trace OPPOSE and both single-letter sends | The six Compact sockets interleave. The names clear the vertical shadows although the leads can cross the plugs in projection. Play puts OPPOSE third down. |
| [P059-Core](P059-Core/README.md) | Separate speeds from timing | The 5 mm Compact step becomes 24 mm on Play. The SKEW tick stays exposed under the speed bank and clear of TIME. |
| [P059-A](P059-A/README.md) | Identify the trigger edge before moving TAIL | TAIL sits above the switch in both. OFF is both the control name and the lower state. Read ON above the lever and OFF below. Check recognition without relying on the name. |
| [P059-B](P059-B/README.md) | Follow the split durations | Each has five slots. WAIT, RATE and SPAN share a line below FAST and SLOW. OPEN is absent in the lettering and control list. Play leaves DEPTH below WAIT. |
| [P060-Core](P060-Core/README.md) | Grab the right dial for the crossing | Only DRIVE has signs and a top tick. The two dials sit below the slots on Compact and above them on Play. END is separate from POS. |
| [P060-A](P060-A/README.md) | Leave room for BACK without spoiling the click | Compact dips BACK between the main grips. Its rear envelope clears HOME by 0.15 mm against 0.10 mm required. Play moves BACK above PEAK. Check the closely spaced HOME, BACK and MOVE names on Compact. |
| [P060-B](P060-B/README.md) | Find the turn lever without brushing DRIVE | Compact puts MAN and AUTO between the two grips, lower than their axes. Play moves both states to the far right. The signed mark stays with DRIVE. |

## Scale and interaction checks

- Chromium 156.0.8078.79 at 1440 × 900 and 390 × 844, light and dark. Each configuration exercised 15 comparisons in four views. Both candidates and all 15 references decoded at their expected heights. The comparison strip accepted keyboard scrolling without page overflow. Reload retained the selected key and view. No control legend intersected the opaque vertical cable model. The title at the bottom can sit under leads. Synthetic P061 exposed the expected UP warning and P106 exposed the covered gate labels.
- In print media all 30 individual sheets returned panel width and height and the 50 mm bar within 0.1 CSS px of the 96 px/in conversion. Check an actual ruler on an unfitted 100% print. The grey screws are full swept envelopes, and the three red marks on each slider are positions of one lamp.
- The 9 HP Crest Relay B draft passed a narrower screen and was replaced. The 8 HP version keeps all six sockets. A 112 mm centre for the last Play jack put its lower body edge 0.23 mm past the support. Reducing the step to 17.5 mm leaves that centre at 109.5 mm. The 9 HP Spring Return B and Landing Vibrato Core also replace wider first passes.
- The real panel heights in print media ranged from 485.652 to 485.663 CSS px. Bars ranged from 188.970 to 188.974 CSS px. P060-A’s HOME and BACK clearance is a separate support check and says nothing about the printed scale.

## Built route comparison

The collection is incomplete. I used the unchanged site compiler with D01 and D12 as the local two-group fixture in a disposable copy. The [standard pilot](../site/README.md) exercises D01 and D22 separately. No route registration or site files change in this study.

I compared the built `/docs/prototype/` index and `/docs/prototype/p056/` through `/docs/prototype/p060/` against `/docs/panels/` and `/docs/project/`. At 1440 × 900 and 390 × 844 in both themes, filtering for P059 left one instrument. On each detail page Core, A and B loaded their own two plugged views at the expected 4 px/mm widths and 514 px height. Choosing Play and reloading restored B and Play. The playing guide expanded with the matching gesture. No page errors or horizontal page overflow were observed.

The paired captures show the same Graphite chrome. On desktop the guide sits next to the rail. At phone width the labels wrap, controls stack above the rail and the wider drawing extends into horizontal scrolling. The five slots and lower timing names remain distinct on P059-B. P060-B shows the signed tick beside the recessed TURN position on Compact. The light and dark surfaces follow the existing foreground, background, muted and accent tokens. The stage keeps its own neutral surround.
