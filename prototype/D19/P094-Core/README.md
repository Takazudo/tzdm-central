# Moving Null · P094-Core

**Proposal on physical hold. Hand, print and signal tests remain open.**

Send a bright sustained note to IN. Set MIX halfway and DEPTH down. Listen to SUM and check SHIFT separately. Throw INVERT from POS to NEG and slide only LAG. Peaks and dips should exchange places.

This is the simplest polarity comparison. With modulation stopped, doubling the relative delay should halve the spacing between adjacent dips on a swept sine.

Set DAMP to minimum for the clearest comparison. With DEPTH down, park RATE. Look at MIX before and after throwing INVERT. Compare SUM against SHIFT, the signed moving branch alone. Both paths at SUM share the converter timebase.

Red follows each slider. A bright LAG cannot report the relative delay once CV moves it. Use the lever to read polarity.

**Curation.** Start here for the clearest notch-spacing test. Check path alignment if the dips fill in.

## Compare both fronts

Choose Compact at 8 HP. It saves 5 HP against Play and 4 HP against the 12 HP sketch. A low central lever keeps the switching finger below the MIX sweep. Play moves that lever above MIX for a top approach.

**Reject either front if this fails.** Patch CV at zero, SUM and SHIFT. Mark MIX halfway. Flip twice, then sweep LAG alone. Reject any shift at MIX, a cable over the lever or a polarity change missing from SHIFT.

### Compact · 8 HP · 40.3 × 128.5 mm

Read the sweep above the cable row. RATE and DAMP flank a lower INVERT lever, away from the MIX cap. Patching below keeps LAG clear at the left edge. Patch bottom, left to right in this order. IN → CV → SUM → SHIFT. Drop leads straight down.

architecture/dimensions.mdx · project panel table

[White print](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 13 HP · 65.64 × 128.5 mm

Start at the top with RATE and DAMP. Flip above MIX, then reach down to LAG. Left-side cables make the lower stroke accessible from below. Patch left, top to bottom in this order. IN → CV → SUM → SHIFT. Drop leads straight down.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[White print](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Cross-check

Both fronts retain all 10 C19 roles and legends. LAG, DEPTH, MIX, RATE, DAMP, INVERT (POS up / NEG down), IN, CV, SUM, SHIFT.

[Signal flow](../../C19/P094-Core.md) · [Instances](../../C19/P094-Core.csv) · [Contour paths, grips and track ends](study.json) · [Review](../review.md)

## Margins in mm

Each cell shows the limiting pair and actual / required allowance. Span reports unused reach inside 105 mm. Feature is the checked threshold. A dash means the screen does not apply. See the [model and limits](../../panel-tools/README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iIN / neighbour · 0.2 / 0.05 | iCV / neighbour · 0.45 / 0.05 |
| body | iIN / support · 0.35 / 0.05 | iCV / support · 0.6 / 0.05 |
| column | — | iCV / iIN · 30 / 13.68 |
| drape | oSUM / tINVERT · 10.0671 / 0.1 | iIN / kRATE · 4.55 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tINVERT POS / tINVERT INVERT · 0.6581 / 0.05 | tINVERT POS / tINVERT INVERT · 0.6581 / 0.05 |
| legend | tINVERT POS / tINVERT · 0.1362 / 0.05 | tINVERT POS / tINVERT · 0.1362 / 0.05 |
| motion | kDAMP / tINVERT · 7.22062 / 0.1 | sDEPTH / sLAG · 6.3 / 0.1 |
| pitch | sDEPTH / sLAG · 14.45 / 9.7 | sDEPTH / sLAG · 13 / 9.7 |
| plug | iCV / oSUM · 0.407745 / 0.1 | iIN / kRATE · 5.66741 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCV / oSUM · 0.407745 / 0.1 | kDAMP / kRATE · 2 / 0.1 |
| screw | iCV / M3-2 · 9.38684 / 0.05 | oSHIFT / M3-2 · 8.5 / 0.05 |
| span | sMIX / tINVERT · 37.9738 / 0 | sMIX / tINVERT · 39.6776 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 30.0501 / 12 | jack shoulders · 90 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone excludes widths below 5 HP. Four straight Ø10 plugs with 0.1 mm between neighbours and 0.05 mm at each edge need 40.4 mm. Staggering the plugs by 3 mm frees the horizontal pitch. A fourth slider needs a bank of at least 44.4 mm. A fifth socket moves the plugs to a column beside three faders requiring 43.4 mm in all.
Each trial keeps full-size controls and y positions while compressing x coordinates. A failure rejects only that arrangement.

| HP | Screen | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iCV / iIN fails column. | iCV / iIN · 3 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCV / iIN fails column. | iCV / iIN · 3 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCV / iIN fails column. | iCV / iIN · 3 / 13.68 |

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
| 12 | 60.6 | adjacent · iCV / neighbour · 0.0315 / 0.05 |
