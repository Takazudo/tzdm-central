# Spectral Imprint · Core · Move a consonant across the middle

**Proposal on physical hold. Listening, paper and hardware tests have yet to run.**

Patch spoken syllables to VOICE and steady noise to CARR. Start with a quick ATTACK, short DECAY and SHIFT at its click. Listen to OUT as LOWMID falls and HIMID rises. Then step SHIFT upward.

The noise should follow the brighter consonants. Compare ENV decay against four isolated bursts at VOICE. With only AIR open, shifting above the bank should silence that destination while ENV can still move.

The lamps show positive weighted source contours before destination changes. Read them from bass to air even when OUT has moved elsewhere. ENV sums them at 0.22 each.

**Choose by ear.** Use Core for a live articulation transfer. Unlike HOLD it always follows the speaker. Broad overlap and the attack threshold can bury quiet consonants.

## Compare the same patch

Compact at 9 HP saves 7 HP against Play and 3 HP against the earlier 12 HP sketch. One line preserves frequency order. The two middle grips remain separate at opposite stops. Play buys more room to change response while holding a band.

**Try on both fronts.** Fill both source sockets. Read the two middle names aloud, pull LOWMID fully down and push HIMID fully up. Reject merged names, moved BASS or AIR, or an apparent change in ENV caused solely by SHIFT.

### Compact · 9 HP · 45.32 × 128.5 mm

BASS through AIR form one continuous bank. Read ATTACK and DECAY at its outer ends and find SHIFT lower in the middle.

Patch the foot left to right. Drop leads below the bank so neither hand crosses a plug. VOICE → CARR → ENV → OUT.

[Bare print](Compact-visual_evidence.svg) · [Patched](Compact-plugged.svg) · [Openings](Compact-cut.svg) · [1:1 sheet](Compact-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

### Play · 16 HP · 80.9 × 128.5 mm

The middle lanes open to a 16 mm pitch. ATTACK and DECAY move together to the left of the signed destination control.

Patch down the left from the top. Dress the bundle left before playing. VOICE → CARR → ENV → OUT.

[Bare print](Play-visual_evidence.svg) · [Patched](Play-plugged.svg) · [Openings](Play-cut.svg) · [1:1 sheet](Play-print.svg)

https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Signal flow and 11 controls](../../C09/P044-Core.md) · [Parts by instance](../../C09/P044-Core.csv) · [Motion pairs and track ends](study.json) · [Review at equal height](../review.md)

## Read the controls

Both drawings retain the same printed names. Positions below run from up to down. The contours pick out paths from the linked diagram. Block names in the study trace internal steps.

| Name | Role | Function |
| --- | --- | --- |
| ATTACK | continuous | Reduce charge duty to soften the onset |
| DECAY | continuous | Reduce discharge duty for a longer tail |
| SHIFT | centre click | Move the destination one band down, straight, or one up. No wrap |
| BASS | unipolar fader | Allow more of the BASS contour through |
| LOWMID | unipolar fader | Allow more of the LOWMID contour through |
| HIMID | unipolar fader | Allow more of the HIMID contour through |
| AIR | unipolar fader | Allow more of the AIR contour through |
| VOICE | input | Supply articulation |
| CARR | input | Supply the sound to articulate |
| OUT | output | Sum the four opened carrier bands |
| ENV | output | 0.22 times sum of four scaled source contours before remapping |

## Calculated limits

Actual / required in mm. Span is the room remaining within 105 mm. Feature reports the generator threshold. See the [screen definitions](../../panel-tools/README.md).

| Limit | Compact | Play |
| --- | --- | --- |
| adjacent | sAIR / neighbour · 0.3 / 0.05 | iCARR / neighbour · 1 / 0.05 |
| body | sAIR / support · 0.95 / 0.05 | iCARR / support · 1.15 / 0.05 |
| centre | bSHIFT / label mask · 6.53325 / 0.05 | bSHIFT / label mask · 11.2996 / 0.05 |
| column | — | iCARR / iVOICE · 30.333 / 13.68 |
| drape | bSHIFT / iCARR · 11.69 / 0.1 | iCARR / kATTACK · 7 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 |
| legend | iVOICE VOICE / iVOICE · 0.6044 / 0.05 | iVOICE VOICE / iVOICE · 0.6044 / 0.05 |
| motion | sAIR / sHIMID · 4.54 / 0.1 | kATTACK / kDECAY · 8 / 0.1 |
| pitch | sAIR / sHIMID · 11.24 / 9.7 | sAIR / sHIMID · 16 / 9.7 |
| plug | iCARR / oENV · 1.106 / 0.1 | iCARR / sBASS · 7.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sAIR / sHIMID · 0.24 / 0.1 | kATTACK / kDECAY · 2 / 0.1 |
| screw | sAIR / M3-1 · 7.25 / 0.05 | oOUT / M3-2 · 8.5 / 0.05 |
| span | sLOWMID / sHIMID · 72.4948 / 0 | sLOWMID / sHIMID · 70.558 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 33.32 / 12 | jack shoulders · 91 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Rejected widths

The body areas first fit the available support area at 5 HP when packed without gaps. Each trial keeps y fixed and scales only x coordinates by the width ratio. It rules out this arrangement at that pitch. Other groupings remain possible.

| HP | Screen | Pair · actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iCARR / iVOICE fails column. | iCARR / iVOICE · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCARR / iVOICE fails column. | iCARR / iVOICE · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCARR / iVOICE fails column. | iCARR / iVOICE · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sAIR / sHIMID fails reach. | sAIR / sHIMID · -1.005 / 0.1 |
