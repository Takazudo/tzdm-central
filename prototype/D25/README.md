# Companion lines · five ways to play a second part

**Physical hold · hardware tests NOT RUN.** Choose a version, then a front. Each A or B starts from Core independently. Both layouts carry the full version. The [circuit studies](../C25/README.md) give the behavior, assumptions and proposed population.

* **Shoreline** moves the split between two drum parts while the melody keeps running.
* **Bookends** sends two readers across one line. Listen for the bell where they meet.
* **Margins** lets two moving limits shape an incoming phrase.
* **Cross Stitch** trades two drawn voltages. Use the unblended pair to decide when to strike.
* **Footnotes** underlines the notes a second voice should remember.

## Width and hand ledger

Open a version for the patch, lamp reading, hand test, two sets of drawings, limiting clearances and every narrower trial. Compact is the preferred width in each row. Each pair below gives the smallest modelled reach gap in mm for that front, including plugs, with 0.10 mm required. A value at the threshold leaves no extra allowance. The last column shows the failed gap one HP below Compact with edge offsets kept. Negative means overlap. Wider Play changes how the hands approach the controls.

| Version | Front parts | Compact HP | Play HP | Compact pair · mm | Play pair · mm | Narrower HP · pair · mm |
|---|---:|---:|---:|---|---|---|
| [P121-Core](P121-Core/README.md) | 13 | 12 | 16 | iCLK / iRST · 0.1 | kRATE / sV5 · 0.477066 | 11 · iCLK / iRST · -0.924 |
| [P121-A](P121-A/README.md) | 14 | 12 | 16 | sV1 / sV2 · 1.05 | kRATE / sV5 · 0.477066 | 11 · sV1 / sV2 · -0.23 |
| [P121-B](P121-B/README.md) | 18 | 12 | 16 | iCLK / iRST · 0.1 | kRATE / sV5 · 0.477066 | 11 · iCLK / iRST · -0.924 |
| [P122-Core](P122-Core/README.md) | 18 | 12 | 18 | iCLK / iRST · 0.1 | sV1 / sV2 · 0.15 | 11 · iCLK / iRST · -0.924 |
| [P122-A](P122-A/README.md) | 19 | 12 | 18 | kRATE / kSPAN · 0.4 | sV1 / sV2 · 0.15 | 11 · kRATE / kSPAN · -4.72 |
| [P122-B](P122-B/README.md) | 19 | 12 | 18 | kRATE / kSPAN · 0.4 | sV1 / sV2 · 0.15 | 11 · kRATE / kSPAN · -4.72 |
| [P123-Core](P123-Core/README.md) | 15 | 12 | 17 | sHI1 / sHI2 · 0.533 | sHI1 / sHI2 · 3.653 | 11 · sHI2 / sHI3 · -1.174 |
| [P123-A](P123-A/README.md) | 16 | 13 | 17 | sHI1 / sHI2 · 0.18 | sHI1 / sHI2 · 3.653 | 12 · sHI1 / sHI2 · -1.5 |
| [P123-B](P123-B/README.md) | 16 | 13 | 17 | sHI1 / sHI2 · 0.18 | sHI1 / sHI2 · 3.653 | 12 · sHI1 / sHI2 · -1.5 |
| [P124-Core](P124-Core/README.md) | 14 | 12 | 16 | sA1 / sA2 · 0.533 | sA2 / sA3 · 1.966 | 11 · sA2 / sA3 · -1.174 |
| [P124-A](P124-A/README.md) | 15 | 12 | 16 | sA1 / sA2 · 0.533 | sA2 / sA3 · 1.966 | 11 · sA2 / sA3 · -1.174 |
| [P124-B](P124-B/README.md) | 15 | 12 | 16 | sA1 / sA2 · 0.533 | sA2 / sA3 · 1.966 | 11 · sA2 / sA3 · -1.174 |
| [P125-Core](P125-Core/README.md) | 18 | 14 | 17 | sV1 / sV2 · 0.68 | sV1 / sV2 · 3.712 | 13 · sV1 / sV2 · -0.352 |
| [P125-A](P125-A/README.md) | 19 | 14 | 17 | sV1 / sV2 · 0.68 | iCLK / iRST · 2.643 | 13 · sV1 / sV2 · -0.352 |
| [P125-B](P125-B/README.md) | 19 | 14 | 17 | sV1 / sV2 · 0.68 | iCLK / iRST · 2.643 | 13 · sV1 / sV2 · -0.352 |

All 248 front instances have a corresponding role, legend, diagram endpoint, population line and order code in [the interface table](../C25/interfaces.csv). Each step lamp is integral to its fader. Counts exclude loose hardware and the other circuit parts. The diagrams show functional dependencies and fan-out. The artwork uses those paths as a visual guide. On Bookends, read 3, 4 and 5 around SPAN in the standard bare, plugged and paper views. The original proofs remain linked for comparison. Dial calibration is provisional.

See [review conditions and observations](review.md) for scale, cable assumptions, remaining risks and the reusable jack rule. No arrangement is a proven minimum.

## Reproduce the comparisons

Run from the repository root with the project panel dependencies. The first command regenerates only these proposals. The remaining commands check the authored guides and interfaces, shared tools and drawing evidence.

```sh
python3 -m prototype.D25.build
python3 -m prototype.D25.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D25
```

Follow [the comparison instructions](../panel-tools/README.md) with `--design-dir prototype/D25` for a fresh local viewer. Keep the two fronts at the same scale. For paper comparisons, print each sheet at 100% with fitting disabled, then measure the 50 mm bar before trying any gesture.
