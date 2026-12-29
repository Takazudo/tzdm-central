# Moving Null · P094-B

**Proposal on physical hold. Hand, print and signal tests remain open.**

Hold a steady tone at IN. Set MIX halfway, choose NEG and lower DEPTH and DAMP. With CV at zero, bring LAG to the calibrated 6 ms test point. Slowly sweep ANCHOR through zero and compare SUM with SHIFT.

The reference moves past the delayed tap. Listen for the dip at equality and check that the leading branch changes sides. Use a removable service witness for the calibrated LAG position. There is no centre detent.

Set DAMP to minimum for the clearest comparison. With DEPTH down, park RATE. Look at MIX before and after throwing INVERT. Compare SUM against SHIFT, the signed moving branch alone. Both paths at SUM share the converter timebase.

Red follows each slider. A bright LAG cannot report the relative delay once CV moves it. Use the lever to read polarity.

**Curation.** Hold for calibration review. Test the proposed 1 kHz residual before describing the crossing as accurate.

## Compare both fronts

Choose Compact at 9 HP. It saves 4 HP against Play and 5 HP against the 14 HP sketch. The top socket takes ANCHOR on both. Compact keeps the lever below the stroke. Play gives the reference lead more room beside the upper dials.

**Reject either front if this fails.** Patch CV, ANCHOR, SUM and SHIFT. Flip at half MIX, park ANCHOR and sweep only LAG. Reject a moved balance, touching plugs or a null that cannot be repeated after calibration.

### Compact · 9 HP · 45.32 × 128.5 mm

Patch ANCHOR above IN and CV. Leave the bottom right clear for INVERT below MIX. The two dials stack to the left of the lever. Patch left, top to bottom in this order. ANCHOR → IN → CV → SUM → SHIFT. Drop leads straight down.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[White print](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 13 HP · 65.64 × 128.5 mm

Start at the top with RATE and DAMP. Flip above MIX, then reach down to LAG. Left-side cables make the lower stroke accessible from below. Patch left, top to bottom in this order. ANCHOR → IN → CV → SUM → SHIFT. Drop leads straight down.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[White print](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Cross-check

Both fronts retain all 11 C19 roles and legends. LAG, DEPTH, MIX, RATE, DAMP, INVERT (POS up / NEG down), IN, CV, SUM, SHIFT, ANCHOR.

[Signal flow](../../C19/P094-B.md) · [Instances](../../C19/P094-B.csv) · [Contour paths, grips and track ends](study.json) · [Review](../review.md)

## Margins in mm

Each cell shows the limiting pair and actual / required allowance. Span reports unused reach inside 105 mm. Feature is the checked threshold. A dash means the screen does not apply. See the [model and limits](../../panel-tools/README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sMIX / neighbour · 0.2 / 0.05 | iANCHOR / neighbour · 0.45 / 0.05 |
| body | iANCHOR / support · 0.6 / 0.05 | iANCHOR / support · 0.6 / 0.05 |
| column | iANCHOR / iIN · 22.5 / 13.68 | iANCHOR / iIN · 22.5 / 13.68 |
| drape | iANCHOR / sLAG · 4 / 0.1 | iANCHOR / kRATE · 4.55 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tINVERT POS / tINVERT INVERT · 0.6581 / 0.05 | tINVERT POS / tINVERT INVERT · 0.6581 / 0.05 |
| legend | tINVERT POS / tINVERT · 0.1362 / 0.05 | tINVERT POS / tINVERT · 0.1362 / 0.05 |
| motion | sDEPTH / sLAG · 4.635 / 0.1 | sDEPTH / sLAG · 6.3 / 0.1 |
| pitch | sDEPTH / sLAG · 11.335 / 9.7 | sDEPTH / sLAG · 13 / 9.7 |
| plug | iIN / sLAG · 3.15 / 0.1 | iANCHOR / kRATE · 5.66741 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sDEPTH / sLAG · 0.335 / 0.1 | kDAMP / kRATE · 2 / 0.1 |
| screw | oSHIFT / M3-2 · 8.5 / 0.05 | oSHIFT / M3-2 · 8.5 / 0.05 |
| span | sMIX / tINVERT · 37.5305 / 0 | sMIX / tINVERT · 39.6776 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90 / 12 | jack shoulders · 90 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone excludes widths below 5 HP. Four straight Ø10 plugs with 0.1 mm between neighbours and 0.05 mm at each edge need 40.4 mm. Staggering the plugs by 3 mm frees the horizontal pitch. A fourth slider needs a bank of at least 44.4 mm. A fifth socket moves the plugs to a column beside three faders requiring 43.4 mm in all.
Each trial keeps full-size controls and y positions while compressing x coordinates. A failure rejects only that arrangement.

| HP | Screen | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). oSHIFT SHIFT / kDAMP fails legend. | oSHIFT SHIFT / kDAMP · -5.2928 / 0.05 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). oSHIFT SHIFT / kDAMP fails legend. | oSHIFT SHIFT / kDAMP · -4.58067 / 0.05 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oSHIFT SHIFT / kDAMP fails legend. | oSHIFT SHIFT / kDAMP · -2.69466 / 0.05 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sDEPTH / sLAG fails reach. | sDEPTH / sLAG · -0.9206 / 0.1 |

### Play at reduced pitch

Same compression and width sources as Compact. The wider drawing keeps the reach and cable separation described above. A clear screen here still needs full print review. None beats the selected width.

| HP | Width in mm | First limiting test or screen result |
| --- | --- | --- |
| 5 | 25.0 | reach · kDAMP / kRATE · -10.3827 / 0.1 |
| 6 | 30.0 | reach · kDAMP / kRATE · -8.8592 / 0.1 |
| 7 | 35.16 | reach · kDAMP / kRATE · -7.287 / 0.1 |
| 8 | 40.3 | reach · kDAMP / kRATE · -5.7209 / 0.1 |
| 9 | 45.32 | reach · kDAMP / kRATE · -4.1914 / 0.1 |
| 10 | 50.5 | reach · kDAMP / kRATE · -2.613 / 0.1 |
| 11 | 55.48 | reach · kDAMP / kRATE · -1.0956 / 0.1 |
| 12 | 60.6 | adjacent · iANCHOR / neighbour · 0.0315 / 0.05 |
