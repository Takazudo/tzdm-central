# tzdm-sel-v: accepted design

A selectable voltage source and signal switch for Eurorack 3U, **8HP, one board**. The owner accepted function, panel and name on 26 December 2026 (Tokyo). Everything here is drawn, calculated or simulated with a simple model. No board is routed and nothing is measured.

![Panel sketch](panel/sketch.png)

## What the owner decided

- Three channels in the style of tzdm-ao: attenuverter plus offset. The offset is a vertical slider **V** from 0 to 5 V and never negative.
- Every channel has its own IN, its own OUT and its own **attenuverter**.
- A left / centre / right switch chooses channel 1, 2 or 3. MAIN sends the chosen channel.
- An extra **OFFSET** input just before MAIN, with its own attenuverter with a centre click: right x1, centre 0, left x-1. It is added to the chosen channel.
- All of it fits 8HP: the switch above MAIN, and OFFSET, its ATTEN and MAIN in the bottom row.
- Uses: three fixed voltages with a switch; an offset for an LFO; a plain switch for signals, **audio too**.
- Name: `tzdm-sel-v`.

Everything below is a choice made in the study. Change it with a reason if a check asks for it, and record the change.

## Behaviour

| Output | Voltage |
| --- | --- |
| OUT n | IN n x (-1 to +1) + V n |
| MAIN | chosen OUT n + OFFSET x (-1 to +1) |

OUT 1 to 3 always work, whatever the switch does, and OFFSET does not reach them. Every empty input is 0 V. Moving the lever from 1 to 3 passes 2. The outputs clip at about +/-11 V. The lamp in each slider shows the voltage of its channel.

## Circuit

| Block | Connection |
| --- | --- |
| +5 V | UA78L05A with 100 ohm and 1 uF in front, as in tzdm-sh |
| -5 V (`N5V`) | Op amp inverter from +5 V, 51 k / 51 k / 22 pF, as in tzdm-vcf |
| Channel attenuverter (3 op amps) | `cv_depth()` of tzdm-vcf: 100 k from IN to the inverting input, 100 k feedback, 22 pF across the feedback, 10 k from the wiper to the other input. **Add 22 pF across the input resistor too**, so that audio cancels at the centre. The pot stands between IN and GND with its **clockwise end at GND**, because the next stage inverts |
| Channel sum (3) | Inverting: 100 k from the attenuverter, 100 k from the slider wiper, 100 k feedback with 22 pF. Slider 10 k between GND (lower end of travel) and `N5V` (upper end). Result `V1` to `V3` |
| OUT 1 to 3 | 1 k 1206 from `V n` to the jack |
| Switch | ON-OFF-ON toggle. `V1` and `V3` go to the outer contacts, `V2` through 4.7 k to the common contact `COM`. Take all three before the 1 k resistors. Lever left = 1, centre = 2, right = 3 |
| Buffer (1) | Follower of `COM` |
| OFFSET attenuverter (1) | As above, but the **clockwise end at the jack**, because the last stage does not invert |
| MAIN sum (1) | Non-inverting: 10 k from the buffer and 10 k from the OFFSET attenuverter to the plus input, 10 k from minus to GND, 10 k from the MAIN jack back to minus. 1 k 1206 inside the loop, 220 pF from the op amp output to minus |
| Slider lamps (3) | `lamp()` of tzdm-vcf: follower with the lamp in its feedback, 2.2 k to GND, BAV99 across the lamp. Source `V n` |
| Power entry | As in tzdm-vcf, shrouded 10-pin header |

That is 13 op amps: three quads and one dual, with one amplifier spare to tie off.

First simulation (`simulation/first.py`, simple op amp, 1 pF across each open contact):

| Test | Result |
| --- | --- |
| MAIN against the chosen channel, OFFSET empty | equal within 0.1 mV |
| 3 V in OFFSET, knob left, centre, right | -3.00, 0.00, +3.00 V added |
| Slider at 0, half and full travel | 0, 2.44, 5.00 V |
| Channel 1 leaking into MAIN in position 2 | -71 dB at 10 kHz, -91 dB at 1 kHz |
| Loss from a channel to MAIN at 10 kHz | 0.16 dB |
| MAIN shorted | OUT 1 to 3 do not move |
| 1 V step with 10 nF on MAIN | **1.39 V peak: not good enough, to be solved.** More feedback capacitance helps little (1.28 V at 470 pF, and 0.4 dB lost at 10 kHz) |

## Panel positions

Front view, mm, origin at the top left of the 40.30 x 128.50 panel. Board 40.0 x 109.8, y 9.35 to 119.15.

| Part | x | y |
| --- | --- | --- |
| Sliders V1, V2, V3 (middle of travel) | 7.00, 20.15, 33.30 | 32.10 |
| ATTEN 1 to 3, small pots | 7.00, 20.15, 33.30 | 60.60 |
| IN 1 to 3 | 7.00, 20.15, 33.30 | 75.95 |
| OUT 1 to 3 | 7.00, 20.15, 33.30 | 89.65 |
| Toggle, its lever moves left and right | 33.30 | 100.75 |
| OFFSET jack | 7.00 | 113.10 |
| OFFSET ATTEN, small pot | 20.15 | 111.10 |
| MAIN jack | 33.30 | 113.10 |
| Power header on the rear, middle, long side along x | 10.75 | 100.75 |

`panel/sketch.py` finds no collision of bodies, pads, header and board edge with these positions. It knows outlines only.

Tight points:

- The closest front parts are 0.05 mm apart by their nominal drawings. Check the largest tolerances.
- The switch is 11.1 mm from OUT 3 and 12.35 mm from MAIN, centre to centre. Two plugs leave little room for a finger. Try it on a panel printed at full size.
- The header body stands about 0.9 mm from the through-hole pads above and below.
- Two sliders at 13.15 mm pitch: every second one can stand upside down on the board, with its two track ends swapped, if the pin rows block the tracks.
- The names stand **above** the jacks, as in the sketch. The print shows OUT 1 to 3 running to the switch and on to MAIN, and OFFSET through its ATTEN to MAIN.

## Parts

Stock was read at JLCPCB on 25 December 2026. Read it again.

| Part | Candidate | Pieces | Stock | Note |
| --- | --- | --- | --- | --- |
| Slider, red lamp | Bourns PTL30-10R0-103B2, C17590043 | 3 | 17 | One set of the other modules needs 13 |
| Toggle ON-OFF-ON | Dailywell 2MS3T1B1M1QES-5, C908281 | 1 | 948 | New for all modules. Solder lugs of 1.52 x 0.51 mm: slots, not round holes. Silver contacts |
| Small pot, 100 k, centre click | Alpha RV09AF-40-25K-B100K-0C85 | 4 | none | From Thonk, sent to JLCPCB |
| Jack | HOAUC HYCW-PJ301CM-146B, C56407603 | 8 | 150 | |
| Quad op amp | TI OPA4197IDR, SOIC-14, C2058532 | 3 | 3,702 | About $2.81. Not used in tzdm yet; tzdm-ao has a record of it. The other modules use OPA4197IPWR, C2057327, TSSOP-14: 202 in stock, about $10. **Take the IDR if it fits the board**, otherwise the IPWR |
| Dual op amp | TI OPA2197IDR, C139363 | 1 | 338 | About $2.40 |
| 5 V regulator | TI UA78L05ACDR, C87360 | 1 | 16,706 | Up to 5 % off, so V ends between 4.75 and 5.25 V |
| Power header | XUNPU IDC2.54-01-05PZS, C7501626 | 1 | 212 | |

Resistors, capacitors, diodes and fuses: the lines of tzdm-vcf and tzdm-sh.
