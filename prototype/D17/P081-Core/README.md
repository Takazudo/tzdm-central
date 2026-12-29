# P081-Core · Common Ground

**Proposed front · Physical hold · Hardware and hand tests NOT RUN**

Mult a synchronous 2 V peak bass note to IN1–3. Open A, B, C and TRIM. Fade REJECT up while listening to DIF1 and then DIF2. Both should nearly disappear while AVG keeps playing. Add a pick attack to IN1 and listen for its quieter inverted image in DIF2 and DIF3.

Watch the three red caps line up. Pin C with one finger and push REJECT with another. Release C and back TRIM off against the top of the REJECT stroke.

Set levels first. All three subtraction paths use one reference amount. AVG precedes that amount. Leave 40 ms for contact changes and keep each difference within ±9 V.

The red lamps follow manual travel only, up to a proposed 2.31 mA. Read the fader position independently of the sound.

**Curation.** Start with Core for a group that shares a backing voice. Unlike the external reference version it needs no fourth feed, and unlike AB mode its fully subtracted outputs should add to silence.

Try to disprove it. Wire all three pairs and AVG. Fail if the hand drags C or if the three residuals fail to cancel when summed at full rejection. A delayed copy can spoil the null.

## Compare at equal scale

Prefer Compact at 10 HP. It saves 2 HP against the first sketch and 10 HP against Play. Three equal lanes sit above their inputs. Follow each one half a pitch right to its difference. AVG sits apart under the wider gap to REJECT. Read each incoming voice and its residual across one row. The dropped right stroke and high TRIM form a separate subtraction strip. The 9 HP trial fails reach (sA / sB · -0.2309 / 0.1 mm actual / required).

[Circuit and signal flow](../../C17/P081-Core.md) · [Population](../../C17/P081-Core.csv) · [Paths and track directions](study.json) · [Review method](../README.md)

Use both print sheets at 100%. Check each 50 mm reference before touching the mock-up. Values below are calculated actual / required in mm. Negative values indicate overlap.

### Compact · 10 HP · 50.5 mm

architecture/dimensions.mdx · project panel table

Three equal lanes sit above their inputs. Follow each one half a pitch right to its difference. AVG sits apart under the wider gap to REJECT.

Drop the leads below the bank to keep the fader paths clear. Fit the lowest sockets first. Follow DIF1 → DIF2 → DIF3 → IN1 → IN2 → IN3 → AVG.

Try these pairs through both stops. C + REJECT · REJECT + TRIM. Wire all three pairs and AVG. Fail if the hand drags C or if the three residuals fail to cancel when summed at full rejection. A delayed copy can spoil the null.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

| Check | Limiting pair and mm | Basis |
| --- | --- | --- |
| adjacent | sA / neighbour · 0.5 / 0.05 | continuous obstacle flush to either module seam |
| body | iIN1 / support · 1.15 / 0.05 | 109.8 high support inset 0.1 per side |
| column | iIN1 / oDIF1 · 21 / 13.68 | jack column pitch |
| drape | kTRIM / oAVG · 11.0907 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | oAVG AVG / kTRIM TRIM · 5.7644 / 0.05 | separate label boxes |
| legend | oAVG AVG / oAVG · 0.6044 / 0.05 | legend vs swept silhouette |
| motion | sA / sB · 5.3 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sA / sB · 12 / 9.7 | no zero-room MIX4 exception |
| plug | iIN1 / iIN2 · 2 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | sA / sB · 1 / 0.1 | simultaneous grip across both strokes |
| screw | sREJECT / M3-1 · 7.25 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | sREJECT / kTRIM · 57.581 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.525 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 36.6197 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

### Play · 20 HP · 101.3 mm

https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

Read each incoming voice and its residual across one row. The dropped right stroke and high TRIM form a separate subtraction strip.

Dress the patch down the left, keeping the stroke side free. Fit the lowest sockets first. Follow AVG → IN3 → DIF3 → IN2 → DIF2 → IN1 → DIF1.

Try these pairs through both stops. C + REJECT · REJECT + TRIM. Wire all three pairs and AVG. Fail if the hand drags C or if the three residuals fail to cancel when summed at full rejection. A delayed copy can spoil the null.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

| Check | Limiting pair and mm | Basis |
| --- | --- | --- |
| adjacent | iIN1 / neighbour · 1 / 0.05 | continuous obstacle flush to either module seam |
| body | iIN1 / support · 1.15 / 0.05 | 109.8 high support inset 0.1 per side |
| column | iIN1 / iIN2 · 22 / 13.68 | jack column pitch |
| drape | oDIF1 / sA · 8.5 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | sA A / oDIF3 DIF3 · 5.176 / 0.05 | separate label boxes |
| legend | kTRIM TRIM / kTRIM · 0.976 / 0.05 | legend vs swept silhouette |
| motion | sA / sB · 8.3 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sA / sB · 15 / 9.7 | no zero-room MIX4 exception |
| plug | oDIF2 / sA · 7.65 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | sA / sB · 4 / 0.1 | simultaneous grip across both strokes |
| screw | kTRIM / M3-1 · 12.0079 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | sREJECT / kTRIM · 40.75 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.525 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 68.9638 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

## Front audit

12 mapped controls among 158 proposed fitted items in either layout. Switch states read up / down. Each identifier retains its literal legend after the initial kind letter.

| ID | Action | State or role | Instance | Compact group | Play group |
| --- | --- | --- | --- | --- | --- |
| sA | Fader for lane A | unipolar fader | sA.panel | A | A |
| sB | Fader for lane B | unipolar fader | sB.panel | B | B |
| sC | Fader for lane C | unipolar fader | sC.panel | C | C |
| sREJECT | Raise the shared subtraction | unipolar fader | sREJECT.panel | REJECT | subtraction |
| kTRIM | Scale the chosen reference before REJECT | continuous | partkTRIM | subtraction | subtraction |
| iIN1 | Voice one | input | iIN1.panel | sources and reference | patch 1 |
| iIN2 | Voice two | input | iIN2.panel | sources and reference | patch 2 |
| iIN3 | Voice three | input | iIN3.panel | sources and reference | patch 3 |
| oDIF1 | Residual of lane A | output | oDIF1.panel | listen | patch 1 |
| oDIF2 | Residual of lane B | output | oDIF2.panel | listen | patch 2 |
| oDIF3 | Residual of lane C | output | oDIF3.panel | listen | patch 3 |
| oAVG | Local average before trim and rejection | output | oAVG.panel | sources and reference | patch 4 |

## Narrower trials

The starting sketch was 12 HP. Even gapless body rectangles require at least 6 HP. These trials reduce horizontal pitch while preserving body dimensions, strokes, type and grip sizes.

| HP | Trial | Limiting pair and mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iIN1 / iIN2 fails column. | iIN1 / iIN2 · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iIN1 / iIN2 fails column. | iIN1 / iIN2 · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sB / sC fails reach. | sB / sC · -1.4238 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sA / sB fails reach. | sA / sB · -0.2309 / 0.1 |
