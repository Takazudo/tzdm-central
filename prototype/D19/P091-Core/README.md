# Echo Relay · P091-Core

**Proposal on physical hold. Hand, print and signal tests remain open.**

Feed a short rim hit to IN. Pan A and B apart and monitor MIX separately. Set TIME1 short and TIME2 long. Lift RETURN cautiously and sweep PASS from local echoes to exchanged answers. Pull KILL to CUT at the bar line.

Listen for a dip around the middle of PASS. This version moves the rhythm between the two lines without asking the player to manage polarity.

Start in CUT with RETURN down. After settling, set DAMP and WET for MIX, then select RUN. Watch both time caps. CUT stops new injection and feedback, so audio already inside each delay can still emerge. The dry contribution can continue.

TIME1 and TIME2 glow with the divider voltage. Read their positions for relative length. PASS and RETURN lamps show hand settings even when XCV biases the route or KILL opens the loop.

**Curation.** Try this first for a two-hand dub break. Rule it out if the repeats grow on any route.

## Compare both fronts

Choose Compact at 11 HP. It saves 4 HP against Play and 3 HP against the 14 HP sketch. Slide sideways from the right return slot to the only lever. Play buys room between the time and return pairs.

**Reject either front if this fails.** Cable A, B and MIX. With both time caps at opposite stops, reach from full RETURN to CUT in one beat. Reverse the caps and repeat. Fail if PASS moves or feedback keeps building.

### Compact · 11 HP · 55.48 × 128.5 mm

Park the time pair above PASS and RETURN. Slide right from RETURN to the bottom switch. Set DAMP and WET above the switch bank. Patch left, top to bottom in this order. IN → XCV → A → B → MIX. Drop leads straight down.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[White print](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 15 HP · 75.8 × 128.5 mm

A gap divides timing from feedback. Each hand can stay in its own pair. The low patch row frees the left wrist to cover TIME1 and TIME2 together. Patch bottom, left to right in this order. IN → XCV → A → B → MIX. Drop leads straight down.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[White print](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Cross-check

Both fronts retain all 12 C19 roles and legends. IN, XCV, A, B, MIX, TIME1, TIME2, PASS, RETURN, DAMP, WET, KILL (RUN up / CUT down).

[Signal flow](../../C19/P091-Core.md) · [Instances](../../C19/P091-Core.csv) · [Contour paths, grips and track ends](study.json) · [Review](../review.md)

## Margins in mm

Each cell shows the limiting pair and actual / required allowance. Span reports unused reach inside 105 mm. Feature is the checked threshold. A dash means the screen does not apply. See the [model and limits](../../panel-tools/README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | kDAMP / neighbour · 0.18 / 0.05 | iIN / neighbour · 0.9 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 1.05 / 0.05 |
| column | iIN / iXCV · 22.5 / 13.68 | — |
| drape | iIN / sPASS · 4.05 / 0.1 | iIN / kDAMP · 17.2986 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sTIME1 TIME1 / oA A · 0.2344 / 0.05 | tKILL RUN / tKILL KILL · 0.71475 / 0.05 |
| legend | tKILL RUN / tKILL · 0.11475 / 0.05 | tKILL RUN / tKILL · 0.11475 / 0.05 |
| motion | kDAMP / sTIME2 · 5.8 / 0.1 | kDAMP / kWET · 8 / 0.1 |
| pitch | sPASS / sRETURN · 14.15 / 9.7 | sTIME1 / sTIME2 · 16 / 9.7 |
| plug | iXCV / sTIME1 · 3.2 / 0.1 | iIN / iXCV · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDAMP / sTIME2 · 0.65 / 0.1 | kDAMP / kWET · 2 / 0.1 |
| screw | oMIX / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 8.5 / 0.05 |
| span | sTIME1 / sTIME2 · 71.3775 / 0 | sRETURN / tKILL · 46.55 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90 / 12 | jack shoulders · 64 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone excludes widths below 6 HP. The paired time controls keep terminal 1 down. They need 14 mm between axes in this bank. A single bank with two more 11.1 mm pitches needs 57.4 mm across including a plug. Stacking the two pairs trades those pitches for a 14.6 mm pinch pitch and a 9.05 mm dial edge. This row needs 5.05 + 10.6 + 14 + 14.6 + 9.05 = 53.3 mm.
Each trial keeps full-size controls and y positions while compressing x coordinates. A failure rejects only that arrangement.

| HP | Screen | Actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kDAMP / sTIME2 fails reach. | kDAMP / sTIME2 · -6.3079 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sPASS / sRETURN fails orientation. | sPASS / sRETURN · 8.9675 / 14 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sPASS / sRETURN fails orientation. | sPASS / sRETURN · 10.2784 / 14 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sPASS / sRETURN fails orientation. | sPASS / sRETURN · 11.5587 / 14 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sPASS / sRETURN fails orientation. | sPASS / sRETURN · 12.8799 / 14 |

### Play at reduced pitch

Same compression and width sources as Compact. The wider drawing keeps the reach and cable separation described above. A clear screen here still needs full print review. None beats the selected width.

| HP | Width in mm | First limiting test or screen result |
| --- | --- | --- |
| 6 | 30.0 | column · iIN / iXCV · 0 / 13.68 |
| 7 | 35.16 | column · iIN / iXCV · 0 / 13.68 |
| 8 | 40.3 | column · iIN / iXCV · 0 / 13.68 |
| 9 | 45.32 | reach · kDAMP / kWET · -6.0422 / 0.1 |
| 10 | 50.5 | reach · kDAMP / kWET · -4.6755 / 0.1 |
| 11 | 55.48 | reach · kDAMP / kWET · -3.3615 / 0.1 |
| 12 | 60.6 | reach · kDAMP / kWET · -2.0105 / 0.1 |
| 13 | 65.64 | reach · kDAMP / kWET · -0.6807 / 0.1 |
| 14 | 70.8 | Clear at this screen only |
