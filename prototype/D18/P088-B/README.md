# Tide Compressor · B

**Proposed. Physical hold. Hand and bench tests NOT RUN.**

Patch a bass-rich loop to IN and its kick stem to KEY. Park MAKE, set THRESH and raise LOWCUT until the kick ducks the loop less. Turn SQUASH down and sweep again. The low end of OUT should stay intact.

Core cannot reject bass selectively in the detector. A shared ceiling before SQUASH also limits both the gain command and LOSS here. A large stored peak can still prolong recovery.

The MEMORY lamp follows the weighted slow store. SQUASH lights with positive reduction drive. Watch LOSS on a meter before makeup and listen to OUT after MAKE. An inserted KEY replaces the buffered program feed to the detector.

**Curation.** Hold for tolerance and transient review. The proposed ceiling is 2.924 V nominal. The upper calculation uses 51 kΩ and 100 kΩ at 0.1%, 20 kΩ at 1% and a 5.01 V reference. At 2.93535 V the extra 50 mV error budget leaves only about 15 mV. Test overshoot at 0 and 1 nF.

## Compare the fronts

Compact at 8 HP saves 6 HP against the 14 HP sketch and saves 8 HP against Play. LOWCUT sits in the diamond between the two setup knobs and two releases. Approach FAST and SLOW from the outside and check the central pointer afterwards. Play gives the timing hand more room.

**Try both.** Drive KEY in bursts and patch LOSS. Hold FAST and turn SLOW, then reverse. Check LOWCUT and MAKE after each pass. Reject any sympathetic turn or LOSS over 3 V on the fast key ramp.

### Compact · 8 HP · 40.3 × 128.5 mm

architecture/dimensions.mdx · project panel table

Read left to right below the moving bank. IN → KEY → LOSS → OUT. Let leads hang down so no return climbs over a cap.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 16 HP · 80.9 × 128.5 mm

Move LOWCUT to the foot of the detector column and MAKE to the opposite corner. Use this version if the centre knob gets brushed.

Read down the left edge from IN → KEY → LOSS → OUT. Fit the lowest plug first. Bring upper cords forward of the plugs, then down the left seam.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Diagram and 11 front roles](../../C18/P088-B.md) · [174 proposed parts](../../C18/P088-B.csv) · [Contour paths and grip pairs](study.json) · [Review](../review.md)

Each socket and moving control keeps its circuit legend. Both drawings use the same signal paths. The vertical cord model leaves all names exposed. Check diagonal leads on a mock-up.

## Clearance ledger

Actual / required in mm. The span entry is unused reach within 105 mm. Feature reports the tested print threshold. See the [screen definitions](../../panel-tools/README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | kFAST / neighbour · 0.4 / 0.05 | iIN / neighbour · 2 / 0.05 |
| body | iIN / iKEY · 0.3 / 0.1 | iIN / support · 2.15 / 0.05 |
| column | — | iKEY / oLOSS · 28.66 / 13.68 |
| drape | iIN / sSQUASH · 8.73776 / 0.1 | iIN / kFAST · 14 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSQUASH SQUASH / iIN IN · 1.6164 / 0.05 | sSQUASH SQUASH / sMEMORY MEMORY · 5.2592 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | kFAST FAST / kFAST · 0.9544 / 0.05 |
| motion | kFAST / kLOWCUT · 6.25171 / 0.1 | kFAST / sMEMORY · 9.65 / 0.1 |
| pitch | sMEMORY / sSQUASH · 21.5 / 9.7 | sMEMORY / sSQUASH · 17 / 9.7 |
| plug | iIN / iKEY · 0.584895 / 0.1 | iIN / kFAST · 14.02 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFAST / kLOWCUT · 0.251712 / 0.1 | kFAST / sMEMORY · 4.5 / 0.1 |
| screw | kMAKE / M3-1 · 0.5 / 0.05 | sSQUASH / M3-1 · 9.53881 / 0.05 |
| span | kFAST / kSLOW · 83.5 / 0 | kFAST / kSLOW · 81 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 29.6709 / 12 | jack shoulders · 86 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear rectangle area first fits at 4 HP on a 109.8 mm support inset 0.1 mm per side. The 4 low jacks alone need at least 38.9 mm across with this shallow stagger. Even putting the outer plugs at the seam allowance exceeds 35.16 mm at 7 HP. Each trial contracts only x centres. Other bank shapes remain possible.

| HP | First limiting measurement by deficit | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iIN / iKEY fails column. | 4 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iIN / iKEY fails column. | 4 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iIN / iKEY fails column. | 4 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iIN / iKEY fails column. | 4 / 13.68 |
