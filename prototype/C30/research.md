# Other quantizers and what these five do differently

Read on 2026-12-31 from the makers' own pages. No art, name, scale list or text was taken over. Prices and stock were ignored.

## Three real quantizers

| Module | What the maker says | Page |
| --- | --- | --- |
| Intellijel Scales | Two outputs with interval shift. Notes are chosen on a one-octave keyboard, 35 scales can be stored. LEARN takes notes from an outside line. Inputs from −10 to +10 V. Quantizing can wait for a trigger. | [Scales](https://intellijel.com/shop/eurorack/scales/) |
| Doepfer A-156 | Two quantizers, one with semitones, one with major, minor and chord scales set by three toggle switches. 0 to 10 V. Each has a trigger output that fires when the output changes. A common transpose input. | [A-156](https://www.doepfer.de/a156.htm) |
| Tubbutec µTune | Two channels, microtonal scales of up to 128 notes in an editor with an SD card. Hysteresis at the input. 16-bit outputs with about 0.15 mV steps over 10 V. Continuous, gated or triggered. | [µTune](https://tubbutec.de/%C2%B5tune/) |

[ADDAC207](https://www.addacsystem.com/en/products/modules/addac200-series/addac207) was opened too. Its page lists note buttons, presets and transposition. Its manual was not read, so nothing here rests on it.

## What is different here

* **P146 Two Scale Fade.** On all three modules a scale is chosen and then changed at once. Here the change is the playing surface: one fader passes through every mixture between two scales, one note at a time.
* **P147 Heard Scale.** Scales has a LEARN function, so learning by itself is not new. On Scales, learning fills a scale that is then stored and recalled. Here nothing is stored. The memory is a moving window: KEEP says how many recent notes count, and in version B each note grows old. An empty memory lets the voltage pass, so the module starts as a wire.
* **P148 Bent Degrees.** µTune reaches any tuning through an editor, a screen and a file. Here each degree has a knob with a click at equal temperament, and one fader brings the whole tuning in. It can do far less, and it can be played.
* **P149 Wide Notes.** On these modules a note is on or off, and all borders lie in the middle. Here each note has a width. A nearly closed fader gives a note that is hit rarely, which no on/off keyboard can do.
* **P150 Vibrato Keeper.** The usual ways to keep expression are to pick the note only at a trigger or to use no quantizer. Here only the slow part of the voltage is put on notes and the fast part is added back.

## Neighbours in this collection

* **P069 Interval Magnet** pulls the voltage towards a grid with adjustable strength, so notes can stay between two targets. In P149 OUT is always an exact note. Only the share of the octave is adjustable.
* **P066** folds octaves and keeps the note as it is. None of the five studies here moves a note to another octave.

## Sources for the parts

| Part | Document | Used for |
| --- | --- | --- |
| DAC80502 | TI SBAS793A, April 2020, electrical characteristics and GAIN register | Linearity, drift, and which reference setting is allowed on 3.2 V |
| ADS8866 | TI SBAS614C, pin functions and electrical characteristics | Reference range 2.5…5 V independent of the supply |
| OPA4197 | TI SBOS737C, section 6.7 | Offset drift, input current |
| TMUX6112 | TI SCDS383F, pin functions and logic levels | Switch pins, 2 V logic high |
| RP2350 | Raspberry Pi RP2350 datasheet, table 1685 | 9 effective bits at least. The section on converter linearity says that details will follow |

The files were read and not copied into the repository. Every other part keeps the evidence of the central part records.
