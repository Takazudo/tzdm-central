# Falling Echo · A

**Proposed · physical hold · hand and hardware tests NOT RUN**

Send TICK to a drum and ACC to its brightness input. Use a 160 ms launch, half ratio, 30 ms floor and 50% loss. Set FEED to ADD and BOOST to 5 V. Strike once at zero for a reference, then repeat from idle with a second HIT at 200 ms. Listen to the 240 ms stroke in both runs. Expect a brighter drum on the repeat, with about 3.6–3.9 V on ACC compared with 2.5 V in the reference run.

ADD restores some energy without moving a running deadline. NEW restarts the phrase and ignores BOOST, with the next stroke at 360 ms.

## Play it

Set BOOST before launching and keep the faders still through the comparison. Listen at 240 ms for the extra energy because the LOSS lamp cannot show the ADD boost at 200 ms. On a separate run, turn FLOOR while holding GAP steady, then pull RATIO and push LOSS.

GAP and RATIO light with their settings. The LOSS lamp follows the ACC-driven wiper and dims as LOSS rises. ADD tops up the pending sample in a separate store, so expect no immediate change at 200 ms. The next rebound copies that sample to ACC. Lamp response still needs a physical check.

**Try to break it.** Patch both markers and BOOST. Reach past FEED for FLOOR without moving LOSS. Reject a shifted second stroke in ADD or a retained boost in NEW.

**Curation.** Keep for players layering quiet rolls under harder hits. Hold for injection timing near an accent transfer.

## Compare at the same height

Compact keeps 8 HP, saving 3 HP against Play and 2 HP against the 10 HP sketch. The change from a slider to a dial identifies the minimum by touch. Play is easier to read when adjusting only timing.

### Compact · 8 HP

Sweep the first two slots for timing. Drop from LOSS to the round FLOOR control to cut off the short intervals. FEED sits below GAP opposite FLOOR. BOOST ends the upper jack row.

Bring HIT and STOP in from below. Let their leads fall between the return labels. Keep the lower right free for LAST.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 11 HP

FLOOR moves under GAP and RATIO. A wider gap to LOSS separates time from energy. FEED is to the right of FLOOR. BOOST is the third input down.

Run the leads down the left edge, with the returns below the launch inputs. Approach FLOOR from below the timing pair.

55.48 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Reading the drawing

[Signal diagram and 11 controls](../../C04/P016-A.md) · [Parts by instance](../../C04/P016-A.csv) · [Contour paths and track ends](study.json) · [Review and assumptions](../review.md)

Both alternatives use the same labels, switch positions and fittings. The two columns give limiting pair and actual / required distance in mm. Span reports room left inside 105 mm. Feature is the generator threshold.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iHIT / neighbour · 0.3 / 0.05 | iBOOST / neighbour · 1 / 0.05 |
| body | iHIT / support · 0.45 / 0.05 | iBOOST / support · 1.15 / 0.05 |
| column | iBOOST / oACC · 18 / 13.68 | iBOOST / iSTOP · 18.4 / 13.68 |
| drape | iBOOST / kFLOOR · 12.0176 / 0.1 | iBOOST / kFLOOR · 6 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tFEED NEW / tFEED FEED · 0.71475 / 0.05 | tFEED NEW / tFEED FEED · 0.71475 / 0.05 |
| legend | tFEED NEW / tFEED · 0.10485 / 0.05 | tFEED NEW / tFEED · 0.10485 / 0.05 |
| motion | sGAP / sRATIO · 4.9 / 0.1 | sGAP / sRATIO · 5.3 / 0.1 |
| pitch | sGAP / sRATIO · 11.6 / 9.7 | sGAP / sRATIO · 12 / 9.7 |
| plug | oACC / oLAST · 1.4 / 0.1 | iBOOST / sGAP · 5.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sGAP / sRATIO · 0.6 / 0.1 | sGAP / sRATIO · 1 / 0.1 |
| screw | oTICK / M3-2 · 7.6118 / 0.05 | oLAST / M3-2 · 7.5 / 0.05 |
| span | sGAP / kFLOOR · 50.0814 / 0 | sGAP / kFLOOR · 50.6671 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 34.7288 / 12 | jack shoulders · 92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The rear envelopes first fit by area alone at 5 HP. Keep the Compact heights and compress only the horizontal positions. Each failed trial rules out that arrangement alone.

| HP | Width and failure | Limiting pair · actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iBOOST / iSTOP fails column. | iBOOST / iSTOP · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iBOOST / iSTOP fails column. | iBOOST / iSTOP · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sGAP / sRATIO fails reach. | sGAP / sRATIO · -0.8795 / 0.1 |
