# Delay and ambience drawing review

Author review by the D19 panel writer on [ab4a6c1](https://github.com/Takazudo/tzdm-central/commit/ab4a6c1a1277894ca8e39a39d8e70e3273aff61c). The [ledger](choices.md) links the dimensions, margins and hand test for each comparison. Independent review, actual finger and cable trials, print measurement, assembly and all hardware tests remain open.

## Compare at equal height

Open `/compare/#key=P091-Core&view=plugged` in the [local harness](../panel-tools/README.md#local-review). Substitute the keys below. Reviewed the bare view, openings, plugged overlay and scale sheet for every pair. The master reported zero errors. All 30 front images and the 15 checked-in 3U references use 514 px height at 4 px/mm. Each print sheet uses 600 px on screen. Chromium print media gave 566.92 CSS px for 150 mm. Each SVG contains a 50 mm bar. Disable fitting and measure it before treating any paper copy as full scale.

The opaque vertical Ø4 mm model found no covered control names. Actual cords can obscure the bottom title, bend sideways over ink or stack in front of a lower jack. Read the bare drawing first. The plugged view shows the swept limits of a switch, not the contact state. Each drawing keeps the input and output colours and the two labels wherever a lever is present.

| Pair | What to look for | Observed on the drawings and remaining risk |
| --- | --- | --- |
| P091-Core | Two times and a quick stop | Compact leaves the bottom right to KILL. Play aligns KILL beneath RETURN. Test a diagonal reach from the upper stop. |
| P091-A | Gate distinct from CUT | PAUSE starts both patch orders and leaves all five older jacks. Trace the left cable past the IN label. |
| P091-B | Sign separate from mute | Compact stacks FLIP above KILL. Play separates them horizontally. Check POS / ALT against RUN / CUT with the hand covering one legend. |
| P092-Core | Brake past the tank leads | DRIVE and PICK stay together away from BRAKE. Compact brings WASH closest to the downward finger. |
| P092-A | Added strike | KICK sits after FIRE. The seventh jack fits at 15 mm column pitch. Play separates trigger plugs below the bank. |
| P092-B | Recovery before the brake | ROOM sits before WET and MIX in both orders. Its offset label clears HPF. Test cable bow near the dial. |
| P093-Core | Scrub past both stops | HOLD sits below HEAD on Compact and to its upper left on Play. Read REC / FIX before sweeping. |
| P093-A | Reverse during a capture | REV follows POS and stays outside the slot bank. Check the left-side labels while the scrubbing hand is present. |
| P093-B | Wrap versus audio | END follows LOOP with a separate opening and red nut. Rely on the label to distinguish the pulse from audio. |
| P094-Core | Avoid moving MIX at inversion | INVERT is low between the knobs or high above the rightmost slot. The 3 mm socket stagger leaves 0.408 mm between the closest plug envelopes. |
| P094-A | A fourth live lane | RETURN has its own slot and lamp between DEPTH and MIX. The narrow grip gap is 0.306 mm. Try the sweep at both extremes. |
| P094-B | Reference cable distinct from CV | ANCHOR heads both columns. INVERT moves from below MIX to above. Calibration and the temporary service mark still need verification. |
| P095-Core | Detector versus room controls | DUCK stays to the right. KEYHP sits away from SIZE. Play reverses the early and late order to put SIZE directly under LATE. |
| P095-A | Hold during a new attack | FREEZE takes the first black jack. The stereo pair stays together. Test the detector pinch with that extra lead hanging down. |
| P095-B | Find the separate early send | LEFT, RIGHT, TAPS and ENV appear in that order. Trace TAPS by name with all four red nuts patched. |

## Why the widths changed

An initial Echo Relay bank cleared 12 HP. Two rows of two at 11 HP keep both time tracks upright. At 10 HP that grouping squeezes their pitch below 14 mm. Moving Null first cleared 9 HP in Core and 10 in each change. A staggered row of four now fits Core at 8 HP. Four faders fit A at 9 HP. The fifth plug in B moves into a column at 9 HP. Spring Brake, Hiss Freeze and Afterimage Reverb each trade a horizontal setup row for staggered or stacked dials. An early arrangement put jack ink too close to the slots. Heading the column with DRIVE, GRAB or FREEZE and moving later names beside the vertical leads avoided shrinking the print.

The 62 narrower Compact rejections retain their limiting measurements. The Play trials expose intermediate widths that clear geometry without full drawing review. The wider Play proposals intentionally keep the extra hand space. The verdicts cover these arrangements only.

The references suggest different strategies. MIX4 keeps the bank together, but its 9.6 mm pitch and Ø9 plug exception cannot carry over. SEL-V's paired adjustment works for DUCK and KEYHP on Play. AR's opposing times suggest the two independent Echo Relay caps. VCF's depth-to-CV alignment helps find modulation until a plug sits in the hand path. SH's vertical stack saves width at the cost of overlapped cords. The [last-move rule and counterexample](README.md#protect-the-last-move) apply to that trade.

## Browser evidence

Chromium 156.0.8078.79, light and dark. Captures were compared locally. No site registration, route or CSS change is included in this group.

| Fixture | Expected | Observed |
| --- | --- | --- |
| Synthetic P001-A, P061-Core, P106-Core, P130-B at 1440 × 900 and 390 × 844 | Known opaque-lead warnings, scroll and preserved selection | All four modes passed the existing browser check. The warnings appeared on plugged views. Back from the two reference pages retained the selection. |
| All 15 D19 pairs at the same sizes | Equal scale, full drawing within its own frame and no document overflow | All 240 pair states decoded with the expected dimensions. The comparison scrolled horizontally using ArrowRight. End alone did not move the horizontal rail. Keyboard focus was visible. Reload restored P094-B plugged. |
| Temporary Graphite build with D01 and D19, same sizes | Match /docs/panels/ and /docs/project/ at /docs/prototype/ and p091/ through p095/ | Same four Graphite tokens. Body text contrast passed 4.5:1. No document overflow. Desktop showed the report beside the pair. Phone stacked controls and report, with oversized art confined to its scrolling region. All five detail pages switched Core/A/B, front, view and comparison and retained the query on reload. |
| P094 at 800 × 900 and 801 × 900 | Existing transition from stack to split | The report moved beside the drawing at 801 px. The rail kept the chosen front in view while the alternative remained reachable horizontally. |

Checked empty results, reset, HP filtering, keyboard focus, mobile navigation, back/return, the P094-A Play and P091-Core Compact set at 26 HP, CSV and JSON exports, removal and clear, unresolved assembly and a component search round trip. A simulated 503 on P092-Core and separately on the index produced the expected unavailable notices. The temporary build passed the projection check across both groups, including 240 drawings and 6,346 instance rows across alternatives. The two existing R01 link exceptions remained allowlisted. Full collection acceptance belongs to integration.
