# Tone source drawing review

Writer review by Codex of the drawings at `e06532417dcd0c91f918a36658993bdf4d772e08` against the circuits and renderer at `94047ea3d3ae66c20e854680b38eccb01b64462f`. Independent recheck, paper measurements, listening and physical tests remain open. See [each arrangement and limiting pair](choices.md).

The fifteen pairs cover 188 controls and sockets, 64 narrower trials and 120 SVGs. The individual check compared interface fields, installed quantities and instances, finish counts, paths, names, signs, switch states, geometry, bytes and rejected widths. No generator errors or ink under the vertical cable model appeared on those fronts. All 15 circuit digests retain the [source correction](https://github.com/Takazudo/tzdm-central/pull/238). Compared with `159007eb8a7c793c534d8fa2dff13b4e75b202cd`, only the twelve views of P029 Compact changed among the drawings.

## Why Harmonic Lock is narrower

The [P029 circuit correction](https://github.com/Takazudo/tzdm-central/pull/205) preserves X3 as the switch name. All six fronts show 2X above the opening and 3X below. The upper open throw selects division by two. The lower grounded throw selects division by three. The closest swept clearance at the 2X lettering is 0.1725 mm, and the gap from the switch name is 0.7174 mm. Both exceed the 0.05 mm screen. Check whether a player reads X3 as the name when the lever points at 2X, especially at a standing angle.

The old straight row at 9 HP pushed RANGE 0.4745 mm past the seam. Independent review found a stagger that fits. All three versions passed the renderer with CENTER at (17.6, 18), RANGE at (36, 23) and X3 at (5, 28) mm. The remaining axes kept their heights from the 10 HP layout and moved to `5.5 + (x − 5.5) × 34.32 / 39.5`, rounded to 0.001 mm. The closest grip gap was 0.817821 mm between CENTER and X3, with 0.32 mm left at the RANGE seam.

Lowering X3 further and setting RANGE below CENTER let the same hand motion fit at 8 HP. On A, even spacing let an upper lead obscure AUDIO. Moving the three monitor axes to 5.2, 18.4 and 29.1 mm keeps all three input names visible. At 7 HP an evenly staggered six-socket trial overlapped the AUDIO and G-CV plugs by 0.336 mm and partly hid all three names. Compressing the final 8 HP pattern instead overlaps ERROR and MIX by 0.6647 mm. Keep 8 HP for HOLD.

Core and B need only two inputs. Both fit at 7 HP with the lever above GLIDE, 0.359175 mm between the closest ends of those grips and the monitor row 2 mm lower to separate the two rows of lettering. Raising CENTER 0.4 mm also opened the gap above X3. At 6 HP the RANGE grip projects 1.099 mm past the edge and B overlaps the BLEND and FOLD grips by 1.3754 mm. Three Ø10 plugs on one horizontal line alone need 30.3 mm including two 0.1 mm gaps and two 0.05 mm seam allowances. Only 30 mm is available. The 14 HP Play alternative gives a separate approach beside GLIDE. None of these trials proves a global minimum.

## Two simultaneous moves

Hold the fader at each stop and operate the other control with the patch leads fitted. Check the full throw on ODD and both directions across the fourth sector on MARK. Distances are calculated between the most distant operating positions. The proposed limit is 105 mm.

| Gesture | Compact span / remaining mm | Play span / remaining mm | What to watch |
| --- | --- | --- | --- |
| P027-B · LENGTH and ODD | 50.70 / 54.30 | 65.83 / 39.17 | Watch the LENGTH cap and fine pointer as ODD changes. BASE should stay fixed. |
| P028-B · H4 and MARK | 55.32 / 49.68 | 68.66 / 36.34 | Verify the replaced slot on DRAW and check H3 and H5. EDGE still sets the longest reach on Play. |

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
| P029-B | Fold the wet voice while monitoring TRACK | Both layouts end with FOLD to the right of BLEND. BLEND and FOLD have 0.28 mm between grips on Compact and 2.9 mm on Play. Its cable column separates TRACK from the hand changing FOLD. |
| P030-Core | Distinguish the coupling hand from a fourth oscillator | The three pitch stops line up while PULL starts later. The larger step on Play reads more clearly. Compact puts SUM in the row above the three individual signals. |
| P030-A | Keep the replacement lead clear of B | Compact groups all four red taps above the three black inputs. Play brings BREAK down the left beside ONE. The failed supply reserve still prevents physical acceptance. |
| P030-B | Change sign without breaking the ring | SPLIT and RING read left to right in both views. Their two cuts are close on Compact. The lowered PULL end on Play leaves more space below the paired switches. |

## Browser evidence

The 115-page Graphite build at the integration revision above supplied the styles and references for the [local comparison](../panel-tools/README.md#local-review) using `--design-dir prototype/D06`. Chromium 156.0.8078.79 ran all fifteen keys and four views at 1440 × 900 and 390 × 844 in light and dark. The two panels and fifteen bare references each measured 514 CSS px at 4 px/mm. The sheets measured 600 px. All 30 print outlines and 50 mm bars matched nominal CSS dimensions within 0.03 mm. Print media yielded a 150 mm sheet height. A printer can still change scale.

The stage scrolled horizontally inside the page. The document stayed within the viewport and Tab showed focus. The P029-B plugged deep link survived reload. Changes of key and view drew the corresponding pair. Screens compared with `/docs/panels/` and `/docs/project/` kept the reference height and Graphite colours. Both mobile sidebars opened and back navigation restored P030-B. The earlier synthetic suite passed its warning, print and navigation cases on P001, P061, P106 and P130.

### Integrated reading check

A local 121-page Graphite build used the site compiler for the five tone sources alone. At `/docs/prototype/` and `/docs/prototype/p026/` through `p030/`, Chromium 156 compared the same desktop and phone sizes and themes against the panels and project pages. Page width stayed within the viewport. Keyboard focus, mobile navigation, filters, no matches, reset, set exports, part links, reload and return worked. On both fronts of P027-B, P028-B and all three P029 versions, the reach section showed the same spans as the hand tests. The selected P026-A Play and P029-Core Compact pair totalled 21 HP and 428 proposed parts. The wider comparisons scrolled within the viewer.

All 30 plugged fronts measured 514 CSS px high at 4 px/mm. At 800 px wide the P029-B three-way view fit at 3.1 px/mm, so setting scroll to zero there did not test a manual move. At 4 px/mm the stage overflowed and kept the manual position across the 800 and 801 px boundary. The selected Play front stayed in view on fresh navigation. The print outline measured 485.66 CSS px high and the 50 mm bar measured 188.97 CSS px in print media. Paper scale still needs a ruler.

Each version now shows its own recommendation under “When to choose it”. The playing guide stops before the drawing links. On P030-A the guide defers physical use because the calculated degraded-rail reserve is 8.072144% against a proposed 20% target. All 2,767 grouped lines across the alternatives still need assembly decisions.

All 151 local downloads matched their staged bytes, including the index, 15 parts tables, 15 records and 120 drawings. Across the records, 45 internal references and 11 metadata-only citations retained no public URL. On P029-A the unavailable switch source remained plain text and the permitted mirror remained a link in both themes at 390, 800, 801 and 1440 px. The export check rejected adding a URL to either withheld class or removing the mirror link. Full collection review remains open.
