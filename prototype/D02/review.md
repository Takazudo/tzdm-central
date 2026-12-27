# Comparing the fronts under patch leads

**Writer review of the artwork at `2b7715d218bda69b09fe5d1d5b98c8fde915a1ca`. Independent review required.** The circuits and shared checks come from `fb0510835cbda97dd87881355c98dd4d8a5c2580`. Physical development remains on hold. No bench, paper, cable or hand tests have run.

## What the drawings show

Use the shared [local comparison](../panel-tools/README.md#local-review) with `--design-dir prototype/D02`. Start at `/compare/#key=P006-Core&view=plugged` and change the key to any illustrated row. Inspect both candidates with Bare, Cutouts, Plugged and Scale print. Each linked guide gives the proposed hand trial and both width histories. The table separates what to look for from what can be seen in the drawings.

| Version | Look for | Observed on Compact and Play |
| --- | --- | --- |
| [P006-Core](P006-Core/README.md) | A clear crossing at the upper stops | DESC clears both slots. The Play crossing gains 3.4 mm pitch and CLK moves up the left edge. |
| [P006-A](P006-A/README.md) | The two voices together | Both start with CV then OPP. HIT moves down to their row in Play. TOP stays at the outer end. |
| [P006-B](P006-B/README.md) | Unnumbered red CV distinct from four black inputs | Compact puts CV above the numbered sockets. Play lines up each external source under its fader. The bare and plugged views agree on both SOURCE states. The tightest Compact plugs have no spare grip clearance beyond the 0.1 mm criterion. |
| [P007-Core](P007-Core/README.md) | Freeze without crossing a raised cap | HOLD is above the last slot on Compact and below it on Play. The power of the lamp cannot be inferred from the three travel marks. |
| [P007-A](P007-A/README.md) | Measurement controls separate from the bar action | THRESH and WIDTH precede HOLD in both rows. Play puts them below the gains with the incoming leads on a separate edge. |
| [P007-B](P007-B/README.md) | Identify the fifth stroke without counting | LIVE starts higher in Compact, with a clear gap after GAIN4. RAW stays on its line in both drawings. |
| [P008-Core](P008-Core/README.md) | Identify the departing threshold | CUT2 stays directly above V2 despite alternating heights. Play levels the dials while preserving the column. |
| [P008-A](P008-A/README.md) | Keep signed feedback separate | The extra shaft is beyond V4 in both. BIAS alone has the centre mark and signs. The Play drawing needs horizontal scrolling on a phone. |
| [P008-B](P008-B/README.md) | Tell a silent reset from a forced arrival | RETURN and HOME occupy the right ends of separate Compact rows. Play moves RETURN under RESET on the opposite side from HOME. |
| [P010-Core](P010-Core/README.md) | A visible change of axis | ROW3 and COL1 have different end heights on Compact. Play puts a dial between banks and the matching ports beneath each bank. |
| [P010-A](P010-A/README.md) | Find DIAG without covering MOVE | Nine leads leave the control lettering clear in the vertical cable model. Play puts DIAG and MOVE either side of SUM. The falling leads cross the bottom identity print. |
| [P010-B](P010-B/README.md) | Distinguish LIMIT from the shared ceiling | Two shafts appear above the staggered bank, then vertically between the two Play banks. HIGH stays close to SUM. |

The P009 Core, A and B proposals are [held](word.md). All six fail the same upper switch legend check. No SVG or successful record is supplied for those versions. The full group check rejects the incomplete set. For P008 the generic HIT description mentions a forced return. Only B has RETURN. The other two guides specify a pulse on an accepted clock move.

## Reproduction and limits

- The 211 assignments across the 15 alternatives reconcile with 100 HYCW-PJ301CM-146B jacks, 67 PTL30-10R0-103B2 faders, 22 2MS1T1B1M2QES-5 levers, 21 PTV09A-4025F-B104 continuous controls and one PTV09A-4225F-B103 centre click. Each front joins back to the corresponding C02 physical instances and separate finish rows. These counts include mutually exclusive alternatives.
- The 168 assignments in the 12 illustrated versions produce 96 SVG views. The artist and the planar checks passed for both arrangements in each pair. There were 60 failed Compact trials and 121 failed Play trials. An opaque straight lead crossed no control legend. A curved lead can still hide letters, particularly around the left stack. The amber hand bands do not simulate three-dimensional fingers.
- Chromium 156.0.8078.79 loaded all 12 pairs with 15 reference drawings at 1440 × 900 and 390 × 844, light and dark. All four views decoded in each case. Keyboard focus, switching versions and views, hash reload, scrolling across the reference strip and returning from the two documentation links worked. The comparison strip scrolled independently. The document stayed within the viewport. The narrower phone viewport requires panning to see both sides of Fork Map A in Play.
- The expected 4 px/mm produced 514 px panel heights and 600 px scale sheets. Fork Map A widths were 283.1875 and 425.1875 px, within 0.02 px of the expected 283.2 and 425.2. The final Grid Intervals B Compact sheet in each run resolved to 128.5 mm metal height and a 50 mm reference within 0.1 CSS px at 96 px/in. Print emulation hid the module references. Verify the physical line before any paper assessment.
- Graphite supplied the foreground, background, accent and muted tokens. The computed foreground/background pairs were RGB (58,65,70) on (242,243,242) and (211,213,217) on (36,38,41). The panel grounds stayed black. Compared full-width and phone captures of the proposals, the reference strip, `/docs/panels/` and `/docs/project/`. Both reference pages opened their mobile sidebar and returned on Escape. The existing module filter is at `/docs/playground/`. An unmatched term displayed the empty result and clearing it restored 15 families.
- The build has no `/docs/prototype/` route. It returned 404 in all four sessions. Site integration, detail links, set selection and export review remain open. This study changes no public route, navigation, stylesheet, breakpoint or existing panel.
