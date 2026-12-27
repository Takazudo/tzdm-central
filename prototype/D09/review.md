# Timbre drawing review

**Author review by Codex. Independent review pending. Physical hold.** The [width ledger](widths.md) opens one page per version with the test for both fronts, calculated grip limits, other screens, diagrams and 40 rejected trials across the set. Limits apply to the tested arrangements only.

Reviewed drawing revision `b98179243c58a9cd5694f6a396a1c9b45a205a4a` against the integrated [circuit studies](../C09/README.md) at `499e2dc60b581d6f4444c25224964b96a2371773`. The generated comparison hash manifest has SHA-256 `cf747ed4e070d4df8b1dbbf9f040bcc551dcd0d2e149b219b89d11810b05e1a7`. Reproduce with the [comparison harness](../panel-tools/README.md) and `--design-dir prototype/D09`. This is a local drawing study outside the site.

## Width challenge

The earlier 62 horizontal reductions failed, but the underlying groupings were too restrictive. [Replay the seven successful rearrangements](trials.py) with `python3 -m prototype.D09.trials`. Each one passed the central generator and the grip and cable screens. Compare the closest simultaneous grip gaps below in mm against the 0.10 mm requirement. The new [ledger](widths.md) reports the selected grouping’s own reduction ladder, separate from these passing trials.

| Version | Previous HP | Passing alternative HP · gap | Selected HP · gap | Deciding change |
| --- | --- | --- | --- | --- |
| P042-Core | 8 | 7 · 0.15 | 6 · 1.926 | Move both tracks above the dials and put BOTH beneath RANGE. |
| P042-A | 8 | 7 · 0.15 | 7 · 0.30 | Give the seven sockets the full height. Set BLEND and DEPTH at 18.1 and 29.4 mm. |
| P042-B | 10 | 9 · 0.10 | 7 · 0.85 | Take all three strokes above the plugs. LOOP is to the right of DEPTH. |
| P043-Core, A and B | 12 | 11 · 0.20 | 9 · 0.20 | Move SWEEP below DRY and stagger the lower sockets around the moving hand. |
| P044-A | 10 | 9 · 0.24 | 9 · 0.24 | Keep the revised lever and dial positions. Both lever states still face clear space in the overlay. |

The 9 HP feedback trial used all the modelled grip allowance. Moving BLEND to 17.3 mm to buy finger room left only 0.13 mm between DOWN and the slot. The selected 7 HP layout instead moves DOWN to the foot, away from every slot. The seven-jack A version still needs a side column. A 6 HP trial with both knobs at x 20.9 and faders at 13.2 and 24.4 gave Q against BLEND a −2.4 mm grip gap.

## What limits the other arrangements

* Wave Splice Core also uses a short left column. Moving W-CV down from y 94 to 96 mm clears the SHIFT grip while leaving 14 mm to EDGE. For A and B, five sockets down the left at 13.68 mm pitch from y 59.5 put A 2.55 mm inside the WIDTH rear envelope at 6 HP. Use the full column at 7 HP. On Play, the seam pair opens to 19 mm pitch.
* Four overlapping return or band strokes require 4 × 11 mm of finger width, three 0.1 mm gaps and two 0.05 mm edge reserves. The resulting 44.4 mm exceeds the 40.3 mm available at 8 HP. Three overlapping strokes likewise need 33.3 mm, more than 6 HP provides. These bounds assume a continuous bank with paired fingers. They cannot exclude staggered or split arrangements.
* Spectral Imprint keeps 11.24 mm pitch and the 0.8 mm outward HIMID offset across all three options. On B, putting HOLD above the gap between VOICE and CARR replaces the former 10 HP five-plug row with four at 9 HP. CARR and ENV retain 0.313 mm between Ø10 barrels.
* Slope Distortion puts the CVs within 0.8 mm of their tracks. Adding SIGN beside MIX obscured EDGES under a straight lead. Moving SIGN to the head of the left column preserved both gap labels at 7 HP. Try reaching U-CV under that lead and reject the drawing if it masks the socket or makes U-CV look like D-CV.

## Examine each pair

At `/compare/#key=P041-Core&view=plugged`, substitute the key below and switch among bare, cut, plugged and print. The table records what was visible at equal scale. Black and red socket counts in parentheses follow input and output order. These counts match both candidates, their signal diagrams and the per-instance circuit tables. The moving stem marks are three positions of a single track. None of the 30 overlays reports a control name under a modelled lead. Leads can cover the module title or lower screw, and the overlay cannot guarantee an actual plug insertion path.

| Key | Compact observation | Play observation | Reject on a mock-up if… |
| --- | --- | --- | --- |
| P041-Core (3/2) | W-CV sits below B, beside SHIFT. | Both tracks clear the entire socket row. | WIDTH catches a source lead at its low end. |
| P041-A (4/2) | TRIG is the last black socket. | TRIG and EDGE straddle the colour change. | The player repatches width instead of the timing input. |
| P041-B (3/3) | SWAP is last, below JOIN. | The two audio sends are adjacent after EDGE. | The lower output lead prevents following the paired edit. |
| P042-Core (2/3) | RATE is above RANGE and separate from BLEND. | RANGE and RATE face each other across the upper row. | The tuning hand drags the coarse setting. |
| P042-A (4/3) | I and Q occupy successive positions in the left stack. | The two single-letter legends sit between R-CV and UP. | The short I mark disappears beside an angled cord. |
| P042-B (2/3) | LOOP is rightmost, after DEPTH. | Its slot starts above the other two. | Pulling feedback down moves the modulation setting. |
| P043-Core (2/2) | SWEEP is alone below DRY. | SWEEP sits left of the four returns. | A return gets picked as the common sweep. |
| P043-A (2/2) | NORM and FLIP bracket the lever below TAP6. | Both states are visible under the middle taps. | The actual up throw hides NORM. |
| P043-B (3/2) | SPLIT sits above the WET–MIX gap. | The last source sits directly above WET. | The second voice crosses SWEEP on its way down. |
| P044-Core (2/2) | The two middle words have a visible gap. | The wider middle pair clears the response dials. | A middle sweep moves an outer fader. |
| P044-A (2/2) | Order is independent of the lower signed dial. | FLIP sits to the upper right of DECAY. | The throw disturbs either time control. |
| P044-B (3/2) | HOLD sits between the source axes above the foot. | HOLD is the last input in the vertical stack. | Fitting all five plugs moves either neighbour. |
| P045-Core (3/3) | The CVs follow the slope pair. Raw sends sit between leads. | RASP sits higher across a gap. | Opposed fingers bump the residual. |
| P045-A (3/3) | FREE and LOCK sit above U-CV. | The switch is clear of both rate strokes. | The switch position obscures the new job of DOWN. |
| P045-B (3/4) | SIGN heads the U-CV column. | The rightmost red send is beyond MIX. | The gate lead hides a CV name or is mistaken for audio. |

## Screen evidence and boundaries

The central generator and independent motion screen check each arrangement separately. The greatest paired span is 87.1923 mm on P043 Compact within the proposed 105 mm. The smallest lever-to-name distance is 0.11475 mm on the FLIP fronts against 0.05 mm. This is a small reserve and depends on the assumed throw. Every real hand, cable bend, nut, switch, lamp and mechanical check remains open.

Chromium 156.0.8078.79 used the built English Graphite assets in light and dark at 1440 × 900 and 390 × 844. The target was 514 CSS px for each 128.5 mm front at 4 px/mm. The 15 existing 3U examples and both candidates matched. The print images used 600 px for a 150 mm sheet. On P045-B the internal drawing measured about 485.65 CSS px and the bar 188.97 px at the browser’s native mm scale. Check 50 mm on paper separately.

Compared the local stage with the built panel viewer and module index at `/docs/panels/` and `/docs/project/`. The stage scrolled within the page, with wrapped controls on mobile. The desktop and mobile backgrounds were #F2F3F2 and #242629 by theme with #3A4146 and #D3D5D9 foregrounds. The instrument and view survived reload and link return. The first link showed keyboard focus. The synthetic run exercised P001-A, P061-Core, P106-Core and P130-B, including covered legend warnings. There is no built Prototype route in this revision. Collection navigation, filters, selection, export and production route tests remain with the site work. No site CSS or breakpoint changed here.
