# Rules, pseudocode and shared circuit

Written 2026-12-31. **On paper only. No board, firmware, hardware test or listening test exists.** The page of each version holds its patch, controls, numbers and the test that could prove it wrong. This page holds what the versions share. [rules.py](rules.py) is a reference model in Python, not firmware. [test.py](test.py) plays the cases below on it.

## Time cannot run backwards, so each study says what it costs

An input edge can only be moved later. Only a rule that already knows the future, because it was recorded, can play earlier.

| Study | What is delayed | Added delay | What is never delayed |
| --- | --- | --- | --- |
| P161 Grid Pull | The whole gate | PULL × the way to the next line, at most one line | The length of the gate |
| P162 Swung Catch | Each hit | Up to the next swung line | A hit up to 5 ms after a free line |
| P163 Tight Loop | Recorded hits only | From half a sixteenth earlier to half a sixteenth later | Hits played live |
| P164 Ratio Lock | Nothing. The beat is its own | The phase closes within about two beats | BEAT while it runs free |
| P165 Length Ruler | The end of the gate | Up to one clock of rounding, or up to MIN | The start of the gate |

All inputs share 0.2…0.3 ms of input filter. P161-B adds 1 ms, because HELD must settle before OUT rises.

## One clock model for all five

The next period is assumed equal to the last one. Two clocks are needed before a grid exists. The phase never passes the next whole clock before its edge has come, so a slowing tempo stretches the last line instead of firing it twice. A clock that comes early moves the count at once.

```text
on clock edge:   period = time since last edge, if that is at most 4 s
                 count = 0 after RESET, else count + 1
every 0.1 ms:    phase = count + min(time since edge / period, just under 1)
no edge for 2.5 periods: period = unknown, the version's no-clock rule applies
RESET:           the next edge is count 0. An edge up to 5 ms old becomes count 0 itself.
```

Dials with zones use equal zones. A border moves 15 % of a zone away from the zone in use, so a dial that rests on a border does not flicker.

## P161

```text
on gate rise at phase x:
    line = last line, if x is at most 5 ms (or 1/8 line) after it, else the next line
    if that line already belongs to a waiting gate: take the line after it
    if queue is full, or DROP and queue not empty: ignore the gate
    else queue it with its rise time, x and line. B: read PITCH 1 ms later
every tick, for the oldest gate in the queue:
    due when phase >= x + PULL * (line - x)
    due at once when there is no clock
    when due: start OUT, at least 1 ms after the last OUT fell. B: write HELD, start OUT 1 ms later
OUT falls when it has been high as long as the gate was
clock lost: all waiting gates get the delay of the oldest one, so their spacing stays
```

PULL works on the way to the line, not on a stored time. The tests cover PULL at 0, half and full, a gate exactly on a line, 5.0 and 5.2 ms after it, a gate that is longer than its wait, nine gates into the queue, a lost clock with two gates waiting, a clock that comes early or late, RESET during a wait, a fader that moves during a wait, and pitch that changes 0.6 ms after the gate.

**PITCH and HELD on B.** The note must survive a wait of up to sixteen clocks, so it is kept as a number. PITCH and HELD go through one switch, one follower, one resistor network and one converter in turn. The converter does not have to be right, it only has to read both alike.

```text
once at the start:           DAC register 4 = 0103h, then 0 V at HELD
1 ms after a gate rises:     wanted = average of 16 readings of PITCH
when the note starts:        word = last good word for this pitch
twice:                       wait 120 µs, read HELD 16 times, word += (wanted - reading) in DAC steps
then:                        OUT rises, 1 ms after the first write
every 10 ms while it rests:  one more reading, move the word by at most one step
```

A PITCH reading that comes in between has priority and adds 234 µs. The longest copy is 942 µs, below the 1000 µs that OUT waits. The test repeats the loop with a DAC path that is 0.3 % wrong and a measuring path that is 0.4 % wrong: the copy ends within 0.35 mV. What cannot cancel is listed in the [error sum of P161-B](P161-B.md#numbers). The source is the largest term. A 1 kΩ source loses 7 mV at 7 V in the 1 MΩ input, so PITCH wants a source of 100 Ω or less.

## P162

```text
pair = 2 / DIV clocks. Line k is at (k div 2) * pair, plus SWING * pair if k is odd
every tick:
    while line k has passed: k = k + 1, remember that a line passed
    if a line passed: GRID. If a hit waits: OUT, once
on hit, if none waits:
    up to 5 ms (or 1/8 gap) after a line that is still free: OUT now
    B in DROP and in the first quarter of the gap: MISS
    else: wait
no clock: a hit goes straight to OUT, GRID rests
```

Lines that an early clock jumps over are not played later. S-CV on A moves the coming late line, which is why the place of line k is worked out new in every tick. The tests cover SWING at 50, 60 and 75 %, DIV 1 to 8, hits on and just after a line, two hits for one line, a clock that jumps from 500 to 350 ms and to 700 ms, SWING turned while the late line is ahead, WIDTH at its end and a voltage of 7 Hz on S-CV.

## P163

```text
first hit after CLEAR: open the recording for BARS * 16 clocks
hit while recording, or with ADD: PLAY now, keep the time until the next clock
next clock: place = count + (hit time - last edge) / true period. Store it, unless a hit lies closer than 1/8 clock
every tick, for each stored hit not yet played in this pass:
    line = floor(place + 0.5)
    due when phase >= place + TIGHT * (line - place). Then PLAY, or LOST if THIN silences it
end of the loop: BARS is read, all hits may play again, DOWN
```

A place is stored after the true period is known, so a tempo that changes during recording does not shift hits. Places in clocks also mean that the loop follows a new tempo. Two hits on one line stay two hits in memory and give one PLAY when they come closer than 11 ms. Halfway between two lines goes to the later one. THIN sorts by the weight of the line: first line of the bar 4, middle of the bar 3, other quarters 2, eighths 1, sixteenths 0. Within a weight the hit that lies farther from its line goes first, then the later one.

The tests cover a late hit that plays earlier and an early hit that plays later, TIGHT at 0, half and full, TIGHT that moves fast through nine passes, two hits on one line, a hit that moves over the end of the loop, hits in PLAY and ADD, five settings of THIN, CLEAR with a hit on the same tick, 400 hits into a memory of 128 and a lost clock.

## P164

```text
x = log2(RATE * period), plus R-CV in octaves
nearest ratio p/q of the offered set, distance d in octaves
locked when d < CATCH, and it stays until d > CATCH + 0.01
locked:    error = p/q * phase - own phase, folded to -0.5…0.5
           speed = p/q / period * (1 + 4 * error, limited to 0.75…1.25)
free:      speed = RATE
TRUE rises when |error| < 0.02 and falls when |error| > 0.04
RESET:     own phase = 0 and wait for the next clock. Without a clock start at once
B, once at the start: DAC register 4 = 0103h
B, 1 ms before each turn: DAC = (2 V + log2(ratio that runs)) / 2, the send doubles it
```

The speed is never negative and never jumps, so entering a lock cannot give two beats or skip one. RATIO is read ahead of the turn, so the pitch rests before the envelope starts. The nearest two ratios are 0.415 octave apart and two half zones need at most 0.40, so there is never a choice. The tests cover all nine ratios from 5 % beside, twelve random entries, a rate that shakes on the border, RESET between two clocks and without a clock, a tempo step, and a slow walk through all ratios.

## P165

```text
on rise: OUT high, start = phase. If added time still runs: TIE keeps OUT and the old start, CUT waits 2 ms low
on fall: played = phase - start
         whole = played, rounded up, unless it is less than 1/16 clock over a whole clock
         end = max(played + ROUND * (whole - played), MIN), then at most MAX
         EXTRA high from now to the end
while the key is held: when phase - start reaches MAX, OUT falls and SHORT fires. The key must be released first
no clock: OUT follows the key
```

A shorter note than played is possible only with MAX, because MAX is known before the key is released. MIN above MAX is allowed and gives MAX. The tests cover notes of 0.4, 1.4, 2, 2.06, 2.08 and 3.6 clocks at three settings of ROUND, MIN above MAX, a second gate 0.2 ms before, on and after the end of added time, a chain of tied gates, a lost clock during added time and a voltage that turns ROUND down while time is being added.

## Shared circuit

**Boards.** The front board carries jacks, pots, comparators, followers and drivers. The engine board carries supplies, processor and converters. Every signal that crosses has one contact in a named plug and socket pair. Supply and logic pairs carry their own ground contact.

**Event input.** 100 kΩ to ground, 100 kΩ to the comparator, BAT54S to ground and VCC, 1 MΩ of positive feedback, 10 kΩ to 3V2. The threshold is 5 V × 10 / 30 = 1.667 V.

| Quantity | Formula | Result |
| --- | --- | --- |
| Rises at | 1.667 × (100 + 1000) / 1000 | 1.83 V |
| Falls at | (1.667 × 1110 − 3.2 × 100) / 1010 | 1.51 V |
| Current at ±12 V | 12 / 100 kΩ | 0.12 mA into the clamp |

Two equal samples 0.1 ms apart count as an edge, and the answer leaves on the next tick: 0.2…0.3 ms. A trigger of 1 ms is seen for certain.

**Gate send.** The processor pin drives an OPA4191 section with gain 1 + 12.1 / 22 = 1.55, then 1.5 kΩ: 4.96 V open, 4.89 V into 100 kΩ. 4.7 kΩ holds the pin low. The [RP2350 datasheet](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf), erratum RP2350-E9 (page 1358), allows 0.12 mA of leakage while a pin floats as an input. That gives 0.56 V at the pin and 0.87 V at the jack, below the 1.51 V where our own inputs fall. The same erratum asks for 8.2 kΩ or less.

**Controls.** Pots sit between +REF and ground and are followed by an OPA4191 section. A 10 kΩ pair halves the voltage for the converter, 10 nF filters it and BAT54S clamps it. Bipolar inputs use 20 kΩ from the jack, 20 kΩ beside 100 kΩ from +REF and 10 kΩ to ground, so −5…+5 V becomes 0.24…2.62 V. The fader lamp follows the lever: an amplifier section drives the lamp until the voltage over 2.2 kΩ equals the wiper, 2.3 mA at the top.

**Switches.** The upper position is the one that the name says. It opens the contact, 10 kΩ pull the pin to 3V2 and the processor reads 1. The lower position joins the pin to ground and reads 0. A broken wire therefore reads as the upper position.

| Switch | Up, contact open, pin 1 | Down, contact closed, pin 0 |
| --- | --- | --- |
| DROP on P161-A | DROP | KEEP |
| LATE on P162-B | LATE | DROP |
| OVER on P163-A | ADD | PLAY |
| TRIP on P164-B | TRIPLE | EVEN |
| TIE on P165-A | TIE | CUT |

**Scan time.** Dials and switches are read 1000 times per second. A switch or a zone counts after eight equal readings, so its answer takes 8 to 9 ms. Levels of faders are smoothed over 5 ms.

**Start.** All sends stay low for 100 ms. Inputs that are high at that moment count only after they have been low. A watchdog of 100 ms restarts a stopped processor.

**Processor.** RP2354B at 48 MHz. One tick of 0.1 ms has 4800 cycles. The cycle counts on the version pages are estimates from the number of comparisons and multiplications, with 300 cycles for inputs and outputs. The largest is P163 with 128 hits: 128 × 18 + 300 = 2604 cycles. State needs 1 KiB for hits and less than 1 KiB for the rest. No firmware exists and nothing was timed.

**Supply.** The processor side is counted with 48 mA. Table 1693 (page 1344) of the RP2350 datasheet gives about 15 mA for simple programs at 150 MHz, so this leaves room for the regulator, the crystal and the flash. The pots, the threshold and the converters take less than 4 mA from the REF5050. The fuse holds 120 mA at 50 °C, and 80 % of it is used as the limit.

**Amplifiers.** One type for all jobs, OPA4191: ±50 µV offset at 25 °C and 0.8 µV per °C for the TSSOP package ([SBOS701D](https://www.ti.com/lit/ds/symlink/opa191.pdf), pages 7 and 9). These rows are given at ±18 V, our rails are ±11.3 V, so they need a check on the bench. Unused sections are tied as followers at ground.

## New parts in this group: none

The ADS8866IDGSR and DAC80502DRXT were chosen before in [C14](../C14/README.md). Their maker data was opened again on 2026-12-31. The supplier pages were not opened again, which each parts list says.

| Part | Read in | Used values |
| --- | --- | --- |
| ADS8866 | SBAS614C, pages 4 and 6 to 8 | ±2 steps nonlinearity, 0.5 step noise, 8.8 µs longest conversion, 10 µF or more at REF |
| DAC80502 | SBAS793A, pages 3, 5, 6, 7, 21 and 31 | ±1 step nonlinearity, ±0.1 % of range, reference 2.4975…2.5025 V and 5 ppm per °C, supply 2.6 mA or less, register 4 is 0003h after reset |
| TMUX6112 | SCDS383F, pages 4 and 6 | 2.0 V logic high, 6 Ω largest mismatch at 25 °C |

**Both converters get 0103h in register 4 before the first word: REF-DIV = 1 and BUFF-GAIN = 1.** After reset the DAC80502 has REF-DIV = 0 and, with RSTSEL at ground, output 0 V. REF-DIV = 0 is allowed only while the reference is below half of the supply, and below half of VDD − 0.2 V under 3.3 V (page 5). A wrong setting raises the reference alarm, which holds the output at 0 V (page 21). REF-DIV = 1 halves the internal 2.5 V and BUFF-GAIN = 1 doubles it again, so the output is 0…2.5 V.

| Version | Supply of the DAC | Allowed with REF-DIV = 0 | Allowed with REF-DIV = 1 | Internal reference | At the jack |
| --- | --- | --- | --- | --- | --- |
| P161-B | 3V2 through 33 Ω, at least 3.013 V | 1.407 V | 2.813 V | 2.4975…2.5025 V | HELD = 4 × DAC − 2.5 V |
| P164-B | +REF through 33 Ω, at least 4.908 V | 2.454 V | 4.908 V | 2.4975…2.5025 V | RATIO = 2 × DAC |

P164-B doubles in the amplifier that drives the jack, with two 51 kΩ 0.1 % resistors. The two stored readings remove their error at 25 °C. Their drift against each other stays and is the largest term in the [error sum](P164-B.md#numbers).

## Rejected for the whole group

* **Dials with numbers on a switch.** A rotary switch would click at each zone, but no shared part with a 25 mm shaft and six positions exists in the catalog.
* **Direct processor outputs.** 3.2 V opens most gates, but the studies ask for 5 V, and a cable could feed back into the pin.
* **Logic chips instead of a processor.** Counters can make the grid of P161 and P162. They cannot keep four gate lengths or 128 places.
* **Taking the tempo from the average of several clocks.** It is steadier with a shaky clock but late after every tempo change. A player hears the late grid sooner than the shake.
