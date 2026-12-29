# Five ways to answer a beat

**Panel proposals · Physical development on hold.** Pick the musical question first. Each version has its own circuit and two proposed arrangements of the same parts. Start with the [width and reach table](choices.md) to compare all fifteen.

| What should happen next? | Core | A | B |
| --- | --- | --- | --- |
| A stick rebounds | [Falling Echo](P016-Core/README.md) shortens the interval and softens the accent. | [Feed](P016-A/README.md) restores energy in time. | [Split](P016-B/README.md) sends even strokes to another voice. |
| A drum needs time to ring | [Rested Voices](P017-Core/README.md) skips drums still recovering. | [Oldest](P017-A/README.md) favours the longest available. | [Steal](P017-B/README.md) interrupts the earliest start when all four are busy. |
| Two rhythms combine | [Charge Beats](P018-Core/README.md) plays when their contributions cross a line. | [Drain](P018-A/README.md) lets B undo A. | [Warn](P018-B/README.md) cues a pickup before the crossing. |
| A phrase goes quiet | [Rest Punctuation](P019-Core/README.md) marks the break, holds through it and accents the return. | [Fill](P019-A/README.md) plays through the break. | [Long](P019-B/README.md) marks a second timeout. |
| A bar answers the player | [Reverse Reply](P020-Core/README.md) plays the attacks in reverse. | [Forward](P020-A/README.md) adds a restart signal and direction. | [Size](P020-B/README.md) stretches the answer at each boundary. |

Each patch describes a listening test with an expected result. Allow startup to settle, present fresh edges after reset and use the [specified loads and ranges](../C04/engineering.md). All timings assume calibrated controls. Sound, real hand clearance, exact contact orientation, lamp response and hardware qualification remain open. Use a single version's [circuit and parts list](../C04/README.md) at a time.

## A rule for paired banks

Line up one socket per fader when the number and order of destinations stay fixed. Read from the moving finger to the socket. Put common triggers, reset and overflow on a different row or side. In Rested Voices the four V sockets stay directly under their four REST slots in both layouts. Compact leaves 0.20 mm between neighbouring 11 mm finger envelopes at 11.2 mm pitch. Play widens the centre interval to 15 mm, giving two groups of two.

This needs room for the actual labels and hanging leads. A fifth socket marked SPILL at the end of the same row would suggest a fifth recovery control. A different failure occurs in Charge Beats A. Putting DRAIN over A because there is space there assigns the subtraction gesture to the wrong lane. The final comparison puts the switch above or below AMTB. A second row of jacks cannot repair an ambiguous control group.

## Reproduce the comparison

Read [review.md](review.md) and the [panel tools](../panel-tools/README.md) for the scale, dependencies and limits. From the repository root, rebuild with the first command only when deliberately revising the proposals. The checks read the committed evidence.

```sh
python3 -m prototype.D04.build
python3 -m prototype.D04.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D04
```

After building the reference site, set SCRATCH to an existing private directory outside Git. Use a fresh destination for each run. Start the server in one terminal and run the last command in a second.

```sh
python3 prototype/panel-tools/review.py "$SCRATCH/fronts" --design-dir prototype/D04
python3 prototype/panel-tools/review.py "$SCRATCH/fronts" --serve 3199
node prototype/D04/browser.mjs "$SCRATCH/captures" 3199
```

[Coordinates and signal paths](fronts.py) · [Listening tests](notes.py) · [Comparison records](records.json) · [Width and margin ledger](choices.md)
