# What survives a full patch?

**Author review of proposals at 2ac54e03d133fa5f2b2ad687a3e95c1b4dd85c83 against def2a4c26754814a49594bda076f42b72f214084.** Independent review and all real hand, lead, paper, assembly and electrical checks remain open. No physical work is authorised.

## Decision ledger

HP columns give Compact and Play. Prefer Compact on the twelve passing rows. Gap is the smallest calculated grip clearance through both strokes in mm, Compact / Play, with 0.1 mm required. Legend gives the tighter ink-to-motion gap over the two fronts, with 0.05 mm required. A failed row lists the two attempted widths and the failed state gap. Each passing guide links all eight views and lists the remaining limits, control instances, source and trial sequence.

| Guide | Front count | HP | Grip gap | Legend | What to check with the leads fitted |
| --- | ---: | --- | --- | ---: | --- |
| [P081-Core](P081-Core/README.md) | 12 | 10 / 20 | 1 / 4 | 0.6044 | A–B sets the pitch. Follow AVG under TRIM before identifying REJECT. |
| [P081-A](P081-A/README.md) | 13 | 11 / 20 | 1 / 4 | 0.6044 | REF has a black nut. The adjacent red AVG must still report the local mean. |
| [P081-B](P081-B/README.md) | 13 | 10 / 20 | 1 / 4 | 0.1499 | Read AB below OMIT at the lower stop. The third stroke still drives DIF3. |
| [P082-Core](P082-Core/README.md) | 12 | 9 / 17 | 1 / 2 | 0.1362 | BASS and AIR set Compact pitch. The LEAN tick remains visible under MONO. |
| [P082-A](P082-A/README.md) | 13 | 11 / 17 | 1 / 2 | 0.1362 | Follow SIDEIN on the right of the upper row before trying AIR. |
| [P082-B](P082-B/README.md) | 13 | 10 / 17 | 1 / 2 | 0.1148 | Read NORM under CROSS. Play separates that lever from MONO. |
| P083-Core | 14 | 11 / 20 | Hold | 0.046 | INVA and INVB upper signs both fail. |
| P083-A | 15 | 11 / 20 | Hold | 0.046 | Same failure with ORDER added. Recheck PAR and SER. |
| P083-B | 15 | 11 / 20 | Hold | 0.046 | Same failure with DUCK added. Retest both return leads. |
| [P084-Core](P084-Core/README.md) | 10 | 8 / 14 | 1.5 / 1 | 0.6116 | DEPTH and CURVE rule out the next narrower pitch. Verify north and south by sight. |
| [P084-A](P084-A/README.md) | 11 | 9 / 14 | 1 / 1 | 0.6116 | ORBIT and REAR are closest. The narrow trial pushes REAR across the seam. |
| [P084-B](P084-B/README.md) | 13 | 10 / 14 | 0.25 / 1 | 0.1362 | IN and R have only 0.25 mm between barrels. Check the fold without crossing the corner leads. |
| [P085-Core](P085-Core/README.md) | 15 | 10 / 20 | 0.2 / 2 | 0.1461 | A and B need the full 11.2 mm pitch. Glance at ABC over ORDER. |
| [P085-A](P085-A/README.md) | 16 | 11 / 20 | 0.2 / 2 | 0.1461 | LOCK remains outside the right key. Test the extra plug against the neighbour. |
| [P085-B](P085-B/README.md) | 16 | 11 / 20 | 0.2 / 2 | 0.1461 | Trace REST before SUM and check both readings during a fade. |

## Reconciliation

The circuit manifest, proposal controls and proposed front hardware match across 201 positions in 15 mutually exclusive options, with 3,346 fitted instances across the alternatives. All 157 positions in the twelve rendered options appear in both layouts, each retaining its legend. The remaining 44 positions stay in the proposed coordinates. Each placement and functional path uses the same control key as its circuit. Contours follow functional influence, including internal normals and alternative switch positions. They do not describe wire connections. Check the diagram in the linked circuit for the branch point.

The generator and independent planar screens accepted the 24 retained layouts. Each pair was checked again with the panel evidence verifier against its circuit, width history and the exact 8 SVG files. The 57 narrower trials include odd sizes. The initial 11 / 12 / 12 HP Queue Mixer bank still passed after reducing pitch, so Core moved down to 10 and A and B to 11. Treat its 0.2 mm grip gap as especially sensitive to finger size. The narrower choice applies to these arrangements and assumptions only.

## Render review

* Chromium 156.0.8078.79 at 1440 × 900 and 390 × 844 in both themes. The local comparison at `/compare/` used the 12 individually verified pairs, plus the 15 existing 3U references. All 96 views loaded at each setting. Compared bare names with plugs, state text and signed ticks, checked openings against the bare fields, and compared the print sheets with the same fronts. Bare, cut and plugged views measured 514 CSS px for 128.5 mm. Print sheets measured 600 CSS px for 150 mm. Stage overflow stayed inside the comparison. The straight Ø4 mm lead model reported no covered control legends. Angled boots, cable bends, title visibility and labels hidden by a hand still need inspection.
* The separate synthetic comparison covered P001-A, P061-Core, P106-Core and P130-B. The expected cable warnings were visible. Print media preserved the panel and 50 mm line at about 485.66 and 188.97 CSS px. A physical ruler check remains outstanding.
* Compared the built Graphite `/docs/panels/` and `/docs/project/` references with a disposable local projection of the verified subset at `/docs/prototype/` and the p081, p082, p084 and p085 detail routes. The projection used the shared viewer, compiler’s per-version export and plain guide, with no change to the site. This was a four-instrument visual exercise. The full group cannot compile yet.
* At 390, 800, 801 and 1440 px in light and dark, the four tokens matched the references and document overflow was zero. The index reset from no matches. A Play deep link correctly showed Play first. The P081-A fronts measured 405.1875 and 221.90625 CSS px wide at 4 px/mm, both 514 high. The wide Play front scrolls inside the rail on a phone. Switched to B and Compact, reloaded the three-way comparison and returned to Core with cutouts. The separate D01/D22 pilot suite exercised set history, parts links, downloads, keyboard navigation, mobile navigation and missing drawings.

After correcting both polarity legends, regenerate all 15 records. Retest both returns with all cables, inspect each switch position, rerun the full design check and compare all five routes before considering integration.
