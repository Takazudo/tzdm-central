# How the timbre fronts read with cables fitted

Author review by Codex of the drawings in `5c2c686a40ee697b20aa5713bec84ba26e05e071`. The original circuit, generator and reference revision was `8e2cb19476ab0408c8f0bf0e9e1590ab369ffd63`. For the follow-up, use the circuit records and panel generator from `c6941d80d253035ca7aa54248265aced64b1f5fd` with this D08 directory. All 15 articles take their opening patch directly from the circuit record. Independent re-review remains open. Physical development is on hold.

For each row I compared Compact and Play at equal height in the [local comparison](../panel-tools/README.md#local-review). I checked the bare legends against the front register, compared the hole pattern with print removed, followed the Ø4 hanging leads on the plugged pair and checked the scale sheet against the bare drawing. The counts and roles agree with the [circuit handoff](../C08/interfaces.json) and fitted instances. The 120 drawings reproduced byte for byte. Straight leads missed all control legends. Cords can still cover the model name at the foot. Read the labels before testing curved leads.

## What to look for

| Pair | Expected and observed in the drawings | First physical challenge if the hold lifts |
| --- | --- | --- |
| [P036-Core](P036-Core/README.md) | EVEN and ODD land directly below H2 and H3 in Compact. Play lifts DRIVE above the bank. Both numbers stay exposed. | Keep H3 low and find DRIVE with two plugs in the way. |
| [P036-A](P036-A/README.md) | FREE above AUTO remains distinct from MATCH below ROOT or beside H3. Play leaves 0.8 mm grip gap to H3. | Flip from AUTO without pushing H3 down. |
| [P036-B](P036-B/README.md) | X shares the three-input row in Compact. The first upper-right trial crossed DRIVE. In Play its lead now falls outside ODD with 3.3 mm clearance to the H3 hand. | The plug itself leaves only 0.3 mm to that hand. Replace it during a held note. |
| [P037-Core](P037-Core/README.md) | Two CV cords leave a clear path between the tracks. The lower IN name survived after shifting L-CV inward. Play pairs both strokes with their own inputs. | Reverse heights in one motion and check whether the neighbouring module crowds LOW. |
| [P037-A](P037-A/README.md) | PASS and OUT read top to bottom. Compact places ORDER between the strokes with 1 mm grip separation. Play moves it outside both. | Repeat the crossing with the lever up and down. |
| [P037-B](P037-B/README.md) | Both at 9 HP. LOCK interrupts the CV row in Compact. Play makes the two edge columns continuous and moves the gate under SHIFT. | Try the thinner 0.218 mm seam clearance in Play against a large adjacent knob. |
| [P038-Core](P038-Core/README.md) | WIDTH drops below the three peak labels. Play puts SIZE above WIDTH. The signed tick survives in both. | Locate WIDTH by feel with SCALE hanging and F3 fixed. |
| [P038-A](P038-A/README.md) | NASAL is inside WIDTH in Compact and outside in Play. The low row distinguishes the two timbre controls in Compact. In Play the SIZE pinch and NASAL grip approach to 0.284 mm. | Move NASAL past the stationary SIZE hand. Check the notch against HIGH. |
| [P038-B](P038-B/README.md) | WHISP falls between SCALE and VOICE in Compact and left of IN in Play. Its lead misses the SIZE click and the F3 name. | Pull the gate lead toward the right as WIDTH reaches its low stop. |
| [P039-Core](P039-Core/README.md) | Both output rows read STAIR, ERROR, MIX. The left BIAS dial in Compact and central one in Play retain a visible top mark. | Pinch the click with a wet output and both measurement leads in place. |
| [P039-A](P039-A/README.md) | Moving the two Compact strokes apart removed a zero grip gap at CODE. UP and FOLD stay separate. UP is only 0.125 mm beyond the swept lever silhouette. | Check both switch positions at an angle. |
| [P039-B](P039-B/README.md) | Staggering all six plugs at 9 HP restored STAIR and ERROR after both lost ink under the 8 HP trial leads. CLOCK is below BLEND in Play. | Change clock cables during a held code and check access to MIX. |
| [P040-Core](P040-Core/README.md) | The gap before DRIVE and lower start separate the drive hand from BOTTOM. Play puts KNEE above DRIVE. | Raise gain with BOTTOM parked at the deepest floor. |
| [P040-A](P040-A/README.md) | The SPLIT and LINK states sit between the input cables in Compact. The lever moves left of OFFSET in Play. | Verify the hand can change the role of BOTTOM deliberately with D-CV filled. |
| [P040-B](P040-B/README.md) | The initial Compact DRIVE and ADD grips touched. The outer lane now leaves 0.5 mm. Both arrangements keep RETURN below ADD. | Try a short CUT to RETURN loop and a loose one across the full stroke. |

The [ledger](README.md) links both width ladders per version. There are 160 rejected narrower trials across the two sets, including the 65 that precede the selected fronts. A negative distance means overlap. First test the closest switch name and the closest grip above. The minimum calculated edge ink is exactly 0.6 mm. The limiting rail web is 0.905 mm against 0.8 mm. Neither value establishes a manufacturing allowance.

## Follow the fitted leads

The comparison now traces straight Ø4 mm leads down from the jack centres of each arrangement. Read the listed order at the lower edge. This projects the upper row past the lower one. It says nothing about the bend of an actual cord or a short return loop.

| Front | Compact | Play |
| --- | --- | --- |
| P036-B | IN falls left of OUT. D-CV separates OUT from EVEN and X separates EVEN from ODD. | IN separates OUT from EVEN. D-CV falls between EVEN and ODD. X is beyond ODD. |
| P039-Core and A | S-CV falls between STAIR and ERROR. IN falls between ERROR and MIX. | S-CV is left of STAIR and IN separates STAIR and ERROR. |
| P039-B | S-CV is left of STAIR. IN separates STAIR and ERROR. CLOCK falls between ERROR and MIX. | The same lead order spans the wider bank. |
| P040-Core, A and B | IN is left of CLIP and D-CV is right of CUT. B adds RETURN on the far right. | IN is left of CLIP. D-CV falls between CLIP and CUT. B keeps RETURN on the far right. |

### Electrical limits on the audition

The two P036-B cosines at 200 and 310 Hz can reach opposite peaks at 50 ms. With x = 5 V and y = −4 V, the ideal ODD expression 1.875x − 0.1x²y demands 19.375 V. Listening only to EVEN cannot prevent the internal overload. Keep the 5 V calibration separate, with X empty. For playback reduce the driven first voice to 2 V peak before connecting X. With the 4 V peak second voice the bound becomes 3.75 + 1.6 = 5.35 V. Each EVEN sideband has ideal amplitude 2 × 4 / 10 = 0.8 V peak. Actual gain errors, headroom and recovery remain unverified. The shared patch keeps X empty for calibration and removes X before restoring the higher input level.

On P038, HIGH follows B3. For a counterexample, set SIZE and SCALE to zero, F2 fully up and F3 fully down. The proposed centre frequencies are about 2.79 kHz for F2 and 981 Hz for F3. HIGH still selects F3. Keep the two peak settings fixed when testing the common shift.

## Screen comparison

Chromium 156.0.8078.79, English Graphite, light and dark at 1440 × 900 and 390 × 844. The local route was `/compare/#key=P037-B&view=plugged`. I reloaded it, tabbed to the first reference link, changed the version selector through all 15 keys and the view selector through bare, cut, plugged and print for each. Both fronts and all fifteen 3U references decoded in each state. Measured height was 514 px at 4 px/mm, and sheet height was 600 px on screen. The widths matched the supplied mm dimensions within 0.15 px. The 128.5 mm metal and 50 mm line matched the browser's 96 px/in conversion within 0.1 px. Print emulation hid the references and kept the 150 mm sheet. Verify the bar with a ruler on actual paper.

The light foreground and background were #3A4146 and #F2F3F2, about 9.32 to 1. Dark used #D3D5D9 and #242629, about 10.32 to 1. The token colours, visible focus ring, mobile form wrap, horizontal scroll within the comparison and return from `/docs/panels/` and `/docs/project/` held in both themes. On the phone the second candidate extends beyond the initial view. Scrolling reaches the last reference without horizontal page overflow. The mobile sidebars on both reference routes opened and closed with Escape. Compare the continuous MIX4 bank, paired SEL-V, opposed AR, aligned VCF and stacked SH at the right of the strip.

The synthetic run covered P001, P061, P106 and P130, including full cable warnings. A concurrent documentation rebuild briefly removed reference SVGs during the first run. All four viewport and theme combinations passed after the build finished. This data-only revision has no built `/docs/prototype/` or `/docs/prototype/p036/` route. Both returned 404. Product navigation, filters, exports and site integration require a separate built collection.

## Reproduce

Use the pinned dependencies in the [panel workflow](../panel-tools/README.md). Run the commands at the repository root. Set SCRATCH to a new private directory outside the checkout. Run the server after the documentation build finishes.

```sh
python3 -m prototype.D08.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D08
python3 prototype/panel-tools/review.py "$SCRATCH/fronts" --design-dir prototype/D08
python3 prototype/panel-tools/review.py "$SCRATCH/fronts" --serve 3218
```

To regenerate after changing the panel definitions or playing scores, run `python3 -m prototype.D08.build`. Inspect the changes before repeating the tests. The fast test also rejects four internally consistent but electrically reversed audio tracks. The shared validator rerenders both layouts and checks the selected width history against the exact circuit digest. Its PARTIAL result covers only these 15 versions.
