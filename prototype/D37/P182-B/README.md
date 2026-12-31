# P182-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can pressure turn a quiet string into a buzzing one? Set BASE 220 Hz, FRET 1.5, PRESS .5, NOTE zero and TAIL 1 s. Drive IN with calibrated bursts and follow OUT. Begin with LIFT down. Sweep SOFT to .05 loss, then select UP on LIFT. Use a contact-only multiplier 1−loss×excess after rotation. UP bypasses contact, DOWN enables it.

Choose Compact at 9 HP to save 1 HP. Find the fret contact boundary and withdraw from it. Start at BASE, then pinch between PRESS and SOFT in the left finger column. Find SOFT 5 mm above the centre of PRESS. Try Play for two independent hands. Set BASE at the top. Move PRESS with the left hand, keeping the other hand on SOFT, 1 mm above the centre of PRESS. The low rail takes the leads outside both arcs. Keep as a way to withdraw the obstacle mid-note.

## Try to reject the choice

With all leads hanging, sweep PRESS to both ends while operating SOFT. Reject a snag, hidden legend or unintended change. At .8 peak and gap .5 require .985 amplitude gain in the soft setting, unity when lifted, before common loss.

[Image assessment](../review.md#p182-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Find the fret contact boundary and withdraw from it. Start at BASE, then pinch between PRESS and SOFT in the left finger column. Find SOFT 5 mm above the centre of PRESS.

Try PRESS with BASE, PRESS with SOFT. Release the grip to read the marks. Closest simultaneous clearance in mm is kSOFT / sPRESS · 0.25 / 0.1.

Patch top to bottom at right. IN → NOTE → OUT. Drop leads vertically. Vertical leads cover 21.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set BASE at the top. Move PRESS with the left hand, keeping the other hand on SOFT, 1 mm above the centre of PRESS. The low rail takes the leads outside both arcs.

Try PRESS with BASE, PRESS with SOFT. Release the grip to read the marks. Closest simultaneous clearance in mm is kSOFT / sPRESS · 2.5 / 0.1.

Patch left to right below the hands. IN → NOTE → OUT. Drop leads vertically. Vertical leads cover 19.6% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P182-B.md) · [All 184 fitted instances](../../C37/P182-B.csv) · [BOM](../../C37/P182-B-bom.md)

Parsed circuit digest `8d3b1fd399493224a497ea492f344b05853a62bccb4271a85eb9a236905ca49c`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iNOTE | tipNOTE | NOTE | Transpose root before tuning compensation | 39.87, 64.0 | 25.25, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 41.0, 20 |
| sPRESS | partsPRESS | PRESS | Reduce clearance from 1 to 0 | 24.05, 81 | 6.0, 38 |
| kFRET | partkFRET | FRET | Increase stopped ratio 1.1…2 | 9.3, 38 | 41.0, 53 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 9.3, 57 | 23.0, 69 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 109.0 | 45.3, 108 |
| tLIFT | swLIFT.panel | LIFT · UP · DOWN | Choose obstacle in or lifted | 9.3, 95 | 41.0, 85 |
| kSOFT | partkSOFT | SOFT | Reduce contact loss 0.5…0.05 | 9.3, 76 | 23.0, 37 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iNOTE · 45.0 / 13.68 | — |
| drape | iIN / sPRESS · 8.32 / 0.1 | oOUT / tLIFT · 13.76154 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tLIFT UP / tLIFT LIFT · 0.7725 / 0.05 | tLIFT UP / tLIFT LIFT · 0.7725 / 0.05 |
| legend | tLIFT UP / tLIFT · 0.12465 / 0.05 | tLIFT UP / tLIFT · 0.12465 / 0.05 |
| motion | kSOFT / sPRESS · 5.4 / 0.1 | kSOFT / sPRESS · 7.65 / 0.1 |
| plug | iNOTE / sPRESS · 7.566498 / 0.1 | iIN / iNOTE · 10.05 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSOFT / sPRESS · 0.25 / 0.1 | kSOFT / sPRESS · 2.5 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kBASE / M3-1 · 5.0 / 0.05 |
| span | sPRESS / kBASE · 26.354434 / 0 | sPRESS / kBASE · 56.7241 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSOFT / sPRESS · -9.6506 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSOFT / sPRESS · -7.9907 / 0.1 | column · iIN / iNOTE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSOFT / sPRESS · -6.3634 / 0.1 | reach · kSOFT / sPRESS · -6.0842 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSOFT / sPRESS · -4.7361 / 0.1 | reach · kSOFT / sPRESS · -4.401 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSOFT / sPRESS · -3.0567 / 0.1 | reach · kSOFT / sPRESS · -2.6639 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kSOFT / sPRESS · -1.3839 / 0.1 | adjacent · kBASE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -0.4745 / 0.05 |
