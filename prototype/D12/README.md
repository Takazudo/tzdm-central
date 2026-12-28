# Five ways to move through a note

Try **Rotating Ellipse** for two sweeps that keep moving together, **Spring Return** for a bend with inertia or **Crest Relay** to hear two voices take turns. **Landing Vibrato** changes the motion as a note ages. **Reversible Contour** lets the player stop time and retrace a shape.

**Physical development on hold.** These are playing proposals and calculations. No hand, paper, clearance, assembly or bench test has been performed. Each link opens a listening task, two sets of drawings, a parts cross-check and the narrower trials. A and B change Core independently.

## Choose a front

Compact is the narrower passing arrangement in each comparison. Play puts the cables on the left and gives the moving hand more space. The two last columns give the smallest simultaneous grip gaps in mm, before deducting the required 0.10 mm. Front counts include the controls and sockets for one instrument. The same parts serve either front.

| Instrument | Version | Front | Compact HP | Play HP | Compact limiting pair and gap | Play limiting pair and gap |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Rotating Ellipse | [P056-Core](P056-Core/README.md) | 9 | 8 | 13 | HEIGHT / WIDTH 1.800 | HEIGHT / WIDTH 4.000 |
| Rotating Ellipse | [P056-A](P056-A/README.md) | 10 | 8 | 13 | HEIGHT / WIDTH 1.800 | HEIGHT / WIDTH 4.000 |
| Rotating Ellipse | [P056-B](P056-B/README.md) | 10 | 8 | 13 | HEIGHT / WIDTH 1.800 | HEIGHT / WIDTH 4.000 |
| Spring Return | [P057-Core](P057-Core/README.md) | 9 | 8 | 14 | DAMP / RATE 1.800 | DAMP / RATE 5.000 |
| Spring Return | [P057-A](P057-A/README.md) | 10 | 8 | 14 | DAMP / RATE 1.800 | DAMP / RATE 5.000 |
| Spring Return | [P057-B](P057-B/README.md) | 11 | 9 | 17 | DAMP / RATE 0.200 | KICK / WALL 4.000 |
| Crest Relay | [P058-Core](P058-Core/README.md) | 9 | 7 | 14 | RATEA / RATEB 0.256 | RATEA / RATEB 5.000 |
| Crest Relay | [P058-A](P058-A/README.md) | 10 | 7 | 14 | RATEA / RATEB 0.256 | ROUND / LEAD 4.057 |
| Crest Relay | [P058-B](P058-B/README.md) | 10 | 7 | 14 | OPPOSE / PLAY 0.120 | RATEA / RATEB 5.000 |
| Landing Vibrato | [P059-Core](P059-Core/README.md) | 10 | 9 | 17 | FAST / SLOW 0.300 | FAST / SLOW 4.000 |
| Landing Vibrato | [P059-A](P059-A/README.md) | 12 | 12 | 19 | FAST / SLOW 0.300 | OPEN / TAIL 2.000 |
| Landing Vibrato | [P059-B](P059-B/README.md) | 11 | 12 | 19 | FAST / SLOW 0.300 | FAST / SLOW 4.000 |
| Reversible Contour | [P060-Core](P060-Core/README.md) | 10 | 8 | 14 | KNEE / PEAK 1.500 | DRIVE / BRAKE 5.000 |
| Reversible Contour | [P060-A](P060-A/README.md) | 11 | 9 | 16 | DRIVE / BACK 0.301 | DRIVE / BRAKE 5.000 |
| Reversible Contour | [P060-B](P060-B/README.md) | 11 | 8 | 16 | DRIVE / TURN 0.240 | DRIVE / TURN 4.500 |

## Where the leads go

Compact staggers two rows of sockets near the foot of the panel. The rows are 18 mm apart except on Reversible Contour A and B, where they are 15 mm apart. Fit the red output row first and feed black inputs from above the row. Lead strain then starts below the hands. Play uses a vertical stack like SH, with 17.5–25 mm between like sockets and another 3 mm at the change of direction. A name to the right of the stack belongs to the next socket down. Fan upper leads to the left, clear of the rack neighbour. Check the straight drop and the dressed bundle separately. Cables can cross each other and the module title in projection.

Use MIX4’s uninterrupted row for gestures that travel together. Keep a shared reference height like the VCF depth and CV columns when one setting explains another. On Spring Return the DAMP and FORCE hand positions occupy the right side, like the control pairs on SEL-V. The paired drive and brake on Contour instead borrow AR’s opposed targets. Play moves them above the whole shape bank. Moving both knobs to the left beside the plugs would put the lead bundle beside the stationary hand.

**Rule for the next study.** Give related faders a common stop line and mark a change of function by shifting the next stop line. Keep the rate pair together on Crest Relay and offset OVER. The small 4 mm step costs no extra column and the 26 mm Play step makes a stronger cue. Test with one finger at each stop. This cue fails for Landing Vibrato B if RATE is paired with FAST by name. RATE sets a duration, so it shares the lower line with SPAN. Height alone cannot explain that distinction. Compare the RAMP trace while changing one duration at a time.

**Cable limit.** A good finger gap can still hide a name or make a patch hard to change. Crest Relay B has 0.12 mm between Ø10 input plugs on Compact. A vertical Ø4 lead from RESET would overlap the A plug in projection by 2 + 5 − (9.80 − 5.08) = 2.28 mm. PLAY over B and OPPOSE over PASS give 2.27 and 2.24 mm respectively. Moving the PASS name right by 0.85 mm leaves 0.298 mm to the OPPOSE lead. Fit the three outputs first and bring the upper leads forward over their bodies. Use Play for live cable swaps. Try six opaque cords before accepting Compact even for a fixed patch. Reject it if strain pulls a lead over a name, dislodges a plug or obstructs ROUND. The drawing cannot establish the depth of a bend or how easily a plug can be removed.

## How the widths were screened

The [common tool](../panel-tools/README.md) starts at the first whole HP whose proposed usable rectangle can contain the summed body areas. That optimistic bound ignores gaps. For each of the 55 narrower trials in the current comparison it keeps every part full size and contracts the horizontal coordinates of the Compact grouping. Each guide lists every intervening whole HP, including odd widths, and the worst failed pair. Widths outside the [project](../../doc/src/content/docs/architecture/dimensions.mdx) and [table](../panel-tools/widths.py) values use 5.08 mm per HP less 0.40 mm and require strip confirmation. Play is kept as a deliberately roomier alternative. The result is specific to these gestures and banks. Other arrangements could be narrower.

The [first trials](initial-trials.json) preserve the 60 rejected contractions from `3888fbf48be2052e3aa5946a8df74a3dc0784cfb`. A failed contraction describes one arrangement. Repositioning RATEB rescued 7 HP on Crest Relay Core and A. B also needed a different socket stagger and a shifted PASS label. Lowering the input row let BACK and TURN sit deeper between the dial grips on Reversible Contour A and B, saving one HP each. The five updated guides show both sets of failures. The other ten instruments retain 40 of the original trials. The [test](test.py) replays the complete original set.

A second check uses the actual finger radii. Two simultaneous knobs on one baseline require 9.05 + 18.10 + 9.05 = 36.20 mm, wider than 7 HP at 35.16 mm. Four overlapping fader strokes require 2 × 5.55 + 3 × 11.10 = 44.40 mm. Five require 55.50 mm, just beyond the proposed 55.48 mm at 11 HP. Every comparison keeps the vertical strokes overlapping in Compact. No use of MIX4’s exceptional 9.6 mm pitch or restricted plug diameter.

## Read the drawings

- Use the [central artwork](../../panels/panel_art.py), logo and Jost Bold with normal 2.4 mm names and the master’s switch sizes. Black anodized aluminium is 1.5 mm thick with one white print. Ground the panel and isolate all other nets. Keep 0.6 mm to the edge and the 0.15 mm feature floor. Each cut view shares its metal outline with the bare artwork. Print the sheet at 100% without fitting and measure the 50 mm bar before using it for a reach trial.
- The overlay shows the body envelopes in cyan, finger travel in amber and red lamp positions at the limits and middle of each slot. Ø10 plugs use black input and red output nuts. A grey lead is translucent in the drawing and opaque in the label test. The contour follows selected causal paths in the [circuit studies](../C12/README.md). The full diagram remains the authority for branching and feedback.
- Assume 10 mm setback and 109.8 mm support height with 0.1 mm side insets. Allow 0.05 mm per obstacle and at least 12 mm between supporting jack shoulders. Check the asymmetric bodies, cut webs and swept Ø6 mounting heads. Test Ø12 knob rotation inside a 9 mm pinch radius, fader fingers of radius 5.5 mm over ±15.25 mm, and toggle fingers of radius 4.5 mm over ±3.2 mm. Keep 0.1 mm between grips, 105 mm maximum paired span and a flush neighbour at each seam. Check actual caps and hands separately.
- [PTL30-10R0-103B2](../../doc/src/content/docs/architecture/dimensions.mdx) uses the full 3 × 38 mm slot. Alternate bodies across each bank. At 0° use high end 3 and low end 1. Exchange the ends at 180°. Wiper 2 stays put, B is positive, E negative and dummy L isolated. Up increases each setting. Verify brightness, polarity and travel with a sample. No small bare shafts are used. The 28.7 mm midpoint rule for a lower small pot still leaves room here, with the nearest aligned dial below a fader at least 33 mm from its midpoint.
- The [front manifest](../C12/interfaces.json) maps 51 Bourns faders, 16 continuous PTV09A-4025F-B104 knobs, 12 PTV09A-4225F-B103 centre clicks, 3 Dailywell 2MS1T1B1M2QES-5 switches and 71 HOAUC HYCW-PJ301CM-146B sockets across mutually exclusive choices. Only LEAN, FORCE, SKEW and DRIVE carry signed ticks. Verify the zero at each click. Confirm jack drawing identity, washers, thread engagement, ground, knob seating, throw direction, 1.4 mm switch spacer and both legends before physical acceptance. Supplier codes identify proposals only.

## Inspect and reproduce

Start with the [drawing review](review.md) and the [comparison harness](../panel-tools/README.md#local-review). Add `--design-dir prototype/D12` to the collection command in a fresh private directory. Inspect the four views beside all fifteen 3U references. [Playing notes](playing.py), [geometry](fronts.py) and [assembly of the guides](build.py) drive the records and drawings. Run from the repository root with the panel workflow dependencies.

```sh
python3 -m prototype.D12.build
python3 -m prototype.D12.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D12
```
