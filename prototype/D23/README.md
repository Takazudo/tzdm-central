# Five ways to remember a voltage

[Compare every size and limiting reach](choices.md) · [Drawing review](review.md) · [Circuit and population index](../C23/README.md)

Start with the note you want to change. Each link gives a patch, a reason to choose it, a way to expose a mistake and two fronts for the same circuit. The A and B alternatives each start from Core.

| Instrument | Core | A | B |
| --- | --- | --- | --- |
| Carbon | [Hear the same address one turn ago](P111-Core/README.md) | [Protect one reply](P111-A/README.md) | [Pan by signed change](P111-B/README.md) |
| Stencil | [Write through a mask](P112-Core/README.md) | [Restore the next fader value](P112-A/README.md) | [Accent each write](P112-B/README.md) |
| Patina | [Play four fading tails](P113-Core/README.md) | [Drain all four together](P113-A/README.md) | [Ride their average](P113-B/README.md) |
| Palimpsest | [Blend toward a new phrase](P114-Core/README.md) | [Recall the previous complete row](P114-A/README.md) | [Leave room for an answering lap](P114-B/README.md) |
| Glasshouse | [Catch a ramp at four different times](P115-Core/README.md) | [Miss the attack intentionally](P115-A/README.md) | [Gate a second voice during motion](P115-B/README.md) |

**All proposals remain on physical hold.** No parts, assembly, power, thermal, mechanical or performance qualification follows from these drawings. Hand, cable, print and bench tests have not run. Start a listening comparison with Carbon Core and Palimpsest Core. Moving one fader from full to half in the first halves the next note. In the second it halves the distance still to travel. The same gesture sounds different even at a steady input.

## Common patch conditions

Use the linked version's circuit limits. Set up the clock and reset first. Begin with slow positive 0–5 V signals from a source at most 100 Ω. Specify one destination per output, at least 100 kΩ and at most 500 pF including the lead. Use an input that accepts the negative swing of DIFF and a trigger threshold low enough for WROTE. Keep 12 V gates away. These are proposed operating conditions.

Allow 250 ms on stable rails. Hold RST high at least 20 ms, release with CLK low and wait at least 10 ms before the first rising clock. Leave time for the startup checks and Stencil's complete scan. Use a period of at least 20 ms with high and low each at least 2 ms. For a hand exercise try 500 ms steps. Finish changing any lever at least 8 ms before its decision. Let sampled inputs settle through the first 0.5 ms and read processor outputs after 2 ms. Patina and Glasshouse allow 0.5–1 ms break time and need at least 2 ms of tracking for the proposed settled DC reading. Treat forced closes within 50 µs of a timing crossing as unresolved.

## How to compare

Compact keeps the leads under the strokes so an address still reads from top to bottom. Play moves the common sockets to the left and the faders to the right. Patch from the bottom up. Repeat from the top with every socket occupied, particularly when reaching for a lower jack behind a cable. Look for the lit lane at each end of travel, read both lever positions and watch a neighbour while turning a knob. Fail the narrower choice on a mistaken connection, a shadowed name, a trapped hand or a changed setting. Repeat against populated neighbours.

* MIX4 keeps the level row continuous. Here two 5.5 mm finger radii plus 0.10 mm need 11.1 mm of pitch. MIX4's exceptional 9.6 mm body pitch and Ø9 plugs would give a misleading answer.
* SEL-V keeps a setting next to its partner. In Stencil the partner is a latch. Putting it above the value in Play changes which direction the recording hand approaches from.
* AR gives opposite motions room. On Palimpsest test both directions with a third finger left on the untouched middle slider. The three adjacent pairs are checked across full travel. The simultaneous three-finger posture remains a hand test.
* VCF keeps depth and source in line. The four-lane banks preserve that order even where a tap shifts sideways by less than 1 mm for cable clearance. Check the tap number before repatching.
* SH stacks jacks economically. Play uses that idea only for shared sockets, with their legends beside the upper cords. Verify cable bends before relying on a vertical stack.

### A spacing rule for the next bank

Use the gap between two vertical leads for the name of the socket below. Project the actual lettering first. For two Ø4 mm cords at pitch *p*, a centred legend has at most *p* − 4 mm across before drift, including side bearings that contain ink. Align the lower jack with that opening. Check all higher rows too.

Patina B shows where the rule fails. An 11.273 mm pitch leaves 7.273 mm clear, less than the 7.716 mm ink width of MEAN at 2.4 mm. Moving the third and fourth tap centres to 27.85 and 40.10 mm opens 8.25 mm between the cords. The MEAN name sits 6.15 mm right of the third centre. Check the actual asymmetric outlines and the margin to both leads. Angled cords can consume that small surplus. Prefer the left stack if the reader cannot identify the red jack without lifting a cord.

## How the fit is calculated

Use the [central style](../../doc/src/content/docs/architecture/panels.mdx), [dimensions](../../doc/src/content/docs/architecture/dimensions.mdx) and [panel tool assumptions](../panel-tools/README.md). The generator draws the logo, contours from the functional paths, Jost Bold and 3U openings. Reserve grounded black anodised aluminium, 128.5 mm tall and 1.5 mm thick with a single white print. No signal conductor may touch the metal. Black nuts identify inputs and red nuts identify outputs. The overlays and cuts are comparison aids only.

| Item | Trial allowance |
| --- | --- |
| Rear support | 10 mm setback, 109.8 mm available height, 0.1 mm inset each side and 0.05 mm registration per part. Verify load and flex on real supports. |
| Opening and print | 1 mm web except 0.8 mm to the fixing edge. Sweep each Ø6 head along its slot. Use 0.6 mm print margin, 0.15 mm minimum feature and normal 2.4 mm names. |
| Patch | Ø10 plug, 13.68 mm minimum column pitch. Jack reserve extends 6.30 above and 7.38 below the axis. Test neighbours flush to each seam. |
| PTL30-10R0-103B2 | 9.5 × 45.5 body, 3 × 38 rounded slot, 30.5 travel with 6.6 foot. Alternate directions. Four-terminal end down uses 3 high and 1 low. Invert those ends when turned. Keep 2 as wiper, B positive, E negative and dummy L open. Verify red lamp orientation and visible travel on samples. |
| 2MS1T1B1M2QES-5 | Ø7.87 washer, 1.4 mm spacer proposal, Ø8 nut corners, ±3.2 mm assumed throw with 1.4 mm tip and 4.5 mm finger radii. Confirm lever contact direction and visibility at both ends. |
| PTV09A-4025F-B104 | LAG alone uses a secondary clockwise control. Allow 5.50 above and 7.85 below the axis, Ø12 rotation and 9 mm pinch radius. No centre zero or detent. No small shaft sits below a fader, so the 28.7 mm rule has no applicable pair. |

The proposed lower bound packs rear rectangles with no gaps. Each narrower whole width in the individual tables compresses only the horizontal centre coordinates. A failure excludes that trial. A second bound applies to a straight shared stroke line. Four simultaneous grip envelopes need 44.40 mm and five need 55.50 mm. The proposed 9 HP width is 45.32 mm. At 11 HP the proposed 55.48 mm misses by 0.02 mm even with optimally spaced centres. Verify odd widths on a strip. Other groupings and real hands could change the selection.

## Reproduce

From the repository root with the [pinned tools](../panel-tools/README.md), use the same build and review process as [the preceding studies](../D22/README.md). Regenerate only this directory. The interface audit checks each C23 instance, quantity, lamp, printed legend and ordered switch pair against both fronts. Each study file lists the named two-hand spans and the directed paths used for contours. The 105 mm span limit is a proposal.

```sh
python3 -m prototype.D23.build
python3 -m prototype.D23.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D23
python3 prototype/panel-tools/review.py "$SCRATCH/fronts" --design-dir prototype/D23
python3 prototype/panel-tools/review.py "$SCRATCH/fronts" --serve 3218
```

Use a fresh destination outside the checkout. Open `/compare/` and switch among the four views. At 4 px/mm all normal fronts and the fifteen references are 514 px high. Print the two sheets at 100% with fitting off and measure each 50 mm line before judging finger space.
