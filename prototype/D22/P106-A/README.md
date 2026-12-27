# Rank · A

**Proposed · physical hold · hand and bench tests unrun.**

Patch G4 to a clap and FREEZ to a long gate. Start with R4 more than 32 codes above every other fader so the clap plays last. Hold FREEZ high for two laps. Swap R1 and R6, then lower R4 more than 32 codes below every other fader to clear the tie band. Release FREEZ a beat before the next lap and listen for the clap to play first at LAP.

FREEZ retains an entire order across multiple laps. Core would expose the unfinished fill on the very next pass.

Connect CLK and RST with clock low. Reset clears the list and the first fresh rise takes the first sorted voice. At each new lap the last complete scan supplies a low-to-high order. Group readings within 32 codes of the lowest remaining value and break ties by column number. LAP marks the first slot and each G marks its own source for 2 ms. BUS follows the selected CV at nominal unity.

Watch the red lamp in the active fader. Its position shows the setting and its light identifies the current lane regardless of level.

**Curation.** Keep for rehearsed fills. A release too close to the boundary can cost another lap.

## Compare at equal scale

Compact at 14 HP saves 6 HP against Play and retains the sketch width. The upper inputs preserve the read from source to trigger. Prefer Play for frequent trigger swaps.

Take each upper lead straight down beside the lower name. Fan lower leads away from the shared sockets. Follow the cap straight down to find a trigger even when its drum plays first.

**Try on both.** With every lane patched find G6 after crossing the outside caps, then find FREEZ without pulling LAP. Keep the gate high through a boundary. Reject a changed order before a release qualified low at least 100 µs before commit.

**Compact.** Read each source down from R through IN to G. A gap between voices three and four marks the middle. Clock and reset are below the left pair, LAP and BUS below the right. FREEZ sits between timing and LAP.

14 HP · 70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

**Play.** Follow the clock stack down the left edge. G sits above IN so the trigger row can be repatched first, with wider space between voices. Reach the third socket down for FREEZ.

20 HP · 101.3 × 128.5 mm · https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Signal diagram and 23 front roles](../../C22/P106-A.md) · [Proposed parts](../../C22/P106-A.csv) · [Paths and paired reaches](study.json) · [Drawing review](../review.md)

Both fronts keep every circuit legend, including the switch states where fitted. No name intersects the modelled vertical leads. Check oblique cords by hand.

## Limiting dimensions

Each value gives actual / required in mm. Span is remaining room inside 105 mm. Feature is the generator threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sR1 / neighbour · 0.2 / 0.05 | iCLK / neighbour · 2 / 0.05 |
| body | iIN1 / support · 0.85 / 0.05 | iCLK / support · 2.15 / 0.05 |
| column | iIN1 / oG1 · 18 / 13.68 | iCLK / iRST · 22 / 13.68 |
| drape | iIN1 / sR1 · 11.25 / 0.1 | iCLK / sR1 · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sR3 R3 / iIN3 IN3 · 4.6476 / 0.05 | oLAP LAP / oG1 G1 · 3.7524 / 0.05 |
| legend | iIN1 IN1 / iIN1 · 0.626 / 0.05 | oLAP LAP / oG1 · 0.425061 / 0.05 |
| motion | sR4 / sR5 · 4.6 / 0.1 | sR1 / sR2 · 7.76 / 0.1 |
| pitch | sR4 / sR5 · 11.3 / 9.7 | sR1 / sR2 · 14.46 / 9.7 |
| plug | iIN4 / iIN5 · 1.3 / 0.1 | iIN1 / oBUS · 4.31782 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sR4 / sR5 · 0.3 / 0.1 | sR1 / sR2 · 3.46 / 0.1 |
| screw | iCLK / M3-2 · 8.635 / 0.05 | oBUS / M3-2 · 10.5 / 0.05 |
| span | sR1 / sR6 · 38.9378 / 0 | sR1 / sR6 · 26.53 / 0 |
| strip | M3 / rail · 2.515 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 65.4591 / 12 | jack shoulders · 121.131 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Packing rear rectangles without gaps first fits by area at 9 HP. The straight bank alone needs 6 × 11.1 = 66.6 mm for touching grip reserves and both seams. The trials keep y and scale x centres only. Each result rejects one arrangement.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | 0 / 13.68 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | 0 / 13.68 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | 0 / 13.68 |
| 12 | same bank at reduced pitch, 60.6 mm (architecture/dimensions.mdx · project panel table). sR4 / sR5 fails reach. | -1.328 / 0.1 |
| 13 | same bank at reduced pitch, 65.64 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sR5 / sR6 fails reach. | -0.5236 / 0.1 |
