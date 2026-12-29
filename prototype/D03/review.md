# Drawing review

Codex author inspection of the [comparison ledger](choices.md). The drawings at `bd05c76ecfa729b04e88a5f0134c451c140272f4` use the circuit and panel tools at `d9cc48d70c7d0d508d490c4c4b5ae7fc1caad7f3`. The record file SHA-256 is `082e86d5f67afd75be4ab8669b15d4cb4e1f39c5fbbd9a940003dd2c4407eec1`. Independent review, tactile work, printed scale and all electrical checks on hardware remain open.

## Two views of each gesture

Each row covers bare, cutout, plugged and paper views on both fronts. Read the individual page for its patch and the attempt that should disqualify the layout. With all plugs shown, no printed name intersects a straight Ø4 mm lead. Real cords can bend into a neighbour, especially at the top of a column.

| Version | Compact observation | Play observation | Check under real leads |
|---|---|---|---|
| P011-Core | The high left slot ends before the DEPTH grip. | The click and signs are visible to the right of the lower lane. | Reach past MOVE to zero the dial. |
| P011-A | PAIR above DOWN clears the RATE slot. LATE and EVEN have a common foot. | The EVEN finger comes within 0.30 mm of the dial grip. | Reverse the two heights without touching the dial. |
| P011-B | SYNC and MOVE are separate shifted names along the seven sockets. | Three inputs precede the two drums. | Pull SYNC alone while holding the late setting. |
| P012-Core | LOCAL has moved below the RATE name. | COAST sits beside the full INERT stroke. | Distinguish TRACK from HOLD with a hand approaching from the side. |
| P012-A | DOUBLE sits above and left of COAST. Both pairs of state labels survive. | Ratio and response are on opposite sides. | Verify the two lower throws independently. |
| P012-B | ERROR comes closest to TOL. LOCK remains below it. | TOL moved above COAST. | Check an angled meter lead against the entire turn. |
| P013-Core | Four output holes share the four delay axes. | RANGE clears the extreme right track. | Identify TWO and THREE after exchanging heights. |
| P013-A | VALUE now stands above the four voice names. High knobs alternate with lower ones. | The row of four knobs sits between the moving slots and their sockets. | Trace CV2 past CV1 and compare a mid-roll adjustment. |
| P013-B | MIRROR at the head of the column is clear of a hanging STRIKE cord. | The left inputs and right RANGE frame the four lanes. | Verify the direction name with both gate states. |
| P014-Core | Lowering CUT clears the foot of FIRST. | SCALE and CEIL face the same hand at mid-stroke. | Reset after changing the limit and listen for the unchanged start. |
| P014-A | Both REST captions fit below SCALE and to the right of FIRST. | The lever is above the ceiling control. | Throw towards END with a cable in CUT. |
| P014-B | CHANGE sits under the end of the first-note lane. | CUT separates the two voltage outputs. | Read the long final legend under a bent lead. |
| P015-Core | The lower jack heights alternate under the dial. | The four vertical slots reach a common line beside THRESH. | Read DIV7 past the threshold hand. |
| P015-A | SHIFT is below its adjacent sockets. | The extra clock input sits between RESET and BASE. | Find the third input without moving DIV5. |
| P015-B | The dials sit at opposite ends with SOFT above and right of HIT. | The threshold pair reads vertically on the right. | Follow the two outgoing beats without tracing a cable. |

At `cf56ccafa7bc9c9ef6b20c410584c5b33f0bbc43`, the first Compact P013-A VALUE and ONE axes differed by only 2 mm vertically. Their names looked like a pair despite passing the cable test. Reducing the four-socket stack pitch from 19 to 17 mm moved VALUE to y = 100, leaving 8 mm to the voice row. The same comparison led to a 22 to 23 mm pitch change on P012 and P014 Core and A. LOCAL moves 2 mm down and CUT moves 4 mm down. Checked the revised outlines against the bare views with all plugs visible.

## Browser and scale

The local [review harness](../panel-tools/review.py) loaded the built Graphite styles and fifteen existing 3U references at `/compare/`. Chromium 156.0.8078.79 displayed all 15 keys with both layouts and all four modes at 1440 × 900 and 390 × 844 in light and dark. All 120 SVG responses matched the files. Both the proposals and existing fronts measured 514 CSS pixels high at 4 px/mm. The 150 mm sheets used 600 pixels on screen. In print emulation the reference panels disappear. The SVG metal and 50 mm bar matched 128.5 and 50 mm at 96 CSS px/in within 0.1 px. Printer scaling is untested.

The P013-A plugged deep link survived reload. Tab reached the reference link. Right Arrow moved the focused comparison. The harness test originally expected End to move horizontally and then interrupted repeated arrow motion with view changes. It now waits for the keyboard scroll to finish and verifies the far edge separately in each mode. Wide groups scroll within the comparison. On mobile, the controls wrap and the second panel can be brought fully into view by scrolling when narrower than the viewport. The 106.3 mm Play front itself needs horizontal scrolling at 390 px. No document overflow or browser errors were observed.

Compared captures with `/docs/panels/` and `/docs/project/` and returned to P015-B. On mobile the project sidebar opened and Escape returned to the page. The panel viewer and comparison share the same stage colours. Computed foreground/background contrast was 10.18 to 1 there, with body text at 9.32 to 1 in light and 10.32 to 1 in dark. No site components or breakpoints changed.

The assigned build returns 404 for `/docs/prototype/` and each of `p011/` through `p015/` below it. The local harness cannot verify the future product routes, filtering, set changes, downloads or component links. Repeat those checks after integration with the site. Keep that acceptance open.
