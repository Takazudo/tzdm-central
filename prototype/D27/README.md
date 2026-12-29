# D27 · Playing the strike and what follows

**Proposal only. Physical hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.** One version uses one [C27 population](../C27/README.md) with either front. Choose A or B independently of Core. None of these combinations implies a build or purchase decision.

Try a single hand first. Mark the fixed dial, start repeated triggers, work the indicated pair over both stops and check the mark after release. Repeat with every port occupied, reversing the insertion order and trying stiff boots. Use the rejection test on each page. The first width is Compact, the second Play, both in HP.

| Voice and live pair | Core | A | B |
|---|---|---|---|
| 808 Kick Bloom · PUNCH with TAIL | [Accent and double strike · 6 / 9](P131-Core/) | [Pitch span · 6 / 10](P131-A/) | [Damping and follower · 7 / 9](P131-B/) |
| 909 Kick Drop · BEND with FALL | [Fixed landing · 6 / 10](P132-Core/) | [Driven body · 7 / 10](P132-A/) | [Pitch CV and attack tap · 7 / 10](P132-B/) |
| 808 Snare Pair · SNAP with TONE | [Shell transfer · 6 / 9](P133-Core/) | [Mode ratio and skin · 6 / 10](P133-A/) | [External noise and HP · 6 / 10](P133-B/) |
| 909 Snare Snap · TONE with SNAP | [Short and long wires · 6 / 10](P134-Core/) | [Split bands · 7 / 10](P134-A/) | [Independent accent · 7 / 10](P134-B/) |
| 808 Cowbell · EDGE with RATIO | [Hold the lower pitch · 6 / 9](P135-Core/) | [CV and free pair · 7 / 10](P135-A/) | [First drop and choke · 6 / 10](P135-B/) |

## What the two widths buy

Compact keeps the cables under the hand. Turn the live dial beside the lit stroke, then return up or down the row for the next change. Play reserves the left edge for plugs and splits the setup controls from the performance pair. Read the right-shifted legends before gripping a dial. The three red positions show the same lever over time. The cyan outlines reserve rear bodies. The gold sweeps show the space allowed for fingers.

Select Compact on all fifteen geometric comparisons. Its smallest grip gap is 0.30 mm on P132-Core and P133-Core, against 0.10 mm required. On P132-Core, the BEND and FALL axes are 14.8 mm apart horizontally. The dial lies within the vertical stroke, so the gap is 14.8 − 9 − 5.5 mm. Widening does not guarantee a bigger gap. P131-B Compact has 2 mm between the DAMP and ENV plugs. Play leaves only 0.5 mm between PUNCH and TAIL but frees the bottom approach.

On P131-A, P133-A, P133-B and P135-B, moving TRIG and ACC to the outer corners below the inner pair let the original 7 HP study shrink to 6 HP. The two inner jacks at 9.8 and 20.2 mm leave 0.4 mm between Ø10 plugs. The lower names shift outward 1.1 mm. This grouping fails with five ports. Centring a third bottom plug at x = 15 between 5.2 and 24.8 mm leaves only 9.8 mm pitch, 0.2 mm of overlap against a required 0.1 mm gap. The 7 HP solution gives the bottom three their own row and puts the version-specific ports above them. On the five-dial versions the separate dial above the fader also needs width. Moving its axis to 20.75 and the opposite upper dial to 9.25 with an 8 mm step gives only 14.01 mm centre distance against 18.1 mm for both grips.

[Width trials](records.json) use the [pinned adapter](../panel-tools/README.md) and [master artwork](../../panels/). Start at the first whole HP with enough support area to hold the rear rectangles without gaps. Compress x coordinates alone, checking every smaller width down to that bound for each grouping. The 47 Compact and 97 Play failures rule out those trials only. The project table gives 6 HP at 30 mm and 10 HP at 50.5 mm. The odd 7 and 9 HP proposals use 5.08 × HP − 0.40 mm, or 35.16 and 45.32 mm. Verify on a real threaded strip.

## Parts and assumptions

Each comparison maps the original ID to its instance, function, unshortened legend and both positions. Follow the linked C27 CSV for the complete fitted list and the [interface manifest](../C27/interfaces.json) for ranges and normals. No aliases, extra controls, switches, state labels, signed marks or centre detents occur. These counts span mutually exclusive instruments.

| Roles | Exact proposed identity | Assumed envelope and open check |
|---|---|---|
| 37 inputs and 21 outputs | [HOAUC HYCW-PJ301CM-146B](../../.claude/skills/component-hoauc-hycw-pj301cm-146b/facts.json) · C56407603 | Switched 3.5 mm THT jack, 9.5 × 13.68 mm reservation. Use Ø7 opening, silver 6 × 9 × 0.5 washer, black input and red output nuts. The distributor drawing names PJ-301CM. Exact suffix, thread, switch and support need samples. |
| 58 continuous dials | [Bourns PTV09A-4025F-B104](../../.claude/skills/component-bourns-ptv09a-pots/facts.json) · C5830005 | 100 kΩ rear mount, 25 mm flat shaft, 11.7 × 13.35 mm. Clockwise increases. Verify Jtung LS10125ZW insert and pointer against the Ø12 sweep. |
| 15 lit faders | [Bourns PTL30-10R0-103B2](../../.claude/skills/component-bourns-ptl30-10r0-103b2/facts.json) · C17590043 | 10 kΩ, 10 mm lever. Allow 9.5 × 45.5 mm and 30.5 mm travel inside a 3 × 38 mm round-ended opening. Four holes down, 1 low, 3 high, 2 wiper, B positive, E negative and L free. Check actual throw, lamp and polarity. |

Use the [panel guide](../../doc/src/content/docs/architecture/panels.mdx) and [dimensions](../../doc/src/content/docs/architecture/dimensions.mdx). Assume grounded 1.5 mm black anodised aluminium at 128.5 mm high, isolated from other nets. White print with 2.4 mm Jost Bold names, 0.6 mm edge and 0.15 mm feature threshold. Sweep both diagonal Ø6 screw heads. Allow 1 mm metal webs with 0.8 at the standard slot edge. Support is 10 mm back, 109.8 mm high and inset 0.1 mm per side. Include 0.05 mm registration per body and at least 12 mm between supporting shoulders. Check stack stiffness, rear clearance, grounding and washer engagement separately.

## Review and reproduction

Codex D27 author review compared each suffix with both D16 and D19 references named on its page. The contact sheets used the standalone SVGs at 4 px/mm, 514 px per front and 600 px per print sheet. The two ends of each reference bar were 200 px apart by construction. Inspect the physical 50 mm bar at 100% with scaling off before using a sheet. The matched images and [individual observations](review.py) are separate from independent RD27 and the later site review.

All control ink clears the straight Ø4 leads. Every Compact title has some coverage. The Play titles stay clear. A hand can hide its own legend and, in some cases, a nearby name. Each comparison lists those intersections for the full 5.5 mm radius fader sweep and 9 mm dial pinch. Release before reading. The 105 mm paired span is a proposal. No calculation tests bent cables, insertion force, visibility from an angle or a particular hand.

The first BENDCV placement in P132-B Play left only 0.02 mm to the FALL opening. Moving the track from x = 21 to 23.5 mm cleared the master. CHOKE needed 7 mm rightward shift on P135-B Play. Moving ACC2 to y = 85 separated its name from TONE. On P135-A Play, RATIOCV at y = 78 leaves the manual interval stroke above its label.

Use the Linux CPython 3.12 pins in [panels.yml](../../.github/workflows/panels.yml). From the repository root, run the builder in a disposable copy and compare the whole D27 folder. The [builder](build.py) locks the reviewed digest set from C27 at `eae23cab12b6b5a4235a477217ce490b76f25e50` merged by #273 at `07df2d7733c2fe2e9e474c7ea7e00c2ec7ee5897`. Review any changed circuit before renewing the lock, rebuilding and repeating every image and hand assessment. The shared check performs a full byte comparison with regenerated artwork.

```sh
python3 -B -m prototype.D27.build
python3 -B -m prototype.D27.test
python3 prototype/shared/check.py --design D27
```
