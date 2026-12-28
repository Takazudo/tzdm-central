# Step memory · panel review

**Writer review by Codex. Independent review still required.** The drawing set at `ed45fd55be84f39baf0668cccc64af3aade04da5` uses the circuit and tools at `8216e14f6ea4f4aa06d614aa335ad93e97247872`. Each record pins its own circuit digest. Changing a switch legend requires a new review of the affected circuit and both drawings.

## What is covered

All fifteen circuits agree with their proposed front roles and quantities, including the knobs, nut colours, washers and switch accessories. The 199 control assignments across alternatives consist of 93 HOAUC HYCW-PJ301CM-146B jacks, 63 Bourns PTL30-10R0-103B2 sliders, 23 Bourns PTV09A-4025F-B104 continuous pots, 13 Bourns PTV09A-4225F-B103 signed pots and seven Dailywell 2MS1T1B1M2QES-5 toggles. These are comparison counts. Use only one circuit's linked population at a time. Supplier references and evidence gaps remain in [C01](../C01/README.md).

The generator returned zero errors across 30 fronts. The [individual check](test.py) reproduced all 120 SVGs and 78 narrower rejections. The previous eleven pairs retained all 88 files byte for byte and all 60 rejections. The shared D01 check accepted 15 versions. No straight Ø4 mm lead masked a control legend in the opaque ink check. Leads still cross parts of the bottom title and could bend over a control in use.

The two drawings of each lever preserve the reviewed upper open and lower grounded positions. These are HIT and TIE on the four departing steps, LOOP and ONCE for launch, STAY and HOME for a limit and NORM and MIRROR for a descent. The check reads both positions from the generated label list. Lever orientation and 1.65 mm type still need a physical check.

## Compare the two fronts

Use the [local review instructions](../panel-tools/README.md#local-review) with `--design-dir prototype/D01`. Start at `/compare/#key=P001-Core&view=plugged`. Replace the key with each row below. Check both layouts against the fifteen reference panels, then switch between Bare, Cutouts, Plugged and Scale print. Print at 100% only after the physical hold is lifted and check the 50 mm bar before judging physical reach.

| Key | Expected gesture or hazard | Observed in the paired drawings |
| --- | --- | --- |
| P001-Core | Hold LV2 through a change of length | LEN2 remains below LV2 in both. Alternating lengths open a route between the top knobs. Compact puts the five plugs exactly at the grip threshold. |
| P001-A | Find the tie belonging to LV2 | Alternating ends keep the second lever above the fader on Compact. Odd switch names sit below their states. Play makes all four HIT and TIE pairs readable along one row. |
| P001-B | Follow a launch to its last level | On Compact the initial cue leads covered RESET and ENTER. Staggering the sockets and shifting both lower names 1.25 mm right cleared them. Play lines ONCE up with START at the left. |
| P002-Core | Move from A3 to B1 | The lower start of B is visible on Compact. GLIDE splits the level bank on Play. The split changes both hand travel and trigger position. |
| P002-A | Separate LOCK from GLIDE | The two dials sit above opposite phrases on Compact. The lower dial on Play points to LOST. The seven bottom plugs need a real removal test. |
| P002-B | Compare the two saved notes | CVA and CVB are adjacent on Compact. On Play the outside pairs combine each request with its saved voice. The shared CV stays distinct. |
| P003-Core | Ride the end weights in opposition | All four slots line up with their own Q. Compact threads upper cords between Q names. The Play inputs occupy a separate left column. |
| P003-A | Compare feedback amount and mix level | RETURN is over the new write on Compact and over its source on Play. LEVEL swaps sides. All four weights still follow the same order. |
| P003-B | Locate the first resumed pulse | Moving the Compact THAW name 1 mm right cleared the SUM lead. Play puts FREEZE and THAW at opposite corners. Check both insertion orders with real cords. |
| P004-Core | Centre the last interval five times | All three ticks and signs remain visible. The 8 HP grip model meets the threshold exactly at INC2 and SPAN. The horizontal Play row removes that adjacency. |
| P004-A | Read the return state without losing the third zero | Compact has two HOME legends on the left. The lower one belongs to the lever. Play puts SPAN between the two controls. Both keep the three signed ticks clear. |
| P004-B | Reach DEPTH and INC3 together | The fourth tick sits below SPAN on Compact and above INC3 on Play. Staggered input and output rows keep the ADD lead off the CV legend. |
| P005-Core | Read zero with BAND5 at full travel | The tick sits above the high pair on Compact and beside the bank on Play. HYST has no signed marks. |
| P005-A | Find MIRROR while following BAND5 | The direction switch and SHIFT bookend the upper Compact row. On Play the right column ends with FALL over TOP. The high band and the SHIFT tick remain distinct. |
| P005-B | Repatch CLOCK without losing the scan | Two black jacks start the lower row. The last two faders retain their names and unobstructed strokes on both panels. |

A second search moved Compact's outer LEN dials inward by 0.7 mm and adjusted jack spacing independently of fader spacing. This took Dwell from 11 to 10 HP. The same separation of constraints took Split from 15, 15 and 17 HP to 14, 14 and 16 HP. In Stair B the first 10 HP input row put cables across all three output names. Interleaving the rows and keeping DEPTH below SPAN allowed clear lettering at 9 and then 8 HP. All five revised choices were redrawn and checked again. No universal lower limit follows from a failed horizontal squeeze.

The Ø10 plug model leaves 0.10 mm between CLK and RESET on Compact Dwell Core and B. On all three Compact Stair panels the same 0.10 mm remains between the INC2 grip and SPAN stroke. The 0.05 mm allowance per side consumes this entire gap. The five cases remain on physical hold even though they meet the numerical test. See the [comparison ledger](README.md#fitted-proposals) for the other pairs.

## Browser checks

The local Graphite build contained 115 pages. Chromium 156.0.8078.79 ran the panel harness at 1440 × 900 and 390 × 844 in both light and dark. The two candidates and all fifteen existing 3U references measured 514 CSS px high at 4 px/mm. The 150 mm print sheets measured 600 px in screen mode. The panel outline, width and reference bar in all 30 print files were within 0.03 mm of their nominal CSS equivalents. No printer measurement was made.

The comparison scrolled inside its focusable stage without increasing document width. The hash survived reload. Keyboard focus remained visible, changing versions and views loaded the corresponding two drawings, and the links to `/docs/panels/` and `/docs/project/` returned to the selected pair. The existing sidebars opened at mobile width. The earlier synthetic harness check on the unchanged viewer also reproduced the expected hidden-label warnings on P001, P061, P106 and P130. The product and synthetic sets were reviewed separately.

This data change adds no browser routes or breakpoints. The checked base has no built `/docs/prototype/` route or instrument detail pages. Their filtering, selection, exports, component links and integrated visual acceptance remain open for the site integration.
