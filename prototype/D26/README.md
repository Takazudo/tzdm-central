# Travel · five ways to interrupt a row

[Compare all fifteen versions](choices.md) · [Scale and cable review](review.md) · [Signal and part evidence](../C26/evidence.md) · [Control register](../C26/interfaces.csv)

**Proposed 3U fronts on physical hold.** Each listening exercise predicts an outcome. Use one matching C26 population for either arrangement. All listening, paper, hand, mechanical and electrical checks remain to be performed.

| Musical question | Start with | Set before the take | While the row plays |
| --- | --- | --- | --- |
| Can I pull one wall away? | [Pendulum](P126-Core/README.md) | Two pitches for the turnarounds | Release one TURN and watch L and R over the wrap |
| Can I go back to the note I owe? | [Bookmark](P127-Core/README.md) | Six pitches and a solo destination | Exchange HOME switches, then call and return |
| Can I slow down without shortening a note? | [Treadle](P128-Core/README.md) | Clock source, RATE and WIDTH | Sweep FOOT through rest while holding WIDTH and moving V5 |
| Can a pitch wait for a particular lap? | [Remainder](P129-Core/README.md) | Five division counts and voltages | Move STEP3 one band while watching its neighbours |
| Can two loops trade a note? | [Cut Map](P130-Core/README.md) | Two breaks around a short span | Move a boundary with SEL and LAST patched |

Start each proposed comparison with CLK low, rails settled for 500 ms and a reset as specified by the matching diagram. Use low impedance sources and one high impedance destination per output. Use only the documented voltage and load ranges. Start slowly so each lamp and event is distinct. A red fader marks the selected address even when its voltage is zero. Use a separate voice or indicator for each pulse. The plugged drawings show the possible motions and lamp positions together. They do not simulate an active step.

## Which hand gets the column?

Keep an uninterrupted pitch row like MIX4. Follow SEL-V's pairing and VCF's depth-to-CV alignment when a change belongs to one note. TURN up means ON, down OFF. HOME up means IN, down OUT. STEP turns clockwise from 1 to 5. On Treadle, separate RATE and WIDTH across the bank like AR's opposed time controls. Neither dial has a signed centre. The bipolar motion belongs at the FOOT input.

**Reuse this rule only when one control owns one address.** For a transition, place the control halfway between the two tracks. Try the wrong rule on Cut Map. A CUT4 centred on V4 invites the player to read it as a mute or the start of a new phrase. In fact, V4 still plays and then the span ends. Move the lever from gap 3 to gap 4, with CUT5 raised, to give the left span V4. Up means CUT and down JOIN. The eighth end is fixed. REV in B changes order for the whole span and belongs outside the seven gaps.

Play uses a left stack like SH with timing at the top and a clear right hand from below. Compact moves sockets down to preserve the full bank at smaller widths. CLK and RST start a separate patch group. On the two-tier decks, connect the lower sockets first and drop the upper leads between them. Reject a cable that rests on a lever, hides the next command or changes an end note. Try right-angle plugs and stiff leads separately. A straight hanging cord can cross the footer even when every port name stays clear.

## Width and touch

Follow the [shared measurement method](../panel-tools/README.md) and the [panel dimensions](../../doc/src/content/docs/architecture/dimensions.mdx). Each comparison gives the body-area bound, every narrower trial up to the choice, the source of the width and the limiting pair in both arrangements. Read a failed column check on a compressed socket row as two axes less than 9.5 mm apart horizontally. They cannot share that height. Changing the deck could change the result.

For a straight bank reserve at least 5.55 mm at each end for a finger against a flush neighbour, plus 11.1 mm per interval. That suggests 77.7, 66.6, 55.5 and 88.8 mm for Pendulum, Bookmark, Treadle and Cut Map respectively. At one HP less the available widths would be 75.8, 65.64, 55.48 and 85.96 mm. Treadle misses even this optimistic test by 0.02 mm. MIX4's 9.6 mm pitch has zero worst-case body clearance and needs Ø9 plugs. No such exception is assumed here.

Remainder reserves 10 mm on each side for the numbered bank. Four intervals plus that reserve take 64.4 mm against 60.6 at 12 HP. A and B need seven plugs in one row. At Ø10 plus 0.1 mm separation and 0.05 mm at each edge, 70.7 mm is needed against 65.64 at 13 HP. At 14 HP the outer centres are 5.1 mm from the edge and plug spacing is 10.1 mm. Try insertion in both orders. Choose Play if plug shoulders or a crossing lead impede the grip. These are choices among the tested arrangements only.

### Remainder numbers

Use the **numbered** bare, plugged and print links on all three Remainder comparisons. The ordinary shared views preserve the unmarked master. The cut is identical. The five continuous PTV09A-4025F-B104 controls have no mechanical index. Assuming a 300° sweep centred vertically, the proposed 2.4 mm Jost Bold digits lie at radius 8.75 mm, from −120° to +120° at 60° intervals. Read after releasing the dial. Check the electrical span, pointer alignment and 1% hysteresis on both sides of each threshold before crediting a setting.

[Scale checks](scale.py) test all 25 outlines against the other numbers, controls, legends, title, screws, cable paths and edge. They preserve the original names when clearing the contours around each digit. The ordinary shared renderer has no STEP profile here. Hold the marked site comparison until the common renderer can include these marks for all six fronts, recompute the narrower trials with ink and verify the results.

## Mechanical assumptions

Use a grounded 1.5 mm black anodized panel 128.5 mm high with one white print, the master logo and contours, 0.6 mm edge allowance and 0.15 mm minimum feature. Use the master's normal 2.4 mm lettering and its switch and lamp sizes. Input nuts are black and output nuts red. Allow the full Ø6 screw-head sweep, asymmetric rear bodies and 0.05 mm registration per part. The 10 mm front setback and typical 109.8 mm usable height are assumptions. The support check uses the spread of jack shoulders. Verify grounding through the finish, flex at the far end under simultaneous fingers, stack clearance, rail and slot tolerances and real assembly depth separately.

The PTL30 tracks alternate ends. Up increases voltage. Odd tracks have 3 high and 1 low, even tracks reverse them, 2 stays the wiper, B is positive, E negative and L open. Test the full 30.5 mm stroke and 6.6 mm foot in a 3 × 38 mm slot. No small shaft sits below a slider here. Retain 28.7 mm midpoint separation if adding one. Check both ±3.2 mm lever extremes, Ø12 knob rotation with 9 mm pinch radius, Ø10 plugs, 13.68 mm minimum vertical jack pitch and Ø4 cable drape. A 105 mm two-finger span is a trial assumption. Repeat with different hands before crediting it.

## Reproduce

Use the repository's pinned panel tools from the project root. The first command regenerates only Travel. The remaining commands read the proposal, compare the front roles and quantities, replay motion and cable checks, reproduce the numbered views and validate the master drawings.

```sh
python3 -m prototype.D26.build
python3 -m prototype.D26.test
python3 prototype/panel-tools/test.py
python3 prototype/shared/check.py --design D26
```
