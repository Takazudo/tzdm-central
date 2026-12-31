# P230-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I let an external effect answer in the next bar while returning to fresh dry sound? Feed IN, patch SEND through an external processor at unity to RET, clock TAKE at 150 BPM. DELAY zero, FADE 80 ms. Compare OUT through two bars. Pulse SWAP before the next downbeat and monitor GATE. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Watch the return lead while sweeping FADE from the delay grip toward dry. Trace the cable path first. Try FADE with DELAY, FADE with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kDELAY / sFADE · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 7 HP. Sweep FADE beside RET, above the send hand. Reach down the right column from DELAY to MIX. Play changes the grip sequence. Sweep FADE between DELAY at upper left and MIX at lower right. Patch the return below both.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject recapture during release, a send dependent on RET, a stale playback after disconnected capture or a release outside the next bar. Reject a change during the current read, a missed seam fade or GATE on an aborted bar.

[Image assessment](../review.md#p230-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Sweep FADE beside RET, above the send hand. Reach down the right column from DELAY to MIX.

Try FADE with DELAY, FADE with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kDELAY / sFADE · 0.25 / 0.1.

Patch top to bottom at left. SWAP → IN → RET → SEND → OUT → GATE → TAKE. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 15 HP · 75.8 × 128.5 mm

Sweep FADE between DELAY at upper left and MIX at lower right. Patch the return below both.

Try FADE with DELAY, FADE with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iRET / iTAKE · 0.866 / 0.1.

Patch left to right below the hands. IN → RET → TAKE → SWAP → SEND → OUT → GATE. Drop leads vertically. Vertical leads cover 44.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C46 signal trace](../../C46/P230-A.md) · [All 206 fitted instances](../../C46/P230-A.csv) · [BOM](../../C46/P230-A-bom.md)

Parsed circuit digest `0ad89050f876243697e6721fd279233acee3233cd0f639beabd3f1344a5fdd2a`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 34.0 | 5.3, 108 |
| iRET | tipRET | RET | External answer | 5.45, 49.0 | 16.167, 108 |
| iTAKE | tipTAKE | TAKE | Quarter clock | 5.45, 109.0 | 27.033, 108 |
| kDELAY | partkDELAY | DELAY | Release offset | 31, 20 | 9.3, 21 |
| sFADE | partsFADE | FADE | Handover | 16.25, 34 | 37.9, 45 |
| kMIX | partkMIX | MIX | Dry to timed insert | 31, 96 | 66.5, 65 |
| oSEND | partoSEND | SEND | Quarter gain from IN | 5.45, 64.0 | 48.767, 108 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 79.0 | 59.633, 108 |
| iSWAP | tipSWAP | SWAP | Exchange halves | 5.45, 19.0 | 37.9, 108 |
| oGATE | partoGATE | GATE | Release window | 5.45, 94.0 | 70.5, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDELAY / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iRET · 15.0 / 13.68 | — |
| drape | iIN / sFADE · 3.3 / 0.1 | kMIX / oGATE · 32.185646 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sFADE FADE / oSEND SEND · 0.686 / 0.05 | oSEND SEND / iSWAP SWAP · 3.3442 / 0.05 |
| legend | iSWAP SWAP / iSWAP · 0.6116 / 0.05 | iSWAP SWAP / iSWAP · 0.6116 / 0.05 |
| motion | kDELAY / sFADE · 5.4 / 0.1 | kMIX / sFADE · 19.641766 / 0.1 |
| plug | iIN / sFADE · 2.45 / 0.1 | iRET / iTAKE · 0.866 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDELAY / sFADE · 0.25 / 0.1 | iRET / iTAKE · 0.866 / 0.1 |
| screw | kDELAY / M3-1 · 5.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sFADE / kMIX · 26.354434 / 0 | sFADE / kDELAY · 56.435378 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 65.2 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDELAY / sFADE · -7.1799 / 0.1 | column · iIN / iRET · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDELAY / sFADE · -5.3498 / 0.1 | column · iIN / iRET · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDELAY / sFADE · -3.5199 / 0.1 | column · iIN / iRET · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDELAY / sFADE · -1.6312 / 0.1 | column · iIN / iRET · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iRET · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iRET · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iRET · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iRET · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iRET · 0.0 / 13.68 |
| 13 | 65.64 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iRET · 0.0 / 13.68 |
| 14 | 70.8 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDELAY / neighbour · -0.3135 / 0.05 |
