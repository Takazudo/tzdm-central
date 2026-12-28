# Tone source drawing review

Writer review by Codex of the drawings at `2675dc2fffbd308ce62318004767b4d9cb0bc104` against the circuits and renderer at `c6941d80d253035ca7aa54248265aced64b1f5fd`. Independent review, paper measurements, listening and physical tests remain open. See [each arrangement and limiting pair](choices.md).

The fifteen pairs cover 188 controls and sockets, 72 narrower trials and 120 SVGs. The individual check compared interface fields, installed quantities and instances, finish counts, paths, names, signs, switch states, geometry, bytes and rejected widths. No generator errors or ink under the vertical cable model appeared on those fronts. After the [source correction](https://github.com/Takazudo/tzdm-central/pull/238), only the circuit digest changed in each design record. All 120 drawings and 15 width histories remain byte-identical to `ee675bc6dbe0c8d51f931c0b84fe43835128f1dd`.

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

The earlier 115-page Graphite build at `499e2dc60b581d6f4444c25224964b96a2371773` supplied the styles and references for the [local comparison](../panel-tools/README.md#local-review) using `--design-dir prototype/D06`. Chromium 156.0.8078.79 ran all fifteen keys and four views at 1440 × 900 and 390 × 844 in light and dark. The two panels and fifteen bare references each measured 514 CSS px at 4 px/mm. The sheets measured 600 px. All 30 print outlines and 50 mm bars matched nominal CSS dimensions within 0.03 mm. Print media yielded a 150 mm sheet height. A printer can still change scale.

The stage scrolled horizontally inside the page. The document stayed within the viewport and Tab showed focus. The P029-B plugged deep link survived reload. Changes of key and view drew the corresponding pair. Screens compared with `/docs/panels/` and `/docs/project/` kept the reference height and Graphite colours. Both mobile sidebars opened and back navigation restored P030-B. The separate synthetic suite passed its warning, print and navigation cases on P001, P061, P106 and P130.

### Integrated reading check

A local 121-page Graphite build used the site compiler for the five tone sources alone. At `/docs/prototype/` and `/docs/prototype/p026/` through `p030/`, Chromium 156 compared the same desktop and phone sizes and themes against the panels and project pages. Page width stayed within the viewport. Keyboard focus, mobile navigation, filters, no matches, reset, set exports, part links, reload and return worked. The selected P026-A Play and P029-Core Compact pair totalled 24 HP and 428 proposed parts. The wider comparisons scrolled within the viewer.

All 30 plugged fronts measured 514 CSS px high at 4 px/mm. At 800 px wide the P029-B three-way view fit at 3.1 px/mm, so setting scroll to zero there did not test a manual move. At 4 px/mm the stage overflowed and kept the manual position across the 800 and 801 px boundary. The selected Play front stayed in view on fresh navigation. The print outline measured 485.66 CSS px high and the 50 mm bar measured 188.97 CSS px in print media. Paper scale still needs a ruler.

Each version now shows its own recommendation under “When to choose it”. The playing guide stops before the drawing links. On P030-A the guide defers physical use because the calculated degraded-rail reserve is 8.072144% against a proposed 20% target. All 2,767 grouped lines across the alternatives still need assembly decisions.

All 151 local downloads matched their staged bytes, including the index, 15 parts tables, 15 records and 120 drawings. Across the records, 45 internal references and 11 metadata-only citations retained no public URL. On P029-A the unavailable switch source remained plain text and the permitted mirror remained a link in both themes at 390, 800, 801 and 1440 px. The export check rejected adding a URL to either withheld class or removing the mirror link. Full collection review remains open.
