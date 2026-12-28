# Landing Vibrato · Core

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Feed a long note gate to GATE, a fixed voltage to TIME and attenuated VIB to pitch. Start FAST high and SLOW low. Centre SKEW, open DEPTH and raise WAIT and OPEN together. Listen for a quick shimmer to grow broader and slower.

WAIT delays the change and OPEN stretches it. One ramp drives both changes. RAMP shows progress, even at low DEPTH where a shallow motion can remain.

Glance at FAST, SLOW, WAIT, OPEN. Each red lever lamp brightens with its own setting from dark toward 2.3 mA. Read the electrical result at the outputs.

**Curation.** Start with this shared gesture for held notes. Keep TIME steady during comparison because moving its threshold can restart progress.

## Compare at equal height

Compact at 9 HP saves 8 HP against Play and saves 7 HP over the earlier 16 HP sketch. The step keeps both pairs in one field of view. Play gives the delay hand a deeper starting position.

**Hand trial on both fronts.** Pair FAST + SLOW, WAIT + OPEN. Keep TIME patched. Move WAIT and OPEN together, then find the SKEW click without touching the speeds. Compare the first and final three cycles of a five-second gate. Reject a pitch step, no growth in period or span, or motion after release settles.

### Compact · 9 HP

The high FAST and SLOW pair leads into a lower timing bank. SKEW sits under the speeds and DEPTH under timing.

Read each row left to right. Inputs GATE → TIME sit above outputs VIB → RAMP. Fit the outputs first. Drop the upper leads through the gaps beside the lower names to keep the sweep clear.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 17 HP

The speed pair sits a full 24 mm above the timing pair. Reach down from the first pair to SKEW and from WAIT to DEPTH.

Patch down the left edge, inputs GATE → TIME, then outputs VIB → RAMP. Dress the bundle left and down before reaching right.

85.96 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Signal diagram](../../C12/P059-Core.md) · [Parts](../../C12/P059-Core.csv) · [Paths and track ends](study.json) · [Drawing review](../review.md)

Both arrangements carry all 10 functions under the same legends. No name intersects a vertical 4 mm lead in the model. Check angled plugs and sideways strain separately.

| Front role | Legend and states | Instance | Order code |
| --- | --- | --- | --- |
| unipolar fader | FAST | partsFAST | C17590043 |
| unipolar fader | SLOW | partsSLOW | C17590043 |
| unipolar fader | OPEN | partsOPEN | C17590043 |
| unipolar fader | WAIT | partsWAIT | C17590043 |
| continuous | DEPTH | partkDEPTH | C5830005 |
| centre click | SKEW | partbSKEW | C5440403 |
| input | GATE | iGATE.panel | C56407603 |
| input | TIME | iTIME.panel | C56407603 |
| output | VIB | oVIB.panel | C56407603 |
| output | RAMP | oRAMP.panel | C56407603 |

## Limiting dimensions

Actual / required in mm. Span is room left within 105 mm. Feature is the generator threshold. See the [model and assumptions](../README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sOPEN / neighbour · 0.12 / 0.05 | iGATE / neighbour · 1.5 / 0.05 |
| body | sOPEN / support · 0.77 / 0.05 | iGATE / support · 1.65 / 0.05 |
| centre | bSKEW / label mask · 7.9 / 0.05 | bSKEW / label mask · 11.2996 / 0.05 |
| column | iGATE / oVIB · 18 / 13.68 | iGATE / iTIME · 25 / 13.68 |
| drape | iTIME / kDEPTH · 10.2975 / 0.1 | bSKEW / iGATE · 11.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bSKEW + / bSKEW SKEW · 0.7152 / 0.05 | bSKEW + / bSKEW SKEW · 0.7152 / 0.05 |
| legend | oVIB VIB / oVIB · 0.6044 / 0.05 | iGATE GATE / iGATE · 0.6572 / 0.05 |
| motion | sFAST / sSLOW · 4.6 / 0.1 | sFAST / sSLOW · 8.3 / 0.1 |
| pitch | sFAST / sSLOW · 11.3 / 9.7 | sFAST / sSLOW · 15 / 9.7 |
| plug | oRAMP / oVIB · 6.66 / 0.1 | iTIME / sFAST · 11.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sFAST / sSLOW · 0.3 / 0.1 | sFAST / sSLOW · 4 / 0.1 |
| screw | oVIB / M3-2 · 8.18104 / 0.05 | oRAMP / M3-2 · 20.5 / 0.05 |
| span | sFAST / sSLOW · 72.474 / 0 | sWAIT / sOPEN · 70.558 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 33.32 / 12 | jack shoulders · 78 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The body area alone needs at least 5 HP. Below, only x positions contract. See the [width method](../README.md).

| HP | Limiting test | Actual / required (mm) |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). oRAMP / oVIB fails column. | oRAMP / oVIB · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sFAST / sSLOW fails reach. | sFAST / sSLOW · -3.5199 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sOPEN / sWAIT fails reach. | sOPEN / sWAIT · -2.2333 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sOPEN / sWAIT fails reach. | sOPEN / sWAIT · -0.9517 / 0.1 |
