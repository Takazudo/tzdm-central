# Spectral Imprint · A · Open high noise with a low drum

**Proposal on physical hold. Listening, paper and hardware tests have yet to run.**

Play low bursts at VOICE against broadband CARR. Set ATTACK short and DECAY long enough to hear the tail. Centre SHIFT and raise BASS alone. At low monitoring level compare NORM with FLIP, then raise SHIFT.

Expect a high hiss in FLIP. The two middle destinations exchange too. Reversal precedes SHIFT, so the remapped top can fall out of range. ENV should report the same source gesture.

The lamps show positive weighted source contours before destination changes. Read them from bass to air even when OUT has moved elsewhere. ENV sums them at 0.22 each.

**Choose by ear.** Keep A for contrary motion across the whole spectrum. Core’s adjacent shift cannot send the first band to the fourth. Check switching clicks and destination bleed.

## Compare the same patch

Compact at 10 HP saves 6 HP against Play and 4 HP against the earlier 14 HP sketch. One line preserves frequency order. The two middle grips remain separate at opposite stops. Play buys more room to change response while holding a band.

**Try on both fronts.** Connect both sources and ENV. In each lever state, lower LOWMID and raise HIMID together while holding the outer settings by eye. Reject ambiguous state text, a bumped outer control or a reversal that moves the fader identities.

### Compact · 10 HP · 50.5 × 128.5 mm

BASS through AIR form one continuous bank. Read ATTACK and DECAY at its outer ends and find SHIFT lower in the middle. FLIP sits between the two time knobs.

Patch the foot left to right. Drop leads below the bank so neither hand crosses a plug. VOICE → CARR → ENV → OUT.

[Bare print](Compact-visual_evidence.svg) · [Patched](Compact-plugged.svg) · [Openings](Compact-cut.svg) · [1:1 sheet](Compact-print.svg)

architecture/dimensions.mdx · project panel table

### Play · 16 HP · 80.9 × 128.5 mm

The middle lanes open to a 16 mm pitch. ATTACK and DECAY move together to the left of the signed destination control. FLIP stands above the gap before SHIFT.

Patch down the left from the top. Dress the bundle left before playing. VOICE → CARR → ENV → OUT.

[Bare print](Play-visual_evidence.svg) · [Patched](Play-plugged.svg) · [Openings](Play-cut.svg) · [1:1 sheet](Play-print.svg)

https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Signal flow and 12 controls](../../C09/P044-A.md) · [Parts by instance](../../C09/P044-A.csv) · [Motion pairs and track ends](study.json) · [Review at equal height](../review.md)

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
| FLIP · NORM / FLIP | two-state toggle | Preserve or reverse the four envelopes before SHIFT |

## Calculated limits

Actual / required in mm. Span is the room remaining within 105 mm. Feature reports the generator threshold. See the [screen definitions](../../panel-tools/README.md).

| Limit | Compact | Play |
| --- | --- | --- |
| adjacent | sAIR / neighbour · 0.3 / 0.05 | iCARR / neighbour · 1 / 0.05 |
| body | sAIR / support · 0.95 / 0.05 | iCARR / support · 1.15 / 0.05 |
| centre | bSHIFT / label mask · 5.875 / 0.05 | bSHIFT / label mask · 8.5317 / 0.05 |
| column | — | iCARR / iVOICE · 30.333 / 13.68 |
| drape | bSHIFT / iCARR · 11.9168 / 0.1 | iCARR / kATTACK · 7 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tFLIP NORM / tFLIP FLIP · 0.71475 / 0.05 | tFLIP NORM / tFLIP FLIP · 0.71475 / 0.05 |
| legend | tFLIP NORM / tFLIP · 0.11475 / 0.05 | tFLIP NORM / tFLIP · 0.11475 / 0.05 |
| motion | sHIMID / sLOWMID · 6.266 / 0.1 | kDECAY / tFLIP · 7.75388 / 0.1 |
| pitch | sHIMID / sLOWMID · 12.966 / 9.7 | sAIR / sHIMID · 16 / 9.7 |
| plug | iCARR / iVOICE · 2.833 / 0.1 | iCARR / sBASS · 7.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kATTACK / tFLIP · 1.75 / 0.1 | kDECAY / tFLIP · 1.65388 / 0.1 |
| screw | sAIR / M3-1 · 7.25 / 0.05 | oOUT / M3-2 · 8.5 / 0.05 |
| span | sLOWMID / sHIMID · 71.8584 / 0 | sLOWMID / sHIMID · 70.558 / 0 |
| strip | M3 / rail · 2.525 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 38.5 / 12 | jack shoulders · 91 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Rejected widths

The body areas first fit the available support area at 6 HP when packed without gaps. Each trial keeps y fixed and scales only x coordinates by the width ratio. It rules out this arrangement at that pitch. Other groupings remain possible.

| HP | Screen | Pair · actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCARR / iVOICE fails column. | iCARR / iVOICE · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCARR / iVOICE fails column. | iCARR / iVOICE · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). kATTACK / tFLIP fails reach. | kATTACK / tFLIP · -1.3302 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sAIR / neighbour fails adjacent. | sAIR / neighbour · -0.2949 / 0.05 |
