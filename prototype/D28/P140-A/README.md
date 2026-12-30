# P140-A · 12 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Scope ENV. Vary RELCV on an audio key, then select CV and sweep REL again. Observe the positive pre-depth key at ENV. Offset recovery with RELCV on SC, then change to direct CV. Start with KICK only, KEY up at KICK, EXT up at SC, D>R and 35% MIX. Increase DUCK from zero. Repeat with every socket occupied. KEY down enables EXT. Its upper SC uses the follower and REL, lower CV requests positive loss directly and bypasses REL. Flip ORDER between phrases. DUCK acts on the entire wet return before MIX. At full key and half depth expect 12 dB loss from 24 × 1 × 0.5, or about 0.251 gain. Dry bypasses this stage. COMP acts on their sum.

Choose Compact at 12 HP. It saves 3 HP. Read the effects above a horizontal REL and DUCK pair. Cross to MIX and land on the analog master below. Play changes the grip sequence. Leave the lower left for detector choice. Follow REL, DUCK and COMP vertically alongside the crossfade.

## Try to reject the choice

Patch all seven sockets. Reject a confused CV and RELCV pair, inverted ENV or a direct CV response that follows REL.

[Image assessment](../review.md#p140-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 12 HP · 60.6 × 128.5 mm

Read the effects above a horizontal REL and DUCK pair. Cross to MIX and land on the analog master below.

Try DUCK with MIX, DUCK with REL, DIV with FB, KEY with EXT. Release the grip to read the marks. Closest simultaneous clearance in mm is kDUCK / sMIX · 0.4 / 0.1.

Patch top to bottom at left. KICK → CLK → SC → CV → RELCV → ENV → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching. KICK alone leaves 41.944 / 0.10 mm from the DUCK pinch to the nearest plug (iKICK). All plugged leaves 20.564 / 0.10 mm from the DUCK pinch to the nearest plug (iCV).

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 15 HP · 75.8 × 128.5 mm

Leave the lower left for detector choice. Follow REL, DUCK and COMP vertically alongside the crossfade.

Try DUCK with MIX, DUCK with REL, DIV with FB, KEY with EXT. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iKICK · 0.833 / 0.1.

Patch left to right below the hands. KICK → CLK → SC → CV → RELCV → ENV → OUT. Drop leads vertically. Vertical leads cover 46.7% of the bottom title ink and no control legend. Read the version before patching. KICK alone leaves 47.803 / 0.10 mm from the DUCK pinch to the nearest plug (iKICK). All plugged leaves 30.000 / 0.10 mm from the DUCK pinch to the nearest plug (iRELCV).

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C28 signal trace](../../C28/P140-A.md) · [All 367 fitted instances](../../C28/P140-A.csv) · [BOM](../../C28/P140-A-bom.md)

Parsed circuit digest `64e01031a1c73323c2da38b9ff12682cbdc5bc6213ea60a8ef7d84baa8cf4b10`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iKICK | tipKICK | KICK | Excite wet branch and supply dry and local key | 5.45, 19.0 | 5.4, 108 |
| iCLK | tipCLK | CLK | One rising edge per quarter | 5.45, 34.0 | 16.233, 108 |
| iSC | tipSC | SC | External audio detector only | 5.45, 49.0 | 27.067, 108 |
| iCV | tipCV | CV | Direct reduction command, independent of REL | 5.45, 64.0 | 37.9, 108 |
| tKEY | swKEY.panel | KEY · KICK · EXT | Choose internal kick or EXT selection | 20, 102 | 10, 81 |
| tEXT | swEXT.panel | EXT · SC · CV | Choose external audio or positive control | 32, 102 | 23, 81 |
| tORDER | swORDER.panel | ORDER · D>R · R>D | Set first and second effect | 54, 26 | 46, 20 |
| kDIV | partkDIV | DIV | Step through three zones | 21, 19 | 10, 18 |
| kFB | partkFB | FB | Raise local delay feedback | 40, 19 | 30, 19 |
| kROOM | partkROOM | ROOM | Increase low-band RT60 target | 40, 39 | 65.8, 21 |
| kLOW | partkLOW | LOW | Open return low-pass | 21, 39 | 11, 43 |
| kDUCK | partkDUCK | DUCK | Increase wet attenuation per full key | 40, 63 | 48.8, 64 |
| kREL | partkREL | REL | Extend audio follower recovery | 21, 63 | 48.8, 42 |
| sMIX | partsMIX | MIX | Linear dry to ducked wet | 54.9, 68 | 67.8, 63 |
| kCOMP | partkCOMP | COMP | Lower master threshold | 50, 103 | 46.8, 86 |
| oOUT | partoOUT | OUT | Main mono audio | 5.45, 109.0 | 70.4, 108 |
| oENV | partoENV | ENV | Selected key before depth | 5.45, 94.0 | 59.567, 108 |
| iRELCV | tipRELCV | RELCV | Offset audio recovery | 5.45, 79.0 | 48.733, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sMIX / neighbour · 0.2 / 0.05 | iKICK / neighbour · 0.4 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iKICK / support · 0.55 / 0.05 |
| column | iCLK / iKICK · 15.0 / 13.68 | — |
| drape | iCLK / kLOW · 4.55 / 0.1 | iRELCV / kCOMP · 11.084757 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tORDER D>R / tORDER ORDER · 0.7285 / 0.05 | tORDER D>R / tORDER ORDER · 0.7285 / 0.05 |
| legend | tEXT SC / tEXT · 0.1362 / 0.05 | tEXT SC / tEXT · 0.1362 / 0.05 |
| motion | kDUCK / sMIX · 5.55 / 0.1 | kDIV / kFB · 8.024984 / 0.1 |
| plug | iKICK / kDIV · 4.55 / 0.1 | iCLK / iKICK · 0.833 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDUCK / sMIX · 0.4 / 0.1 | iCLK / iKICK · 0.833 / 0.1 |
| screw | kFB / M3-1 · 7.36846 / 0.05 | kROOM / M3-1 · 6.002756 / 0.05 |
| span | kDUCK / sMIX · 79.858948 / 0 | kDUCK / sMIX · 79.99875 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 65.0 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 5 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDIV / kFB · -10.1617 / 0.1 | column · iCLK / iCV · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDIV / kFB · -8.594 / 0.1 | column · iCLK / iCV · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDIV / kFB · -6.9763 / 0.1 | column · iCLK / iKICK · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kDIV / kFB · -5.3646 / 0.1 | column · iCLK / iKICK · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDIV / kFB · -3.7908 / 0.1 | column · iCLK / iKICK · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | reach · kDIV / kFB · -2.1667 / 0.1 | column · iCLK / iKICK · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDUCK / sMIX · -0.8589 / 0.1 | column · iCLK / iKICK · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iKICK · 0.0 / 13.68 |
| 13 | 65.64 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iKICK · 0.0 / 13.68 |
| 14 | 70.8 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · iKICK / neighbour · 0.0438 / 0.05 |
