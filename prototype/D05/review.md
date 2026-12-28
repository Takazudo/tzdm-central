# Drawing review · event logic

Writer inspection of [bc43b6f](https://github.com/Takazudo/tzdm-central/commit/bc43b6f953016c872246646e626ee447fffc7798), checked separately and in combination with integration 499e2dc60b581d6f4444c25224964b96a2371773. The branch point remains 8e2cb19476ab0408c8f0bf0e9e1590ab369ffd63. Independent review remains open. All observations below concern drawings and calculations. No paper measurement, mock lead, real finger, mechanical, timing or electrical test has run.

## Repeat the comparison

Build the Graphite references using the [panel tool instructions](../panel-tools/README.md). Collect the proposals in a fresh output directory with `python3 prototype/panel-tools/review.py "$OUT" --design-dir prototype/D05`. Serve that directory with `python3 prototype/panel-tools/review.py "$OUT" --serve 3188`. Use the instrument and view selectors, or open `/compare/#key=P024-A&view=plugged`. The comparison hash file for the 120 standard views had SHA-256 `1b0f5b009f4241c2056f4c9e4807702610d7c75b1038a9aa3ea38baa9babb6ae`. The final collection matched the inspected views byte for byte. [Local regeneration](test.py) also compares the supplemental scale drawings.

Chromium 156.0.8078.79, light and dark, 1440 × 900 and 390 × 844. All fifteen versions and all four view modes per viewport and theme. Compared both front drawings at equal height, plus the fifteen 3U references. Reviewed the proposal images together by family and compared the contact sheets against the plugged and cut views. Compared all twelve revised drawings against edcbb6c at the same scale. Only the Compact drawings for P021 Core, P021 A and P024 B changed. The other 108 standard views matched the earlier hashes. The stepped sockets on both Near Unison fronts keep the red decision above the black reset. On Ordered Key B the three tips remain aligned down the right side, with the shifted jack columns below the timers.

| Expectation | Observed |
| --- | --- |
| Keep the hand comparison at 4 px/mm | Bare, cut and plugged fronts 514 px high. All fifteen references 514 px. Candidate widths within 0.1 px of four times the mm width. |
| Keep a working size reference | Sheets 600 px on screen. All thirty panel and 50 mm bar bounds within 0.1 CSS px of their physical lengths at 96 px/inch. Print media used 150 mm sheets. Disable fit and measure the reference before judging a physical copy. |
| Expose all alternatives | Both candidates decoded in all modes. No missing image or page error. Tab showed focus. Hash reload retained P024-A and Plugged. The comparison scrolled independently with no document overflow. P025-B Play centred at 323.59 × 514 px on the narrow display. |
| Match the existing site | Compared with captures of /docs/panels/ and /docs/project/ in both themes. Mobile sidebar opened on both routes. Browser return restored P025-B. Foreground and background were #3A4146 on #F2F3F2 or #D3D5D9 on #242629. Form controls wrapped and the focus outline remained visible. No breakpoint or site style changed. |
| Distinguish covered names from uncovered ones | The synthetic P001-A, P061-Core, P106-Core and P130-B comparisons displayed the expected covered names. No proposed name intersects the opaque vertical lead model. The sloping lead challenge below exposes a risk on every front. |
| Check public routes when available | /docs/prototype/ and p021/ through p025/ beneath it returned 404 on this base. Site navigation, filters, component and variant links, exports and selection persistence await the separate site integration. |

## What to challenge on each pair

Use the [ledger](choices.md) for each grip, failed width and direct links to the four views. Trace the printed name from the black input nut through the relevant control to the red output, then check the patch against its linked circuit diagram. Exercise both positions of every switch. Judge the following differences with every socket occupied.

| Version | Compact observation | Play observation and remaining question |
| --- | --- | --- |
| P021 Core | WINDOW and WIDTH share a baseline. MATCH steps inward below A. Check the lower CLEAR by nut colour. | The longer reach to WIDTH distinguishes pulse from wait. Can the wrist hold that diagonal? |
| P021 A | LEAD and LAG read inward above the stepped MATCH and CLEAR pair. | The bell pair leaves the clap column. Trace the A-first direction without following the nearest lead. |
| P021 B | WINA and WINB are consecutive. The smallest grip gap is at WINB and WIDTH. | WIDTH stands alone below both waits. Check that the A and B allowances remain identifiable when swapped. |
| P022 Core | ARM lies between the timing tracks and CANCEL/PEND. | ARM drops under EXPIRE. Try a bent clock cord while returning the tip to REST. |
| P022 A | Two neighbouring levers share a row directly above the plugs. | The lower control row frees both tips from the stack. Guard TWO against an accidental return while asking. |
| P022 B | PASS and SEND form the lowest pair. The left-hand ARM stroke is closest to EXPIRE. | ARM sits to the right of the audio pair. Pull SEND while guarding the lever. |
| P023 Core | GAP and AWINS share an axis. Check the A legend near the upper tip. | A lower break track separates the two life limits. Test priority without brushing the nearer limit. |
| P023 A | FADE beside GAP leaves 0.40 mm between grip envelopes. E1 and E2 mirror the inputs. | The same grip gap falls to 0.30 mm despite 4 HP extra. Try opposing fingers before crediting the wider layout. |
| P023 B | AWINS above LOCK places both decisions at the right edge. LOST ends its own tier. | GAP divides the switches. Check the tighter AWINS side first, then trace LOST below CUT. |
| P024 Core | KEY2 is flanked by two levers on 10 mm pitch. | 13.5 mm pitch and an upper word row give more room. Check for a changed outside key after two throws. |
| P024 A | The middle key sits beside HARD. The vertical tips leave 0.60 mm between grip envelopes. | HARD below KEY2 breaks the sequence line. Can the hand reach the accent without entering the word? |
| P024 B | The left shift keeps STEP and CLEAR below the timing pair. Try KEY2 while shielding OPEN. | The right-column CLEAR ends beside STEP. Confirm the player distinguishes it from RESET and MISS. |
| P025 Core | G inputs align with their USE levers. JOIN occupies the centre gap below. | The voters run down the left. Trace G3 without mistaking the next USE lever for its partner. |
| P025 A | EXACT interrupts the path between NEED and USE3. | EXACT moves away from the masks. Try the extra lateral reach while following the COUNT output. |
| P025 B | POLL is the final black socket beside GROUP. | The isolated POLL lead hangs to the right of JOIN. Bend it inward to challenge the name and nut. |

Across all three Gate Vote versions the supplemental dial views leave all four numbers visible around the bore. Their geometry assumes a straight mapping from mechanical travel to the four setting targets. Calibration and shared renderer support remain outstanding.

## Width checks and exceptions

The standard ladder rejected 54 smaller widths from the rear-area lower bounds, including odd HP. Each guide also checks the Play grouping compressed to one HP below Compact. These failures are specific to the tested spacings. A further test preserves 5.2 mm seam datums, replacing x with 5.2 + (x − 5.2) × (trial width − 10.4) / (original width − 10.4). Twelve versions still fail mechanical screens. The remaining three lose result lettering under the lead model.

* P021 Core and A now use 6 HP. A separate passing trial at the same width holds the columns at 5.06 and 18.65 mm. That leaves just 0.0328 mm from MATCH ink to a straight cable and 0.058 mm for CLEAR. The inward step and 3 mm stagger increase those gaps to 0.5428 and 0.5728 mm. At 5 HP the compressed CLEAR legend overlaps the MATCH plug.
* P024 B now uses 7 HP. The old coordinates fit as drawn with 0.068 mm between CLEAR and a straight lead. Shifting both socket columns 2.5 mm left leaves 0.4048 mm for CLEAR while retaining 12 mm timer pitch. At 6 HP the LIMIT and OPEN grip envelopes overlap by 0.7611 mm.
* P025 Core and A at 9 HP and B at 10 HP lose part of COUNT and GROUP. The extra space in the selected arrangements keeps those two decisions readable in this model.

## Cable challenge and holds

The [repeatable cable check](test.py) measures the distance from each printed control name to the union of all Ø4 mm leads hanging straight down. Each of the three revised Compact drawings has a minimum gap of 0.3956 mm at A. These are drawing distances without a cable tolerance allowance. A second calculation tilts all leads 3° to the right from the jack centres. In this challenge at least one name loses ink on every one of the thirty fronts. On the revised Compact fronts the affected names are A and MATCH on P021 Core, A, LEAD and MATCH on P021 A, and A, B, PASS, MISS, STEP and CLEAR on P024 B. Try real plugs with bends to either side before relying on any of these readings.

The 0.05 mm A legend clearance on the P023 and P024 switches has no reserve above the screen. The closest grip clearance is the P023-A Play pair at 0.30 mm against 0.10 mm required. The shortest adjacent-module clearance is 0.20 mm at a Compact Downbeat Request plug. Examine those cases first. The [circuit timing and electrical holds](../C05/engineering.md) apply unchanged.
