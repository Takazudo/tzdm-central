# Three makers move time, but none of them does these five things

Pages opened on 2026-12-31. Only what the makers write is used here. No module was heard or measured.

| Real module | What its maker describes | What is different here |
| --- | --- | --- |
| [Barton BMC028 Live Rhythm Quantizer](https://bartonmusicalcircuits.com/lrq/), [manual of 1-7-2015](https://bartonmusicalcircuits.com/lrq/documentation.pdf), page 1 | EARLY and LATE knobs cut the time around each clock into three windows. A switch per window passes a hit, ignores it, or delays it to the next clock. It works with triggers and treats a gate as a trigger. | P161 keeps the length of the gate and can move it only part of the way. P162 delays to swung lines inside the clock, not only to the clock. P162-B has one late window that grows with the gap and tells the player with MISS. |
| [4ms Shuffling Clock Multiplier Plus, manual 1.0a of 13 September 2022](https://4mscompany.com/media/SCMPLUS/manual/SCM-plus-manual-1.0.pdf), pages 3 to 5 | Multiplies a clock. SLIP makes chosen beats late, SHUFFLE chooses which ones, SKIP drops beats. Its counter starts again on every clock. | It makes beats and takes no hits. P162 has the late line too, but its use is to catch hits from outside. The pair of P162 can also be two clocks long, which a counter that restarts on every clock cannot do. |
| [Mutable Instruments Tides (2018) manual](https://pichenette.readthedocs.io/en/latest/modules/tides_2018/manual/) | With a clock patched, FREQUENCY becomes a ratio of that clock. | P164 stays a free beat between the ratios. The lock has a width that the player sets, down to none, and TRUE shows when it holds. P164-B gives the ratio as a pitch. |
| [Mutable Instruments Grids manual](https://pichenette.readthedocs.io/en/latest/modules/grids/manual/) | Drum patterns from a map. Swing works with the internal clock only. | P162 predicts the late line from the last period, so swing works with an outside clock. The price is an error in the first clock after a tempo change, which P162 states. |

## What this changed in the circuits

* Barton's DELAY sends a hit to the next clock only. That is PULL at 100 % and DIV at 1. The musical reason for P161 is therefore the middle of the fader, and the front must make the middle easy to hold.
* 4ms starts its counter again on every clock. P162 and P161 do the same for the phase, but keep counting clocks, so a pair or a line can be longer than one clock.
* Grids has no swing with an outside clock. This is the reason to write down the prediction error and to test the early clock first.

## Gaps

* No maker's page was opened for a module that records live hits and changes how tight it plays them, as P163 does. Samplers and computers do this. No claim is made that P163 is the first.
* No maker's page was opened for a module that rounds the length of a gate, as P165 does. [Trigger Buffer by ML Modules](https://library.vcvrack.com/ML_modules/TrigBuf) is software that holds a trigger until a clock comes, which moves the start and not the end.
