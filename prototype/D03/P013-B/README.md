# Trigger Fan · B

**Proposal on physical hold. All hand and bench tests unrun.**

Set RANGE to 100 ms and DLY2 to one quarter. Drive MIRROR on alternate strikes, stable at least 50 µs either side of STRIKE. Listen for TWO near 25.6 ms then 74.7 ms. Change MIRROR mid-stroke and wait for the next attack to reverse.

The four red lamps follow slider positions and dim near zero. Use the drum strikes to judge order. No lamp confirms that a voice has fired.

**Curation.** Choose B for a reversible fill while keeping Core’s four settings intact. The gate direction is captured but the faders remain live. Test both extremes for lost crossings.

## Compare the same patch

Prefer Compact at 11 HP. Compact saves 6 HP against Play and 1 HP against the 12 HP sketch.

**Try on both fronts.** With all four leads in, slide DLY3 past DLY2. Call the next order with MIRROR low and then high. Reject confusion between the two drums or more than one END per completed run.

### Compact · 11 HP

Patch MIRROR at the top before STRIKE and KILL. Move the inner pair beneath RANGE while checking the two outer lamps for accidental movement.

Let MIRROR, STRIKE, KILL, END fall down the left. Drop ONE through FOUR below their own tracks so the wire never crosses the scale.

55.48 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 17 HP

Keep the direction cable on the left and change the timebase on the right. Sweep from FOUR back to ONE for the reversed phrase.

Let MIRROR, STRIKE, KILL, END fall down the left. Drop ONE through FOUR below their own tracks so the wire never crosses the scale.

85.96 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Flow and operating limits](../../C03/P013-B.md) · [Parts](../../C03/P013-B.csv) · [Paths, fingers and track ends](study.json) · [Review](../review.md)

Both views keep all 13 front parts. Each path includes the relevant circuit blocks. The print uses these circuit names without aliases. Read switch positions from top to bottom.

| Legend | Function | States |
|---|---|---|
| DLY1 | Delay ONE or advance in mirror | — |
| DLY2 | Delay TWO or advance in mirror | — |
| DLY3 | Delay THREE or advance in mirror | — |
| DLY4 | Delay FOUR or advance in mirror | — |
| RANGE | Lengthen the full sweep | — |
| STRIKE | Start four new delays on a rise | — |
| KILL | Clear pending events and pulses while high | — |
| ONE | Trigger after DLY1 | — |
| TWO | Trigger after DLY2 | — |
| THREE | Trigger after DLY3 | — |
| FOUR | Trigger after DLY4 | — |
| END | Mark the last of four crossings | — |
| MIRROR | High at the stroke reads the four distances from the top | — |

## Tightest clearances

Actual / required mm. Span gives room left inside a 105 mm reach. Feature gives the thin-print screen threshold. [Model, tolerances and limits](../../panel-tools/README.md).

| Screen | Compact | Play |
|---|---|---|
| adjacent | sDLY4 / neighbour · 0.14 / 0.05 | iKILL / neighbour · 1 / 0.05 |
| body | iKILL / support · 0.4 / 0.05 | iKILL / support · 1.15 / 0.05 |
| column | iKILL / iSTRIKE · 26 / 13.68 | iKILL / iSTRIKE · 20 / 13.68 |
| drape | iKILL / sDLY1 · 3.7 / 0.1 | iKILL / sDLY1 · 7.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oTHREE THREE / oFOUR FOUR · 3.5148 / 0.05 | sDLY1 DLY1 / oEND END · 3.8548 / 0.05 |
| legend | oTWO TWO / oTWO · 0.6116 / 0.05 | oTWO TWO / oTWO · 0.6116 / 0.05 |
| motion | sDLY1 / sDLY2 · 4.43 / 0.1 | sDLY1 / sDLY2 · 6.3 / 0.1 |
| pitch | sDLY1 / sDLY2 · 11.13 / 9.7 | sDLY1 / sDLY2 · 13 / 9.7 |
| plug | oFOUR / oTHREE · 1.13 / 0.1 | oFOUR / oTHREE · 3 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sDLY1 / sDLY2 · 0.13 / 0.1 | kRANGE / sDLY4 · 1.46 / 0.1 |
| screw | kRANGE / M3-1 · 8.03377 / 0.05 | oONE / M3-2 · 12.8394 / 0.05 |
| span | sDLY1 / sDLY4 · 59.7768 / 0 | sDLY1 / sDLY4 · 55.4899 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 99.5453 / 12 | jack shoulders · 104.101 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear area alone needs at least 6 HP with 109.8 mm available height. Compress the Compact x centres in proportion to width, keeping y, legends and hardware sizes fixed. Each rejection applies only to this trial.

| HP | Limiting check | Actual / required mm |
|---:|---|---|
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). oFOUR / oTHREE fails column. | oFOUR / oTHREE · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oFOUR / oTHREE fails column. | oFOUR / oTHREE · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). oFOUR / oTHREE fails column. | oFOUR / oTHREE · 0 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oFOUR / oTHREE fails column. | oFOUR / oTHREE · 0 / 13.68 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sDLY2 / sDLY3 fails reach. | sDLY2 / sDLY3 · -0.8691 / 0.1 |
