# Comparing the drawings

Writer review by Codex at `9695643a797f98b71ae777f5df184fe26c46131f` on the C13 integration `fd466d356e22d35c707cf2be09fe771475bbe8f7`. These are proposed geometries. Independent re-review, measured paper, mock leads, different hands, mechanical qualification and electrical tests remain open. **Physical hold.**

## What to inspect

Use the [per-version ledger](choices.md) for the limiting pairs and 63 rejected widths. Compact won on width in all fifteen pairs. The exercise tests two groupings per instrument and the narrower pitch trials. A different grouping may save more space. Check the smaller choice first, then repeat the same reach in Play.

| Version | What stood out in the comparison | First reason to try Play |
| --- | --- | --- |
| P061 Core | The lower bank leaves PLAY clear but the upper stop points straight at BIAS. | Play puts both response knobs to the left of the flick. |
| P061 A | CLEAR sits below the gap between DECAY and PLAY. The response grips clear by 2 mm. DOWN and LAST are the tightest plug pair at 0.345 mm. | The vertical pair leaves 4 mm and LAST moves to the end of the stack. |
| P061 B | DWELL is reachable from the lower gap. The last two plugs clear by 0.345 mm. | The hand can change rest time above the stroke without entering the bottom fan. |
| P062 Core | MID sits slightly right of its jack to miss SHIFT. GAP and LEAD remain distinguishable but close. | At 21 mm pitch two fingers cross with 7 mm more separation. |
| P062 A | SIGN is clear of the crossing. ABS has just 0.1362 mm to the proposed tip envelope. | The thumb can change state below RIGHT between phrases. Verify both stops. |
| P062 B | The input order is RCV then SHIFT in Compact. AMT is directly above RIGHT. | The inputs reverse order in Play and both knobs sit below the crossing. |
| P063 Core | A and B now sit directly above their own jacks. The TRAVEL cord drops between them. Check both with stiff leads. | The wider fan puts the input cord outside all four outputs. |
| P063 A | Placing WRAP below TRAVEL initially put the cable across the lever. Swapping the two preserves OFF and ADD D. | The right hand can approach the lever from the edge. Check it against the adjacent module. |
| P063 B | Six tracks fit across the row with the four attenuators above A through D. LA and LB leave 0.5 mm for the two fingertip envelopes. | More room between SCAN and OVER and a distinct step in height separate the four levels. |
| P064 Core | The offset pair reads horizontally over the wet controls. The two input plugs are the tightest grip pair. | A 23 mm vertical offset pitch leaves 5 mm for the nulling grip. |
| P064 A | XY and XX sit on opposite sides of the low lever with the input leads below. | The lever moves up between YB and ROUND, away from the fan. |
| P064 B | AMOUNT and BASE are on 12 mm centres with the BASE body inverted and its track ends reversed. The lamp can stay dark on a negative dry signal. | A 15 mm dry-to-wet pitch opens 4 mm between the finger envelopes. |
| P065 Core | The lower DOWN legend clears FINE after moving the dial down. The plug and pinch reserve have 1 mm to spare before tolerance. | Moving FINE to the left avoids a turn immediately below the lower stop. |
| P065 A | SET breaks the left column between black keyboard inputs and red outputs. Trace its offset label first. | In the low bank SET becomes the centre socket. Watch the small plug gap. |
| P065 B | The PAR legend and upper end of AXIS share a narrow approach. Do the switch change with the hand off the slot. | The lever sits under FINE in a different column from AXIS. |

## Retesting narrower groupings

The earlier 9 HP choices for P061-A and P064-B rejected straight compression too early. Both now fit at 8 HP (40.3 mm). The revised trials use full-size hardware and each version’s own controls, signal paths and hand pairs. Compare the four views for [P061-A](P061-A/README.md) and [P064-B](P064-B/README.md).

- **P061-A.** Trying CLEAR in the former DWELL position at (20, 82) and LAST at the end of the four-output fan passed geometry but a vertical lead partly covered DOWN. Moving CLEAR to (19.25, 82) and shifting DOWN ink 1 mm right cleared it. The nearest legend-to-plug margin is 0.309 mm. A second 8 HP trial kept the Play heights and moved the jack, response and PLAY axes to 5.2, 19.6 and 34.5 mm. That also rendered with no covered legend, but the main throw had only 0.3 mm to the neighbour after reserving a finger. The chosen row keeps 4.8 mm there and lets the player read the directions together. The 12 HP Play alternative retains a separate response column.
- **P064-B.** The four sockets reuse A’s stagger while BASE stays fully independent of AMOUNT. Moving ROUND down to (10, 82) gives the two throws room at x = 21 and 33 mm. The AMOUNT name clears the dial by 0.446 mm. The 14 HP Play layout keeps the input stack and gives the two fingers three additional millimetres of pitch.
- **One HP less.** At 7 HP the available width is 35.16 mm. Even without plugs the two side-by-side dial grips in either upper pair need 9 + 18.1 + 9 mm plus 0.05 mm at each seam, or 36.2 mm. Four Ø10 plugs with a 3 mm stagger need at least 10.1 + 3 × √(10.1² − 3²), about 39.03 mm. The ladder records the column conflict for the compressed versions. This argument covers the two retained row arrangements only.

## Reading the selector

For P064-A, X and XA both contribute to the first factor. The second factor comes through SQUARE. XY selects the sum of Y and its scaled offset YB. XX selects the sum of X and its scaled offset XA. Both paths meet before ROUND and AMOUNT. PROD follows that wet result and MASK follows its magnitude. The two [signal lists](P064-A/study.json) include a fixed branch only for X and XA, plus the selectable branch for each of the four contributors. The [path test](test.py) rejects direct Y or YB bypasses and missing X or XA selector branches for either output on either layout, sixteen negative cases in total.

## Scale and legibility

The [comparison harness](../panel-tools/README.md#local-review) served all 15 keys at `/compare/` in Chromium 156.0.8078.79. All 30 bare, cut, plugged and scale drawings were compared with the checked-in 3U references. At 4 px/mm each panel and each of the fifteen reference fronts measured 514 CSS px high. Each 150 mm sheet occupied 600 px in the comparison. In the intrinsic SVG the metal and reference bar matched 128.5 mm and 50 mm to within 0.1 CSS px at 96 px/in. Browser scale leaves printer scaling untested.

Both themes at 1440 × 900 and 390 × 844 retained the scrollable comparison without page overflow. Checked reload, keyboard focus, return from the panel viewer and module index, matching holes, output colour, orientation, switch states and legibility through the full set of image pairs. The synthetic P001, P061, P106 and P130 examples exercise warning states separately. In particular the synthetic P061 hides UP. No D13 control legend intersects the vertical Ø4 cable model. Some cords cross the bottom title. Try opaque bent leads, especially at A and MID, before accepting the layout.

The tightest edge reserve is 0.3 mm against 0.05. The minimum swept screw clearance to the hand is 5 mm. Switch washer to ink is at least 0.8149 mm using Ø7.87, separate from the lever-tip test at ±3.2 mm with 1.4 mm radius. A 105 mm simultaneous span leaves at least 39.0265 mm even from SCAN to LD. All figures use the [trial assumptions](README.md#fit-assumptions). None demonstrates comfortable use.

## Graphite review

Used the existing site compiler and registration in a disposable ten-study build with groups 13 and 22. Compared `/docs/prototype/` and `/docs/prototype/p061/` through `/docs/prototype/p065/` against `/docs/project/` and `/docs/panels/`. The separate standard pilot used groups 01 and 22. No registration or chrome changes belong to this group.

- At 1440 × 900, 390 × 844, 800 × 900 and 801 × 900 in both themes, all three versions loaded their own reports and both fronts at 4 px/mm. Switching from Play to Compact kept the image proportions. The three-version cut comparison survived reload. No page overflow or browser errors occurred. On the phone the dense bank scrolls inside the comparison. At 800 px the report stacks below the drawings and at 801 px the report sits beside the scrollable rail. The four Graphite colour tokens stayed consistent.
- Searching P061 returned one study. Filtering at 12 HP exposed Play. Replacing Core Compact with A Play left one selection at 12 HP and 213 proposed fitted instances. An empty search result reset to all ten studies. The standard pilot separately exercised keyboard and mobile navigation, selected-set exports, back and forward history, component links, unresolved evidence, print sizing and missing data or drawings.
- The 13/22 export comparison checked 240 drawings and 5,613 fitted instances across alternatives. The D13 portion uses 130 controls and 2,136 proposed fitted instances. The dedicated [viewer check](test.py) compares every source including 45 unavailable primary URLs and four restricted switch citations. Only metadata reaches the viewer for these 49 occurrences. Deliberately restoring withheld links was rejected in every version.
