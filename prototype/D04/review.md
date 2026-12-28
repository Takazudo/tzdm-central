# Reading the rhythmic response panels

**Writer review by Codex. Independent review and physical tests remain open.** Drawing revision `3a31d503ed314b6b2ff73e70b2d4abe50414a9b4` uses the tools and circuits at `d540d330bfcc416642d06a6e3eb61089f6da7c6c`. Each design also binds its exact circuit digest. See [the ledger](choices.md) for both HP values, the closest grips and links to every view, margin and failed width.

## What the drawings test

Read the red fader as a moving light. The plugged view shows the two extremes and the middle together. The coloured patches and dashed rectangles are review aids. The bare view uses the central logo, Jost Bold and white contours following each instrument's functional paths. The paths are a drawing guide. For example, STOP in Falling Echo cancels a pending LAST. Follow the [circuit descriptions](../C04/README.md) for the actual logic, signals and state transitions.

* The [panel standard](../../doc/src/content/docs/architecture/panels.mdx) calls for grounded 1.5 mm black anodised aluminium, single white print, 128.5 mm high. The drawings use a minimum white feature threshold of 0.15 mm, 0.6 mm edge reserve, standard 2.4 mm legends and the smaller master lever lettering. The full Ø6 mm screw sweep includes the slot ends. The minimum screw opening web to the edge is 0.905 mm against the 0.8 mm screen. Confirm the maker's tolerance before relying on that web.
* The [dimensions](../../doc/src/content/docs/architecture/dimensions.mdx) and [screen](../panel-tools/geometry.py) reserve 109.8 mm support height at 10 mm setback with 0.1 mm inset per side. Asymmetric rear reservations include 6.30/7.38 mm above/below a jack and 5.50/7.85 mm for a dial. Allow 0.05 mm registration per body. The least jack shoulder span is 24.1 mm against 12 mm. Confirm stiffness, washer seating and ground isolation of other nets.
* Check all positions with Ø10 mm plugs, straight Ø4 mm leads, Ø12 mm swept knobs and Ø18 mm pinch envelopes. A lever sweeps ±3.2 mm with 4.5 mm finger radius. Trial slider travel extends ±15.25 mm with a 5.5 mm finger radius. Independently test hands against both seams. The largest paired reach uses about 72.47 of 105 mm. No small bare pots are used. The shortest jack column pitch is 15 mm against 13.68 mm. The narrowest grip gap is 0.20 mm against 0.10 mm. These small reserves need a real two-hand check with adjacent modules.
* Reach the upper controls without crossing plugs. Compact keeps cables low even when the numbered row would normally be at the left. The lowest jack legends sit in gaps between higher leads. Play offsets the left-column legends to the right. No straight lead obscures a control name. Stacked cords can still hide the module name, cover a lower socket or bend across a nearby label.
* The [width ladder](../panel-tools/widths.py) uses the project table and provisional 5.08 × HP less 0.40 mm at 7, 9, 11 and 13 HP. Check those sizes on a strip. For each of 53 failed trials the coordinates alone compress across the width. If two jack axes move within 9.5 mm horizontally, the checker applies the column test even on the same row. A reported vertical separation of zero in that case also means overlapping Ø10 plugs. The area bound ignores all hand space. The selected widths are the narrower passing layouts in the pairs. No exhaustive minimum follows.

## Circuit and part agreement

The [interface table](../C04/interfaces.json), signal diagrams, instance ledger, cuts and legends cover the same 159 roles across mutually exclusive proposals. The checks trace each role to its circuit line, exact part, supplier code and associated finish quantities. No control is substituted. The parts below are comparison counts across the alternatives. The two fronts share one proposed population per version.

| Count | Front role | Proposed part | Code | Still to verify |
| --- | --- | --- | --- | --- |
| 92 | Jack | HOAUC HYCW-PJ301CM-146B | C56407603 | Drawing equivalence, nut pitch and thickness, silver 6 × 9 × 0.5 mm washers, black input and red output nuts |
| 44 | Illuminated fader | Bourns PTL30-10R0-103B2 | C17590043 | Lamp brightness and slot travel at both ends |
| 11 | Continuous dial | Bourns PTV09A-4025F-B104 | C5830005 | Pointer alignment and fit with the Ø10 mm LS10125ZW knob |
| 3 | Signed DEPTH | Bourns PTV09A-4225F-B103 | C5440403 | Electrical offset at the click and sign of EDIT |
| 9 | Maintained toggle | Dailywell 2MS1T1B1M2QES-5 | C908280 | Open above, grounded below, low-current operation, nut, washer and 1.4 mm spacer |

Alternate the PTL30 bodies across each bank. In study.json, high and low identify the upper and lower **travel** ends. Upright means 3 up and 1 down, inverted exchanges them. Terminal 2 stays the wiper, B positive, E negative, L open. LOSS takes the retained voltage at the lower end and ground at the upper end so that more loss gives less light. Only DEPTH has the centre tick and signs. Check actual shafts and contacts against the [remaining holds](../../doc/src/content/docs/verification/holds.mdx).

## Equal-scale inspection

Use the [local harness](README.md#reproduce-the-comparison) at `/compare/#key=P019-B&view=plugged`. Substitute each key below, then cycle Bare, Cutouts, Plugged and Scale print. The expected correspondence is one opening per role in the same place in every view, two distinct groupings, a legible moving hand and the same height as the reference at 4 px/mm. The following are observations of drawings only.

| Key | Compact | Play | Physical rejection to try |
| --- | --- | --- | --- |
| P016-Core | Round FLOOR below LOSS contrasts with the three slots. | FLOOR joins the timing pair. | Turning the minimum also moves LOSS. |
| P016-A | FEED sits clear of BOOST across the patch row. | GAP moves right to clear the BOOST legend. | A stiff lead hides NEW or ADD. |
| P016-B | ALT fills the gap between TICK and LAST. | ALT sits above LAST in the column. | The ALT switch position reads as the jack label. |
| P017-Core | SPILL sits above the four numbered destinations. | A left outlet stands apart from two pairs. | A hand on REST4 mistakes SPILL for V4. |
| P017-A | OLDEST is distinct from the first two names. | ROT and AGE are above and below the lever. | The lower throw hides AGE. |
| P017-B | Four staggered upper sockets leave all V numbers visible. | CHOKE sits below SPILL clear of V1. | Both red overflow leads are confused. |
| P018-Core | LINE leaves room above RESET. | The open right side admits a pinch. | A high B loop crosses the pointer. |
| P018-A | Moving DRAIN to the top lines it up with B and AMTB. | DRAIN lands below AMTB instead. | The polarity lever looks assigned to A. |
| P018-B | NEAR sits between LEVEL and FIRE. | WARN and LEAK form a second pair. | Adjusting the warning changes leakage. |
| P019-Core | Both signs remain visible over EDIT. | EDIT lies to the left of the signed grip. | Modulation lead masks the tick. |
| P019-A | RATE ends the top row above FILL. | The cue is last in the stack. | A fill change disturbs WIDTH. |
| P019-B | LONG has no signed markings. | Moving DEPTH 0.6 mm right increases BACK clearance from 0.086 to 0.654 mm. | Turning both dials exhausts the 0.4 mm grip gap. |
| P020-Core | FREEZE sits between TRIM and BAR. | REC and HOLD sit above the slot bank. | A wide sweep flips the lever. |
| P020-A | Restart is in the upper row separate from FIRST. | The two switches sit at opposite ends of the bank. | The player changes direction while trying to freeze. |
| P020-B | STRCH is the far right input. | SIZE moves below the gap between the tracks. | The stretch lead pulls across TRIM. |

MIX4 demonstrates a contiguous bank but its 9.6 mm pitch has no worst-case reserve. Here the closest pitch is 11.2 mm with full Ø10 plug testing. SEL-V suggests keeping each numbered output aligned with its own fader. AR suggests separating opposed timing moves, used here for TRIM and WIDTH. The VCF vertical depth relationship guides WAIT and DEPTH. Moving EDIT below that pair preserves its visible zero on Compact. SH demonstrates how a single column can work. Applying that idea to four independent voice outputs would lose their direct pairing, so Play keeps those four across the bottom.

The Chromium 156.0.8078.79 run compared all 15 versions, two fronts and four views at 1440 × 900 and 390 × 844 in light and dark. All 15 reference images decoded alongside the pair at 514 CSS pixels tall, with 600 px for each 150 mm sheet. The sheets retained the 128.5 mm panel and 50 mm bar at 96 CSS pixels per inch. Print media hid the references. Measure the bar on actual paper at 100% before judging reach. No paper test ran.

The comparison region scrolled horizontally on phone without page overflow. Focus was visible after Tab. The hash survived reload and returning from `/docs/panels/` and `/docs/project/`. The Graphite foreground and background pairs were 58/65/70 on 242/243/242 and 211/213/217 on 36/38/41. The synthetic P001, P061, P106 and P130 regression separately exercised cable warnings. No product page or navigation changed. The site at this revision lacks `/docs/prototype/`. Product route, mobile navigation, filters and export acceptance remain with site integration.
