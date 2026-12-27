# Timbre drawing review

**Author review by Codex. Independent review pending. Physical hold.** The [width ledger](widths.md) opens one page per version with the test for both fronts, calculated grip limits, other screens, diagrams and 62 rejected trials across the set. Limits apply to the tested arrangements only.

Reviewed drawing revision `64366f2fb46da600b8e37305e1c1b2f35834ac29` against the integrated [circuit studies](../C09/README.md) at `8e2cb19476ab0408c8f0bf0e9e1590ab369ffd63`. The generated comparison hash manifest has SHA-256 `da259d7b18ea5bc203a3820314b2aa3ab0b103e4602b56022b0c9286eccad748`. Reproduce with the [comparison harness](../panel-tools/README.md) and `--design-dir prototype/D09`. This is a local drawing study outside the site.

## What changed under inspection

* The first six-socket Wave Splice column left 0.27 mm between W-CV and the WIDTH opening against a 0.3 mm generator limit. The revised 18.2 mm WIDTH axis clears it. On Play, moving both tracks left 3 mm retained their 19 mm pitch and freed the LEVEL grip.
* Sideband Pair initially left 0.528 mm between BOTH and BLEND. Raising the entire compact bank 4 mm puts the names on different lines with 3.6476 mm between their boxes. A narrower hand arrangement at 7 HP put BLEND at 17.4 and DEPTH at 28.6 mm. DOWN then touched the swept stem. The three-track trial at 9 HP also left only 0.02 mm at LOOP’s outside grip against 0.05 mm.
* Spectral Imprint Core fits at 9 HP with 11.24 mm pitch. A 0.8 mm outward offset of the HIMID name increases the middle ink gap from about 1.53 to 2.33 mm. On A, transplanting FLIP at 25.25 mm into the 9 HP trial put its grip 3.43 mm inside DECAY’s. On B the foot alone needs five 10 mm plugs, four 0.1 mm gaps and two 0.05 mm seam reserves. This uses all 50.5 mm at 10 HP. Measure actual plug barrels and threaded strip alignment before trusting it. Prefer Play immediately if they exceed the model.
* Three side-by-side names on the low Slope Distortion row cleared the ideal cable model but EDGES read into MIX. MIX moved up next to D-CV. ROUND and EDGES now sit at 13 and 27 mm between the hanging leads, with names directly above. U-CV stays offset to the right of the IN cord. Inserting lower plugs first still needs a real trial.

## Examine each pair

At `/compare/#key=P041-Core&view=plugged`, substitute the key below and switch among bare, cut, plugged and print. The table records what was visible at equal scale. Black and red socket counts in parentheses follow input and output order. These counts match both candidates, their signal diagrams and the per-instance circuit tables. The moving stem marks are three positions of a single track. None of the 30 overlays reports a control name under a modelled lead. Leads can cover the module title or lower screw, and the overlay cannot guarantee an actual plug insertion path.

| Key | Compact observation | Play observation | Reject on a mock-up if… |
| --- | --- | --- | --- |
| P041-Core (3/2) | W-CV sits below the left stroke. | Both tracks clear the entire socket row. | WIDTH catches a source lead at its low end. |
| P041-A (4/2) | TRIG is the last black socket. | TRIG and EDGE straddle the colour change. | The player repatches width instead of the timing input. |
| P041-B (3/3) | SWAP is last, below JOIN. | The two audio sends are adjacent after EDGE. | The lower output lead prevents following the paired edit. |
| P042-Core (2/3) | RATE is above RANGE and separate from BLEND. | RANGE and RATE face each other across the upper row. | The tuning hand drags the coarse setting. |
| P042-A (4/3) | I and Q occupy successive positions in the left stack. | The two single-letter legends sit between R-CV and UP. | The short I mark disappears beside an angled cord. |
| P042-B (2/3) | LOOP is rightmost, after DEPTH. | Its slot starts above the other two. | Pulling feedback down moves the modulation setting. |
| P043-Core (2/2) | The fifth slot drops below TAP6. | SWEEP moves across the full return bank to the left. | A return gets picked as the common sweep. |
| P043-A (2/2) | NORM and FLIP bracket the lever below DRY. | Both states are visible under the middle taps. | The actual up throw hides NORM. |
| P043-B (3/2) | SPLIT takes the middle of the foot. | The last source sits directly above WET. | The second voice crosses SWEEP on its way down. |
| P044-Core (2/2) | The two middle words have a visible gap. | The wider middle pair clears the response dials. | A middle sweep moves an outer fader. |
| P044-A (2/2) | Order is independent of the lower signed dial. | FLIP sits to the upper right of DECAY. | The throw disturbs either time control. |
| P044-B (3/2) | The central black HOLD separates CARR from ENV. | HOLD is the last input in the vertical stack. | Fitting all five plugs moves either neighbour. |
| P045-Core (3/3) | CVs align with the slopes above, the raw sends sit between leads. | RASP sits higher across a gap. | Opposed fingers bump the residual. |
| P045-A (3/3) | FREE and LOCK remain above MIX. | The switch is clear of both rate strokes. | The switch position obscures the new job of DOWN. |
| P045-B (3/4) | SIGN extends the low row to the right. | The rightmost red send is beyond MIX. | The gate lead hides a CV name or is mistaken for audio. |

## Screen evidence and boundaries

The central generator and independent motion screen check each arrangement separately. The greatest paired span is 79.3194 mm on P042-A Play within the proposed 105 mm. The smallest lever-to-name distance is 0.11475 mm on the FLIP fronts against 0.05 mm. This is a small reserve and depends on the assumed throw. Every real hand, cable bend, nut, switch, lamp and mechanical check remains open.

Chromium 156.0.8078.79 used the built English Graphite assets in light and dark at 1440 × 900 and 390 × 844. The target was 514 CSS px for each 128.5 mm front at 4 px/mm. The 15 existing 3U examples and both candidates matched. The print images used 600 px for a 150 mm sheet. On P045-B the internal drawing measured about 485.65 CSS px and the bar 188.97 px at the browser’s native mm scale. Check 50 mm on paper separately.

Compared the local stage with the built panel viewer and module index at `/docs/panels/` and `/docs/project/`. The stage scrolled within the page, with wrapped controls on mobile. The desktop and mobile backgrounds were #F2F3F2 and #242629 by theme with #3A4146 and #D3D5D9 foregrounds. The instrument and view survived reload and link return. The first link showed keyboard focus. The synthetic run exercised P001-A, P061-Core, P106-Core and P130-B, including covered legend warnings. There is no built Prototype route in this revision. Collection navigation, filters, selection, export and production route tests remain with the site work. No site CSS or breakpoint changed here.
