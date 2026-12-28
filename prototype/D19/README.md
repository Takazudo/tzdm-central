# Five ways to interrupt a tail

Choose by what must survive the interruption. [The comparison ledger](choices.md) links all fifteen proposals, both fronts, the competing widths and the hand tests. [Drawing review](review.md) records what the screens showed. Keep every option on physical hold.

| Keep this sound | Start here | Try this change |
| --- | --- | --- |
| Echoes already in flight | [Echo Relay](P091-Core/README.md) breaks the loop at KILL | [Pause the input](P091-A/README.md) or [change the cross polarity](P091-B/README.md) |
| The spring after closing the return | [Spring Brake](P092-Core/README.md) lets the tank keep ringing | [Strike from silence](P092-A/README.md) or [keep a second bus open](P092-B/README.md) |
| A chord behind fresh notes | [Hiss Freeze](P093-Core/README.md) scrubs a held window | [Reverse the read](P093-A/README.md) or [clock another voice](P093-B/README.md) |
| The moving tap while the sum cancels | [Moving Null](P094-Core/README.md) exposes SHIFT | [Feed back the tap](P094-A/README.md) or [move the reference](P094-B/README.md) |
| A late room behind a new attack | [Afterimage Reverb](P095-Core/README.md) ducks the early field | [Hold late energy](P095-A/README.md) or [take the taps separately](P095-B/README.md) |

## Protect the last move

Reserve the line from the end of the live stroke to the stop control before packing the setup knobs. Test the return trip with all plugs present. Echo Relay puts KILL 15.85 mm to the right of RETURN and 9 mm below its midpoint. Even from the upper travel limit to the lower lever limit the centre distance stays under 32 mm. A side exit lets the wrist avoid the time pair. On B, aim for the lower lever by touch and reject the layout if the hand catches FLIP first.

The rule only helps if a second action is wanted. Hiss Freeze is a counterexample. An uninterrupted follow-through into HOLD could release the recording lock. Leave a gap below HEAD or move HOLD to the other hand. Spring Brake needs the whole downward stroke itself, so both tank leads leave on the far side. Never use distance alone to infer access past a stiff cable.

## What the comparison assumes

Use the [project dimensions](../../doc/src/content/docs/architecture/dimensions.mdx), [panel practice](../../doc/src/content/docs/architecture/panels.mdx), [motion model](../panel-tools/README.md#width-and-motion-assumptions) and [C19 signal and part records](../C19/README.md). The full population is identical between Compact and Play for one version. There are 178 front roles across mutually exclusive alternatives. The counts below are cross-checks only.

| Roles | Manufacturer and full part | Catalog code | Front assumption |
| --- | --- | --- | --- |
| 83 jacks | HOAUC HYCW-PJ301CM-146B | C56407603 | Black input and red output nuts, Ø10 plugs. Verify drawing identity, switched tip, washer and thread engagement. |
| 49 illuminated tracks | Bourns PTL30-10R0-103B2 | C17590043 | 10 kΩ linear. Leave L open, B positive, E negative. Check brightness and direction on samples. |
| 33 dials | Bourns PTV09A-4025F-B104 | C5830005 | Continuous 100 kΩ. Check insert, pointer and clockwise law. No signed centre or detent. |
| 13 levers | Dailywell 2MS1T1B1M2QES-5 | C908280 | 1.4 mm spacer assumed. Verify both legends against actual throw, contact orientation and low-current switching. |

The rear envelope is a clearance allowance only. Assume a grounded 1.5 mm black anodized 3U front, 128.5 mm high, with all other nets isolated. The model sets support 10 mm back, 109.8 mm high, inset 0.1 mm per side, with 0.05 mm registration per body. It measures the full Ø6 head sweep, moving grips, asymmetric bodies and cut webs separately from white ink. The standard logo, contour generator and Jost Bold sizes stay in use. Normal names are 2.4 mm with the master’s smaller lever lettering. Keep 0.6 mm to the edge and 0.15 mm minimum features. No small bare shafts occur here. Keep 28.7 mm below a slider midpoint if one is later introduced.

Each study file lists the high and low ends in drawing order. The four-terminal end faces down at 0°, with 3 high and 1 low. Reverse those track ends at 180° while keeping 2 as wiper and preserving lamp polarity. Alternate overlapping tracks below 14 mm pitch. Both TIME rheostats keep 1 down and 2 strapped to 3. Their 14.15 mm Compact separation lets both stay upright. Each 3 × 38 mm slot is tested over 30.5 mm travel. Lamp colour alone cannot prove the selected routing.

The strongest risk is the hand model. At an 11.4 mm lane pitch, two 5.5 mm finger radii leave 0.4 mm before registration. Two 6 mm radii overlap by 0.6 mm. A Compact edge at 39.75 mm on the proposed 45.32 mm front leaves only 0.07 mm beyond the modelled finger, or 0.02 mm after registration. Test the right stop on Spring Brake, Hiss Freeze and Afterimage Reverb against a populated neighbour. Move to Play or redesign if that grip fails. Check every extrapolated width on a strip.

## Reproduce

Run from the repository root with the [pinned panel tools](../panel-tools/README.md). The first command regenerates this group's records, local guides, ledger and four SVGs per front. The shared validator repeats the master check, renders each drawing and compares the saved bytes. For the equal-height comparison, follow [local review](../panel-tools/README.md#local-review) with `--design-dir prototype/D19`.

```sh
python3 -m prototype.D19.build
python3 -m prototype.D19.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D19
```

Use [fronts.py](fronts.py) for coordinates and contour paths, [music.py](music.py) for hand sequences and listening decisions. In the study files, block names bridge transitions without adding holes. Each path highlights a functional dependency. The linked C19 diagrams retain the split, blend and return details. In particular, the external tank bridges DRIVE to PICK and the digitized reference in Moving Null stays within the converter path. A contour does not specify wiring.
