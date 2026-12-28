# Moving Null · P094-A

**Proposal on physical hold. Hand, print and signal tests remain open.**

Play a short metallic hit into IN. Begin at zero RETURN, set MIX halfway and shorten LAG. Raise RETURN slowly and alternate POS and NEG. Compare the ring at SHIFT with the comb at SUM.

The limited regeneration uses the damped tap before inversion. Changing the output sign should leave the regeneration law intact.

Set DAMP to minimum for the clearest comparison. With DEPTH down, park RATE. Look at MIX before and after throwing INVERT. Compare SUM against SHIFT, the signed moving branch alone. Both paths at SUM share the converter timebase.

Red follows each slider. A bright LAG cannot report the relative delay once CV moves it. Use the lever to read polarity.

**Curation.** Choose for pitched metal tails. Check stability near the shortest delay and maximum return.

## Compare both fronts

Choose Compact at 9 HP. It saves 6 HP against Play and 7 HP against the 16 HP sketch. RETURN occupies its own slot between DEPTH and MIX. Play gives the polarity hand a separate upper approach.

**Reject either front if this fails.** Patch CV at zero, SUM and SHIFT. Leave MIX halfway, throw INVERT and sweep LAG alone. Then change RETURN beside MIX. Reject any balance drift, unintended feedback change or growing ring.

### Compact · 9 HP · 45.32 × 128.5 mm

Read the sweep above the cable row. RATE and DAMP flank a lower INVERT lever, away from the MIX cap. Patching below keeps LAG clear at the left edge. Patch bottom, left to right in this order. IN → CV → SUM → SHIFT. Drop leads straight down.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[White print](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 15 HP · 75.8 × 128.5 mm

Start at the top with RATE and DAMP. Flip above MIX, then reach down to LAG. Left-side cables make the lower stroke accessible from below. Patch left, top to bottom in this order. IN → CV → SUM → SHIFT. Drop leads straight down.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[White print](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Cross-check

Both fronts retain all 11 C19 roles and legends. LAG, DEPTH, MIX, RATE, DAMP, INVERT (POS up / NEG down), IN, CV, SUM, SHIFT, RETURN.

[Signal flow](../../C19/P094-A.md) · [Instances](../../C19/P094-A.csv) · [Contour paths, grips and track ends](study.json) · [Review](../review.md)

## Margins in mm

Each cell shows the limiting pair and actual / required allowance. Span reports unused reach inside 105 mm. Feature is the checked threshold. A dash means the screen does not apply. See the [model and limits](../../panel-tools/README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iIN / neighbour · 0.2 / 0.05 | iCV / neighbour · 0.45 / 0.05 |
| body | iIN / support · 0.35 / 0.05 | iCV / support · 0.6 / 0.05 |
| column | — | iCV / iIN · 30 / 13.68 |
| drape | oSUM / tINVERT · 10.3378 / 0.1 | iIN / kRATE · 4.55 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tINVERT POS / tINVERT INVERT · 0.6581 / 0.05 | tINVERT POS / tINVERT INVERT · 0.6581 / 0.05 |
| legend | tINVERT POS / tINVERT · 0.1362 / 0.05 | tINVERT POS / tINVERT · 0.1362 / 0.05 |
| motion | sDEPTH / sRETURN · 4.606 / 0.1 | sDEPTH / sLAG · 6.3 / 0.1 |
| pitch | sDEPTH / sRETURN · 11.306 / 9.7 | sDEPTH / sLAG · 13 / 9.7 |
| plug | iCV / iIN · 2.02038 / 0.1 | iIN / kRATE · 5.66741 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sDEPTH / sRETURN · 0.306 / 0.1 | kDAMP / kRATE · 2 / 0.1 |
| screw | iCV / M3-2 · 9.98455 / 0.05 | oSHIFT / M3-2 · 8.5 / 0.05 |
| span | sMIX / tINVERT · 37.3883 / 0 | sMIX / tINVERT · 40.0797 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 35.0486 / 12 | jack shoulders · 90 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone excludes widths below 5 HP. Four straight Ø10 plugs with 0.1 mm between neighbours and 0.05 mm at each edge need 40.4 mm. Staggering the plugs by 3 mm frees the horizontal pitch. A fourth slider needs a bank of at least 44.4 mm. A fifth socket moves the plugs to a column beside three faders requiring 43.4 mm in all.
Each trial keeps full-size controls and y positions while compressing x coordinates. A failure rejects only that arrangement.

| HP | Screen | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iCV / iIN fails column. | iCV / iIN · 3 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCV / iIN fails column. | iCV / iIN · 3 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCV / iIN fails column. | iCV / iIN · 3 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sDEPTH / sRETURN fails reach. | sDEPTH / sRETURN · -0.9464 / 0.1 |

### Play at reduced pitch

Same compression and width sources as Compact. The wider drawing keeps the reach and cable separation described above. A clear screen here still needs full print review. None beats the selected width.

| HP | Width in mm | First limiting test or screen result |
| --- | --- | --- |
| 5 | 25.0 | reach · kDAMP / kRATE · -11.4037 / 0.1 |
| 6 | 30.0 | reach · kDAMP / kRATE · -10.0844 / 0.1 |
| 7 | 35.16 | reach · kDAMP / kRATE · -8.723 / 0.1 |
| 8 | 40.3 | reach · kDAMP / kRATE · -7.3667 / 0.1 |
| 9 | 45.32 | reach · kDAMP / kRATE · -6.0422 / 0.1 |
| 10 | 50.5 | reach · kDAMP / kRATE · -4.6755 / 0.1 |
| 11 | 55.48 | reach · kDAMP / kRATE · -3.3614 / 0.1 |
| 12 | 60.6 | reach · kDAMP / kRATE · -2.0105 / 0.1 |
| 13 | 65.64 | reach · kDAMP / kRATE · -0.6807 / 0.1 |
| 14 | 70.8 | Clear at this screen only |
