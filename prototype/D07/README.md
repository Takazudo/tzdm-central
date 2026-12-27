# Tone sources · choose the gesture

These are proposals for one instrument at a time. Pick Core or one independent change, then compare two ways to reach exactly the same controls. **Physical hold applies throughout.** Listening and hand trials describe what to try. Hardware, print scale, assembly, current and sourcing remain unqualified.

| Start with | Core | A | B |
| --- | --- | --- | --- |
| Undertone Organ | [Build a chord under a fixed note](P031-Core/README.md) | [Restart its bass on cue](P031-A/README.md) | [Chop the two deepest voices](P031-B/README.md) |
| Rotating Sine Pair | [Sweep a quarter cycle](P032-Core/README.md) | [Flip both references](P032-A/README.md) | [Multiply by a second carrier](P032-B/README.md) |
| Crackle Field | [Space the noise bursts](P033-Core/README.md) | [Follow the peaks of a recording](P033-A/README.md) | [Split a spark into two](P033-B/README.md) |
| Difference Tone | [Find the low beat](P034-Core/README.md) | [Replace the right carrier](P034-A/README.md) | [Separate the upper whistle](P034-B/README.md) |
| Reversing FM Voice | [Listen to backward travel](P035-Core/README.md) | [Feed it back with either sign](P035-A/README.md) | [Hold a turn and change pitch](P035-B/README.md) |

Open the [width and grip ledger](choices.md) for the smallest passing arrangement of each pair. Start with the bare view, follow a finger from a lamp to its name, then fill every jack in the overlay and try to trace the same route. The [drawing notes](review.md) give observed catches and physical tests still needed. The [circuits](../C07/README.md) give the signal paths, control ranges, installed counts and open part decisions.

## What the coloured overlay means

The [standard screen](../panel-tools/README.md) draws moving hand envelopes in amber, proposed rear extents in cyan, black input and red output nuts, and grey leads. Three images of a red lever mark the ends and middle of one stroke. Each actual lamp follows its own physical slider. A plugged zero on CV, S-CV, R-CV, B-CV or I-CV breaks a local normal and halves the matching panel contribution to its average. A lamp alone cannot reveal that change.

All trials assume a grounded black anodised 1.5 mm panel, 128.5 mm tall, support set back 10 mm with 109.8 mm available height, a single white print and the central logo, contours and Jost Bold names. The 2.4 mm names retain the master's switch and sign exceptions. Keep 0.6 mm to the print edge and the 0.15 mm feature floor. Positive y runs down from the top left. The two diagonal slots and full Ø6 mm head sweeps stay fixed. Jack shoulders support the front. Verify stiffness at the opposite corner of a side stack under the farthest fader load.

The [shared dimensions](../../doc/src/content/docs/architecture/dimensions.mdx) and [study profiles](../panel-tools/geometry.py) supply the envelopes. Keep 0.05 mm per body for registration, Ø10 plugs, Ø12 knob sweeps with a 9 mm pinch radius, 5.5 mm fader fingers and full 30.5 mm travel. No bare trimmers appear here. TRIM is a full signed knob. Keep the lever's 1.4 mm spacer and check both ±3.2 mm tip positions against the real throw. The additional label check reserves a 4 mm radius over the Ø7.87 mm washer and 0.05 mm to ink. Check the actual nut corners and lever sight line under oblique light.

## One lesson for the next bank

When two hands pull adjoining bars, reserve **11.1 mm between centres** for this hand model before packing jack bodies. At 11.5 mm the DIV3 and DIV5 fingers leave 0.5 mm. Alternate the dense tracks, reversing terminals 1 and 3 on the turned body to keep up louder or further. Terminal 2 remains the wiper. Keep B positive, E negative and L open at either angle. Confirm actual pin orientation, slot travel and lamp brightness before relying on that convention.

MIX4's contiguous levels are useful, but its exceptional 9.6 mm pitch leaves zero worst-case body space and only takes Ø9 mm aligned plugs. Two 11 mm fingers there would overlap by 1.4 mm. And 11.1 mm fails for a dial beside a slider, which needs 14.6 mm at the same height. At 7 HP the reduced Difference Tone trial crowds TRIM into DRIVE even after lowering the knob. Try different heights and keep all the controls.

SEL-V pairs each channel with an adjustment. Here WIDTH keeps COLOR nearby, with their vertical order reversed in Play. AR's separated rise and fall suggest flanking the pitch correction with LEAK and DRIVE. VCF makes a depth easy to trace down to its CV. Here the compact phase bank keeps MOVE on the DEPTH side and offsets ports so leads miss the output names. SH's narrow vertical sequence works for a single task. The Play stack borrows that reading direction for sockets alone, keeping hanging leads left of the main strokes. Compact puts leads below the banks so the playing surface can span both edges.

## Reproduce

From the hub root with the [panel dependencies](../panel-tools/README.md) installed, regenerate with `python3 -m prototype.D07.build`. Check with `python3 -m prototype.D07.test`, `python3 prototype/panel-tools/test.py` and `python3 prototype/shared/check.py --design D07`. Use the [local review page](../panel-tools/README.md#local-review) with `--design-dir prototype/D07` for all four modes at equal height.
