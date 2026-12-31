# Real quantizers next to these five

Makers' own pages, read on 2026-12-31. They show what players already have. None of them is evidence for a part or a rating, and no circuit or panel was copied. I did not hear or touch these modules.

| Module | What its maker describes | What stays open for us |
| --- | --- | --- |
| [Instruō harmonàig](https://www.instruomodular.com/product/harmonaig/) | A quantizer with a keyboard that gives four chord tones. Chord quality is automatic, manual or by CV. Four user voicings, inversion and voicing by CV | Voicings are stored shapes that one selects. No fader opens a chord one voice at a time |
| [Doepfer A-156](https://doepfer.de/a156.htm) | Two quantizers. The second can use major and minor scales, major and minor chords, or root and fifth, with sixth or seventh. An empty trigger jack means continuous operation. A trigger output fires at each new step | Scale or chord is a switch. Nothing lies between them, and the chord does not follow a second voltage |
| [Ornament and Crime, Harrington 1200](https://ornament-and-cri.me/user-manual-v1_3/) | Triads change by the P, L and R steps of neo-Riemannian theory, each with its own trigger input. Root on output A, triad on B, C and D. TR1 resets and has priority. Inversion from a menu and a CV | The player triggers a transformation, not a chord. The next chord cannot be named by a bass sequence |
| [Intellijel Scales](https://intellijel.com/shop/eurorack/scales/) | Two channels in a user-defined scale. SHIFT makes a second voice at an interval inside the scale. Can be locked to a trigger | One harmony voice in parallel. The interval is a number, and there is no judgement of what two free inputs sound like together |

## What each study does differently

* **P151 Open Triad** against harmonàig: only thirds of the key, no chord qualities to choose. In return one fader opens the chord by one voice per zone and always in the same order. The hand learns it like a drawbar.
* **P152 Chord Magnet** against the A-156: the way from scale to chord is a continuous fader instead of a switch. The chord moves with its own input, so a melody can follow a progression. MOVE fires only when the melody note has changed, which is the idea of the A-156 trigger output applied to one voice.
* **P153 Short Steps** against Harrington 1200: P, L and R also move few voices by small steps, but the player has to think in transformations. Here a root arrives from any sequencer, and the module looks for the short way. The priority of RESET over TRIG follows the same reasoning as TR1 there.
* **P154 Parallel Degrees** against Scales: three voices with one fader each, all visible at the same time. SHIFT in version B moves the root and every voice together.
* **P155 Sweet Second** has no direct model on these pages. It takes two free melodies and corrects the second one against the first. A list of intervals per zone replaces the choice of a scale.

## Taken over because players know it

* An empty TRIG jack means free running, as on the A-156.
* 1 V per octave with C at 0 V.
* Rising edges take a new note. Changes of the dials wait for the edge while a trigger is patched.

## Gaps

* The harmonàig manual is a separate PDF and was not read. Its range and timing are therefore not compared.
* The makers give no figures for the border between two notes, so 0.1 semitone of credit is our own choice.
* The search was not complete. A module that does the same as P155 may exist.
