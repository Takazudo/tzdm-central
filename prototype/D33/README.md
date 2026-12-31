# Thirty fronts for five timing quantizers

**On hold. Nothing was printed, cut, fitted or played.**

The circuits are in [C33](../C33/README.md). Each version has two fronts with the same parts. Compact has one column of jacks and one lane for one hand. Play puts the jacks at the bottom and gives the hands the upper part. Numbers are Compact / Play in HP.

| Study | Core | A | B |
| --- | --- | --- | --- |
| P161 Grid Pull | [6 / 8](P161-Core/README.md) | [6 / 8](P161-A/README.md) | [6 / 9](P161-B/README.md) |
| P162 Swung Catch | [6 / 10](P162-Core/README.md) | [6 / 10](P162-A/README.md) | [6 / 10](P162-B/README.md) |
| P163 Tight Loop | [6 / 9](P163-Core/README.md) | [6 / 9](P163-A/README.md) | [8 / 10](P163-B/README.md) |
| P164 Ratio Lock | [6 / 7](P164-Core/README.md) | [6 / 9](P164-A/README.md) | [6 / 9](P164-B/README.md) |
| P165 Length Ruler | [6 / 11](P165-Core/README.md) | [6 / 11](P165-A/README.md) | [6 / 11](P165-B/README.md) |

[How every front looks](review.md)

## Numbers around the dials

DIV, BARS, MIN and MAX choose from a short list, so their values are printed around the dial. The numbers stand in the middle of equal parts of the turn. The electrical turn of the potentiometer was not measured, so the marks are provisional.

## Build

```sh
python3 -B -m prototype.D33.build --check
python3 -B -m prototype.D33.test
```
