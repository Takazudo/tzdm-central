# Comparing proposed 3U fronts

Use this tool to test a gesture before accepting a width. The inputs are a checked [circuit and design](../README.md) and a small JSON study file. The drawings are review material. Physical work remains on hold. All motion, clearance and cable results are calculations. No hardware, paper measurement or hand trial has been performed.

## First run

From the repository root, use the [panel workflow](../../.github/workflows/panels.yml) versions. The shared contract can run alone. Rendering also needs NumPy 2.5.3, ContourPy 1.4.0, Shapely 2.2.0 and fontTools 4.69.1. The master's test uses trimesh 5.2.6. The example hashes use CPython 3.12 on Linux x86-64. Check those versions before investigating drift.

```sh
python3 panels/test.py
python3 panels/export.py --check
python3 prototype/panel-tools/test.py
```

## Designing a pair

Start with the stable IDs and actual printed legends from the matching circuit. Add supplemental controls. Write the actions in the design record for this version, including what the musician watches, grabs together, sets once and keeps clear when patched. Repeat for both changes to Core. Reviewing a proposal requires its matching circuit group. The synthetic examples only exercise the interface.

Use the root on Python's import path. This example works in a fresh Python process from that directory.

```python
from importlib import import_module
tools = "prototype.panel-tools."
adapter = import_module(tools + "adapter")
widths = import_module(tools + "widths")
renderer = import_module(tools + "render")
evidence = import_module(tools + "evidence")
example = import_module(tools + "examples").example

circuit, design, hp, points, intent = example("P061-Core")
report = adapter.diagnose(circuit, hp, points, intent)
print(report.warnings)               # opaque cable coverage of legend ink
print(report.failures())             # inexpensive screen before contour drawing
margins, files = renderer.render(circuit, hp, points, intent)
print(renderer.hashes(files))
compact = design["layouts"][0]
compact.update(hp=hp, width_mm=widths.WIDTHS[hp], width_source=widths.source(hp),
               parts=points, margins=margins)
lower, rejected = evidence.ladder(circuit, compact, intent)
print(lower, rejected[-1])
```

For real records, replace the example with the accepted circuit, a layout's whole HP and its list of [placements](../shared/schema.py). Use mm from the upper left and positive y down. Set the group on each placement. Use 0° except for inverted PTL30s at 180°. Keep timing and reset controls identifiable outside the primary sweep. A rotary selector is specifically the six-position octave scale. Use a separate reviewed profile for any other selector or unfamiliar part. An unresolved MPN uses the role's trial envelope and leaves identity open. Check manufacturer, suffix, package and order code independently in the circuit record.

Create the JSON file named by `design["width_history"]`. Its top-level fields are `Compact`, `Play`, `lower_hp` and `trials`. Each of the first two is an intent object, defined by [Study](adapter.py). For example, this is the complete intent for one synthetic arrangement.

```json
{
  "signal": [["sPLAY","oPOS"],["sPLAY","kSENSE","oUP"],["sDECAY","oDOWN"]],
  "pairs": [["sPLAY","kSENSE"]],
  "offsets": [],
  "faders": [
    {"control":"sPLAY","high":3,"low":1,"positive":"B","negative":"E","dummy":"L"},
    {"control":"sDECAY","high":1,"low":3,"positive":"B","negative":"E","dummy":"L"}
  ]
}
```

* Trace the actual functional paths in signal order. End each path at a control. An input may only start the path and an output may only finish it. Split branches into separate paths. Insert circuit block IDs at intermediate transitions where no physical control exists. Each step must stay in one block or follow a directed edge. Only controls become contour points. Inspect the path against the signal names and block behavior, especially when many controls share one block. The checker cannot infer those semantics.
* Give both layouts the same paths and simultaneous finger pairs. Use an empty pair list for a single-hand task with no simultaneous targets. Every moving pair is still tested for clearance. Name the paired task or reason for a single target in the reach notes.
* Each optional offset is an object with `control`, `dx` and `dy` in mm. Only the name moves. The switch state legends stay at the two ends in up/down order. Use short distinct meanings from the circuit. Inspect both lever positions. Keep the master's Jost Bold sizes, normally 2.4 mm. The master provides smaller switch and lamp lettering. Exposed trimmers, including supplemental trims, are limited to setup or secondary priority. Never reduce text to force a pass.
* Compare `adapter.tracks(points)` in placement order against the circuit's track and lamp notes. Up means more. The four-terminal end is normally down. Turning the body reverses terminals 1 and 3. Keep 2 as wiper, B positive, E negative and L open. The witness checks this convention only. No connectivity or lamp-current test runs.
* Generate each layout with `render`. Write each returned string as UTF-8 bytes at its own group-relative path from the corresponding layout field. The four keys are `visual_evidence` (bare), `cut`, `plugged` and `print`. Copy the returned margin list in order. Require zero generator errors. Bind the design with `contract.digest(circuit)`. Write the comparison notes separately at `design["comparison"]`. Include the gesture, cable route, difference in hierarchy, limiting pairs, width tradeoff, comparison at scale, named reviewer and untried hand test. Select the smaller passing option. Explain the clearer choice in a tie.
* Run `ladder` on the selected arrangement. Store the first result in `lower_hp` and the second in `design["rejections"]`. Start with `trials: []` in the history. To test a different narrower arrangement pass the same list of overrides to `ladder` as its fourth argument. Each override contains `hp` and the complete `parts` list. A passing physical screen interrupts the rejection sequence. Investigate it before selecting a wider proposal.
* See [pair and joined](test.py) for a full disposable pair, including the real plugin loader. The shared checker calls [validate_group](validate.py) after the structural joins. It reads only the supplied group, checks measurements and compares every reviewed SVG byte. Use `python3 prototype/shared/check.py --design D01` with the appropriate group ID once its matching data and circuit validator are present.

### Zone marks for any dial or fader

A control without clicks that has zones can print them. Put the same entry in both layout intents before `diagnose`, `render` and `ladder`, and save it in the width history.

```python
intent["sectors"] = {"zones": {
    "kROOT": ["C", "", "D", "", "E", "F", "", "G", "", "A", "", "B"],
    "sSPARSE": ["12", "7", "5", "3", "2", "1"],
}, "provisional": True}
```

Labels run clockwise, or from the bottom of a fader to the top. An empty text prints a tick. Use 2 to 24 zones and labels of up to 3 characters, normally one or two. The control's `range` must say the count, for example `12 zones C…B`. Contour lines keep clear of the labels, and pieces of line shorter than 3.2 mm beside them are left out. All zones are equally wide: dials share a nominal 280° arc on a ring 2.75 mm outside the knob, and faders share the 30 mm travel. The usual checks apply to neighbouring legends, hardware, cables, screws and edges. If more than 12 zones do not fit, label some of them and print ticks for the rest. The marks show where a zone should be. Travel, pointer, calibration and hysteresis are not measured. The four sections below are older forms for single studies. New studies use this one.

### Provisional Relay B numbers

For P101-B only, put the same optional entry in both Compact and Play intents before calling `diagnose`, `render` and `ladder`. Save it in the width history along with the usual fields.

```python
intent["sectors"] = {"control": "kLIMIT", "count": 8, "provisional": True}
```

The [Relay proofs](https://github.com/Takazudo/tzdm-central/blob/0c15dcfc51e1a02bf23f651b6f09fdcb59586a2c/prototype/D21/limit.md) place 1 through 8 clockwise on an 8.75 mm radius, starting at −122.5° from the top with 35° between centres. These are proposed print positions. The continuous PTV09A-4025F-B104 has no detent. Electrical travel and pointer alignment still need verification. The plugged view omits the LIMIT pointer. Read after releasing the knob because a pinching hand can hide the numbers.

The bare, plugged and scale-print views share the numbered ink. The cut stays unchanged. Omitting the entry preserves the original drawings. [Sector checks](sectors.py) cover the individual 2.4 mm Jost Bold outlines, neighbouring legends, title, moving hardware, leads, screw heads and edges. The cleared field must preserve names and logo, with at least 0.2 mm to cuts and the usual edge and feature limits. Regenerate both sets of SVGs and margins and verify the pair before using it in the comparison.

### Provisional Needlework counts

For P117 only, use the following entry on both layouts before running the same checks and saving the width history. The REP bank and Relay LIMIT accept separate, mutually exclusive forms of `sectors`. Omit the field to retain the unmarked artwork.

```python
intent["sectors"] = {"bank": "REP", "count": 5, "lean": key == "P117-A", "provisional": True}
```

The [count proofs](https://github.com/Takazudo/tzdm-central/blob/e413bc626f46102e80b1b29da5691f2ccaf1840e/prototype/D24/scale.py) put 1 through 5 beside each of REP1 through REP5. The 2.4 mm Jost Bold numbers rise in 6 mm steps, 4.55 mm right of each track axis. On A only, a 0.7 × 1.4 mm tick above LEAN indicates even spacing. LEAN stays continuous with no detent, signed zero or polarity symbols. Read after lifting the finger. Calibration and hysteresis can shift the count boundaries.

Recompute all margins and narrower trials with the marks present. In the 12 HP Compact proof the outermost number clears the edge by 1.0132 mm. Compressing those axes to 11 HP leaves 0.4809 mm against the 0.6 mm requirement. This rejects that arrangement only.

### Provisional Bookends lengths

For P122 Core, A and B only, put this entry in both layout intents before diagnosis, rendering and the width search. Save both intents in the width history. As with the other scales, omitting the entry preserves the unmarked drawings.

```python
intent["sectors"] = {"control": "kSPAN", "count": 3, "provisional": True}
```

The [Bookends proof](https://github.com/Takazudo/tzdm-central/blob/b6a03af062cf6d399850d3752dca95e48348c69e/prototype/D25/span.py) labels three lengths, **3, 4 and 5**, clockwise around the continuous SPAN dial. The centres lie on an 8.3 mm radius, with 4 at the top and 3 and 5 a third of a nominal 280° arc to either side. These positions assume equal bands. Verify the pointer, calibration and hysteresis. With HEAD, TAIL, GO and MEET patched, shorten the phrase from five to four while switching HIT3. Check that RATE stays fixed and the hand leaves the centre switch visible.

### Provisional Remainder divisors

For P129 Core, A and B only, add this entry to both layout intents before diagnosis, rendering and the width search. Save the intents in the width history. Omit the entry to preserve the original drawings.

```python
intent["sectors"] = {"bank": "STEP", "count": 5, "provisional": True}
```

Each of kSTEP1 through kSTEP5 is a continuous PTV09A-4025F-B104 with no detent. The [numbered proofs](https://github.com/Takazudo/tzdm-central/blob/56cafae2167d77f136ea14f4eba7c9e607b6d15e/prototype/D26/scale.py) place 1 through 5 clockwise on an 8.75 mm radius at −120°, −60°, 0°, 60° and 120° from the top. The angles are proposed print positions. Verify calibration, hysteresis and pointer alignment separately.

The staggered 13 HP proof leaves 0.9922 mm between the numbers and the closest legend. Clear contours around each numeral, round the clipped ends and restore the original names. The bare, plugged and scale-print views must reproduce the proof and keep every cut unchanged. With V3 raised, change STEP3 by one sector, release the dial and check STEP2 and STEP4. A geometric pass leaves this hand test open.

## Width and motion assumptions

[Project dimensions](../../doc/src/content/docs/architecture/dimensions.mdx) and the [panel guide](../../doc/src/content/docs/architecture/panels.mdx) take precedence. Use 128.5 mm high, grounded black anodised aluminium, 1.5 mm thick, with single white print. Keep all other nets isolated. Control support is assumed 10 mm back, 109.8 mm high and inset 0.1 mm at each side. At least two jack shoulders spanning 12 mm support this trial. The 1.4 mm toggle spacer, support stiffness, ground contact and jack thread engagement need physical review.

[Width lookup](widths.py) covers every whole HP from 2 to 32. Use the project table through 14 wherever listed, including project 3 and 5 HP. [Doepfer Table 1](https://doepfer.de/a100_man/a100m_e.htm) gives actual widths for 16, 18, 20, 21, 22 and 28 HP of 80.9, 91.3, 101.3, 106.3, 111.4 and 141.9 mm. Other sizes, including odd widths such as 9 HP at 45.32 mm, use a **proposed** 5.08 mm pitch less 0.40 mm total. Verify these on a strip before relying on them. The short-slot reference tests preserve the master's −0.066 mm allowance. A proposal requires nonnegative play with a full M3. This can exclude short slots. No alternate fixing or moved screw is silently accepted.

The optimistic bound packs only the body rectangles into that support area, without gaps. Below it even that area is insufficient. Try each integer from the bound to one below the choice, including a concrete narrower trial even at the bound. By default the trial reduces x pitch with unchanged y, envelopes, openings, text and hand sizes. A rejection rules out that trial only. Try a different grouping and widths below the first sketch. Record failed and successful alternatives in the comparison. No minimum over all possible designs follows. The two final layouts must change a relative spacing by at least 4 mm after axis normalization. Independent review must still judge the musical difference.

| Check | What the numbers mean |
| --- | --- |
| Rear body | Half-width, above and below in [geometry.py](geometry.py) use the project reservations. Jack splits 6.30/7.38 and knob splits 5.50/7.85 are asymmetric study assumptions, terminals down. The bare secondary shaft uses 5.55/8.00. Add 0.05 mm per body for registration. Confirm orientations, tolerance stacks and support on samples. |
| Openings and print | Leave 1 mm of metal between openings and to edges, except 0.8 mm at the standard M3 slot edge. Sweep a Ø6 head through every allowed centre. Check 0.6 mm ink margin, separate label boxes by 0.05 mm and test the 0.15 mm feature threshold with the master. The feature value reports a passing threshold. For signed knobs and trims, keep all name and title masks at least 0.05 mm from the exposed centre tick. Check its ink after drawing, allowing 0.001 mm for polygon rounding. |
| Movement | Model Ø12 knob rotation with a 9 mm pinch radius, bare shaft grip radius 6 mm and the lever tip at ±3.2 mm with radius 1.4 mm and 4.5 mm finger radius. Throw is a proposal based on the viewer. The 2MS drawing gives no angle. Check both positions and washers on a sample. Indicator reserve is Ø5 behind a Ø3.4 light-pipe opening. |
| Faders | Use the [PTL30 record](../../.claude/skills/component-bourns-ptl30-10r0-103b2/facts.json), 9.5 × 45.5 mm maximum body, 30.5 mm maximum travel and 6.6 mm foot. Use a 3 × 38 mm rounded window, radius 1.5, with a default name offset of +21 mm below the midpoint, 2 mm below the slot end. Verify slot ends with the real lever. Alternate overlapping tracks below 14 mm pitch. Leave at least 28.7 mm to a small shaft below. |
| Patch and reach | Test every Ø10 plug, ≥13.68 mm jack column pitch, vertical Ø4 hanging cables, adjacent equipment flush to each edge and all active hands across travel, including 5.5 mm fader finger radius. Require 0.1 mm between paired envelopes. Named pairs have a proposed 105 mm maximum span to opposite stops. Test cable bends, plug insertion order, vision and different hands separately. |

MIX4 keeps its level bank contiguous. Its exceptional 9.6 mm pitch leaves no worst-case body clearance and limits aligned plugs to Ø9. This tool grants no such exception. SEL-V pairs each fader with its secondary shaft. AR separates opposed rise and fall. VCF aligns each depth with its CV. SH shows a narrow vertical stack. Prefer left-hand cables and right-hand controls. Bottom jacks can preserve column identity under a bank, but the upper lead may hide the lower legend. In the six-lane example trace the lower row with all twelve leads fitted before crediting the grouping. A geometric pass cannot settle that task.

### Cable visibility

The diagnostic intersects each printed legend with the union of opaque 4 mm vertical leads from the jack axes to the bottom edge. The overlay uses translucency to reveal what lies behind a cable. Read the warning above it or inspect the plugged SVG's `cable-warning` description. A partly covered label has some ink under a lead. A fully covered label has no ink outside the modelled leads. Both need review with real cables.

The synthetic examples expose UP on P061 and CV on P001 and P130 to full coverage. In P106 Compact all six G names disappear under the upper leads. Swapping jack rows in Play leaves the input names partly covered. Compare the bare view before following a channel in the plugged view. A warning does not measure readability, and an empty warning list cannot establish it.

## Local review

After the frozen pnpm install, prepare the existing documentation assets. Use a new output directory outside Git. Run the browser check from a second terminal while the loopback server is active.

```sh
node scripts/assets.mjs --prepare
pnpm --dir doc build
python3 prototype/panel-tools/review.py "$SCRATCH/fronts"
python3 prototype/panel-tools/review.py "$SCRATCH/fronts" --serve 3199
node prototype/panel-tools/browser.mjs "$SCRATCH/captures" 3199
```

Open `/compare/` on that server. The page reuses the built Graphite styles and fifteen 3U drawings. The synthetic viewer covers Core, A and B for P001, P061, P106 and P130. Select a view, scroll horizontally and compare both fronts at 4 px/mm. To inspect a validated group instead, supply `--design-dir prototype/D01` to the first Python command with another fresh output directory. The browser regression uses the synthetic set. Print each sheet at 100% with fitting disabled and check the 50 mm line with a ruler. Browser scale alone does not verify printer scale.

Render sequentially in an isolated Python process. Each layout clears the master's drawing cache and drops its temporary panel. Width screens do no contour work. Keep one group per run, at most 30 drawings with four views each. The harness writes hashes as it collects the evidence. [Paired hashes](paired.json) lock both P061-Core synthetic fronts. In Compact at 10 HP the two dial grips leave 1.0 mm. At 9 HP they overlap by 0.9489 mm, below the required 0.1 mm gap. Play at 16 HP moves the response pair beside the tracks and leaves 0.5 mm at the closest grip pair. The extra width helps the cable path but gives no guarantee of better minimum hand clearance. The remaining synthetic drawings exercise rendering and comparison only.
