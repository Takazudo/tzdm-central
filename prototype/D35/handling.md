# Resonators · hand positions and cable routes

The first candidate reused 17 pairs of physical layouts for 90 options. Removing the legends exposed the repetition. The revised [hand plans](gestures.py) specify a response control for each option, a thumb side, a stroke height and a choice of finger positions. See each comparison for the exact coordinates, a two-control rejection test and the nearest failed narrower arrangements. These trials exclude specific placements. They do not establish the smallest possible packing.

## How to read the plans

Each row in the table in gestures.py reads Core, A, B. A through I put the Compact thumb on the left, J through R on the right. Within each set of nine, three high strokes, three middle and three low each admit three different response positions. The tuner remains at the head of the finger column. The response control gets the closest remaining seat to the fader centre in that column. A spare control can therefore go above or below it. Find the matching option by its pair of names in study.json and check the printed grouping in its comparison.

On 6 HP the three jack shoulders make a shallow V under that hand. Wider Compact options put the plugs down the outside of the thumb, with labels facing inward beyond the falling leads. For Play the sliding hand changes sides. The response hand reaches diagonally across the open middle from the reference or setup controls. Stroke height reverses high and low. A straight lower rail takes the leads down away from the sweep. With four inputs, OUT rises 8 mm above the rail to distinguish it from a fourth source and any second return. On the column version four sources use an 18 mm pitch. The output gets the last seat if alone or the penultimate seat if paired.

## Same width, different movement

All four Core examples use 6 and 9 HP. Coordinates below give the slider centre and its live partner in mm from the upper left. Handedness changes the working reach relative to a fixed left-to-right cable order.

| Study | Compact | Play | Reason to try the grip |
| --- | --- | --- | --- |
| P173 | BEND (6,36) and TIP (20.9,39) | BEND (39.32,64) and TIP (22.32,36) | Set upper-mode attack over the pitch lead. Leave DEC low for the tail. |
| P178 | LINK (24,51) and DIFF (9.1,49) | LINK (6,51) and DIFF (23,52) | Keep both hands level for a fine sweep across unison at different coupling. |
| P194 | GIVE (24,36) and STEP (9.1,39) | GIVE (6,64) and STEP (23,36) | Select the destination above the clock while transferring with the opposite hand. |
| P199 | GAP (24,36) and PAPER (9.1,60) | GAP (6,64) and PAPER (23,75) | Drop the pitch hand toward the near-contact end of the stroke before backing off. |

## Regression and limits

Run `python3 -B -m prototype.D35.diversity` from the repository root after regenerating all six groups. Discard control IDs, ordering, part types and width. Translate each front to the origin and scale each axis independently to occupy 30 × 90 mm. For each equal-count pair take the greatest distance from a centre to its nearest counterpart in either direction (symmetric Hausdorff distance). Different counts already rule out identical cuts. Translation, positive axis rescaling or renaming alone give zero. Reflection changes the working hand and is retained. The 4 mm screening threshold on this common field is an author choice to exclude small shifts. The closest pair measured 6 mm, P173-B and P185-B Compact. This is a similarity screen, independent of physical clearances in the original coordinates.

The first revised P200 Compact trial let FREE overlap the CATCH opening. Pulling FREE 0.9 mm toward the column recovered the print gap. Inspect the plugged image again if the lead angle changes. Likewise keep the TILT inset at P196-A. The separate generator and shared checks cover physical envelopes and marks at real dimensions. See each group's review.md for the revised image pass and review-first.md for earlier observations. Reject a layout if a held lead rides on the illuminated grip or obscures an adjacent control during the paired action. Physical, paper, bench and listening tests NOT RUN.
