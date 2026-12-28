# Drawing review at the same scale

[Pair ledger](choices.md) · [Measurement assumptions and holds](README.md) · [Comparison tool](../panel-tools/README.md)

This is a review of drawings. The independent check of each pair, printed ruler check, cable mockups, hand trials and bench work remain open. For each row, open the corresponding version in the ledger for its patch, rejection task, front population, limiting pairs and full width history.

## What was checked

The [reference revision](https://github.com/Takazudo/tzdm-central/tree/e0d34f94360d69dc5e4018bab5f3256154ff0c87) contains [the circuit revision](https://github.com/Takazudo/tzdm-central/tree/734d39acb4be57b179fc92fb8cb967ae60215757/prototype/C10). The local harness manifest for the 120 reviewed SVGs has SHA-256 `ed8d6078a1f7d2b4360d643304f05cfc39620a6bb846c0191273b441ca03fb7a`. The design records have SHA-256 `6ba7fc03efd4d3cfb5bb22cb092a2d298b267bc92fbba2207a70ed418a24f142`.

* Chromium 156.0.8078.79 loaded the built English Graphite styles and 15 existing 3U references on the local `/compare/` harness. For each version use `#key=P048-B&view=plugged` with its key and select Bare, Cutouts, Plugged and Scale print. Each view showed both arrangements. The runs covered 1440 × 900 and 390 × 844, both light and dark. All 17 images decoded in each state. Both fronts and all references stood 514 CSS px high at 4 px/mm, with the two sheets at 600 px and nominal panel widths within one pixel. Print emulation gave 150 mm sheet height, embedded 128.5 mm metal and 50 mm line within 0.1 CSS px of nominal conversion.
* The controls wrapped on the phone. The comparison scrolled independently with no horizontal page overflow. The P048-B pair could be followed across to the reference bank. The focus outline and theme colours followed the Graphite tokens. Light and dark backgrounds were rgb(242,243,242) and rgb(36,38,41). The same contour colours remained visible in both. No page errors or control-name coverage warnings appeared in the final set. The translucent leads still cross some title lettering, so read the version before inserting plugs.
* Reload retained P046-A plugged. Tab reached the viewer link. Returning from `/docs/panels/` and `/docs/project/` recovered P050-B. The reference viewer switched bare and populated layers, selected MIX4 and exposed its drawing link. ModuleIndex is on `/docs/playground/` in this build. An unmatched term gave the empty state and clearing it restored 15 families. The synthetic comparison also exercised P001-A, P061-Core, P106-Core and P130-B including obscured-label warnings. No breakpoint or site code changed.
* The local build returned HTTP 404 at `/docs/prototype/` and the five `/docs/prototype/p046/` through `/docs/prototype/p050/` routes. These studies sit outside that build. Public detail navigation, component links, exports, filters, mobile navigation and selection on the integrated pages still require site review.
* The master generator returned zero errors on every front. The cut, bare, plugged and sheet views agreed on the openings and the three printed views shared their ink. The diagram, label, role, state, front instance and quantity checks covered all 166 controls twice for placement. The minimum web to the M3 edge was 0.905 mm against 0.8. The least distance left to a moving screw head was 6.25 mm. The closest cable to a non-jack gesture left 5.3 mm on P049-A. The longest paired span was 94.689 mm between VENT and the TONGUE socket on P050-B Play. Treat the socket as a plug envelope. The check does not model fingers wrapping a plug during insertion.
* Each width history has a lower bound and narrower rejection per whole HP. The tables cover 55 widths across the fifteen versions, with both groupings tested at each width. These are reductions of the two proposed arrangements. Hold any narrower design that needs different control sizes, a moved fixing or hidden text for separate review.

## What to inspect in each pair

| Version | Compact observation | Play observation | Check next |
|---|---|---|---|
| P046-Core | POS starts the row above FREQ, clear of the signed tick at the other end | The two heights separate attack from response | Find the same null after retuning |
| P046-A | DAMP is black before two red returns | The offset brake name sits beside its own socket below P-CV | Trace DAMP through a full patch before retriggering |
| P046-B | Five slots put the pickup at the opposite edge from POS | The pickup starts the lower trio | Listen for a pickup step while leaving HARD fixed |
| P047-Core | BURST sits under the raised PICK at the opposite end to LENGTH | The lower three strokes read together | Check that angled EXC does not deflect the hand |
| P047-A | INVERT, POS and NEG read in order between return bank and jacks | BURST and switch are farther apart | Read the lower state with the lever down |
| P047-B | TOUCH is flanked by EXC and RAW | The left stack leaves an opening between TOUCH and STRING | Confirm which packet survives a held touch |
| P048-Core | The two equal tails flank the lowest slot | The deeper centre step aligns with MIX | Distinguish a solo peak from cancellation in MIX |
| P048-A | WEIGHT forms the low corner of the triangle above A-IN and LINK | Three level knobs share a baseline | Check a pinched WEIGHT against the patched inputs |
| P048-B | The four low sockets alternate in height. LIFT follows red B | LIFT moves left and A, MIX and B line up | Route upper cables forward and check both directions of isolation |
| P049-Core | The diagonal pitch pair leaves the lower SPEED stop exposed | The shifted S-CV name separates from the PRESS stroke | Re-enter low speed after a tuning move |
| P049-A | FWD appears above the lever and REV below. REV also names the switch | The level row opens more space beside the lever | Read the tip position rather than relying on the heading |
| P049-B | ROSIN ends the row beside LOSS | The last two slots exchange positions, moving grain next to SPEED | Repeat onset with one hand resting on the speed cap |
| P050-Core | Two input holes and two staggered listening holes stay below the pitch pair | The wind colour starts lower than AIR and VENT | Return AIR to zero past both CV leads |
| P050-A | The small 2 above BORE's pivot reaches the 0.05 mm legend limit | The extra width changes the knob approach, leaving that same local limit | Check the actual lever at both stops before crediting either label |
| P050-B | Raising TONGUE 2.5 mm separated it visually from BREATH | TONGUE ends the stack left of PIPE | Check a short interruption with a full lead set |

## Changes after comparison

On P048-B the straight 9 HP rows gave −0.195 mm between adjacent Ø10 plugs. Alternating heights by 3 mm gives 0.254 mm at A-IN and LINK against 0.1 required. A narrower reach screen alone would miss the lead depth problem in the [cable notes](README.md).

On P050-B the first level input row passed the box check but BREATH and TONGUE read as a single line. Moving TONGUE up 4 mm touched TUNE's label box. The 2.5 mm rise leaves 0.6304 mm minimum between names. The before and after captures differed on that Compact set alone. Rechecking all four views preserved the Play arrangement and all other drawing hashes.
