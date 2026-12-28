# Comparing the fronts under patch leads

**Writer review of the artwork at `2f0d073631ac0716033ec451aca41a12630455fc`. Independent review required.** The circuits and shared checks come from `499e2dc60b581d6f4444c25224964b96a2371773`. Physical development remains on hold. No bench, paper, cable or hand tests have run.

## What the drawings show

Use the shared [local comparison](../panel-tools/README.md#local-review) with `--design-dir prototype/D02`. Start at `/compare/#key=P006-Core&view=plugged` and change the key to any illustrated row. Inspect both candidates with Bare, Cutouts, Plugged and Scale print. Each linked guide gives the proposed hand trial and both width histories. The table separates what to look for from what can be seen in the drawings.

| Version | Look for | Observed on Compact and Play |
| --- | --- | --- |
| [P006-Core](P006-Core/README.md) | A clear crossing at the upper stops | DESC clears both slots. The Play crossing gains 3.4 mm pitch and CLK moves up the left edge. |
| [P006-A](P006-A/README.md) | The two voices together | Both start with CV then OPP. HIT moves down to their row in Play. TOP stays at the outer end. |
| [P006-B](P006-B/README.md) | Unnumbered red CV distinct from four black inputs | Compact puts CV above the numbered sockets. Play lines up each external source under its fader. The bare and plugged views agree on both SOURCE states. The tightest Compact plugs have no spare grip clearance beyond the 0.1 mm criterion. |
| [P007-Core](P007-Core/README.md) | Freeze without crossing a raised cap | HOLD is above the last slot on Compact and below it on Play. The power of the lamp cannot be inferred from the three travel marks. |
| [P007-A](P007-A/README.md) | Measurement controls separate from the bar action | THRESH and WIDTH precede HOLD in both rows. Play puts them below the gains with the incoming leads on a separate edge. |
| [P007-B](P007-B/README.md) | Identify the fifth stroke without counting | LIVE starts higher in Compact, with a clear gap after GAIN4. RAW stays on its line in both drawings. |
| [P008-Core](P008-Core/README.md) | Identify the departing threshold | CUT2 stays directly above V2 despite alternating heights. Play levels the dials while preserving the column. |
| [P008-A](P008-A/README.md) | Keep signed feedback separate | The extra shaft is beyond V4 in both. BIAS alone has the centre mark and signs. The Play drawing needs horizontal scrolling on a phone. |
| [P008-B](P008-B/README.md) | Tell a silent reset from a forced arrival | RETURN and HOME occupy the right ends of separate Compact rows. Play moves RETURN under RESET on the opposite side from HOME. |
| [P009-Core](P009-Core/README.md) | Read the four targets in memory order | BIT0 and NOW occupy the first column. BIT2 lines up with AGE2 in both views. On Play the levers move beneath the slots and the clock leads move left. |
| [P009-A](P009-A/README.md) | Keep the fill switch out of the word | INVERT sits under AGE3 beside the three incoming plugs on Compact. In Play it occupies the right corner below BIT3 and beside MATCH. The extra cut is distinct from the four target openings. |
| [P009-B](P009-B/README.md) | Trace partial and exact agreement with every lead attached | Compact puts NEAR beside MATCH, with MIN to the right of CLEAR. Play puts NEAR beside SCORE and MIN just above and to the right. MIN has a single name and no ticks or centre mark. |
| [P010-Core](P010-Core/README.md) | A visible change of axis | ROW3 and COL1 have different end heights on Compact. Play puts a dial between banks and the matching ports beneath each bank. |
| [P010-A](P010-A/README.md) | Find DIAG without covering MOVE | Nine leads leave the control lettering clear in the vertical cable model. Play puts DIAG and MOVE either side of SUM. The falling leads cross the bottom identity print. |
| [P010-B](P010-B/README.md) | Distinguish LIMIT from the shared ceiling | Two shafts appear above the staggered bank, then vertically between the two Play banks. HIGH stays close to SUM. |

## Reading a word with the switches fitted

The earlier single-character 0 left 0.024 mm against its own lever sweep, below the 0.05 mm requirement. The accepted LO and HI marks preserve the upper open and lower grounded contacts. Measuring the ink boxes against the full swept tip gives 0.1362 mm for LO and 0.2225 mm for HI across all 24 switch positions on the six drawings. The smallest spare clearance is 0.0862 mm. The geometry stays fixed. Check both legends with a real lever and oblique sight lines before relying on the result.

The following are additional failures at the next smaller width, alongside the worst deficits in each guide. Core and A at 8 HP overlap the NOW and AGE1 finger envelopes by 0.9517 mm. B at 9 HP overlaps the CLEAR plug and MIN grip by 1.100512 mm. Both require a positive 0.1 mm gap. At 13 HP on Play Core and A the CLEAR plug leaves only 0.0064 mm to the neighbour. At 14 HP on Play B it leaves 0.0438 mm. Both fall short of 0.05 mm.

## Where the cords can hang

Patch the lower tier first. Bring the upper leads forward of the lower plug bodies before letting them drop. Lift the bundle for access to each lower jack. This route needs a depth test. The overlay checks names and hand travel under straight cords and excludes cord contact with plugs.

For adjacent Ø10 mm plugs, the projected opening equals the pitch minus 10 mm. The following Compact combinations illustrate why the upper leads cannot be assumed to pass through the lower row. Each guide calculates its own closest lower pair from the jack centres.

| Version | Lower plugs | Pitch in mm | Opening in mm | Shortfall for a 4 mm cord (mm) |
| --- | --- | --- | --- | --- |
| P006-A | CV and OPP | 13.7 | 3.7 | 0.3 |
| P006-B | CLK and CV1 | 10.1 | 0.1 | 3.9 |
| P007-Core, A and B | ACC and BEAT | 13.7 | 3.7 | 0.3 |
| P008-Core and B | CV and HIT | 12.7 | 2.7 | 1.3 |
| P009-B | CV and NEAR | 10.6 | 0.6 | 3.4 |
| P010-A | HOME and MOVE | 12 | 2 | 2 |
| P010-B | HIGH and SUM | 12 | 2 | 2 |

On P006-B a centred cord would overlap each adjacent plug by 1.95 mm in projection. On P010-A five outputs leave four interior openings. None admits the proposed cord at plug depth. With a complete patch, check bend radius, strain relief, insertion and removal access, then sight the lower names from the playing position. Keep the front on hold if any lead must kink or cover a control. A wider opening on another front does not prove access either.

## Fork Map feedback

Compare P008-A with the earlier artwork at `0deb066cccb9d80e0671064310075f2730e29bc4`. Both drawings now send V1, V2, V3 and V4 through the decision path to LEAP. SELF selects the departing stage’s internal level plus BIAS in CV mode. EXT uses PATH. V2 remains the paired reach example. Removing a single feedback path failed the builder check for each stage on each arrangement.

In Compact the diagonal contours below V1 and V3 now converge toward LEAP. Play gains a smaller enclosed contour between V1 and V2 and new diagonals below V3. Both views retain the CUT columns, BIAS signs and centre mark. The two cutouts are unchanged. The contour pattern shows the combined paths. Read the [signal diagram](../C02/P008-A.md) to follow a particular departure.

## Holding the timing column still

The standard width tables scale every x coordinate. The supplementary trials fix the incoming stack at 5.4 mm and scale only the remaining x coordinates. All three Sorted Arpeggio trials passed the full renderer. I compared each with its illustrated Play front in Chromium at 4 px/mm, using bare, cut, plugged and print views. The clock stack remains in place while the outer notes move inward.

| Version | Trial HP | Limiting grip | Trial gap in mm | Illustrated Play HP | Play gap in mm |
| --- | --- | --- | --- | --- | --- |
| P006-Core | 13 | NOTE1 and NOTE2 | 2.5359 | 14 | 3.6 |
| P006-A | 13 | NOTE1 and NOTE2 | 2.5359 | 14 | 3.6 |
| P006-B | 14 | SPAN and SOURCE | 0.5105 | 15 | 1.5 |

Keep the illustrated Play widths for the extra finger room. At 12 HP on Core and A, NOTE4 overlaps the neighbour by 0.3644 mm. At 13 HP on B, SPAN and SOURCE grips overlap by 0.5105 mm. The same fixed-column method fails on Peak Loop at 13 HP for Core and A and 14 HP for B. RESET lettering reaches the GAIN1 opening at 0.00 mm. The 15 Compact selections and their rejection history stand.

## Reproduction and limits

- The 211 assignments across the 15 alternatives reconcile with 100 HYCW-PJ301CM-146B jacks, 67 PTL30-10R0-103B2 faders, 22 2MS1T1B1M2QES-5 levers, 21 PTV09A-4025F-B104 continuous controls and one PTV09A-4225F-B103 centre click. Each front joins back to the corresponding C02 physical instances and separate finish rows. These counts include mutually exclusive alternatives.
- The 15 pairs produce 120 SVG views. The artist and the planar checks passed for both arrangements in each pair. There were 72 failed Compact trials and 148 failed Play trials. An opaque straight lead crossed no control legend. A curved lead can still hide letters, particularly around the left stack. The amber hand bands do not simulate three-dimensional fingers.
- Chromium 156.0.8078.79 loaded all 15 pairs with 15 reference drawings at 1440 × 900 and 390 × 844, light and dark. All four views decoded in each case. Of 60 light desktop comparisons, 57 matched the earlier captures byte for byte. Only P008-A bare, plugged and print changed. All 30 cutouts and all calculated grip margins match the previous draft. Keyboard focus, switching versions and views, hash reload, scrolling across the reference strip and returning from the two documentation links worked. The comparison strip scrolled independently. The document stayed within the viewport. The narrower phone viewport requires panning to see both sides of Fork Map A in Play. Panning to the right brought SELF and BIAS into view in both themes while the document stayed at 390 px.
- The expected 4 px/mm produced 514 px panel heights and 600 px scale sheets. Fork Map A widths were 283.1875 and 425.1875 px, within 0.02 px of the expected 283.2 and 425.2. All 30 sheets in each run resolved to 128.5 mm metal height and a 50 mm reference within 0.1 CSS px at 96 px/in. Print emulation hid the module references. Verify the physical line before any paper assessment.
- Graphite supplied the foreground, background, accent and muted tokens. The computed foreground/background pairs were RGB (58,65,70) on (242,243,242) and (211,213,217) on (36,38,41). The panel grounds stayed black. Compared full-width and phone captures of the proposals, the reference strip, `/docs/panels/` and `/docs/project/`. Both reference pages opened their mobile sidebar and returned on Escape. The existing module filter is at `/docs/playground/`. An unmatched term displayed the empty result and clearing it restored 15 families.

## Playing guides in Graphite

**Guide revision `9213bd6c91995002ba5a78bc529883defc5dba77` with the viewer from `d6eb67669d98e3a8d867fda4d5e634484c5b8227`.** The 120 drawings, 211 control assignments, numerical margins and width selections are unchanged. Only the reach and cable fields changed in the layout records.

The old comparison heading let the viewer read through the end of the file. That produced 18 or 20 paragraphs, including literal Markdown links. Each guide now begins its panel comparison with `## Compare fronts`. The builder runs the viewer’s reader on each saved file and requires exactly the original recommendation, patch and gesture. Replacing the heading with the earlier text failed this comparison for all 15 versions.

The viewer prints the recommendation under **When to choose it**. Opening **Playing guide** shows the patch, gesture and proposed rejection test. **Reach, cables and narrower trials** contains the selected front’s grouping, closest grip pair, clearance, lead directions and remaining cable tests. For example, switching P006-B from Compact to Play changes CLK and CV1 at 0.1 mm to SPAN and SOURCE at 1.5 mm. The 3.9 mm cable shortfall belongs to Compact.

### Local site check

- Used the site compiler in a disposable copy with D01 and D02 as the two test groups. The ordinary D01 and D22 pilot ran separately. Both 126-page builds passed the site checks with the two existing archive link exceptions. The D01 and D02 export check reconciled 240 drawings, 4,370 grouped lines and 6,012 fitted instances across alternatives.
- Opened `/docs/prototype/` and each detail from `/docs/prototype/p006/` through `/docs/prototype/p010/`. Compared P006-B with the earlier reader output and inspected all 15 corrected desktop guides. The earlier parts and width links no longer appear as raw text. Opening a front’s reach section reveals its grip and cable instructions without duplicating the group description.
- In Chromium 156.0.8078.79, tested the three versions and both fronts on each page at 1440 × 900, 390 × 844, 800 × 900 and 801 × 900 in light and dark. Checked the recommendation, all three displayed guide paragraphs and the matching reach and cable text with keyboard expansion. The report stacked at 800 px and returned beside the drawings at 801 px. The document and expanded paragraphs fit the viewport. The comparison rail retained 514 px panel heights at 4 px/mm.
- On desktop and phone, replaced P006-Core with P006-B, added P008-A and checked the 24 HP set after reload. Both CSV and JSON reflected the replacement. Followed a PTL30 part to the matching instruments and returned to P006-B. P010-A Play measured 485.661 CSS px high with a 188.973 px reference line under print emulation. Measure the path itself, since the browser automation box includes extra space around the stroke.
- These are local checks of registered routes. The complete collection, public integration, independent review and physical tests remain open. No production routes, site styles or deployment settings changed.
