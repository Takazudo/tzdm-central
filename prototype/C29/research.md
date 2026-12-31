# Real quantizers and what differs here

Read on 2026-12-31. Only pages and manuals of the makers. These products are context. They are not evidence for any part, and nothing of their panels or texts is copied.

| Product | What the maker says | Source |
| --- | --- | --- |
| Doepfer A-156 | Two quantizers, 0…10 V. One can use major or minor as scale, chord or fifth, with an added sixth or seventh, set by three switches. Runs at about 500 Hz without a trigger cable, on the rising edge with one. The transpose input is rounded to semitones | [Manual, pp. 1–5 and the technical part](https://doepfer.de/a100_man/A156_man.pdf), [product page](https://doepfer.de/a156.htm) |
| Intellijel Scales | One octave of keys chooses the notes, and it can learn them. SHIFT moves an output inside the scale or changes scale or root. The trigger delay can be set. Inputs and outputs −10…+10 V, 8 HP | [Product page](https://intellijel.com/shop/eurorack/scales/) |
| ADDAC207 | Four voices, scales from buttons. Notes can be taken above, below or ignored. Reaction time can be set in a menu. More than 12 notes per octave, 10 HP | [Product page](https://www.addacsystem.com/en/products/modules/addac200-series/addac207) |
| Tubbutec µTune | Step size in volts per octave can be set, scales with up to 128 notes, equal divisions by a shortcut in the editor. Inputs use hysteresis. 16 bit DAC, about 0.15 mV, 8 HP | [Product page](https://tubbutec.de/%C2%B5tune/) |
| Instruō harmonàig | Four chord voices from one input, a large button keyboard, gate or trigger output, analog slew per output, 18 HP | [Product page](https://www.instruomodular.com/product/harmonaig/) |

## What the group takes from them

- A pulse on every change and continuous running without a clock are common ground. All five studies do both.
- The transpose input of the A-156 is rounded to semitones before it is added. P141-B does the same, for the reason given in the [notes](engineering.md#p141).
- About 0.15 mV per step is a usual resolution. Here it is 0.153 mV. The makers' pages give no total error with temperature, so there is nothing to compare with the budget here.

## What differs

| Study | Closest product | Difference |
| --- | --- | --- |
| P141 Twelve Doors | Intellijel Scales | Each note is a lever that stays where it is. The position is the state, so the hand can prepare or flip a door without a lamp, a page or a long press. HOLD freezes the note while the doors change |
| P142 Thinning Scale | Doepfer A-156 | The A-156 changes between scale, chord and fifth with a switch. Here one fader runs through six sets that are nested, from twelve notes to one, and a voltage can play it |
| P143 Leaning Snap | ADDAC207 | Above and below are two fixed modes there. Here the line between two notes can sit anywhere from 22 to 78 %, by fader or voltage, and the two directions have separate triggers |
| P144 Patient Note | ADDAC207 | The reaction time there is a menu setting. Here time and catch zone are two faders under the fingers, the waiting note can be seen as a gate and be released by the clock |
| P145 Octave Tiles | Tubbutec µTune | Scales there are made in an editor and stored on a card. Here the division is one dial and the width of the octave one fader, both can be played, and the step number is an output |

## Not opened

The manual of Intellijel Scales under its old address gave an error page. The statements above come from the product page, which does not mention hysteresis.
