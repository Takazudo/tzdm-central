# Rhythm on a narrow panel

[Compare all fifteen choices](choices.md) · [Drawing review](review.md) · [Circuit studies and proposed parts](../C03/README.md)

**Physical hold.** These are proposed fronts. No paper, hand, electrical, assembly or hardware tests have run. A smaller passing study is the preference among two alternatives. Other widths and groupings remain possible.

| What should change under your hand? | Start with | Choose A for | Choose B for |
|---|---|---|---|
| Distance between two hits | [Elastic Offbeat](P011-Core/README.md) | [Opposite pushes](P011-A/README.md) | [An outside clock](P011-B/README.md) |
| How quickly a pulse catches up | [Clock Flywheel](P012-Core/README.md) | [Double time](P012-A/README.md) | [An entrance cue](P012-B/README.md) |
| The order of four attacks | [Trigger Fan](P013-Core/README.md) | [A changing voltage](P013-A/README.md) | [Reversed timing](P013-B/README.md) |
| How much of the last gate to borrow | [Gate Tailor](P014-Core/README.md) | [A rest before a tick](P014-A/README.md) | [The difference between lengths](P014-B/README.md) |
| Which accents reach the drum | [Divider Chords](P015-Core/README.md) | [A roll of the long cycles](P015-A/README.md) | [A separate soft drum](P015-B/README.md) |

**Trigger Fan A needs a decision.** The circuit study still finds the wrong last voice in 26 of 60 distinct orders at 50 ns. Keep the exact requirement and the failed result together. A wider front cannot repair [the selection race](../C03/evidence.md#fan-selection).

## Where to put the leads

Keep a vertical chain when a player must identify a particular voice by touch. SEL-V pairs each setting with its shaft. VCF puts each depth over its CV. On Trigger Fan the invariant is the x coordinate of delay, optional CV and output. Drop the drum cables below the bank. Keep the shared controls off those four axes where possible. A bend back across a fader, a tilted viewing angle or a change of playing hand can invalidate the benefit.

A counterexample is Divider Chords. No one division owns HIT. Four weights contribute to the same comparison. Putting HIT under DIV7 solely to preserve a column would suggest a dedicated seventh output. In Play move all sockets left instead. In Compact read the lower zigzag as a shared bus with inputs first. Try naming both drum leads with all six sockets filled.

MIX4 keeps its levels contiguous. Its 9.6 mm pitch has zero worst-case body margin and requires Ø9 plugs on those axes. Here even the closest aligned delay pair is 11.13 mm apart. AR separates opposed controls. Elastic Offbeat A keeps the two displacement tracks level for a counter-move while moving RATE up. SH uses a single narrow stack. Borrow the vertical reading order for Clock Flywheel cables but leave the tracking lever outside the stack. Only the two-lane studies with a clear lower bank move the entire cable row below both hands.

## How to read the numbers

Use the [project dimensions](../../doc/src/content/docs/architecture/dimensions.mdx), [print guide](../../doc/src/content/docs/architecture/panels.mdx) and [panel screen](../panel-tools/README.md). The proposed 128.5 mm front is grounded 1.5 mm black anodised aluminium with one white print. Isolate every other net. The central generator supplies the logo, signal contours, Jost Bold names at the usual 2.4 mm and its own lever captions. The print edge allowance is 0.6 mm. The 0.15 mm feature test is a threshold. Black nuts receive signals and red nuts send them.

The model assumes support 10 mm back, 109.8 mm high, inset 0.1 mm either side, and two jack shoulders at least 12 mm apart. Allow 0.05 mm per moving envelope. The sleeve, support stiffness, electrical bond, flatness, jack thread and switch spacer still need real parts. Trial gaps include asymmetric rear bodies, openings, Ø6 screw travel and a neighbour flush to both seams. Leave 1 mm webs except 0.8 mm to the M3 slot edge. Odd widths use the stated width source on each page and need a strip check.

| Front part | Role and limits |
|---|---|
| Bourns PTL30-10R0-103B2 · C17590043 | 9.5 × 45.5 mm body, 3 × 38 mm opening, ±15.25 mm motion, 5.5 mm finger radius. Up increases the setting. Alternate close bodies. Each study records which of 1 and 3 goes high and low. Reverse the ends on rotation, keep 2 as wiper, B positive, E negative, L open. On INERT preserve the wiper tie to the corresponding track end. Lamp semantics are on each page. |
| Bourns PTV09A-4025F-B104 · C5830005 and PTV09A-4225F-B103 · C5440403 | Continuous 100 kΩ settings and signed 10 kΩ DEPTH respectively. Only DEPTH gets the click, centre tick and −/+. Check residual at the click. Use a full Ø12 turn and 9 mm pinch radius. No small-shaft trim. The lower CV knobs on Trigger Fan A Play sit 39 mm below their fader centres, beyond the 28.7 mm small-pot floor. |
| Dailywell 2MS1T1B1M2QES-5 · C908280 | Test both captions with ±3.2 mm assumed travel, 4.5 mm finger radius and the proposed 1.4 mm spacer. Confirm up open, down grounded, washer clearance and actual lever travel. |
| HOAUC HYCW-PJ301CM-146B · C56407603 | Use Ø10 plugs, 13.68 mm minimum column pitch, Ø4 vertical opaque leads and inspect both layers of print. Angled leads and plug insertion remain open. |

A grip gap includes both complete trajectories. Require at least 0.1 mm. The span check reserves 105 mm for the named two-finger task and reports what remains. On Trigger Fan Core and B Compact the 0.13 mm gap leaves only 0.03 mm above that allowance. Try Play if natural fingertip width or a neighbouring cord catches. Before any decision print at 100% without fitting and measure the 50 mm line. Test both hands with every plug fitted. Reject a hidden name, accidental move or missed stop. The circuit evidence controls all timing and lamp assumptions.

## Reproduce

Use the pinned [panel tools](../panel-tools/README.md). From the repository root, run the builder without the flag to regenerate after editing the two source tables. The flag compares every generated byte.

```sh
python3 -m prototype.D03.build --check
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D03
```

For the local browser check use a fresh private directory outside the checkout for each output. Run the last command in another terminal while the loopback server is active.

```sh
node scripts/assets.mjs --prepare
pnpm --dir doc build
python3 prototype/panel-tools/review.py "$SCRATCH/rhythm" --design-dir prototype/D03
python3 prototype/panel-tools/review.py "$SCRATCH/rhythm" --serve 3199
node prototype/D03/review.mjs "$SCRATCH/captures" 3199
```
