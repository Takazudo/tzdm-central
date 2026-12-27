# Playing with four memories and a grid

**Physical hold.** These are proposed ways to play, with calculated clearances. Hand, cable, electrical, assembly and paper tests remain open. No purchasing or production decision follows from this comparison.

Choose **Sorted Arpeggio** to rewrite a chord while the previous one finishes. **Peak Loop** stores dynamics so you can cut just the last beat. **Fork Map** makes the current note a choice about where to go next. **Gate Fingerprint** listens for a rhythm in the four newest samples. **Grid Intervals** changes the transposition and melody at different rates.

## Compare the fronts

Open a version to compare pitch, timing, hand sequence, cable routes, fallback width and every failed narrower trial. Bold HP marks the provisional choice. Each grip entry names the closest pair over its full travel and shows actual / required clearance in mm. The front count applies to either arrangement separately. [Circuit descriptions and populations](../C02/README.md) cover one instrument at a time.

| Instrument | Version | Front parts | Compact HP | Play HP | Compact grip | Play grip |
| --- | --- | --- | --- | --- | --- | --- |
| Sorted Arpeggio | [P006-Core](P006-Core/README.md) | 11 | **9** | 14 | sNOTE1 / sNOTE2 · 0.2 / 0.1 | sNOTE1 / sNOTE2 · 3.6 / 0.1 |
| Sorted Arpeggio | [P006-A](P006-A/README.md) | 12 | **9** | 14 | sNOTE1 / sNOTE2 · 0.2 / 0.1 | sNOTE1 / sNOTE2 · 3.6 / 0.1 |
| Sorted Arpeggio | [P006-B](P006-B/README.md) | 16 | **10** | 15 | iCLK / iCV1 · 0.1 / 0.1 | kSPAN / tSOURCE · 1.5 / 0.1 |
| Peak Loop | [P007-Core](P007-Core/README.md) | 11 | **9** | 14 | sGAIN1 / sGAIN2 · 0.3 / 0.1 | sGAIN1 / sGAIN2 · 1.2 / 0.1 |
| Peak Loop | [P007-A](P007-A/README.md) | 13 | **9** | 14 | sGAIN1 / sGAIN2 · 0.3 / 0.1 | sGAIN1 / sGAIN2 · 1.2 / 0.1 |
| Peak Loop | [P007-B](P007-B/README.md) | 13 | **12** | 15 | sGAIN1 / sGAIN2 · 0.3 / 0.1 | sGAIN1 / sGAIN2 · 1.2 / 0.1 |
| Fork Map | [P008-Core](P008-Core/README.md) | 14 | **11** | 18 | kCUT1 / kCUT2 · 0.715138 / 0.1 | kCUT1 / kCUT2 · 1.0 / 0.1 |
| Fork Map | [P008-A](P008-A/README.md) | 16 | **14** | 21 | kCUT1 / kCUT2 · 0.715138 / 0.1 | kCUT1 / kCUT2 · 1.0 / 0.1 |
| Fork Map | [P008-B](P008-B/README.md) | 16 | **11** | 18 | kCUT1 / kCUT2 · 0.715138 / 0.1 | kCUT1 / kCUT2 · 1.0 / 0.1 |
| Gate Fingerprint | [P009-Core](P009-Core/README.md) | 13 | **9** | 14 | iCLEAR / iCLK · 0.2 / 0.1 | sAGE1 / sAGE2 · 1.8 / 0.1 |
| Gate Fingerprint | [P009-A](P009-A/README.md) | 14 | **9** | 14 | iCLEAR / iCLK · 0.2 / 0.1 | sAGE1 / sAGE2 · 1.8 / 0.1 |
| Gate Fingerprint | [P009-B](P009-B/README.md) | 16 | **10** | 15 | iCLK / iDATA · 0.15 / 0.1 | kMIN / tBIT3 · 1.797059 / 0.1 |
| Grid Intervals | [P010-Core](P010-Core/README.md) | 14 | **14** | 18 | sCOL1 / sCOL2 · 0.2 / 0.1 | kRANGE / sCOL1 · 0.7 / 0.1 |
| Grid Intervals | [P010-A](P010-A/README.md) | 16 | **14** | 18 | sCOL1 / sCOL2 · 0.2 / 0.1 | kRANGE / sCOL1 · 0.7 / 0.1 |
| Grid Intervals | [P010-B](P010-B/README.md) | 16 | **14** | 18 | sCOL1 / sCOL2 · 0.2 / 0.1 | kRANGE / sCOL1 · 0.7 / 0.1 |

All 15 versions supply two fitted proposals with four views each. Gate Fingerprint reads newest first. LO means an absent gate and HI a present gate. Read the weight directly in the same column, above the switch in Play and below it in Compact. Sorted Arpeggio B has exactly the required 0.1 mm plug gap. Start any future mock-up with that row fully occupied.

## Method

Compare both silhouettes in the [shared review harness](../panel-tools/README.md#local-review) with the design directory set to `prototype/D02`. Use 4 px/mm on screen. On a future 100% paper print with fitting off, measure the 50 mm line before judging reach. A valid browser size alone cannot establish paper scale.

The [master artist](../../panels/panel_art.py) draws its contours from the directed paths in [fronts.py](fronts.py). Use a grounded 1.5 mm black anodised aluminium panel, 128.5 mm high, with one white print. Each bare view includes the logo and Jost Bold legends, usually 2.4 mm. The shared toggle style uses a 2 mm name and 1.65 mm two- or three-letter states. Open is above, grounded below. The only signed centre click belongs to BIAS. Verify its zero and both switch positions on samples.

In the plugged view, red nuts send signals and black nuts receive them. Amber represents fingers, cyan outlines rear bodies and grey shows a straight Ø4 mm lead. The three marks per slot represent one red lamp at the two travel limits and midpoint. The lamp follows the local wiper and can go dark near zero. It cannot tell you which step is playing. Alternate PTL30 tracks reverse terminals 1 and 3 to keep up positive. Retain B positive, E negative and dummy L open on every orientation.

Use the [screen profiles](../panel-tools/geometry.py) with 10 mm setback, 109.8 mm support height, 0.05 mm allowance per body, 1 mm opening webs and 0.8 mm at fixing edges. Check Ø6 screw heads over both full slots and a flush neighbour on either side. Try Ø10 plugs, 13.68 mm jack columns, Ø12 rotating knobs with 9 mm pinch radius, 5.5 mm fader fingers through 30.5 mm of travel and 4.5 mm fingers on a proposed ±3.2 mm lever swing. No bare trim shafts are used. Each named pair has a 105 mm opposite-stop span limit. Check curved leads, thick strain reliefs, lever angles and different hand sizes separately. Straight leads can still cover the lower panel title.

Keep plug spacing separate from cable clearance. Subtract 10 mm from the pitch of adjacent Ø10 plugs before comparing that opening with a Ø4 cord. On Sorted Arpeggio B the 10.1 mm pitch passes the plug check but leaves an opening 3.9 mm too narrow for a cord. Try carrying the upper cords forward of the lower plugs instead. The drawing checks opaque leads against labels and moving hands. It skips cable contact with jack bodies. Test bend radius, strain relief, visibility and access to insert and remove each plug under a full patch.

Each proposed width passes the generator with 0.6 mm print inset and a 0.15 mm feature threshold. See the [width sources](../panel-tools/widths.py). Odd widths without a recorded dimension use 5.08 × HP less 0.4 mm, pending strip checks. The width tables start at the first width where all rear rectangles could fit within the support by area. They retain vertical coordinates, moving horizontal centres by the ratio of trial width to candidate width. Bodies, labels and grip envelopes retain their size. A failure applies only to that arrangement. None establishes a global minimum.

The Sorted Arpeggio and Peak Loop guides also test a stationary timing column. Sorted Arpeggio fits one HP narrower in Play with that column fixed. The illustrated Play fronts retain the extra HP for a wider two-finger comparison. Peak Loop loses RESET print clearance next to GAIN1 under the same reduction.

## A rule for the next bank

Keep a straight line between two controls that edit the same event. Stagger neighbouring pairs along that line to make room for fingers. Fork Map keeps the SEL-V pairing with a 14 mm dial stagger. The straight alternative tests whether the eye can track four thresholds faster. A bottom jack can extend the line as in the VCF depth and CV pair. Test the next label down with an opaque lead before trusting it. An earlier Sorted Arpeggio B trial put CV1–4 above the clock row and a cord crossed RESET. Swapping the socket tiers kept the chord together and uncovered the legend.

MIX4 provides a contiguous hand path, but its exceptional 9.6 mm pitch leaves no worst-case clearance and limits aligned plugs to Ø9 mm. The closest four-pitch row here uses 11.2 mm. A continuous row can also hide a change of function. Grid Intervals steps down 11 mm between banks, or separates them with the shared dial in Play. AR’s opposed movements inform the two-hand gain and blend test. SH’s narrow stack works for incoming leads in Play when the lower names move clear of the hanging cords.

## Reproduce

Use the [pinned tools](../panel-tools/README.md#first-run). The drawing source checks control roles, exact instances, finishing quantities, circuit paths, switch states, full grip travel and opaque cables. The builder compares the diagrams, width histories, all four SVGs per arrangement and playing guides against the source notes.

```sh
python3 -B -m prototype.D02.build --check
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D02
```

The builder checks all 15 pairs. Omit `--check` to rebuild from the playing notes and panel coordinates. [Drawing review](review.md) · [Playing notes](playing.py) · [Records](records.json)
