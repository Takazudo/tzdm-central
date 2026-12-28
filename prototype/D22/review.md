# Drawing review · Rank through Hem

Author review by Codex of the drawings at `e1e993b64d21e65601671c85b35297e5ff4c25ed` against the panel tools, circuit and references at `5f435be0b50510651d7ca85b07c5577c74f24119`. Independent review is still required. Physical development is on hold. [Per-version measurements and choices](choices.md)

## What changed after looking at the fronts

Each row covers the six fronts for the named instrument. Compare Core, A and B in order. Inspect the black and red nuts against the circuit input and output list. The cut views should keep every opening in place when the print disappears. The scale sheets should restore the bare print above the reference bar. Both checks held across the 30 sets.

| Instrument | Test and observation | What to try next |
| --- | --- | --- |
| Rank | Follow R6 through twelve plugs. All six G legends disappeared in the synthetic Compact example. In the proposed Compact they sit to the right of the upper leads. The centre gap keeps FREEZ and RANK visible. Play puts the G row first. | Pull an upper lead sideways and trace G6 again. Check that the BUS contour does not suggest a false trigger connection. |
| Tollgate | Reach both ends. Opposite stops use 85.15 mm in Compact and 92.71 mm in Play. TAIL is above the centre. WET sits beside DRY in Compact and below it in Play. The wider middle gap marks the second group of four. | Check the 0.4 mm Compact outside grip margin against an occupied seam. Try HOLD and CLEAR under a fingertip. |
| Two Rooms | Flip the third lever at both limits. MIRROR is above each switch, DIRECT below. DIFF has its own opening beyond the stereo pair. An early Play B trial overlapped the PAN5 grip with SLEW by 1.38 mm. Moving the bank left and SLEW right leaves 1.17 mm between those grips. | Verify the assumed throw. The nearest switch legend has 0.1362 mm clearance against a 0.05 mm requirement. Check visibility when the lever is up. |
| Return Trip | Follow the third loop and identify the lower plug. R3 and R4 passed an initial cable test but their inward lettering appeared joined. Starting at x = 15.85 mm with 11.14 mm pitch puts all four names to the right of the corresponding leads. The A and B shared jacks sit below OUT in Compact. Play separates those sockets from the upper loops. | Test a return pull first. Compact has 0.14 mm grip separation against 0.10 mm required. Play needs access to the upper return past the lower send. |
| Hem | Follow IN6 back to the outgoing cap. Both remain in column six. Play lowers the pair by 15 mm. LOCK or PAIR occupies the centre of the bottom row in Compact, the third socket on the left in Play. | Confirm a player can find the departing source on the first try. Do not treat NEXT as a reliable event counter. |

The [per-version studies](records.json) record 85 whole-width rejections from body area to the preferred width. For a second grouping test, compress the Play x coordinates by the ratio of the trial width to Play width and round to four decimals. Keep the bodies, text and y coordinates fixed. The following nearest narrower trials all fail the 0.1 mm grip requirement. Negative gaps mean overlap.

| Instrument | Trial HP | Limiting pair and gap in mm |
| --- | --- | --- |
| Rank · all | 13 | R1 / R2 −1.6303 |
| Tollgate · all | 17 | LV1 / LV2 −2.3996 |
| Two Rooms · Core and A | 11 | PAN1 / PAN2 −2.2220 |
| Two Rooms · B | 11 | SLEW / PAN5 −5.4554 |
| Return Trip · Core | 10 | CLK / RST −2.5093 |
| Return Trip · A and B | 10 | TAIL or BYP / HIT −3.4456 |
| Hem · all | 13 | FADE1 / FADE2 −1.6303 |

These are comparisons of specific grips. Other groupings and finger sizes could change the choice. None proves a minimum.

## Local visual evidence

Used the [comparison harness](../panel-tools/README.md#local-review) after building the Graphite documentation. Used Chromium 156.0.8078.79 at 1440 × 900 and 390 × 844 in light and dark modes. Inspected captures locally. No screenshots are part of the study.

- The synthetic regression opened `/compare/#key=P061-Core&view=plugged` and exercised P001-A, P061-Core, P106-Core and P130-B. Their expected cable warnings were present.
- The proposed set opened `/compare/#key=P106-Core&view=plugged` using the design directory. Repeated the browser assertions for all 15 keys, switching bare, plugged, cut and print views. The key and view survived reload. Tab focused the panel viewer link. All 17 images per comparison decoded. The stage scrolled horizontally without page overflow. At mobile width the next panel comes into view by scrolling. Every plugged drawing had an empty opaque-lead warning list.
- At 4 px/mm the two 3U panels and 15 references were each 514 px high. Sheet images measured 600 px. The final print geometry check on P110-B kept the 128.5 mm panel and 50 mm reference within 0.1 CSS px at 96 px/in. Print media hid the references and gave the sheet its 150 mm physical CSS height. Printer output remains unmeasured.
- The harness inherited Graphite foreground and background values of RGB (58,65,70) on (242,243,242) and (211,213,217) on (36,38,41). Checked foreground, background, muted and accent token presence. The reference routes `/docs/panels/` and `/docs/project/` opened and returned to P110-B. Both mobile sidebars opened in both themes. No browser errors were reported.
- This base has no built Prototype route. Collection filters, set changes, component links, exports and product navigation need later integration review. Only the comparison and unchanged references are covered here.
