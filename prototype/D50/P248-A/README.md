# P248-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the sign and size of an octave error survive swapping a live pair? Patch 440 Hz to IN and 220 Hz to REF. Start SPAN 1500 cents, THR 0.9 and SMOOTH zero. Read CENTS only when LOCK is high. Hold a positive octave then mute REF. Vary smoothing while keeping the span reference visible.

Choose Compact at 8 HP. It saves 5 HP. Keep SMOOTH with SPAN between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put SMOOTH with SPAN across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, vary smoothing while keeping the span reference visible. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p248-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep SMOOTH with SPAN between the left cable exits and the setup column. Follow the thumb vertically.

Try SMOOTH with SPAN. Release the grip to read the marks. Closest simultaneous clearance in mm is kTHR / sSMOOTH · 0.3 / 0.1.

Patch top to bottom at left. HOLD → CENTS → LOCK → SIGN → REF → IN. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Put SMOOTH with SPAN across the centre stroke. Approach from the side and let leads fall below both wrists.

Try SMOOTH with SPAN. Release the grip to read the marks. Closest simultaneous clearance in mm is iHOLD / iREF · 0.908 / 0.1.

Patch left to right below the hands. IN → REF → HOLD → CENTS → LOCK → SIGN. Drop leads vertically. Vertical leads cover 45.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C50 signal trace](../../C50/P248-A.md) · [All 194 fitted instances](../../C50/P248-A.csv) · [BOM](../../C50/P248-A-bom.md)

Parsed circuit digest `fab32dd760dc1b75d7bd2b79cfe9c64daab6e09bbe36139118a8f256a900559d`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 109.0 | 5.55, 107 |
| iREF | tipREF | REF | Analysis audio | 5.45, 91.0 | 16.458, 107 |
| kSPAN | partkSPAN | SPAN | Select bipolar range | 31.05, 42 | 56.44, 27 |
| sSMOOTH | partsSMOOTH | SMOOTH | Average signed cents | 16.25, 73 | 32.82, 54 |
| kTHR | partkTHR | THR | Require correlation | 31.05, 88 | 9.2, 59 |
| oCENTS | partoCENTS | CENTS | Signed deviation | 5.45, 37.0 | 38.274, 107 |
| oLOCK | partoLOCK | LOCK | Two reliable periods | 5.45, 55.0 | 49.182, 107 |
| iHOLD | tipHOLD | HOLD | Latch result | 5.45, 19.0 | 27.366, 107 |
| oSIGN | partoSIGN | SIGN | Positive error | 5.45, 73.0 | 60.09, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kSPAN / neighbour · 0.25 / 0.05 | kSPAN / neighbour · 0.2 / 0.05 |
| body | iHOLD / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iHOLD / oCENTS · 18.0 / 13.68 | — |
| drape | iHOLD / sSMOOTH · 3.3 / 0.1 | iHOLD / sSMOOTH · 30.641953 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSMOOTH SMOOTH / kTHR THR · 6.346 / 0.05 | oCENTS CENTS / iHOLD HOLD · 2.8488 / 0.05 |
| legend | sSMOOTH SMOOTH / iREF · 0.296967 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kTHR / sSMOOTH · 5.45 / 0.1 | kTHR / sSMOOTH · 14.27 / 0.1 |
| plug | oSIGN / sSMOOTH · 2.45 / 0.1 | iHOLD / iREF · 0.908 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTHR / sSMOOTH · 0.3 / 0.1 | iHOLD / iREF · 0.908 / 0.1 |
| screw | iIN / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sSMOOTH / kSPAN · 56.439702 / 0 | sSMOOTH / kSPAN · 56.595797 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 54.54 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kTHR / sSMOOTH · -9.0281 / 0.1 | column · iHOLD / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kTHR / sSMOOTH · -7.1551 / 0.1 | column · iHOLD / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kTHR / sSMOOTH · -5.3188 / 0.1 | column · iHOLD / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kTHR / sSMOOTH · -3.4827 / 0.1 | column · iHOLD / iREF · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kTHR / sSMOOTH · -1.5876 / 0.1 | column · iHOLD / iREF · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iHOLD / iREF · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHOLD / iREF · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iHOLD / iREF · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHOLD / iREF · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kSPAN / neighbour · -0.5064 / 0.05 |
