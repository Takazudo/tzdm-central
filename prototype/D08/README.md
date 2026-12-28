# Playing with timbre

**Physical development is on hold.** These panels compare ways to play a proposed instrument. No hardware, lead, hand, printer or listening test has run. The widths are the smallest passing choices in these trials. Other arrangements remain possible.

- **Harmonic Extractor** lets a player bring back a low note by turning down the drive. Choose A to resist that change over a sustained note or B to hear two voices multiply.
- **Moving Pass Window** gives two fingers opposite ends of a spectral opening. A listens outside the opening. B holds the edges while the hand prepares their next positions.
- **Moving Vocal Tract** moves three peaks together. A cuts a fixed hole in the middle feed. B turns a sustained vowel into air.
- **Voltage Terraces** removes fine level changes and supplies the missing voltage separately. A changes the order of the levels. B waits for a clock.
- **Unequal Clipping** trims one side of a wave and exposes the lost crest. A ties the limits together. B can replace the crest with a processed copy.

**Two listening checks.** On [P036-B](P036-B/README.md) calibrate with X empty. Reduce the driven first voice to 2 V peak before connecting X and keep it at or below that level until X is unplugged. On [P038-A](P038-A/README.md) hold SIZE, SCALE and F3 steady while raising F2 above F3. HIGH follows F3 on all three vocal versions regardless of pitch order.

## Width and grip ledger

Open a version for the patch, reach score, lamps, curation decision, two sets of four views, numeric margins, widths rejected in both arrangements and a location for every legend. The linked [circuit reports](../C08/README.md) supply the diagram, proposed parts and test conditions. **Bold** marks the preferred width in HP. The two grip columns show the limiting control IDs and gap in mm, including occupied jacks. Each requires 0.1 mm.

| Version | Front count | Compact | Play | Compact grip | Play grip |
| --- | --- | --- | --- | --- | --- |
| [P036-Core](P036-Core/README.md) | 9 | **8** | 10 | sH2 / sH3 · 3.1 | oEVEN / oOUT · 2.5 |
| [P036-A](P036-A/README.md) | 10 | **8** | 10 | kDRIVE / tMATCH · 2.5 | sH3 / tMATCH · 0.8 |
| [P036-B](P036-B/README.md) | 10 | **8** | 10 | iD-CV / iIN · 1 | iX / sH3 · 0.3 |
| [P037-Core](P037-Core/README.md) | 9 | **8** | 9 | bSHIFT / kSLOPE · 2 | kSLOPE / sHIGH · 1.837 |
| [P037-A](P037-A/README.md) | 10 | **8** | 9 | sHIGH / tORDER · 1 | kSLOPE / sHIGH · 1.837 |
| [P037-B](P037-B/README.md) | 10 | 9 | **9** | bSHIFT / kSLOPE · 2 | kSLOPE / sHIGH · 1.837 |
| [P038-Core](P038-Core/README.md) | 10 | **10** | 13 | sF1 / sF2 · 0.5 | iIN / iSCALE · 3 |
| [P038-A](P038-A/README.md) | 11 | **12** | 15 | sF1 / sF2 · 0.5 | bSIZE / sNASAL · 0.283859 |
| [P038-B](P038-B/README.md) | 11 | **10** | 13 | sF1 / sF2 · 0.5 | iIN / iSCALE · 3 |
| [P039-Core](P039-Core/README.md) | 9 | **8** | 11 | bBIAS / kDRIVE · 2 | bBIAS / sSTEP · 3.5 |
| [P039-A](P039-A/README.md) | 10 | **8** | 11 | sBLEND / tCODE · 1 | bBIAS / sSTEP · 3.5 |
| [P039-B](P039-B/README.md) | 10 | **9** | 11 | bBIAS / kDRIVE · 2 | bBIAS / sSTEP · 3.5 |
| [P040-Core](P040-Core/README.md) | 9 | **8** | 10 | sBOTTOM / sTOP · 1 | sBOTTOM / sTOP · 3.564 |
| [P040-A](P040-A/README.md) | 10 | **8** | 10 | sBOTTOM / sTOP · 1 | bOFFSET / tLINK · 1.974 |
| [P040-B](P040-B/README.md) | 11 | **10** | 11 | sADD / sDRIVE · 0.5 | kKNEE / sBOTTOM · 1.173 |

The 9 HP tie goes to P037-B Play. Both edges lead directly to their CV sockets. LOCK sits on the other side of the pair, under SHIFT. The hand gets 67.95 mm of unused paired span versus 54.74 mm in Compact, but the outside edge finger has only 0.218 mm to an occupied seam. Try that seam first. The smallest grip gap of the whole set is 0.284 mm on P038-A Play between SIZE and NASAL. A wider face can still give a tighter grip.

## What the drawings assume

Use the [common screen and width sources](../panel-tools/README.md). Each face is 128.5 mm high, grounded 1.5 mm black anodised aluminium with single white print. Keep other signals isolated. Allow 10 mm behind the face and 109.8 mm of support height. The central generator supplies the logo, signal contours and Jost Bold lettering. Normal names use 2.4 mm type, toggle names 2 mm and their two states 1.65 mm. Ink stays at least 0.6 mm inside the edge. The 0.15 mm feature entry records the generator threshold. Contours show relationships. Use the linked block diagram to distinguish branches, subtraction and feedback.

Black nuts receive and red nuts send. The overlay adds Ø10 plugs, straight Ø4 leads, Ø12 knob sweeps, amber grips and cyan rear envelopes. Each slider shows the same red lever in three positions. Check the full 30.5 mm stroke, 9 mm pinch radius, ±3.2 mm lever throw, 1.4 mm toggle spacer, asymmetric bodies, 0.05 mm registration per part, webs and full Ø6 screw travel with neighbours fitted. The Ø10 nominal knob still needs its shaft and insert checked. No exposed small pots or separate lamp openings are required. Only true signed zeros receive a click and −/+ marks. Measure the actual electrical centre before trusting a click.

The [physical register](../C08/interfaces.json) and fitted instances agree across both arrangements. All 149 control assignments retain their source IDs and labels. PTL30-10R0-103B2 uses 2 as wiper, B positive, E negative and L isolated. A turned position track takes 1 high and 3 low. Audio tracks with fixed terminals keep 1 low and 3 high. The individual study files give both witnesses. The continuous PTV09A-4025F-B104 and signed PTV09A-4225F-B103 keep their full grips. Verify the 2MS1T1B1M2QES-5 throw and HYCW-PJ301CM-146B shoulder and thread on samples. Exact codes and unresolved qualifications remain with [C08](../C08/engineering.md).

The [current estimates](../C08/engineering.md) are provisional. All three P038 versions exceed both 96 and 120 mA at the hot screen. P037-B, P039-Core, P039-A, P040-A and P040-B also exceed 96 mA. The assumed 10 mA noise source draw remains unknown. P038-B reserves 24.52 mA of a separate 25 mA regulator input budget, leaving just 0.48 mA. Check inrush, simultaneous loads and rail drop even for versions below the screens.

Across the 15 alternatives, 920 of 2,597 proposed fitted items still have unresolved assembly routes. Count each circuit once across its two fronts. Keep the power, stack, supplier and electrical holds independent of the panel results.

## A rule for the next bank

Keep a bank intact when the hand compares neighbouring values. Route leads below it and stagger sockets until the hanging lead clears the next legend. Follow the names as well as the nuts. VCF pairs depth and CV vertically. SEL-V pairs actions on one value. P037-B Play can use both ideas because moving LOCK to the right keeps the edge pair intact. An SH-style single column works for the SLOPE and SHIFT hand, but would put LOW below HIGH and make the crossing harder to read. The two opposed stops on P040 borrow the distinction between rise and fall on AR.

Check the track ends before shrinking the pitch. MIX4 keeps levels contiguous at 9.6 mm with zero worst-case space and a Ø9 plug limit. That exception does not apply here. A 7 HP P036 trial with 11.5 mm spacing and H2 inverted cleared the geometric screen, but reversing that audio track would contradict its terminal assignment. Keeping all three upright needs at least 14 mm pitch in this screen. The two outer grip centres also need 5.55 mm each to the seam. That bank needs 39.1 mm across, beyond 7 HP at 35.16 mm. The 8 HP bank leaves 14.1 mm pitch. Revisit the calculation if the terminal assignment or the one-row gesture changes.

[Drawing review and reproduction](review.md) · [Panel definitions](fronts.py) · [Playing scores](notes.py) · [Machine-readable comparisons](records.json)
