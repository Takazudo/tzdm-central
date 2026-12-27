# Drawing review · event logic

Writer inspection of [c9cffb3](https://github.com/Takazudo/tzdm-central/commit/c9cffb30ed0e6d130a17d56bf6335314aaacd6a8), based on 8e2cb19476ab0408c8f0bf0e9e1590ab369ffd63. Independent review remains open. All observations below concern drawings and calculations. No paper measurement, mock lead, real finger, mechanical, timing or electrical test has run.

## Repeat the comparison

Build the Graphite references using the [panel tool instructions](../panel-tools/README.md). Collect the proposals in a fresh output directory with `python3 prototype/panel-tools/review.py "$OUT" --design-dir prototype/D05`. Serve that directory with `python3 prototype/panel-tools/review.py "$OUT" --serve 3188`. Use the instrument and view selectors, or open `/compare/#key=P024-A&view=plugged`. The comparison hash file for the 120 standard views had SHA-256 `b529c3323b955c19ab9f930452b0f471254bc7135c39e9d38e028e6b5e4ea103`. The final collection matched the inspected views byte for byte. [Local regeneration](test.py) also compares the supplemental scale drawings.

Chromium 156.0.8078.79, light and dark, 1440 × 900 and 390 × 844. All fifteen versions and all four view modes per viewport and theme. Compared both front drawings at equal height, plus the fifteen 3U references. Reviewed the proposal images together by family and compared the contact sheets against the plugged and cut views. Labels on the short stroke jacks originally sat halfway between sockets. Bringing the short names closer to the corresponding hole kept each name clear of the straight lead while improving the read across a pair.

| Expectation | Observed |
| --- | --- |
| Keep the hand comparison at 4 px/mm | Bare, cut and plugged fronts 514 px high. All fifteen references 514 px. Candidate widths within 0.1 px of four times the mm width. |
| Keep a working size reference | Sheets 600 px on screen. All thirty panel and 50 mm bar bounds within 0.1 CSS px of their physical lengths at 96 px/inch. Print media used 150 mm sheets. Disable fit and measure the reference before judging a physical copy. |
| Expose all alternatives | Both candidates decoded in all modes. No missing image or page error. Tab showed focus. Hash reload retained P024-A and Plugged. The comparison scrolled independently with no document overflow. P025-B Play centred at 323.59 × 514 px on the narrow display. |
| Match the existing site | Compared with captures of /docs/panels/ and /docs/project/ in both themes. Mobile sidebar opened on both routes. Browser return restored P025-B. Foreground and background were #3A4146 on #F2F3F2 or #D3D5D9 on #242629. Form controls wrapped and the focus outline remained visible. No breakpoint or site style changed. |
| Distinguish covered names from uncovered ones | The synthetic P001-A, P061-Core, P106-Core and P130-B comparisons displayed the expected covered names. No proposed name intersects the opaque vertical lead model. A sloping lead, body glare or an adjacent finger may change that result. |
| Check public routes when available | /docs/prototype/ and p021/ through p025/ beneath it returned 404 on this base. Site navigation, filters, component and variant links, exports and selection persistence await the separate site integration. |

## What to challenge on each pair

Use the [ledger](choices.md) for each grip, failed width and direct links to the four views. Trace the printed name from the black input nut through the relevant control to the red output, then check the patch against its linked circuit diagram. Exercise both positions of every switch. Judge the following differences with every socket occupied.

| Version | Compact observation | Play observation and remaining question |
| --- | --- | --- |
| P021 Core | WINDOW and WIDTH share a baseline. MATCH ends the A column. | The longer reach to WIDTH distinguishes pulse from wait. Can the wrist hold that diagonal? |
| P021 A | LEAD and LAG are together above MATCH and CLEAR. | The bell pair leaves the clap column. Trace the A-first direction without following the nearest lead. |
| P021 B | WINA and WINB are consecutive. The smallest grip gap is at WINB and WIDTH. | WIDTH stands alone below both waits. Check that the A and B allowances remain identifiable when swapped. |
| P022 Core | ARM lies between the timing tracks and CANCEL/PEND. | ARM drops under EXPIRE. Try a bent clock cord while returning the tip to REST. |
| P022 A | Two neighbouring levers share a row directly above the plugs. | The lower control row frees both tips from the stack. Guard TWO against an accidental return while asking. |
| P022 B | PASS and SEND form the lowest pair. The left-hand ARM stroke is closest to EXPIRE. | ARM sits to the right of the audio pair. Pull SEND while guarding the lever. |
| P023 Core | GAP and AWINS share an axis. Check the A legend near the upper tip. | A lower break track separates the two life limits. Test priority without brushing the nearer limit. |
| P023 A | FADE beside GAP leaves 0.40 mm between grip envelopes. E1 and E2 mirror the inputs. | The same grip gap falls to 0.30 mm despite 4 HP extra. Try opposing fingers before crediting the wider layout. |
| P023 B | AWINS above LOCK places both decisions at the right edge. LOST ends its own tier. | GAP divides the switches. Check the tighter AWINS side first, then trace LOST below CUT. |
| P024 Core | KEY2 is flanked by two levers on 10 mm pitch. | 13.5 mm pitch and an upper word row give more room. Check for a changed outside key after two throws. |
| P024 A | The middle key sits beside HARD. The vertical tips leave 0.60 mm between grip envelopes. | HARD below KEY2 breaks the sequence line. Can the hand reach the accent without entering the word? |
| P024 B | The last two jacks lie beneath the word and the timing pair. | The right-column CLEAR ends beside STEP. Confirm the player distinguishes it from RESET and MISS. |
| P025 Core | G inputs align with their USE levers. JOIN occupies the centre gap below. | The voters run down the left. Trace G3 without mistaking the next USE lever for its partner. |
| P025 A | EXACT interrupts the path between NEED and USE3. | EXACT moves away from the masks. Try the extra lateral reach while following the COUNT output. |
| P025 B | POLL is the final black socket beside GROUP. | The isolated POLL lead hangs to the right of JOIN. Bend it inward to challenge the name and nut. |

Across all three Gate Vote versions the supplemental dial views leave all four numbers visible around the bore. Their geometry assumes a straight mapping from mechanical travel to the four setting targets. Calibration and shared renderer support remain outstanding.

## Width checks and exceptions

The standard ladder rejected 57 smaller widths from the rear-area lower bounds, including odd HP. Each guide also checks the Play grouping compressed to one HP below Compact. These failures are specific to the tested spacings. A further test preserves 5.2 mm seam datums, replacing x with 5.2 + (x − 5.2) × (trial width − 10.4) / (original width − 10.4). Ten versions still fail mechanical screens. The remaining five lose result lettering under the lead model.

* P021 Core and A at 6 HP lose part of MATCH. At 6 HP, moving the columns to 5.2 and 19.2 mm instead trades that loss for coverage of CLEAR.
* P025 Core and A at 9 HP and B at 10 HP lose part of COUNT and GROUP. The extra space in the selected arrangements keeps those two decisions readable in this model.

The 0.05 mm A legend clearance on the P023 and P024 switches has no reserve above the screen. The closest grip clearance is the P023-A Play pair at 0.30 mm against 0.10 mm required. The shortest adjacent-module clearance is 0.20 mm at a Compact Downbeat Request plug. Examine those cases first. The [circuit timing and electrical holds](../C05/engineering.md) apply unchanged.
