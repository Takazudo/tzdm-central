# Rotating Ellipse · A

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Drive stereo pan from X and brightness from Y. Match WIDTH and HEIGHT, keep LEAN centred and feed a held cue to REV while Y is rising. The sound should turn back through the same space. Release the cue to go forward.

REV changes both slopes without clearing the stored coordinates. SYNC instead parks the pair near the positive X start. A held reversal makes the difference easy to hear.

Glance at RATE, WIDTH, HEIGHT. Each red lever lamp brightens with its own setting from dark toward 2.3 mA. Read the electrical result at the outputs.

**Curation.** Keep for live cues if the switch transient stays small. Check both axes together for skew.

## Compare at equal height

Compact at 8 HP saves 5 HP against Play and saves 2 HP over the earlier 10 HP sketch. Use the short reach across the radii for flattening. Play gives the speed hand a separate starting height.

**Hand trial on both fronts.** Pair WIDTH + HEIGHT. With REV high and both sends plugged, close WIDTH beside a fixed HEIGHT. Reopen, cue in each quadrant and finally hold SYNC. Reject an accidental speed change, a jump on REV or failure to return to the start on SYNC.

### Compact · 8 HP

Find the two aligned radii to the right of the slightly raised RATE. ROUND and LEAN sit below the bank. REV ends the upper row.

Read each row left to right. Inputs SPEED → SYNC → REV sit above outputs X → Y. Fit the outputs first. Drop the upper leads through the gaps beside the lower names to keep the sweep clear.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 13 HP

RATE drops by 20 mm relative to the radii. Find LEAN below HEIGHT and step down left to ROUND. REV follows SYNC above X.

Patch down the left edge, inputs SPEED → SYNC → REV, then outputs X → Y. Dress the bundle left and down before reaching right.

65.64 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Signal diagram](../../C12/P056-A.md) · [Parts](../../C12/P056-A.csv) · [Paths and track ends](study.json) · [Drawing review](../review.md)

Both arrangements carry all 10 functions under the same legends. No name intersects a vertical 4 mm lead in the model. Check angled plugs and sideways strain separately.

| Front role | Legend and states | Instance | Order code |
| --- | --- | --- | --- |
| continuous | ROUND | partkROUND | C5830005 |
| centre click | LEAN | partbLEAN | C5440403 |
| unipolar fader | RATE | partsRATE | C17590043 |
| unipolar fader | WIDTH | partsWIDTH | C17590043 |
| unipolar fader | HEIGHT | partsHEIGHT | C17590043 |
| input | SPEED | iSPEED.panel | C56407603 |
| input | SYNC | iSYNC.panel | C56407603 |
| output | X | oX.panel | C56407603 |
| output | Y | oY.panel | C56407603 |
| input | REV | iREV.panel | C56407603 |

## Limiting dimensions

Actual / required in mm. Span is room left within 105 mm. Feature is the generator threshold. See the [model and assumptions](../README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iREV / neighbour · 1 / 0.05 | iREV / neighbour · 1.5 / 0.05 |
| body | iREV / support · 1.15 / 0.05 | iREV / support · 1.65 / 0.05 |
| centre | bLEAN / label mask · 3.9 / 0.05 | bLEAN / label mask · 11.2996 / 0.05 |
| column | iREV / oY · 18 / 13.68 | iREV / iSYNC · 21 / 13.68 |
| drape | iSPEED / kROUND · 10.3776 / 0.1 | iREV / sRATE · 12 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bLEAN + / bLEAN LEAN · 1.2816 / 0.05 | bLEAN + / bLEAN LEAN · 1.2816 / 0.05 |
| legend | iREV REV / iREV · 0.6044 / 0.05 | iSPEED SPEED / iSPEED · 0.6572 / 0.05 |
| motion | sHEIGHT / sWIDTH · 6.1 / 0.1 | sHEIGHT / sWIDTH · 8.3 / 0.1 |
| pitch | sHEIGHT / sWIDTH · 12.8 / 9.7 | sHEIGHT / sWIDTH · 15 / 9.7 |
| plug | iREV / iSYNC · 4.15 / 0.1 | iREV / iSYNC · 11 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sHEIGHT / sWIDTH · 1.8 / 0.1 | sHEIGHT / sWIDTH · 4 / 0.1 |
| screw | oX / M3-2 · 7.86638 / 0.05 | sHEIGHT / M3-1 · 9.25 / 0.05 |
| span | sWIDTH / sHEIGHT · 71.923 / 0 | sWIDTH / sHEIGHT · 71.011 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 28.3 / 12 | jack shoulders · 87 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The body area alone needs at least 5 HP. Below, only x positions contract. See the [width method](../README.md).

| HP | Limiting test | Actual / required (mm) |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iREV / iSYNC fails column. | iREV / iSYNC · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bLEAN / kROUND fails reach. | bLEAN / kROUND · -3.1117 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bLEAN / kROUND fails reach. | bLEAN / kROUND · -0.5509 / 0.1 |
