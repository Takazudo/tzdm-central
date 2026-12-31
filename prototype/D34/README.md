# Fronts for the level and filter quantizers

Two fronts for each of the fifteen versions in [C34](../C34/README.md). **Physical work is on hold. Paper, hand and hardware tests are NOT RUN.**

| Study | On the narrow front | On the wide front |
| --- | --- | --- |
| P166 Rounded Stairs, 6 and 11 HP | One hand holds height and bend of a stair | One lever for each hand, the knob between them |
| P167 Fuzzy Borders, 6 and 11 or 13 HP | A column of questions and answers | The three outputs stand under FUZZ like a scale |
| P168 Rung Gates, 7 and 12 HP | The ladder stands in one column | The gates climb like stairs, no lead hides another |
| P169 Decibel Steps, 6 and 11 HP | A strip in the order of use | A free lever for wide throws |
| P170 Scale Sweep, 7 and 12 HP | Two fingers side by side | One hand per lever, the key in the middle |

[Widths and grips](choices.md) · [What the images show](review.md)

The narrow front is the choice in every version. The wide one is the better instrument for P168, if gates are repatched while playing.

## What to trust

* The [shared tool](../panel-tools/README.md) checks bodies, strokes, plugs, grips, leads that hang straight down, screws and print. It knows no real hand, and no lead that leans.
* STEPS, ROOT and STEP carry marks in the middle of each zone. The boundaries lie between them. The real travel of pointer and lever is not measured.
* MINOR stands on top at its switch. Up is always more on a fader, also on the turned ones.

## Rebuild

```sh
python3 -B -m prototype.D34.build
python3 -B -m prototype.D34.build --check
python3 -B -m prototype.D34.test
```

`fronts.py` holds the placement by hand, `playing.py` the words. Everything in the folders of the versions is generated.
