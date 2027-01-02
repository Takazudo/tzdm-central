# Passive contacts and four scopes

M0 [#343](https://github.com/Takazudo/tzdm-central/issues/343) records the nominal
targets for M5 [#348](https://github.com/Takazudo/tzdm-central/issues/348).
Run `node --test software/model-audit/contacts.test.mjs` from Central.
These cases compute independent reference values. Production playback, live
editing, capture timing and UI evidence remain open for M5. Physical work stays on hold.

## Checked design inputs

At Central `51d7ce6d8680b9eeb8c5cc3c01cd2a544650478d`, the hub pins
P-MULT at `f05713334a127d8bd55acc58e0fe1339948aab82` and SCOPES at
`304419a3587ee3b50678c59cdf14b3cecc79dafb`. Both newer design pins below
have byte-identical `circuit/jacks.json` and `hardware/<face>/cad/drawings/panel-front.svg`
to Central's [jack records](../../signals/jacks/) and [panel assets](../../doc/public/panels/).
Check geometry against each pin's `cad/panel.py` and `cad/layout.py`.
Coordinates below are front-view mm from the top left, x right and y down.

| M5 face and CAD | Size and centres | Panel SVG SHA-256 |
| --- | --- | --- |
| [tzdm-p-mult-3u](https://github.com/Takazudo/tzdm-p-mult/tree/ac903df3a12f8fbd6e91880701ff217457644036/hardware/tzdm-p-mult-3u/cad) | 3U 2HP, 9.80 × 128.50. J1–J8 at x 4.9, first y 17.07, step 13.68 | `a19427003a935bd726d9293a397b6df592f4e5bfe50b615b35d0256fe2d34f0a` |
| [tzdm-p-mult-1u](https://github.com/Takazudo/tzdm-p-mult/tree/ac903df3a12f8fbd6e91880701ff217457644036/hardware/tzdm-p-mult-1u/cad) | 1U 5HP, 25 × 39.65. J1–J4 in order (6.4, 13.775), (18.6, 15.875), (6.4, 23.775), (18.6, 25.875) | `65405444b65288a3b20a78bd1fadb364435a0d8b2d1ed234c057ffaad18b4f50` |
| [tzdm-scopes-3u](https://github.com/Takazudo/tzdm-scopes/tree/2e8b8cfa32c2886eed3df3ef7c431a879d060d21/hardware/tzdm-scopes-3u/cad) | 3U 12HP, 60.60 × 128.50. J1–J8 at x 5, first y 17.07, step 13.68. RV1–RV8 at x 53.4, first y 15.64, step 13.62. W1–W4 at x 27.365, first y 23.91, step 27.36. Windows 33.4 × 18.2 | `a7b1b559315078c121a5f6a2497b6e45707bbb526ff56127870833e2bc0e1f95` |

At this baseline all three faces have **zero playable tuples**. The
[manifest](../panels/manifest.mjs) marks all contacts passive and disabled,
all eight trimmers unsupported and four screens without a signal. Neither
family has fixed settings, front buttons, lamps or a processor binding.
[Explanatory data](../../apps/playground/src/models.mjs) presents directed
jacks and only J1–J4 as points on each 3U face. Its first-jack rule and
claim of working thrus conflict with the designs and the
[build selection](../../apps/playground/build.mjs). Neither family enters
the six-face runtime. Keep the physical labels when correcting the routing.

## P-MULT and SCOPES conductors

[P-MULT patching](https://github.com/Takazudo/tzdm-p-mult/blob/ac903df3a12f8fbd6e91880701ff217457644036/doc/src/content/docs/project/how-to-use.mdx)
and [net table](https://github.com/Takazudo/tzdm-p-mult/blob/ac903df3a12f8fbd6e91880701ff217457644036/doc/src/content/docs/architecture/index.mdx)
put J1–J4 on A and, on 3U only, J5–J8 on B. Every contact accepts a
source. Any other three can feed separate loads. TN is open and B has
no normal to A. Refuse a change to 1U that would drop a B connection.

[SCOPES board nets](https://github.com/Takazudo/tzdm-scopes/blob/2e8b8cfa32c2886eed3df3ef7c431a879d060d21/doc/src/content/docs/project/tzdm-scopes-3u/index.mdx)
pair IN/OUT J1/J2, J3/J4, J5/J6 and J7/J8. Each pair carries the same
voltage in either direction. Each screen observes its own pair. Audio,
CV, pitch and gates all use the same unity transfer. Preserve signed
volts including DC. The model omits source loading and cable losses.
P-MULT specifies no clamp. The SCOPES ±12 V observation range applies
to measurement only. A display warning must leave the thru untouched.

Use the [wide solver's](../engine/wide.md) existing digital rules. One
plug per jack, one driver per joined tree, one sample per cable and no
internal delay. Reject a conductor cycle or second source even if silent,
without changing the active patch. A floating bank reads 0 V. Connected
and floating are independent flags. A cable to a floating contact still
breaks B-MULT B's normal. Unplugging a driver clears old passive history.
The test computes paths on the entire candidate by distance from each
observation. Example `audio → P-MULT 3U → SCOPES row 1 → P-MULT 1U → load`
delivers frame zero at frame four. Chaining all four scope rows takes five
cables to the load. M5 must also prove these transitions on a running graph.

The [current wide shapes](../engine/wide-plan.hpp) for these conductors
exist only in conformance builds. The [receiver compiler](../engine/compile-receivers.mjs)
addresses active inputs and outputs only. Keep fixture codes private.

## SCOPES displays

Follow [use](https://github.com/Takazudo/tzdm-scopes/blob/2e8b8cfa32c2886eed3df3ef7c431a879d060d21/doc/src/content/docs/project/use.mdx),
[acquisition](https://github.com/Takazudo/tzdm-scopes/blob/2e8b8cfa32c2886eed3df3ef7c431a879d060d21/doc/src/content/docs/architecture/index.mdx)
and the [firmware](https://github.com/Takazudo/tzdm-scopes/tree/2e8b8cfa32c2886eed3df3ef7c431a879d060d21/firmware)
at the design pin. Each row in order uses one VOLTS/TIME pair
(RV1/RV2 through RV7/RV8) and one independent display (W1 through W4).

- `core/scope_scale.c` and `core/scope_engine.c` give clockwise increasing
  steps. VOLTS selects ±1, ±2, ±5 or ±10 V. TIME selects the **whole width**
  in ms from 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000 and
  10000. Firmware starts at ±5 V and 20 ms before knob readings arrive.
- `core/scope_draw.h` and `scope_mark_for` in `core/scope_draw.c` place
  zero at dot 86 of a 320 × 172 picture and nominal full scale 80 dots
  away. CLIP begins beyond 86/80 of the selected span. OVER 12 V takes
  priority beyond ±12 V. Test the latter with synthetic observation data
  even if a bounded source never exceeds 12 V.
- Up to 500 ms, look for a rising crossing of the midpoint of the recent
  range over roughly the longer of 0.5 s and four widths. Put the edge at
  column 32. Rearm below midpoint by at least the larger of one eighth of
  the range and six nominal ADC codes. Free-run below about 0.1 V peak to
  peak or after more than 600 ms plus one width without an edge. From 1 s,
  roll and preserve per-column minima and maxima. Changing TIME should
  expose retained history. The fixture uses known extrema and ideal volts,
  omitting converter rounding, interpolation and knob hysteresis.
- Simulated hardware normally samples at 125 kHz per row. The 1 and 2 ms
  settings can use 2.8 ms bursts at 500 kHz unless a standing row needs
  at least 100 ms. The design estimates 42.6 pictures/s and around 13–28
  updates/s on fast rows alongside others. Short pulses can be missed
  during gaps. Use the Web engine's actual rate for the software oracle
  (8, 24, 36, 44.1, 48, 96 and 384 kHz in the tests). No emulation of
  converter scheduling, calibration, noise, alias response or analog accuracy.

The [Web monitor](../web/README.md) shows the rack mix after protection.
It cannot supply four independent voltage traces. The existing eight
probe summaries also lose sample order. The synthetic budget example uses
one outstanding packet with 320 min/max float32 pairs per row at up to
24 Hz. That gives 10,240 bytes per four-row payload and 245,760 bytes/s
per face before headers. Holding the first credit for 500 ms must leave
the signal path live. The design has no freeze button. Stalling the
display consumer simulates a frozen picture.

M1 and M5 still need to bound **aggregate** capture, history, queue and
processing costs across the rack. Measure real delivery rates, drop and
stale-generation handling, pulse visibility and simultaneous mixed
settings. Compare through voltages with and without observation, including
while credit is withheld. The one-face arithmetic and synthetic packets
here provide reference values only.
