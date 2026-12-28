# Tone sources · drawing review

Writer review by Codex of the drawings at `e1ae7f4dd59aef661af8464dc5fd7d9a7c4fb5f9`, with C07, reference panels and renderer from `d9cc48d70c7d0d508d490c4c4b5ae7fc1caad7f3`. **Independent review pending. Physical hold.** See the [per-version ledger](choices.md) for limits and links. Each pair shares a circuit digest and directed paths. Contours connect functional landmarks. Read the linked C07 diagram for branches, normals and conditions.

## What to look for

Use the local comparison route `/compare/#key=P031-Core&view=plugged`. Substitute any key below. Compare with the bare front, cutouts and scale sheet. The final columns give minimum clearance in mm from any straight Ø4 cable to any control legend, including state names and signs. Reserve 0.05 mm each for lead and print registration. Recheck bent leads, thumb width, lamp glare and plug removal in person.

| Key | Proposed gesture | Observed in Compact and Play | Compact | Play |
| --- | --- | --- | --- | --- |
| P031-Core | Move the middle pair together | DRY breaks below the four aligned starts in Compact and above them in Play. The four bottom sockets leave a visible middle gap. | 5.6116 LOW | 2.0408 LOW |
| P031-A | Restart with DRY steady | The fifth socket fills the middle gap. Play keeps the third socket identifiable by a side label, though an angled lead can hide START. | 5.6116 LOW | 0.8444 START |
| P031-B | Pull CHOP with DIV7 fixed | The CV cable now drops between EXT and MIX. Compact has two slots in the last column. Play shifts the lower track farther out. | 2.5472 EXT | 2.0408 LOW |
| P032-Core | Hold ANGLE through a depth sweep | Compact's stepped dials and tracks agree in direction. Play deepens the step and takes MOVE off the lower bank. | 0.1570 TURN | 1.0616 MOVE |
| P032-A | Sweep without switching | NORM and INV fit above and below the central lever. Its place between fingers makes accidental contact a priority test. Play moves the lever above DEPTH. | 0.1570 TURN | 1.0616 MOVE |
| P032-B | Locate PROD beside TURN | Four outputs remain in order below three inputs. Play places FOLLOW beside the upper ANGLE stroke and before SIN. | 0.3460 TURN | 0.3984 FOLLOW |
| P033-Core | Separate quiet time from burst length | WIDTH ends below REST in Compact. The much lower start on Play and COLOR above it strengthen that distinction. | 0.6296 GRAIN | 0.6296 GRAIN |
| P033-A | Trace a recorded peak to GRAIN | Both lower names fit between leads by a small margin. In Play the SOURCE text steps to the right of the stack before TICKS. | 0.1224 TICKS | 0.5616 SOURCE |
| P033-B | Compare two kinds of gap | PAIR and COLOR align as lower dials only in Compact. On Play the large diagonal between them distinguishes timing from timbre. | 0.6296 GRAIN | 0.6296 GRAIN |
| P034-Core | Cross unison with GAP steady | The tick above the low centre dial remains exposed between the two tracks. The Play grip goes vertically from GAP to TRIM. | 1.8332 RAW | 1.7552 G-CV |
| P034-A | Replace the right carrier | ALT moves below DRIVE in Compact, with space to trace both returns. Play groups ALT directly before the output nuts. | 1.9832 RAW | 1.7552 G-CV |
| P034-B | Follow both products | DIFF occupies the middle of the red row. SUM ends the row in Compact and the column in Play. | 1.8332 RAW | 1.7552 G-CV |
| P035-Core | Move BIAS past the click | DC above and AC below remain outside the BIAS arc. AC also names the switch. Verify that players read the upper state as DC. Play separates the lever from the turn by height. | 0.3756 SIGN | 1.6556 SIGN |
| P035-A | Change feedback sign | Both middle dials have exposed ticks. The 21 mm pitch doubles in Play. Distinguish the lower BAL by touch before raising BACK. | 0.3756 SIGN | 1.6556 SIGN |
| P035-B | Hold a reverse interval | FREEZE sits above the outer edge of the REV plug. In Play its long legend comes closest to a hanging lead. Keep the last input distinct from FULL. | 0.3756 SIGN | 0.2228 FREEZE |

### Corrections and limits

- Putting LOW at x = 50 and CHOP at 59 mm in the first lower bank overlapped rear envelopes by 0.5 mm. Moving CV up admitted a four-plug row and a full CHOP stroke at 12 HP. DRY now starts 5 mm lower than the adjacent register.
- In the first phase and noise trials FOLLOW and SOURCE disappeared in part behind the upper plug leads. Offsetting the names 8 mm on the left stack recovered both. Even after eliminating direct coverage, TURN on P032-B had only 0.066 mm left and TICKS on P033-A had 0.0824 mm. Recentering the lower names through their socket positions and adjusting upper axes cleared the additional 0.1 mm screen. A lead wider than 4.24 mm could cover TICKS even when straight. Aim a bent lead there first.
- Moving TRIM from y = 70 to 72 mm raised the closest finger gap from 0.1385 to 0.7737 mm on all three Compact Difference Tone studies. The signed markings still clear the top jack names.
- The grey overlay projects a hanging cable past lower plugs. In a real patch insert the lower plugs first, then let the upper cords hang in front of them. Several leads can overlap in projection on a left stack. Test their depth and bend radius and try removing a lower plug without disturbing an upper one. Parts of the lower title and screw can hide behind the cables. Fasten before patching.
- Each width ledger checks every whole HP between the optimistic area bound and the choice, including provisional odd widths. Verify 7, 9, 11, 17 and 19 HP relief on a real strip. As a separate screen, reducing Play x centres in proportion to width first cleared body and grip checks at 15/15/17 HP for the organ, 11 for the sine pair, 12 for noise, 11 for difference and 13 for reversal. Some of these narrower side stacks pass the early screen. The retained wider Play drawings preserve the 13 mm divisor pitch, 23 mm BASE to GAP spacing or larger TUNE to AC gap. All are wider than their selected Compact partner. No global minimum is established.

## Evidence and open questions

The 159 front instances across alternatives comprise 77 HOAUC HYCW-PJ301CM-146B jacks (C56407603), 43 Bourns PTL30-10R0-103B2 faders (C17590043), 19 Bourns PTV09A-4025F-B104 continuous pots (C5830005), 16 Bourns PTV09A-4225F-B103 signed pots (C5440403) and four Dailywell 2MS1T1B1M2QES-5 toggles (C908280). The [interface audit](test.py) matches control, function, priority, normal, lamp, range, block, instance, manufacturer part number and order code. It checks the Jtung LS10125ZW knob counts, black and red nut sets, silver washers, toggle hardware and 1.4 mm spacers separately. Count only one chosen circuit. Verify sample shoulders, pointer seating, switch orientation, silver contact behaviour, centre error and actual ground contact. Service adjustments stay internal.

The [circuit conditions](../C07/engineering.md) and [sensitivity study](../C07/review.md) remain in force. At the 50 °C 120 mA hold point the positive allowance leaves 1.474 mA for P034 and 2.327 mA for P035-A. Require loaded hot, startup, fault and regulator checks throughout. Preserve clock edge and reset timing checks, gain and phase limits, noise threshold and quiet time tests, carrier offsets, sign chatter and hold leakage tests. All sourcing routes, incomplete identities and assembly steps remain conditional.

Chromium 156 on the local comparison page loaded all fifteen pairs in light and dark at 1440 × 900 and 390 × 844. Bare, cut and plugged panels measured 514 CSS px high alongside the fifteen reference drawings at 4 px/mm. Sheets measured 600 px high with print media switching to 1 mm per mm. Both rows kept the 50 mm reference. Confirm scale with a physical ruler before a hand trial. The stage scrolled independently without page overflow. Keyboard focus, direct fragment opening, switching versions and views, returning and reloading preserved the selected pair. The controls wrapped above the sideways comparison on mobile. No missing images or page script errors appeared. The synthetic checks retained their expected covered-name warnings.

The built Graphite references at `/docs/panels/` and `/docs/project/` opened in both themes and sizes. Mobile sidebar opening and Escape were checked. The base lacks `/docs/prototype/` and the five corresponding detail routes. Collection navigation, filters, exports, parts links and live page behaviour still require integrated review. This comparison changes no site chrome or production routes.
