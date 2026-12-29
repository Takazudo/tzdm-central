# P139-B · 12 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Feed a texture into TEXT and leave KICK quiet. Raise SEND, then key the texture from an independent SC. Leave KICK silent and raise SEND on TEXT. The extra input excites only the field. Select SC to key it separately. Start with KICK only, KEY up at KICK, EXT up at SC, D>R and 35% MIX. Increase DUCK from zero. Repeat with every socket occupied. KEY down enables EXT. Its upper SC uses the follower and REL, lower CV requests positive loss directly and bypasses REL. Flip ORDER between phrases. DUCK acts on the entire wet return before MIX. At full key and half depth expect 12 dB loss from 24 × 1 × 0.5, or about 0.251 gain. Dry bypasses this stage. COMP acts on their sum.

Choose Compact at 12 HP. It saves 3 HP. Set ORDER beside the delay and room cluster. Move across REL and DUCK into MIX, then down to COMP. Play changes the grip sequence. Trace the effects across the top. Slide from REL down to DUCK beside MIX, with the key switches low left.

## Try to reject the choice

Hold SEND through a MIX sweep. Reject a nudge to REL, texture in the dry copy or self-triggered reduction from TEXT.

[Image assessment](../review.md#p139-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 12 HP · 60.6 × 128.5 mm

Set ORDER beside the delay and room cluster. Move across REL and DUCK into MIX, then down to COMP.

Try DUCK with MIX, DUCK with REL, DIV with FB, KEY with EXT, SEND with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kDUCK / sMIX · 0.4 / 0.1.

Patch top to bottom at left. KICK → CLK → TEXT → SC → CV → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching. KICK alone leaves 40.385 / 0.10 mm from the DUCK pinch to the nearest plug (iKICK). All plugged leaves 21.067 / 0.10 mm from the DUCK pinch to the nearest plug (iTEXT).

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 15 HP · 75.8 × 128.5 mm

Trace the effects across the top. Slide from REL down to DUCK beside MIX, with the key switches low left.

Try DUCK with MIX, DUCK with REL, DIV with FB, KEY with EXT, SEND with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kREL / kSEND · 0.906084 / 0.1.

Patch left to right below the hands. KICK → CLK → TEXT → SC → CV → OUT. Drop leads vertically. Vertical leads cover 42.3% of the bottom title ink and no control legend. Read the version before patching. KICK alone leaves 46.395 / 0.10 mm from the DUCK pinch to the nearest plug (iKICK). All plugged leaves 28.230 / 0.10 mm from the DUCK pinch to the nearest plug (iSC).

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C28 signal trace](../../C28/P139-B.md) · [All 274 fitted instances](../../C28/P139-B.csv) · [BOM](../../C28/P139-B-bom.md)

Parsed circuit digest `b76802f1a7b7027e2e859247e30e935379e7270a026ffaae8d0ff514974338e8`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iKICK | tipKICK | KICK | Excite wet branch and supply dry and local key | 5.45, 19.0 | 5.4, 108 |
| iCLK | tipCLK | CLK | One rising edge per quarter | 5.45, 37.0 | 18.4, 108 |
| iSC | tipSC | SC | External audio detector only | 5.45, 73.0 | 44.4, 108 |
| iCV | tipCV | CV | Direct reduction command, independent of REL | 5.45, 91.0 | 57.4, 108 |
| tKEY | swKEY.panel | KEY · KICK · EXT | Choose internal kick or EXT selection | 20, 102 | 10, 81 |
| tEXT | swEXT.panel | EXT · SC · CV | Choose external audio or positive control | 32, 102 | 23, 81 |
| tORDER | swORDER.panel | ORDER · D>R · R>D | Set first and second effect | 54, 26 | 46, 20 |
| kDIV | partkDIV | DIV | Step through three zones | 21, 19 | 10, 18 |
| kFB | partkFB | FB | Raise local delay feedback | 40, 19 | 30, 19 |
| kROOM | partkROOM | ROOM | Increase low-band RT60 target | 40, 39 | 65.8, 21 |
| kLOW | partkLOW | LOW | Open return low-pass | 21, 39 | 11, 46 |
| kDUCK | partkDUCK | DUCK | Increase wet attenuation per full key | 40, 61 | 48.8, 66 |
| kREL | partkREL | REL | Extend audio follower recovery | 21, 61 | 48.8, 44 |
| sMIX | partsMIX | MIX | Linear dry to ducked wet | 54.9, 65 | 67.8, 61 |
| kCOMP | partkCOMP | COMP | Lower master threshold | 50, 101 | 46.8, 86 |
| oOUT | partoOUT | OUT | Main mono audio | 5.45, 109.0 | 70.4, 108 |
| iTEXT | tipTEXT | TEXT | Texture for wet excitation only | 5.45, 55.0 | 31.4, 108 |
| kSEND | partkSEND | SEND | Raise texture level | 23, 82 | 30, 42 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sMIX / neighbour · 0.2 / 0.05 | iKICK / neighbour · 0.4 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iKICK / support · 0.55 / 0.05 |
| column | iCLK / iKICK · 18.0 / 13.68 | — |
| drape | iCLK / kLOW · 4.55 / 0.1 | iSC / kCOMP · 11.130522 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tORDER D>R / tORDER ORDER · 0.7285 / 0.05 | tORDER D>R / tORDER ORDER · 0.7285 / 0.05 |
| legend | tEXT SC / tEXT · 0.1362 / 0.05 | tEXT SC / tEXT · 0.1362 / 0.05 |
| motion | kDUCK / sMIX · 5.55 / 0.1 | kREL / kSEND · 6.906084 / 0.1 |
| plug | iKICK / kDIV · 4.55 / 0.1 | iCLK / iKICK · 3.0 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDUCK / sMIX · 0.4 / 0.1 | kREL / kSEND · 0.906084 / 0.1 |
| screw | kFB / M3-1 · 7.36846 / 0.05 | kROOM / M3-1 · 6.002756 / 0.05 |
| span | kSEND / sMIX · 59.638425 / 0 | kSEND / sMIX · 53.991153 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 65.0 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 5 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDIV / kFB · -10.1617 / 0.1 | column · iCLK / iKICK · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDIV / kFB · -8.594 / 0.1 | column · iCLK / iKICK · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDIV / kFB · -6.9763 / 0.1 | column · iCLK / iKICK · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kDIV / kFB · -5.3646 / 0.1 | column · iCLK / iKICK · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDIV / kFB · -3.7908 / 0.1 | column · iCLK / iKICK · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | reach · kDIV / kFB · -2.1667 / 0.1 | column · iCLK / iKICK · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDUCK / sMIX · -0.8589 / 0.1 | reach · kREL / kSEND · -4.095213 / 0.1 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kREL / kSEND · -2.837517 / 0.1 |
| 13 | 65.64 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | reach · kREL / kSEND · -1.597511 / 0.1 |
| 14 | 70.8 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kREL / kSEND · -0.326571 / 0.1 |
