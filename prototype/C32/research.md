# Real quantizers do the note choice, these five do something with it

Facts come from the makers' own pages and manuals, read on 2026-12-31. No panel art, names or text were taken over.

| | [Doepfer A-156](https://doepfer.de/a156.htm) ([manual](https://doepfer.de/a100_man/A156_man.pdf)) | [Intellijel Scales](https://intellijel.com/downloads/manuals/scales_manual_1.01_2021.05.11.pdf) (manual 1.01, 2021-05-11) | [Mutable Instruments Marbles](https://pichenettes.github.io/mutable-instruments-documentation/modules/marbles/manual/) | C32 |
| --- | --- | --- | --- | --- |
| What it is | Two quantizers for 0…10 V | Quantizer for −10…+10 V and step sequencer | Random voltages with a scale stage | Five melody tools with a quantizer inside |
| No trigger cable | Follows IN continuously | Untriggered mode | Has its own clock | P159 and P160 follow IN, found by a probe on the empty jack |
| Trigger cable | Takes the note on the edge | Takes the note, with a delay that can be set | Tolerates about 3 ms of skew | Waits 1 ms, then reads for 0.4 ms |
| Trigger out | On every new note | Can be set: every new note, every trigger, or off | Separate gates | 1.5 ms after OUT, so the pitch has settled |
| Shift | Transpose input | Several modes, one inside the scale | Spread and bias | MOVE of P158 counts scale degrees |

## What the comparison changed

- **Waiting after a trigger.** Two of the three makers handle sequencers whose voltage arrives late. C32 has a fixed 1 ms, because no register control exists for it.
- **Moving inside the scale.** Scales has a diatonic shift for a live voltage. P158 keeps the phrase itself as degrees, so the key can change after recording.
- **Scale and randomness.** Marbles thins a scale down to its root. P157 keeps all seven notes and changes how strongly the walk returns home.

## Where each study leaves the plain quantizer

- **P156:** a plain quantizer jumps from the old note to the new one. This one owes you every note between them.
- **P157:** makes its own pitch and needs no voltage at all. P071 Returning Drift is continuous and has no scale.
- **P158:** a loop that is written by holding a gate, not by turning steps.
- **P159:** one trigger gives up to 17 notes, always ending on the one that was asked for.
- **P160:** P016 Falling Echo repeats triggers. Here the pitch moves with every repeat.

## Component sources

| Part | Source | Used for |
| --- | --- | --- |
| DAC80502DRXT | [SBAS793A](https://www.ti.com/lit/ds/symlink/dac80502.pdf) p3…6, 21, 31 | Pins, INL, drift, reference limits |
| ACASA1003U1003P1AT | [Vishay 28770](https://www.vishay.com/docs/28770/acasat.pdf), 15-Jun-2026, p1…3, 8 | Ratio, tracking, pins |
| OPA4197IPWR | [TI](https://www.ti.com/lit/ds/symlink/opa4197.pdf) p7…8 | Drift, bias, current |
| RP2354B | [Raspberry Pi, release 9](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf) p964…970, 1124…1131, 1339, 1350 | Converter, TRNG, pad erratum |
| PTV09A-4025F-B103 | [Bourns](https://www.bourns.com/docs/Product-Datasheets/PTV09.pdf) Rev. 70 | Dials, record already in central |

DAC, array and dial are not in the shared prototype candidate list. The dial has a central record, the DAC is already used in C14, the array is used by tzdm-ao. Not opened: the BAT54S sheet at its maker (HTTP 403).
