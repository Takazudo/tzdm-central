# P083-Core · Parallel Returns

**Proposed front · Physical hold · Hardware and hand tests NOT RUN**

Patch SEND1 to RETA and SEND2 to RETB. Feed IN a 100 Hz tone at 2 V peak. Start both switches at NOR with DRY down, SEND and both trims open and FXA and FXB matched. Flip INVA to INV, wait 80 ms and trim ALEV for a quiet SUM. Bring DRY up to hear the original again.

Read the red return levels, then reach INVA with a finger still on ALEV. Repeat INVB with BLEV and bring the two wet caps back together.

SEND drives both loops. ALEV and BLEV set send levels. FXA and FXB bring the signed returns back at SUM alongside DRY. On INVA and INVB, NOR keeps the return polarity and INV reverses it. Allow 80 ms per throw. The upper legend assumes throw 3 open, the lower throw 1 grounded. Confirm both contact assignments and lever direction on a sample.

The red lamps follow manual travel only, up to a proposed 2.31 mA. Read the fader position independently of the sound.

**Curation.** Start with Core for subtracting one processor from another. Both sends follow the same source even when a return changes sign.

Try to disprove it. With both loops filled, reject a bumped FXB or DRY, a cord across either lever or a persistent direct-loop residual. Processor latency can defeat a null even at equal levels.

## Compare at equal scale

Prefer Compact at 11 HP. It saves 3 HP against the first sketch and 9 HP against Play. The two send trims sit beneath their wet faders. Their levers form the last row before the cables. DRY and common SEND have a separate right column. Move the polarity levers up against the two wet strips and put trims underneath. Each send faces its return across the left rail. The 10 HP trial fails reach (kBLEV / kSEND · -1.2517 / 0.1 mm actual / required).

[Circuit and signal flow](../../C17/P083-Core.md) · [Population](../../C17/P083-Core.csv) · [Paths and track directions](study.json) · [Review method](../README.md)

Use both print sheets at 100%. Check each 50 mm reference before touching the mock-up. Values below are calculated actual / required in mm. Negative values indicate overlap.

### Compact · 11 HP · 55.48 mm

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

The two send trims sit beneath their wet faders. Their levers form the last row before the cables. DRY and common SEND have a separate right column.

Drop the leads below the bank to keep the fader paths clear. Fit the lowest sockets first. Follow SEND1 → SEND2 → SUM → RETA → RETB → IN.

Try these pairs through both stops. INVA + ALEV · FXA + FXB · INVB + BLEV. With both loops filled, reject a bumped FXB or DRY, a cord across either lever or a persistent direct-loop residual. Processor latency can defeat a null even at equal levels.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

| Check | Limiting pair and mm | Basis |
| --- | --- | --- |
| adjacent | kALEV / neighbour · 0.2 / 0.05 | continuous obstacle flush to either module seam |
| body | sDRY / support · 0.4 / 0.05 | 109.8 high support inset 0.1 per side |
| column | iIN / oSEND2 · 15 / 13.68 | jack column pitch |
| drape | iRETA / tINVA · 4.7641 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | tINVA INV / iRETA RETA · 0.4543 / 0.05 | separate label boxes |
| legend | tINVA NOR / tINVA · 0.11475 / 0.05 | legend vs swept silhouette |
| motion | kALEV / sFXA · 5.4 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sDRY / sFXB · 18.4 / 9.7 | no zero-room MIX4 exception |
| plug | iIN / iRETB · 4 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | kALEV / sFXA · 0.25 / 0.1 | simultaneous grip across both strokes |
| screw | sDRY / M3-1 · 5.75 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | sFXA / sFXB · 69.3796 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.475 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 38.0789 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

### Play · 20 HP · 101.3 mm

https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

Move the polarity levers up against the two wet strips and put trims underneath. Each send faces its return across the left rail.

Dress the patch down the left, keeping the stroke side free. Fit the lowest sockets first. Follow IN → SUM → RETB → SEND2 → RETA → SEND1.

Try these pairs through both stops. INVA + ALEV · FXA + FXB · INVB + BLEV. With both loops filled, reject a bumped FXB or DRY, a cord across either lever or a persistent direct-loop residual. Processor latency can defeat a null even at equal levels.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

| Check | Limiting pair and mm | Basis |
| --- | --- | --- |
| adjacent | iIN / neighbour · 1 / 0.05 | continuous obstacle flush to either module seam |
| body | iIN / support · 1.15 / 0.05 | 109.8 high support inset 0.1 per side |
| column | iIN / iRETB · 22 / 13.68 | jack column pitch |
| drape | kALEV / oSEND1 · 9 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | tINVA NOR / tINVA INVA · 0.62675 / 0.05 | separate label boxes |
| legend | tINVA NOR / tINVA · 0.11475 / 0.05 | legend vs swept silhouette |
| motion | kALEV / kBLEV · 7 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sFXA / sFXB · 19 / 9.7 | no zero-room MIX4 exception |
| plug | iIN / oSUM · 10 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | kALEV / kBLEV · 1 / 0.1 | simultaneous grip across both strokes |
| screw | sDRY / M3-1 · 12.2591 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | sFXA / sFXB · 69.066 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.525 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 48.3322 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

## Front audit

14 mapped controls among 206 proposed fitted items in either layout. Switch states read up / down. Each identifier retains its literal legend after the initial kind letter.

| ID | Action | State or role | Instance | Compact group | Play group |
| --- | --- | --- | --- | --- | --- |
| iIN | Dry source and loop drive | input | iIN.panel | returns and source | patch 3 |
| iRETA | First return | input | iRETA.panel | returns and source | patch 1 |
| iRETB | Second return | input | iRETB.panel | returns and source | patch 2 |
| oSEND1 | Feed processor A | output | oSEND1.panel | sends and mix | patch 1 |
| oSEND2 | Feed processor B | output | oSEND2.panel | sends and mix | patch 2 |
| oSUM | Fixed reserve mix | output | oSUM.panel | sends and mix | patch 3 |
| sDRY | Direct contribution | unipolar fader | sDRY.panel | DRY | DRY |
| sFXA | Bring back loop A | unipolar fader | sFXA.panel | FXA | FXA |
| sFXB | Bring back loop B | unipolar fader | sFXB.panel | FXB | FXB |
| kSEND | Raise common drive | continuous | kSEND.panel | drive | drive |
| kALEV | Trim first send | continuous | partkALEV | A | A |
| kBLEV | Trim second send | continuous | partkBLEV | B | B |
| tINVA | Change first return polarity | NOR / INV | parttINVA | A | A |
| tINVB | Change second return polarity | NOR / INV | parttINVB | B | B |

## Narrower trials

The starting sketch was 14 HP. Even gapless body rectangles require at least 5 HP. These trials reduce horizontal pitch while preserving body dimensions, strokes, type and grip sizes.

| HP | Trial | Limiting pair and mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iIN / iRETB fails column. | iIN / iRETB · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iIN / iRETB fails column. | iIN / iRETB · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iIN / iRETB fails column. | iIN / iRETB · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). kALEV / kBLEV fails reach. | kALEV / kBLEV · -4.6345 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kALEV / kBLEV fails reach. | kALEV / kBLEV · -2.9696 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). kBLEV / kSEND fails reach. | kBLEV / kSEND · -1.2517 / 0.1 |
