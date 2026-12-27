# Landing Vibrato · B

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Patch GATE and a steady TIME, listen to VIB on pitch and watch RAMP. Set FAST above SLOW and DEPTH high. After a short WAIT, try RATE down and SPAN up. The wobble should slow before it swells. Swap the two durations.

RATE sets time to reach SLOW. SPAN sets time to reach final depth and alone feeds RAMP. They replace the single OPEN control.

Glance at FAST, SLOW, WAIT, RATE, SPAN. Each red lever lamp brightens with its own setting from dark toward 2.3 mA. Read the electrical result at the outputs.

**Curation.** Keep for independent phrasing after both orders are clear at speed. A shared rise would erase the reason for this version.

## Compare at equal height

Compact at 12 HP saves 7 HP against Play and saves 6 HP over the earlier 18 HP sketch. The step keeps both pairs in one field of view. Play gives the delay hand a deeper starting position.

**Hand trial on both fronts.** Pair FAST + SLOW, WAIT + SPAN, RATE + SPAN. Mark the two speed stops, then move WAIT and SPAN together. Cross RATE and SPAN and return SKEW to centre. Reject a shifted speed, indistinguishable timing banks or a RAMP trace that follows RATE instead of SPAN.

### Compact · 12 HP

The high FAST and SLOW pair leads into a lower timing bank. SKEW sits under the speeds and DEPTH under timing. WAIT, RATE and SPAN form the lower trio.

Read each row left to right. Inputs GATE → TIME sit above outputs VIB → RAMP. Fit the outputs first. Drop the upper leads through the gaps beside the lower names to keep the sweep clear.

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 19 HP

The speed pair sits a full 24 mm above the timing pair. Reach down from the first pair to SKEW and from WAIT to DEPTH. Read RATE and SPAN together to the right of WAIT on the lower line.

Patch down the left edge, inputs GATE → TIME, then outputs VIB → RAMP. Dress the bundle left and down before reaching right.

96.12 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Signal diagram](../../C12/P059-B.md) · [Parts](../../C12/P059-B.csv) · [Paths and track ends](study.json) · [Drawing review](../review.md)

Both arrangements carry all 11 functions under the same legends. No name intersects a vertical 4 mm lead in the model. Check angled plugs and sideways strain separately.

| Front role | Legend and states | Instance | Order code |
| --- | --- | --- | --- |
| unipolar fader | FAST | partsFAST | C17590043 |
| unipolar fader | SLOW | partsSLOW | C17590043 |
| unipolar fader | WAIT | partsWAIT | C17590043 |
| continuous | DEPTH | partkDEPTH | C5830005 |
| centre click | SKEW | partbSKEW | C5440403 |
| input | GATE | iGATE.panel | C56407603 |
| input | TIME | iTIME.panel | C56407603 |
| output | VIB | oVIB.panel | C56407603 |
| output | RAMP | oRAMP.panel | C56407603 |
| unipolar fader | RATE | partsRATE | C17590043 |
| unipolar fader | SPAN | partsSPAN | C17590043 |

## Limiting dimensions

Actual / required in mm. Span is room left within 105 mm. Feature is the generator threshold. See the [model and assumptions](../README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sFAST / neighbour · 0.3 / 0.05 | iGATE / neighbour · 1.5 / 0.05 |
| body | sFAST / support · 0.9 / 0.05 | iGATE / support · 1.65 / 0.05 |
| centre | bSKEW / label mask · 7.9 / 0.05 | bSKEW / label mask · 11.2996 / 0.05 |
| column | — | iGATE / iTIME · 25 / 13.68 |
| drape | bSKEW / iGATE · 10.3776 / 0.1 | bSKEW / iGATE · 11.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bSKEW + / bSKEW SKEW · 0.7152 / 0.05 | bSKEW + / bSKEW SKEW · 0.7152 / 0.05 |
| legend | oVIB VIB / oVIB · 0.6044 / 0.05 | iGATE GATE / iGATE · 0.6572 / 0.05 |
| motion | sFAST / sSLOW · 4.6 / 0.1 | sFAST / sSLOW · 8.3 / 0.1 |
| pitch | sFAST / sSLOW · 11.3 / 9.7 | sFAST / sSLOW · 15 / 9.7 |
| plug | bSKEW / iGATE · 10.3776 / 0.1 | iTIME / sFAST · 11.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sFAST / sSLOW · 0.3 / 0.1 | sFAST / sSLOW · 4 / 0.1 |
| screw | oVIB / M3-2 · 9.66087 / 0.05 | oRAMP / M3-2 · 20.5 / 0.05 |
| span | sWAIT / sSPAN · 66.5577 / 0 | sWAIT / sSPAN · 60.7931 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 48.6 / 12 | jack shoulders · 78 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The body area alone needs at least 6 HP. Below, only x positions contract. See the [width method](../README.md).

| HP | Limiting test | Actual / required (mm) |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bSKEW / kDEPTH fails reach. | bSKEW / kDEPTH · -7.06309 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bSKEW / kDEPTH fails reach. | bSKEW / kDEPTH · -5.19659 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sFAST / sSLOW fails reach. | sFAST / sSLOW · -3.4853 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sFAST / sSLOW fails reach. | sFAST / sSLOW · -2.5493 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sFAST / sSLOW fails reach. | sFAST / sSLOW · -1.5833 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sFAST / sSLOW fails reach. | sFAST / sSLOW · -0.6548 / 0.1 |
