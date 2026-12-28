# Five ways to change a beat

Choose a patch below or [compare all widths and grip limits](choices.md). Each row offers three independent instruments. Each instrument has a short front and a second way to reach exactly the same controls. These are 128.5 mm high proposals on physical hold. No hand, bench or printer test has run.

| What changes? | Core | A | B |
| --- | --- | --- | --- |
| Relay · when a note ends | [Wait for a cue](P101-Core/README.md) | [Hold a second gate](P101-A/README.md) | [Count to a deadline](P101-B/README.md) |
| Splice · what replaces a chord | [Mix in an accent](P102-Core/README.md) | [Trade places in stereo](P102-A/README.md) | [Cut a rest](P102-B/README.md) |
| Anchor · where a line lands | [Return to a voltage](P103-Core/README.md) | [Soften the rebound](P103-A/README.md) | [Keep a second line moving](P103-B/README.md) |
| Guest List · who plays next | [Skip a refusal](P104-Core/README.md) | [Follow the winning number](P104-A/README.md) | [Force a straight fill](P104-B/README.md) |
| Keyholes · how deep a dip goes | [Duck a drone](P105-Core/README.md) | [Reveal a slice](P105-A/README.md) | [Echo the missing sound](P105-B/README.md) |

Start with CLK slow and RST low. Allow at least 500 ms for startup and wait for stable inputs. High RST overrides playback. Release with CLK low for at least 1 ms before starting again. Use separate high impedance destinations and check the [individual signal limits and recovery notes](../C21/README.md). Lamps indicate playback. The three red marks on a plugged track illustrate one lamp at three positions along its travel.

## Reading the drawings

Compact puts numbered jacks below the controls to protect the sweep and keeps CLK and RST first in a staggered lower row. Play moves shared cables to the left. On each front, follow the number on the cap to the matching jack even where the socket moves slightly sideways for cable clearance. Black nuts receive, red nuts send. Cyan outlines reserve rear bodies, amber shows the grip and grey traces a vertical lead. The contours follow functional paths through the shared circuit diagram. They do not depict wiring.

Open the [drawing review](review.md) for the screen assumptions and the [LIMIT guide](limit.md) for Relay B. Both fronts show provisional numbers 1 to 8 in the bare, plugged and print views. The plugged view leaves the pointer off until alignment is verified. Compare at equal height using the [local harness](../panel-tools/README.md) with `--design-dir prototype/D21`. Print one sheet at 100% without fitting. Measure the 50 mm reference before testing reach.

Run from the repository root with the panel workflow dependencies.

```sh
python3 -m prototype.D21.build
python3 -m prototype.D21.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D21
```
