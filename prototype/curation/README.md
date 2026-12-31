# Which gesture would you miss?

Try the five studies below as a paper rehearsal. Draw a sound, decide when it changes, narrow the part you hear, accent it with a flick and cue a different order for the next bar. This is a set of listening questions. It assumes outside clocks, voices and monitoring as needed. Every instrument remains a proposal on **physical hold**. No hardware, finger, paper scale or listening test has run.

## First pass · 54 HP

The widths are the reviewed Compact and Play alternatives. Use the first width for the total. The parts columns count distinct identity leads in one version. Open lines count groups of proposed parts with any evidence gap. A familiar part can still have an open line.

| Study | HP | Matched / new | Open lines | What to try first |
| --- | --- | --- | --- | --- |
| [Drawn Cycle](../D06/P028-Core/README.md) | 14 / 20 | 53 / 1 | 173 | Trace one crest through heights 3–5. A false break in the row would turn a shape into two unrelated gestures. Check the SN74HC148DR candidate and trace the address at a binary carry. |
| [Dwell Steps](../D01/P001-Core/README.md) | 10 / 16 | 51 / 0 | 97 | Give the first two levels the same height. Tap out 1, 2, 1, 4 clocks and move the last length after entry. A mid-step change would undermine the whole idea. |
| [Moving Pass Window](../D08/P037-Core/README.md) | 8 / 9 | 28 / 0 | 29 | Cross LOW and HIGH with both modulation leads fitted. BAND fades and REST carries the dry signal minus BAND. At the shared corner frequency, the [proposed response](../C08/P037-Core.md) leaves 1/2 of the input amplitude at shallow SLOPE and 1/4 at steep SLOPE. One identity line still needs reconciliation, the SSI2164S-TU order route. |
| [Fader Velocity](../D13/P061-Core/README.md) | 8 / 12 | 24 / 0 | 100 | Trace a slow rise and a fast fall, then mark the expected pulses. Start here because a single stroke tests position, speed and direction. Contact noise could imitate an attack. |
| [Rank A](../D22/P106-A/README.md) | 14 / 20 | 46 / 0 | 121 | Reorder six cards behind a freeze cue, leaving twelve lane leads in place. Reveal the new order on a downbeat. A partial update or a lost trigger column would spoil the fill. |

Rank A earns more space than a four-note arpeggio because the performer can prepare the next order without changing the current one. Drawn Cycle adds an unfamiliar encoder to ask a question none of the others answer about drawing the source itself. If the purpose is a quick tactile check, start with Fader Velocity before taking on the selector timing and denser banks.

### When space or unfamiliar parts decide

- **19 HP for a player with voices already patched.** [Downbeat Request](../D05/P022-Core/README.md) at 6 HP gives the free hand a cue. [Pitch Mirror](../D13/P065-Core/README.md) at 6 HP supplies contrary motion. [Two-finger Spread](../D13/P062-Core/README.md) at 7 HP lets two fingers exchange the lead. If a cable catches ARM or the fingers must lift, drop the cue and try Spread Play at 11 HP. The remaining pair uses 17 HP.
- **34 HP with no new candidate identities or ambiguous identity lines.** Keep Dwell Steps and Fader Velocity. Add [Reverse Reply](../D04/P020-Core/README.md) and [Voltage Terraces](../D08/P039-Core/README.md), both 8 HP. Supply the source externally. Reverse Reply trades waveform selection for event timing and Terraces exposes discarded detail. Trace an early bar and a slow threshold crossing first. Even these four have 97, 100, 92 and 33 open lines respectively. No common part count is an assembly commitment.

## Similar hands, different music

| Pair | How to choose | Where the changes lead |
| --- | --- | --- |
| [P006](../D02/P006-Core/README.md) and [P106](../D22/P106-Core/README.md) | Swap two heights halfway through a lap. In 9 HP the first sorts four pitches. In 14 HP the second moves six sources while each keeps its own trigger. Choose by whether pitch or identity should move. | Try P006-A for opposing voices. Compare P006-B’s external chord with P106 before duplicating the sort. P106-A postpones the change and P106-B uses rank height for accents. |
| [P007](../D02/P007-Core/README.md) and [P111](../D23/P111-Core/README.md) | Put a short peak *between* clock edges. Both use 9 HP. Peak Loop should remember the peak and Carbon should sample the visit. Compare that difference before treating either as a replacement. | P007-A measures time above threshold and B contrasts the live sound. P111-A protects selected memories and B exposes signed change. Carbon adds ADS8689IPWR and DAC80502DRXR candidates. |
| [P008](../D02/P008-Core/README.md) and [P126](../D26/P126-Core/README.md) | Trace four moves from home. Fork Map changes stride with a live threshold in 11 HP. Pendulum changes direction at a marked landing in 16 HP. Try adjacent turns and look for a trapped pair. | P008-A closes the decision loop and B offers a forced return. P126-A interrupts direction and B accents the turn separately. The latter two need a clear distinction between a wrap and a marked turn. |

**A case for waiting.** [Hem](../C22/P110-Core.md) can join sounds across a beat, yet two requested starts can coincide on one NEXT output. Draw the events at a cut followed by a full-length fade. A single rising edge cannot count both. Keep Core, LOCK and PAIR on editorial hold until that timing requirement has an explicit resolution. Retain all six fronts.

## Read the full comparison

[Choices](choices.tsv) gives a nearest study and three separately authored decisions per row. **Advance** means include in a next rehearsal. **Develop further** means resolve a specific uncertainty first. **Combine** means try the linked idea in the same comparison while preserving both identities. **Hold** means a named obstacle currently outweighs the musical benefit. An editorial advance never lifts the physical hold.

[Panel lessons](lessons.md) explain when to move a bank, change sides or widen. The [three shortlists](sets.json) keep their listening questions, keys and HP budgets. For a different version use its own population, cable path and uncertainty. A and B each start from Core.

### Reproduce the comparison

Run from the repository root with Python 3.10 or later. Choose unused destinations outside the checkout for the two optional outputs.

```sh
python3 prototype/curation/check.py
python3 prototype/curation/test.py
python3 prototype/curation/check.py --export "$PRIVATE_DIR/decisions.json"
python3 prototype/curation/sheets.py "$PRIVATE_DIR/sheets"
```

Open the private index and follow a study or its relative. Each offline sheet shows five reference fronts and six plugged proposals at 3 px/mm. Scroll each bank horizontally on a narrow display. For physical scale use the individual design's print SVG at 100% and measure the 50 mm reference first. Use paper fingers and mock leads to rehearse the movement. Trace events or signal bounds on a separate line. The later circuit criterion remains untested. Keep these sheets out of the site.

For site integration call `prototype.curation.check.projection()` or consume the identical JSON export. Join `decisions` by version key and `relative` by study ID. Use each set's `choices` keys to resolve versions. Display the editorial decision beside its reason, `difficulty`, `cables` and proposed `nextTest`. Keep the persistent physical hold visible. Pair this subset with the full validated circuit and design records for the actual control changes, alternative cable route, bill of materials and individual source gaps. It contains no local links or sheets.

- `reuseCandidates` counts unique manufacturer, full MPN, package and C-code matches in the central inventory or usage records for proposed JLCPCB or LCSC lines. Verify assigned role, suffix, rating and source independently before reuse.
- `newCandidates` counts distinct complete supplier identities with a manufacturer and MPN pair absent from those baselines. `newParts` lists their distinct MPNs. `unresolvedLines` counts incomplete lines and familiar pairs without an exact match, including different packages or routes. These are comparison leads. No equivalence, availability or price is implied.
- `nonstandardLines` includes unresolved routes and all routes other than standard. `openLines` counts any gap once per line. Counts can overlap. `fitted` is a proposed instance count and `packagesWithChannels` counts channel records. Read both alongside the actual failure mode. A single badly timed edge can matter more than a hundred familiar passives.

The focused check validates the join and document links. Run the [full group checks](../README.md) separately for panel regeneration and circuit validation.

## Ten strikes and returns

For a paper rehearsal at 150 BPM mark every 400 ms. Give [Bloom](../D27/P131-Core/README.md) a longer TAIL, then stretch FALL on [Drop](../D27/P132-Core/README.md) at the same final pitch. Neither schedules the release answer of [P076](../C16/P076-Core.md). Sweep the two skins of [Pair](../D27/P133-Core/README.md) against the noise balance of [Snap](../D27/P134-Core/README.md). Both start the wires from the strike, unlike the crest-driven [P077](../C16/P077-Core.md).

Draw the interval between two [bell](../D27/P135-Core/README.md) phases. Spread [six free phases](../D28/P136-Core/README.md) and interrupt OH with CH. Repeat on [two windows](../D28/P137-Core/README.md) and shorten START travel before blaming the decay. On [Ride](../D28/P138-Core/README.md) move BELL while keeping the address fixed. See the [strike sources](../C27/history.md) and [metal and return sources](../C28/traces.md) for the boundaries of each comparison.

Take either kick into [Grid](../D28/P139-Core/README.md) and [Press](../D28/P140-Core/README.md) in turn. At DIV 1/8 mark the delay at 200 ms and the room swell later. Under KEY EXT compare an offbeat SC through the envelope follower with an independent CV ramp. Half DUCK at full key removes 12 dB from the entire wet return. Leave the dry trace alone before COMP. Compare [P091](../C19/P091-Core.md) for repeat steering, [P092](../C19/P092-Core.md) for a spring cut and [P095](../C19/P095-Core.md) for early taps alone. These exercises leave the three set budgets unchanged.

## Thirty ways to land

Send one slow triangle on paper through [Twelve Doors](../D29/P141-Core/README.md), [Leaning Snap](../D29/P143-Core/README.md) and [Slope Runner](../D32/P156-Core/README.md). Mark every note change. The first moves the notes, the second moves the moment and the third fills the space between two notes. If the marks of two studies agree everywhere, keep only one of them in the rehearsal.

Then put notes aside. Draw a gate 40 ms after the beat and let [Grid Pull](../D33/P161-Core/README.md) carry it part of the way to the next line. On [Length Ruler](../D33/P165-Core/README.md) the same gate keeps its start and changes its end. [Decibel Steps](../D34/P169-Core/README.md) and [Scale Sweep](../D34/P170-Core/README.md) use steps for loudness and for a filter, so compare them by ear and not by pitch. The three set budgets stay unchanged.
