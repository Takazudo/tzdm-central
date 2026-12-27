# Tone source drawing review

Writer review by Codex of the drawings at `f5ad38d6d1e22f2aeb78071df210ff0fbfa50db3` against the circuits and renderer at `499e2dc60b581d6f4444c25224964b96a2371773`. Independent review, paper measurements, listening and physical tests remain open. See [each arrangement and limiting pair](choices.md).

The fifteen pairs cover 188 controls and sockets, 72 narrower trials and 120 SVGs. The individual check compared interface fields, installed quantities and instances, finish counts, paths, names, signs, switch states, geometry, bytes and rejected widths. No generator errors or ink under the vertical cable model appeared on those fronts. The twelve records and 96 drawings for P026, P027, P028 and P030 remain byte-identical to the earlier set at `52e5181abd596eb0fb391b028fd2864637256891`.

The [P029 circuit correction](https://github.com/Takazudo/tzdm-central/pull/205) preserves X3 as the switch name. All six fronts show 2X above the opening and 3X below. The upper open throw selects division by two. The lower grounded throw selects division by three. The closest swept clearance at the 2X lettering is 0.1725 mm, and the gap from the switch name is 0.7174 mm. Both exceed the 0.05 mm screen. Check whether a player reads X3 as the name when the lever points at 2X, especially at a standing angle.

For each P029 version the 9 HP trial puts the RANGE grip 0.4745 mm beyond the right edge. A straight row with the same order needs at least 4.55 mm at the left seam, 13.6 mm from the lever to CENTER, 18.1 mm between the two knobs and 9.05 mm at the right seam. That totals 45.30 mm against 45.32 mm available. The 0.02 mm left would have to absorb all extra spacing beyond the model. The 10 HP drawing gives 2 mm between both knob grips. The 14 HP alternative moves the lever below both knobs and frees the lower edge for the glide hand. These comparisons do not establish a global minimum.

## What to look for

Read each key at `/compare/#key=P028-B&view=plugged` by replacing P028-B. Compare Bare, Cutouts, Plugged and Scale print. These observations concern drawings only.

| Version | Intended test | What the two drawings show |
| --- | --- | --- |
| P026-Core | Cross two ratios with BOTH fixed | Compact puts the lever over the blend end. Play takes it higher, out of the line between the two ratio caps. The lower CV names sit between the four leads on Compact. |
| P026-A | Keep the skip lead outside the crossed hands | SKIP is at the bottom right of Compact and the bottom left of Play. Separate the SKIP and ROOT plugs by touch before trying a live change. |
| P026-B | Hold cross modulation while fading | BLEND and CROSS are close on Compact with 0.24 mm between grip envelopes. Play widens the gap and moves both modulation cords away. Check the lever above CROSS at full travel. |
| P027-Core | Extend the attack without losing pitch | The short stroke from TUNE down to ATTACK on Compact gets longer on Play. The last two red plugs move to the left, leaving the whole lower edge accessible. |
| P027-A | Replace the carrier without disturbing the vowel | A uniform 8 HP socket stagger put ink under leads. Moving the first two upper axes to 5.2 and 18.4 mm clears PITCH below. Play moves the INSERT name farther right to escape the vertical cable. |
| P027-B | Thin the launches during a sweep | The repeated ODD name and state flank ALL above the attack stroke. Confirm the selected end with a real lever. Play puts the lever higher and the sliders lower. |
| P028-Core | Read six equal intervals as one cycle | Both banks have five equal gaps. At 14 HP the 0.76 mm finger gap along the row leaves less room than Play. The two reference plugs sit below the bank on Compact. |
| P028-A | Reverse the scan while holding H4 | Both views separate MIRROR from the caps. The FWD ink is only 0.10485 mm from the swept silhouette against a 0.05 mm screen. Check legibility from an angle. |
| P028-B | Identify the overwritten slot | Compact fits the fourth knob by staggering its neighbours. Play puts the four controls on one baseline and WRITE above the monitors. Neither face indicates the active sector electrically. |
| P029-Core | Change harmonic while lowering GLIDE | Compact keeps X3 over GLIDE with both capture knobs to its right. Play puts the lever beside the stroke. Even at the upper stop, the lever and glide grips have 3.09 mm between them on Play. |
| P029-A | Follow live ERROR while holding the pitch | The lower black row ends with HOLD in Compact. The left column on Play puts HOLD just above the first red tap. Its lead misses both printed states. Check an angled cord entering from the right. |
| P029-B | Fold the wet voice while monitoring TRACK | Both layouts end with FOLD to the right of BLEND. The Play pair leaves 2.9 mm between finger envelopes. Its cable column separates TRACK from the hand changing FOLD. |
| P030-Core | Distinguish the coupling hand from a fourth oscillator | The three pitch stops line up while PULL starts later. The larger step on Play reads more clearly. Compact puts SUM in the row above the three individual signals. |
| P030-A | Keep the replacement lead clear of B | Compact groups all four red taps above the three black inputs. Play brings BREAK down the left beside ONE. The failed supply reserve still prevents physical acceptance. |
| P030-B | Change sign without breaking the ring | SPLIT and RING read left to right in both views. Their two cuts are close on Compact. The lowered PULL end on Play leaves more space below the paired switches. |

## Browser evidence

The 115-page Graphite build supplied the styles and references for the [local comparison](../panel-tools/README.md#local-review) using `--design-dir prototype/D06`. Chromium 156.0.8078.79 ran all fifteen keys and four views at 1440 × 900 and 390 × 844 in light and dark. The two panels and fifteen bare references each measured 514 CSS px at 4 px/mm. The sheets measured 600 px. All 30 print outlines and 50 mm bars matched nominal CSS dimensions within 0.03 mm. Print media yielded a 150 mm sheet height. A printer can still change scale.

The stage scrolled horizontally inside the page. The document stayed within the viewport and Tab showed focus. The P029-B plugged deep link survived reload. Changes of key and view drew the corresponding pair. Screens compared with `/docs/panels/` and `/docs/project/` kept the reference height and Graphite colours. Both mobile sidebars opened and back navigation restored P030-B. The separate synthetic suite passed its warning, print and navigation cases on P001, P061, P106 and P130.

There is no built `/docs/prototype/` or detail route at this revision and this study changes no site styles or breakpoints. Filters, selection, exports and integrated navigation still need site review.
