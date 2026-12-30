# Metal and rumble · thirty proposed fronts

**Physical hold. Paper, printer calibration, fitting, real hands, hearing and hardware tests NOT RUN.**
Each link compares Compact with Play in HP and includes the four views, exact control mapping,
patch sequence, rejected widths and limiting measurements. Choose the smaller passing Compact in
each pair. The [image review](review.md) explains where the extra width could be worth keeping.

| Study | Core | A | B |
| --- | --- | --- | --- |
| 808 Hats | [8 / 11](P136-Core/) | [8 / 13](P136-A/) | [8 / 11](P136-B/) |
| 909 Hats | [8 / 11](P137-Core/) | [8 / 13](P137-A/) | [8 / 11](P137-B/) |
| 909 Ride | [6 / 10](P138-Core/) | [8 / 11](P138-A/) | [8 / 10](P138-B/) |
| Rumble Grid | [12 / 15](P139-Core/) | [12 / 15](P139-A/) | [12 / 15](P139-B/) |
| Rumble Press | [12 / 15](P140-Core/) | [12 / 15](P140-A/) | [12 / 15](P140-B/) |

## Playing decisions

* On 808 Hats, change the interval spread while holding common pitch. On 909 Hats, the fader
  instead skips up to 20 ms at unity rate. Keep CH and OH together and try simultaneous events
  after a long OH. On Ride, **BELL up means more bow**. The legend alone could suggest the opposite.
  Confirm by ear before relying on it. All recordings remain proposals.
* On both returns, use the adjacent KEY and EXT switches as a two-step choice. Read the upper and
  lower states in order. KICK ignores EXT. EXT selects sidechain audio at SC or direct loss at CV.
  CLK separates KICK from the sidechain jacks. Read D>R as delay then room, R>D as room then delay.
  The ordinary full-size DUCK knob has no centre stop or printed zero. It reduces the complete wet
  return before MIX. The compressor measures the resulting sum, so an output change alone cannot
  isolate duck gain. Compare dry and wet separately. Grid uses DSP for that sum and master, Press
  keeps both analog. Follow the [C28 traces](../C28/traces.md) and [transfer and test notes](../C28/engineering.md).
* Each study.json traces contributions to the outputs. Control names describe influences and block
  IDs bridge the directed C28 crossings. Parallel paths can share a contour. For example Press has a
  separate analog dry KICK path. On Press B, RET feeds the local TRIM wiper. With RET empty, SEND
  feeds it internally before output limiting. Check that normal before inserting an external return.
  Grid B uses SEND as a knob on TEXT only. Read the IDs in the version's own table.
* Compact reserves a vertical patch column except on the three-jack Ride. Play moves the plugs below
  the hands. Compact's narrower pinch can fail for larger fingers. For example the 14.9 mm DUCK to
  MIX pitch leaves 0.4 mm with 9 and 5.5 mm radii. A 6 mm moving fingertip would overlap by 0.1 mm.
  A real cable boot can also lean into this space. Reject on contact even if the computed gap passes.

## Profiles and assumptions

Both drawings use exactly one [C28 population](../C28/README.md) per key. A and B each start from Core.
The comparisons link all fitted instances, including internal parts that have no panel position.
All 192 front IDs retain their original labels. No supplemental or substitute parts. The proposed
profiles come from the [adapter](../panel-tools/adapter.py) and [project dimensions](../../doc/src/content/docs/architecture/dimensions.mdx).
The [inventory](../../.claude/skills/component-spec-audit/references/inventory.json) records no installed
placements for these entries. The master part and assembly holds remain in force.

| Function | Manufacturer, complete proposed MPN and order code | Owner evidence and open points |
| --- | --- | --- |
| Illuminated track | Bourns PTL30-10R0-103B2 · C17590043 · 30 mm THT, 10 mm lever | [PTL REV. 10/19](../../.claude/skills/component-bourns-ptl30-10r0-103b2/facts.json). Upright with four terminals down, 3 high, 1 ground, 2 wiper, B anode, E cathode, L open. Red follows travel. Brightness untested. |
| Continuous dial | Bourns PTV09A-4025F-B104 · C5830005 · 9 mm rear mount, 25 mm flat shaft THT | [PTV09 REV.70 01/25](../../.claude/skills/component-bourns-ptv09a-pots/facts.json). Clockwise increase, no detent. Ø12 knob with 9 mm pinch radius. |
| Two-state lever | Dailywell 2MS1T1B1M2QES-5 · C908280 · SPDT ON-ON, 10-48 THT | [2M owner record](../../.claude/skills/component-dailywell-2ms-toggles/facts.json). Primary contact drawing unresolved. Assume POS.1 up, POS.3 down. Check continuity, ±3.2 mm throw and 1.4 mm spacer. |
| Mono jack | HOAUC HYCW-PJ301CM-146B · C56407603 · switched 3.5 mm threaded THT | [HYC-2610161150](../../.claude/skills/component-hoauc-hycw-pj301cm-146b/facts.json). Mirror, revision unstated. Confirm shoulder, thread, Ø9 washer and TN operation. |

Use the [master style](../../doc/src/content/docs/architecture/panels.mdx) on grounded 1.5 mm black
anodised aluminium with other nets isolated. White Jost Bold names normally use 2.4 mm, smaller master
switch text and 0.6 mm edge clearance. The feature margin is the certified 0.15 mm threshold.
The study assumes 109.8 mm support at 10 mm setback, inset 0.1 mm each side. Allow 0.05 mm registration
per body, Ø6 screw heads throughout slot travel, 1 mm opening webs with 0.8 mm at screw edges.
The [screen](../panel-tools/geometry.py) sweeps 30.5 mm travel in a rounded 3 × 38 mm slot, a 4.5 mm
toggle fingertip, Ø10 plugs and vertical Ø4 leads. Opposite stops of paired gestures must fit within
105 mm. Distances in the comparisons are residuals after radii unless the basis in records.json
specifies a pitch, support span or raw measurement. Release fingers before reading marks.

For each arrangement the body-area bound is the first width with (width − 0.2) × 109.8 mm² at least
the sum of rear rectangles. Try every whole HP up to the proposal by reducing x pitch, retaining y,
all part dimensions and all lettering. There are 80 narrower Compact and 129 narrower Play failures.
A column failure occurs when jack axes are less than 9.5 mm apart horizontally and vertical pitch
is below 13.68 mm. The search excludes only the placements tried. The 11, 13 and 15 HP Play fronts
use proposed widths of 55.48, 65.64 and 75.80 mm. Each has calculated 2.475 mm M3 strip play.
Check the proposed 5.08 × HP − 0.40 mm relief on a real strip. See [width sources](../panel-tools/widths.py).

## Reproduce

Run at the repository root with the [pinned Linux CPython 3.12 packages](../../.github/workflows/panels.yml).
Run the builder in a disposable copy and compare the entire directory byte for byte. It locks the parsed
[C28 digest map](../C28/digests.json) from [correction #290](https://github.com/Takazudo/tzdm-central/pull/290)
at `7c21841812f668668e798dbe172924a019f5de9e`, integrated at `06f58be42c902d5ee962c0eb7a29827c538b8ecf`.

The [signed-input correction](../C28/engineering.md) adds a 100 kΩ reference arm on the engine
at GP46 for P136-A and P137-A, and GP45 for P138-B and P140-A. Each gains one fitted part.
The DAC review distinguishes ±6% maximum gain error at the specified table conditions from the
±2% calibrated target. All front identities, terminal assignments, placements and drawings remain
unchanged. Calibration and physical verification remain open.

Review changed circuits and renew that lock before repeating
the render and image assessment. The shared scoped run should say PARTIAL and count 15 versions.

```sh
python3 panels/test.py
python3 panels/export.py --check
python3 prototype/panel-tools/test.py
python3 -B -m prototype.D28.build
python3 -B -m prototype.D28.test
python3 prototype/shared/check.py --design D28
```

[fronts.py](fronts.py) sets the geometry, [playing.py](playing.py) the hand sequences and [build.py](build.py)
the generated comparisons. [test.py](test.py) reads back the delivered SVG rings, overlays and 50 mm
references. Site integration and built-page review belong to the later join.
