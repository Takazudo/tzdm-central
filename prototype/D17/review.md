# What survives a full patch?

**Author review of proposals at 88e68c1ad8183380e162103c8a13ce4e7594a053 against 94047ea3d3ae66c20e854680b38eccb01b64462f.** Independent recheck of Hinge Stereo and all real hand, lead, paper, assembly and electrical checks remain open. No physical work is authorised.

## Decision ledger

HP columns give Compact and Play. Prefer Compact on the fifteen passing rows. Gap is the smallest calculated grip clearance through both strokes in mm, Compact / Play, with 0.1 mm required. Legend gives the tighter ink-to-motion gap over the two fronts, with 0.05 mm required. Each passing guide links all eight views and lists the remaining limits, control instances, source and trial sequence.

| Guide | Front count | HP | Grip gap | Legend | What to check with the leads fitted |
| --- | ---: | --- | --- | ---: | --- |
| [P081-Core](P081-Core/README.md) | 12 | 10 / 20 | 1 / 4 | 0.6044 | A–B sets the pitch. Follow AVG under TRIM before identifying REJECT. |
| [P081-A](P081-A/README.md) | 13 | 11 / 20 | 1 / 4 | 0.6044 | REF has a black nut. The adjacent red AVG must still report the local mean. |
| [P081-B](P081-B/README.md) | 13 | 10 / 20 | 1 / 4 | 0.1499 | Read AB below OMIT at the lower stop. The third stroke still drives DIF3. |
| [P082-Core](P082-Core/README.md) | 12 | 9 / 17 | 1 / 2 | 0.1362 | BASS and AIR set Compact pitch. The LEAN tick remains visible under MONO. |
| [P082-A](P082-A/README.md) | 13 | 10 / 17 | 1 / 2 | 0.1362 | Follow SIDEIN on the right of the upper row before trying AIR. |
| [P082-B](P082-B/README.md) | 13 | 9 / 17 | 0.82 / 2 | 0.11475 | Hold AIR while switching MONO. Read NORM under CROSS. Play separates that lever from MONO. |
| [P083-Core](P083-Core/README.md) | 14 | 11 / 20 | 0.25 / 1 | 0.11475 | Pin ALEV while changing INVA. Check NOR above and INV below each switch. |
| [P083-A](P083-A/README.md) | 15 | 11 / 20 | 0.25 / 1 | 0.11475 | Read PAR and SER under ORDER before reversing a return. The series tap precedes INVA. |
| [P083-B](P083-B/README.md) | 15 | 11 / 20 | 0.25 / 1 | 0.11475 | Follow DUCK past IN in Compact and below IN in Play. Confirm the key clears both switches. |
| [P084-Core](P084-Core/README.md) | 10 | 8 / 14 | 1.5 / 1 | 0.6116 | DEPTH and CURVE rule out the next narrower pitch. Verify north and south by sight. |
| [P084-A](P084-A/README.md) | 11 | 9 / 14 | 1 / 1 | 0.6116 | ORBIT and REAR are closest. The narrow trial pushes REAR across the seam. |
| [P084-B](P084-B/README.md) | 13 | 10 / 14 | 0.25 / 1 | 0.1362 | IN and R have only 0.25 mm between barrels. Check the fold without crossing the corner leads. |
| [P085-Core](P085-Core/README.md) | 15 | 10 / 20 | 0.2 / 2 | 0.1461 | A and B need the full 11.2 mm pitch. Glance at ABC over ORDER. |
| [P085-A](P085-A/README.md) | 16 | 11 / 20 | 0.2 / 2 | 0.1461 | LOCK remains outside the right key. Test the extra plug against the neighbour. |
| [P085-B](P085-B/README.md) | 16 | 11 / 20 | 0.2 / 2 | 0.1461 | Trace REST before SUM and check both readings during a fade. |

## Reconciliation

The circuit manifest, proposal controls and proposed front hardware match across 201 positions in 15 mutually exclusive options, with 3,346 fitted instances across the alternatives. Both layouts retain all 201 positions and names across the fifteen options. Every control has a matched fitted instance. Each placement and functional path uses the same control key as its circuit. Contours follow functional influence, including internal normals and alternative switch positions. They do not describe wire connections. Check the diagram in the linked circuit for the branch point.

The generator and independent planar screens accepted the 30 retained layouts. Each pair was checked again with the panel evidence verifier against its circuit, width history and the exact 8 SVG files. The 72 reduced-pitch trials include odd sizes. The initial 11 / 12 / 12 HP Queue Mixer bank still passed after reducing pitch, so Core moved down to 10 and A and B to 11. Treat its 0.2 mm grip gap as especially sensitive to finger size. The narrower choice applies to these arrangements and assumptions only.

## Hinge Stereo · keep the fader pitch

The earlier 11 HP insert and 10 HP reversal left space to remove at the right. Compressing every horizontal distance put BASS and AIR too close together, so the original trials missed two usable widths. Both revisions preserve the 12 mm fader pitch. All 15 Play alternatives and the other 13 Compact records remain unchanged from 56a1e97d34678a2ff338f5db20d9fbef91388179.

* **P082-A at 10 HP.** Every centre stays put. The SIDEIN plug clears the seam by 0.5 mm and its body clears the support limit by 0.65 mm. Glance along the four input labels before replacing the upper band. At 9 HP the 45.32 mm panel falls short of the 49.6 mm needed from the BASS grip to SIDEIN. Proportional compression overlaps the BASS and AIR grips by 0.2309 mm.
* **P082-B at 9 HP.** Move only MONO and CROSS 5.18 mm left to x = 28.82 and 39.82 mm at y = 43 mm. Keep their 11 mm pitch. AIR and MONO now set the grip limit at 0.82 mm. Check for a bumped fader during both throws. The 8 HP panel offers 40.3 mm against 43.92 mm needed from BASS to CROSS. Compression overlaps AIR and MONO by 0.3785 mm. With opposed inputs MONO should cancel the sweep at LEFT and RIGHT. Listen separately to SIDE for the reversal during MONO.

The [audit](audit.py) measures the outer grip span plus 0.05 mm at each seam for every Compact bank. Sliding the entire bank sideways cannot fit the next smaller width in any of the fifteen cases. Moving a subgroup can still change the result, as the two switches demonstrate. These are proposals for the tested arrangements. No global minimum or physical fit is established.

## Parallel Returns · voltage sign and hand clearance

The earlier plus sign missed the 0.05 mm clearance requirement by 0.004 mm on both levers. With the [revised return states](../C17/P083-Core.md#panel-interface), NOR leaves 0.11475 mm and INV leaves 0.16475 mm at each swept tip across all six layouts. The positions, letter sizes and clearance limits are unchanged. NOR preserves polarity and INV reverses it. The upper state assumes throw 3 open and the lower state assumes throw 1 grounded. Confirm direction and continuity independently on actual switches.

Compact leaves 0.25 mm between the ALEV grip and FXA stroke. A 10 HP trial overlaps the BLEV and SEND grips by 1.2517 mm. At 11 HP the cable hanging from RETA clears the INVA hand by 4.7641 mm. Play spends nine more HP to move all loops to the left and the levers above the trims. The limiting lead clearance rises to 9 mm between SEND1 and ALEV. Before accepting Compact, try reaching INVA with an angled lead in RETA and a second hand steadying ALEV. Reject any shift in DRY, FXB or the neighbouring lever.

All six drawings show the two return strips in the same order. Compared with Core, A adds a third switch beside the two polarity levers and B adds a black socket outside the three input positions. Check ORDER against the route heard at SEND2, then check DUCK against SUM with the dry attack exposed. The [three patch guides](README.md) describe separate listening tests.

## Render review

* Chromium 156.0.8078.79 at 1440 × 900 and 390 × 844 in both themes. The local comparison at `/compare/` used the 15 verified pairs, plus the 15 existing 3U references. All 120 views loaded at each setting. Compared bare names with plugs, state text and signed ticks, checked openings against the bare fields, and compared the print sheets with the same fronts. Bare, cut and plugged views measured 514 CSS px for 128.5 mm. Print sheets measured 600 CSS px for 150 mm. Stage overflow stayed inside the comparison. The straight Ø4 mm lead model reported no covered control legends. Angled boots, cable bends, title visibility and labels hidden by a hand still need inspection.
* The earlier separate synthetic comparison covered P001-A, P061-Core, P106-Core and P130-B. The expected cable warnings were visible. Print media preserved the panel and 50 mm line at about 485.66 and 188.97 CSS px. A physical ruler check remains outstanding.
* Compared the built Graphite `/docs/panels/` and `/docs/project/` references with a disposable local D17 build at `/docs/prototype/` and its p081, p082, p083, p084 and p085 detail routes. The shared group compiler validated D17. The projection check verified 120 drawings, 2,644 grouped lines and 3,346 fitted instances across options, including all 30 print rulers. The registered viewer was confined to the local copy.
* On `/docs/prototype/p082/`, compared the previous and revised fronts at 4 px/mm. Compact A now measures 202 CSS px wide and Compact B measures 181.265625 px. Both remain 514 px high. Play A still measures 343.828125 px wide. On the phone, B shows both state pairs above the plug bank with Play reachable by scrolling the comparison. Compared bare, cut, plugged and print views for both revisions. SIDEIN stays inside the right edge and both B switches track their openings.
* At 390 and 1440 px, selected Compact A with the 10 HP filter and replaced it with Compact B under 9 HP. Reload, CSV and JSON agreed on 10 HP with 201 fitted items for A and 9 HP with 210 for B. Opened the B guide to confirm SIDE still carries the CROSS change during MONO.
* At 390, 800, 801 and 1440 px in light and dark, the four tokens matched the references and document overflow was zero. The index reset from no matches. A Play deep link correctly showed Play first. The P081-A and P083-A fronts each measured 405.1875 and 221.90625 CSS px wide at 4 px/mm, both 514 high. The wide Play front scrolls inside the rail on a phone. Switched to B and Compact, reloaded the three-way comparison and returned to Core with cutouts. At 390 and 1440 px, replaced P083-Core Compact with P083-A Play using the 20 HP filter and added P085-B Compact. The reloaded selection and both CSV and JSON exports agreed on 31 HP and 517 proposed fitted items. Checked removal, clearing, the component back-link, unresolved assembly, mobile sidebar and a deliberately unavailable P083-B detail. The earlier D01/D22 pilot suite covered keyboard navigation and missing drawings.

The full group validator reports “PARTIAL D17 / 15 versions / physical hold” because it checks one group of the collection. All fifteen proposals passed. Recheck physical reach, lever sense, lamp behaviour, printed scale and hot current before considering hardware.
