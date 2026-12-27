# Choosing a tone source

[Compare the widths and grip limits](choices.md) · [Drawing review](review.md) · [Circuits and quantities](../C06/README.md)

Follow one change by ear. For two pitches trading resets, start with Alternating Sync Duet. For a separate vowel and attack, use Vowel Packets. To draw the sound itself, try Drawn Cycle. Harmonic Lock takes its reference from an incoming note. Mutual Pull Drone lets the players disturb one another.

**Physical hold.** These are proposals for comparison. P030-A fails the degraded-supply reserve calculation. Hardware, printing, listening and hand tests remain unrun. Harmonic Lock uses the same X3 switch on all three versions. The upper 2X position selects the second harmonic and the lower 3X position selects the third.

## Reading the fronts

A red nut sends a signal and a black nut takes one. The short line at noon and the two signs belong only to a true centre zero. A switch name sits above its two states. Read the upper state as open and the lower as grounded. The contours follow functional relationships. Read the linked circuit diagram for direction and branch detail. For example, the two ratio CVs add to separate commands and the two triangles meet again at PAIR. BLEND has no say in the depth of cross modulation.

Print both sheets at 100% with fitting disabled. Measure each 50 mm bar before using the sheet. Lay mock cords over the highest sockets first, then reverse the order. Sweep both controls in each named pair to opposite stops with neighbouring panels occupied. Look at the lever from standing height in both positions and photograph the pointers before and after each run. Reject any unreadable state, trapped lead, unintended pitch change or blocked cap.

## When to keep a bank intact

A continuous gesture should have a continuous row. For equal fader heights the proposed 5.5 mm finger radius, 0.1 mm pair gap and 0.05 mm seam allowance per end require 11.1 mm per lane. Six need 66.6 mm even before a knob or cable. A proposed 13 HP gives 65.64 mm. The 14 HP Drawn Cycle keeps all six heights on the same 11.76 mm pitch. Its B version fits four dials by moving alternating centres 6 mm vertically. Verify the pointing angle and fine tick with the actual knobs.

MIX4 shows the value of a single run. Its 9.6 mm pitch and Ø9 plug limit cannot justify these clearances. SEL-V pairs a lane with its secondary setting. VCF lines up depth and CV. For a long continuous stroke we instead put the patch route below the entire run or down the left like the SH stack. AR separates movements that oppose each other. Try that distinction whenever the next stroke changes what the first ones mean.

**Counterexample.** Giving PULL the same height and interval as A, B and C would imply a fourth pitch. Compact separates it by at least 15.9 mm from C and drops it 6 mm. Play drops it 16 mm. Test with the lamps dark, B moving and all four monitors occupied. If the wrong cap moves, revisit the hierarchy even if the planar check passes. The bank rule assumes coplanar upright fingers. It does not cover a bent cord, a broad thumb or a hand crossing diagonally.

## Mechanical assumptions

Use the [central sizing and clearance model](../panel-tools/README.md#width-and-motion-assumptions). A grounded black anodised 1.5 mm front is 128.5 mm tall. Jack shoulders establish a 10 mm setback with 109.8 mm assumed support height. Keep other nets isolated. White Jost Bold uses the master's 2.4 mm names, switch sizes, logo and contours. Check print to 0.6 mm and minimum features to 0.15 mm. Web, swept Ø6 fasteners, asymmetric rear reservations, lever throw, full fader travel, Ø10 plugs, Ø12 knob rotation, grip, cables and seams are separate screens. There is no exposed secondary shaft below a fader. The 28.7 mm lower trim rule therefore has no instance here.

The [front assignments](../C06/interfaces.json) give exact identities. Check Bourns PTL30-10R0-103B2 (C17590043) windows at both ends. Alternate overlapping tracks below 14 mm pitch. Up increases with terminal 3 high normally and 1 high when turned. Keep 2 as wiper, B positive, E negative and L unused. P026, P028 and P030 use 4.7 kΩ lamp returns. P027 and P029 use 2.2 kΩ. Confirm low light and command isolation before judging by eye.

Check the Jtung LS10125ZW insert on Bourns PTV09A-4025F-B104 (C5830005) and PTV09A-4225F-B103 (C5440403) where specified. Check HOAUC HYCW-PJ301CM-146B (C56407603) shoulders, washers and nut engagement. Confirm the Dailywell 2MS1T1B1M2QES-5 (C908280) throw and 1.4 mm spacer. These are proposed role matches only. See the individual parts links for quantities, unresolved fields and any other resistance values.

## Reproduce

From the repository root with the [panel dependencies](../panel-tools/README.md), use these commands.

```sh
python3 -B -m prototype.D06.build
python3 -B -m prototype.D06.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D06
```

Each study records the path witnesses, both hands, rotations and any label offsets. The comparison lists every whole width from the area bound through the last rejection. The preferred width is the smaller of the two passing arrangements. Other groupings may fit differently.
