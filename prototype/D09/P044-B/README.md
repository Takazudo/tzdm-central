# Spectral Imprint · B · Keep a vowel after the breath stops

**Proposal on physical hold. Listening, paper and hardware tests have yet to run.**

Start HOLD low. Feed VOICE a sustained vowel and CARR a saw chord. Set response by ear, centre SHIFT and lift HOLD to 5 V. Stop speaking, trade LOWMID for HIMID, then release the gate.

The captured shape should remain editable. Its lamps and ENV still follow the four fader weights. Release should reveal the live followers, which continued running behind the hold. Starting high should capture silence until release.

The lamps show positive weighted source contours before destination changes. Read them from bass to air even when OUT has moved elsewhere. ENV sums them at 0.22 each. HOLD captures before the faders. A held light can still dim under the hand.

**Choose by ear.** Choose B for carving a still frame. Core loses the sound as the voice decays. Hold duration remains conditional on leakage and acquisition.

## Compare the same patch

Compact at 10 HP saves 6 HP against Play and 2 HP against the earlier 12 HP sketch. One line preserves frequency order. The two middle grips remain separate at opposite stops. Play buys more room to change response while holding a band.

**Try on both fronts.** Fit VOICE, CARR and HOLD. While high, take LOWMID to minimum and HIMID to maximum. Reject movement at either outer band or a gate mistaken for ENV. Watch for a drooping held shape during one warm second.

### Compact · 10 HP · 50.5 × 128.5 mm

BASS through AIR form one continuous bank. Read ATTACK and DECAY at its outer ends and find SHIFT lower in the middle. HOLD occupies the middle socket.

Patch the foot left to right. Drop leads below the bank so neither hand crosses a plug. VOICE → CARR → HOLD → ENV → OUT.

[Bare print](Compact-visual_evidence.svg) · [Patched](Compact-plugged.svg) · [Openings](Compact-cut.svg) · [1:1 sheet](Compact-print.svg)

architecture/dimensions.mdx · project panel table

### Play · 16 HP · 80.9 × 128.5 mm

The middle lanes open to a 16 mm pitch. ATTACK and DECAY move together to the left of the signed destination control. HOLD is third down between CARR and ENV.

Patch down the left from the top. Dress the bundle left before playing. VOICE → CARR → HOLD → ENV → OUT.

[Bare print](Play-visual_evidence.svg) · [Patched](Play-plugged.svg) · [Openings](Play-cut.svg) · [1:1 sheet](Play-print.svg)

https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Signal flow and 12 controls](../../C09/P044-B.md) · [Parts by instance](../../C09/P044-B.csv) · [Motion pairs and track ends](study.json) · [Review at equal height](../review.md)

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
| HOLD | input | High freezes all four contours upstream of their faders |

## Calculated limits

Actual / required in mm. Span is the room remaining within 105 mm. Feature reports the generator threshold. See the [screen definitions](../../panel-tools/README.md).

| Limit | Compact | Play |
| --- | --- | --- |
| adjacent | iVOICE / neighbour · 0.05 / 0.05 | iCARR / neighbour · 1 / 0.05 |
| body | iVOICE / support · 0.2 / 0.05 | iCARR / support · 1.15 / 0.05 |
| centre | bSHIFT / label mask · 9.03377 / 0.05 | bSHIFT / label mask · 11.2996 / 0.05 |
| column | — | iCARR / iHOLD · 22.75 / 13.68 |
| drape | bSHIFT / iHOLD · 11 / 0.1 | iCARR / kATTACK · 7 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 |
| legend | iVOICE VOICE / iVOICE · 0.6044 / 0.05 | iVOICE VOICE / iVOICE · 0.6044 / 0.05 |
| motion | sHIMID / sLOWMID · 6.266 / 0.1 | kATTACK / kDECAY · 8 / 0.1 |
| pitch | sHIMID / sLOWMID · 12.966 / 9.7 | sAIR / sHIMID · 16 / 9.7 |
| plug | iCARR / iHOLD · 0.1 / 0.1 | kATTACK / oENV · 7.14008 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCARR / iHOLD · 0.1 / 0.1 | kATTACK / kDECAY · 2 / 0.1 |
| screw | sAIR / M3-1 · 7.25 / 0.05 | oOUT / M3-2 · 8.5 / 0.05 |
| span | sLOWMID / sHIMID · 71.8584 / 0 | sLOWMID / sHIMID · 70.558 / 0 |
| strip | M3 / rail · 2.525 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 40.4 / 12 | jack shoulders · 91 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Rejected widths

The body areas first fit the available support area at 6 HP when packed without gaps. Each trial keeps y fixed and scales only x coordinates by the width ratio. It rules out this arrangement at that pitch. Other groupings remain possible.

| HP | Screen | Pair · actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCARR / iHOLD fails column. | iCARR / iHOLD · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCARR / iHOLD fails column. | iCARR / iHOLD · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iCARR / iHOLD fails column. | iCARR / iHOLD · 0 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCARR / iHOLD fails column. | iCARR / iHOLD · 0 / 13.68 |
