# Relay B · setting a deadline

[Compact sector proof](P101-B/Compact-limit.svg) · [Play sector proof](P101-B/Play-limit.svg) · [Patch](P101-B/README.md) · [Timing and circuit](../C21/P101-B.md)

Turn clockwise for more time. Aim at the middle of a number, wait for a steady setting, then enter the patched step. The step remembers that setting. Count clock rises **after** entry. A fresh cue or NEXT can leave earlier. Without CLK there is no deadline. Check by repeating the count with a quiet cue.

| Clocks | Nominal code band | Centre, clockwise from top |
| --- | --- | --- |
| 1 | 0–511 | −122.5° |
| 2 | 512–1023 | −87.5° |
| 3 | 1024–1535 | −52.5° |
| 4 | 1536–2047 | −17.5° |
| 5 | 2048–2559 | 17.5° |
| 6 | 2560–3071 | 52.5° |
| 7 | 3072–3583 | 87.5° |
| 8 | 3584–4095 | 122.5° |

The proposed readout holds the old choice within 32 ADC codes of a boundary. It reads every 4 ms and requires two matching readings. Move from both directions when checking a sector. The [continuous Bourns PTV09A-4025F-B104 record](../../.claude/skills/component-bourns-ptv09a-pots/facts.json) gives 280° mechanical travel, linear taper, no detent. The table assumes the useful range spans all of that travel, centred at twelve o’clock. Verify the electrical endpoints, shaft indexing and knob line before fixing angles. The numbers remain provisional.

## Reading the drawings

On [Compact](P101-B/Compact-visual_evidence.svg), look above V3. On [Play](P101-B/Play-visual_evidence.svg), look to the upper right. The bare, plugged and 1:1 print views use the same eight numbers as the corresponding full-size proof. The plugged view omits the pointer because its alignment is unknown. Release the knob to see the numbers and count the clock rises to check the setting. The cut views show only the metal.

The [sector checks](https://github.com/Takazudo/tzdm-central/blob/0b4ef04ddc41ef8c569c0106a84cf5201c9f5433/prototype/panel-tools/sectors.py) place 2.4 mm Jost Bold numbers on an 8.75 mm radius. Compare [the calculated drawing gaps](P101-B/README.md#limiting-pairs) to the required clearances for the knob sweep, names, logo, leads, screws and edges. The print must retain 0.15 mm features and 0.6 mm edge clearance. The [D21 test](test.py) compares all six print paths with the two proofs and checks the metal independently.

Keep the numbers provisional until electrical travel, pointer indexing and entry timing have been checked on hardware. Verify the 50 mm reference on paper before judging reach. Physical tests and manufacture remain on hold.
