# Interfaces and tests

**Proposals on physical hold.** Choose a playing task first. Open a version for its listening test, two panel drawings, cable route, limiting dimensions and links to the circuit and parts.

| Version | Front parts | Compact HP · closest grip gap in mm | Play HP · closest grip gap in mm | Preferred HP |
| --- | ---: | --- | --- | ---: |
| [Contact Split](P096-Core/README.md) | 10 | 8 · GUARD / SCRAPE 0.385 | 11 · KNOCK / SCRAPE 2.000 | 8 |
| [Add a raw recording](P096-A/README.md) | 11 | 8 · GUARD / SCRAPE 0.385 | 11 · KNOCK / SCRAPE 2.000 | 8 |
| [Blank the trigger](P096-B/README.md) | 11 | 8 · GUARD / SCRAPE 0.385 | 11 · KNOCK / SCRAPE 2.000 | 8 |
| [Pedal Compass](P097-Core/README.md) | 11 | 8 · HPF / PHASE 0.500 | 11 · BACK / SEND 1.000 | 8 |
| [Keep the repeats](P097-A/README.md) | 12 | 8 · HPF / PHASE 0.500 | 11 · BACK / SEND 1.000 | 8 |
| [Substitute the comparison](P097-B/README.md) | 12 | 9 · CUE / MAIN 0.300 | 12 · BACK / SEND 1.000 | 9 |
| [Leak Finder](P098-Core/README.md) | 9 | 8 · LEVEL / RESID 0.783 | 11 · FINE / LEVEL 0.742 | 8 |
| [Trim a small lag](P098-A/README.md) | 10 | 8 · FINE / PHASE 0.362 | 11 · FINE / LEVEL 0.742 | 8 |
| [Record the peak error](P098-B/README.md) | 10 | 8 · LEVEL / RESID 0.783 | 11 · FINE / LEVEL 0.742 | 8 |
| [Patch Beacon](P099-Core/README.md) | 11 | 8 · FREQ / GATE 0.439 | 11 · FREQ / BURST 0.812 | 8 |
| [Substitute noise](P099-A/README.md) | 12 | 8 · FREQ / GATE 0.439 | 11 · FREQ / BURST 0.812 | 8 |
| [Listen during the gaps](P099-B/README.md) | 12 | 9 · FREQ / GATE 0.439 | 12 · FREQ / BURST 0.812 | 9 |
| [Latency Window](P100-Core/README.md) | 10 | 9 · LATE / MISS 0.250 | 12 · CLOSE / OPEN 2.000 | 9 |
| [Freeze the delay voltage](P100-A/README.md) | 12 | 9 · LATE / MISS 0.250 | 12 · CLOSE / OPEN 2.000 | 9 |
| [Abort a trial](P100-B/README.md) | 11 | 9 · LATE / MISS 0.250 | 12 · CLOSE / OPEN 2.000 | 9 |

Each trio reads Core, A and B. A and B change Core independently. Grip gaps must reach 0.1 mm. A passing grip gap alone cannot qualify a drawing. Pedal Compass and Leak Finder use NOR above the lever for unchanged polarity and INV below for reversal. The closest of these marks clears its hardware by 0.11475 mm against a 0.050 mm limit. On Pedal Compass B, Play puts PHASE directly below HPF to clear MAIN. All fifteen Compact arrangements save 3 HP each against Play. Check the proposed gestures before choosing the narrower reach.

## A rule for comparing cable paths

Test the widest legend in the lower row with a lead descending from each upper socket. For a straight 4 mm cord, leave more than 2 mm from its axis to the closest ink. If the gap fails, shift the pair of sockets or move all leads to one edge. The bare outline of a jack gives no information about the label below.

On Latency Window an early 9 HP arrangement put EARLY and GOOD under the first input cable. The final upper row starts at 11.9 mm, between output axes at 5.2 and 18.15 mm. The same width now passes the straight-lead screen. The rule fails for angled boots and for grips that wrap around the plug. Try the four event leads and pull BACK toward the side of the rack before accepting a hand trial.

Read the [drawing review](review.md) for the limits of each comparison. Rebuild from the repository root with the [pinned panel tools](../panel-tools/README.md). The builder writes the group index only after all fifteen pairs pass.

```sh
python3 -m prototype.D20.build
python3 -m prototype.D20.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D20
```
