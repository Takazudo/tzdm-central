# Drawing review · Carbon through Glasshouse

Author review of `7b4bc3eeb2aaa871f3039916a7c5a597c9712359`. The base is `04e8a20ebdd330ea9a5242ea98079d0d791029df` with C23 at `5d49a35d941687af44db0f770dfcba24210dd523`. Independent inspection and physical tests remain open.

## What to look for

The [width ledger](choices.md) links both candidates for each row. Each version also lists the limiting pairs, required and actual distances, front counts, narrower trials and signal diagram. The two numbers below give the smallest distance in mm from any printed control or state name to the union of vertical Ø4 cords. Run `python3 -m prototype.D23.test` for the nearest names. These distances exclude cord movement, shadows and finger occlusion.

| Version | Compact | Play | Observed in the paired drawings and the next physical check |
| --- | --- | --- | --- |
| P111-Core | NOW 0.1896 | NOW 1.2216 | The lower pair now sits between source leads. The red outputs read horizontally in Compact and vertically in Play. Check the second gain with both leads pulled upwards. |
| P111-A | NOW 0.1896 | NOW 1.2216 | Four KEEP/REC openings move from the top to between the gains and sources. Try returning KEEP2 to REC without contacting GAIN2 at its lower end. |
| P111-B | NOW 0.1896 | NOW 1.2216 | The third red nut terminates the reply group in both. Identify DIFF by name before fitting the signed destination. |
| P112-Core | COPY 0.2716 | COPY 0.8556 | All five INK/HOLD pairs read in the same order above or below their value tracks. Check a low V4 with a finger on the lever. |
| P112-A | COPY 0.2716 | COPY 0.8556 | WIPE and PEN have black nuts. WIPE sits beyond PEN in both reading directions. Try a single-cell restore without lifting RST. |
| P112-B | COPY 0.2716 | COPY 0.8556 | The longer WROTE fits right of COPY or below it. The wider gap beside V1 separates the Play labels. Check an accent lead pulled toward COPY. |
| P113-Core | LOAD 0.2412 | LOAD 0.9372 | The lower input is centred in a gap between CELL cords. Pull LOAD first and check whether it brings a tap out with it. |
| P113-A | LOAD 0.2412 | LOAD 0.9372 | DRY sits beside reset in Compact and below it in Play. Verify that reaching for a drain does not disturb the running clock. |
| P113-B | LOAD 0.2412 | MEAN 0.5940 | The additional red socket has its own row above READ in Compact. It breaks up the input column in Play. Check that a player can distinguish the average from the scan when the leads bend. |
| P114-Core | LOOP 0.3700 | HOLD 0.8760 | DUB3 lies between two equal pitches with the monitor leads below. Check all three fingers together with the centre at zero. |
| P114-A | LOOP 0.3700 | UNDO 0.6468 | Widening CLK–RST from 12 to 14 mm moved their leads off the ends of UNDO. The earlier nearest distance was 0.0628 mm. Test recall with both clocks dressed inward. |
| P114-B | LOOP 0.3700 | HOLD 0.8760 | The single ODD/ALL lever moves from below lane three to above lane one. Watch the centre finger when changing the policy on Compact. |
| P115-Core | SCAN 0.2682 | SCAN 0.7932 | The four hold outputs form a separate red row from the scan and close pair. Check H2 and H3 against their lamps at opposite stops. |
| P115-A | SCAN 0.2682 | SCAN 0.7932 | LAG sits over the centre or beyond the right edge of the bank. Play leaves 0.5 mm grip clearance to OPEN4. Check the upper pinch in Compact and the outside neighbour in Play. |
| P115-B | SCAN 0.2682 | SCAN 0.7932 | AIR extends the shared output group past SHUT. Verify the gap between motion gates with a fast observer and follow the correct red lead back. |

## Comparison method

The first compressed four-track sketch left some legends between two possible sockets. The next version moved the bottom sockets under their own names. In the screen for Patina, evenly spaced leads clipped LOAD and MEAN. Spreading the gaps according to the ink widths left the grip spacing intact. The CLK and RST legends still read to the upper right of their jacks. Reject the grouping if the staggered rows cause a wrong patch.

I compared all thirty plugged, bare, cutout and print views in Chromium 156.0.8078.79. The same metal path appears in each view. The bare, plugged and sheet versions share the ink path. The cutout removes it. Each sheet shows its own 50 mm line. The fifteen C23 records match the mapped roles, 205 instances, lamp meanings, state order and both sets of names. All 30 generator checks returned no errors. These checks cannot identify a reversed physical switch, prove pin fit or verify an electrical response.

At `/compare/` I used each P111–P115 key with Core, A and B against the fifteen 3U references. I expected a 514 px panel height at 4 px/mm and 600 px sheets in screen mode. The desktop sweep matched all four views. All fifteen plugged pairs matched at 1440 × 900 and 390 × 844 in light and dark. The focused rail scrolled independently of the page. No names triggered a vertical cable warning. The synthetic P106 case did hide the six G labels in Compact, as intended for that regression. The synthetic P001, P061, P106 and P130 checks also covered reload, keyboard focus, the 50 mm vector reference, print mode and return from `/docs/panels/` and `/docs/project/`.

The measured sheet geometry is digital. A printed ruler, real lead set, populated neighbours, switching clearance and all bench results remain on hold.

## Playing guide in Graphite

I built the five studies in a disposable copy with the existing site registration, record projection, static guide and viewer. This was a focused route test with independent group validation. The collection remains incomplete. No route registration or style changed in the checkout.

* At `/docs/prototype/` I expected five instruments. I found five. In light and dark at 1440 × 900 and 390 × 844 I opened `p111/` through `p115/` with `?variant=A&layout=Play&view=plugged&scale=4`. Both drawings reached 514 px tall. Switching to all variants, B, Compact and cutouts yielded three images. Reload retained B and cutouts. Switching to Core and plugged restored the overlays.
* At 800 × 900 the Glasshouse A pair used the full stage above the notes. At 801 × 900 it occupied a narrower scrolling area beside the notes. The same switch worked in both themes. The page had zero horizontal overflow in all 56 captures. The first comparison used the light Graphite foreground (58, 65, 70) over (242, 243, 242). Dark used (211, 213, 217) over (36, 38, 41). On the phone the slider row stayed at scale while the report moved below it.
* On the dark phone I tested no matches and reset, then selected Carbon Core. Filtering to 15 HP exposed Carbon A Play. Choosing that replaced Core. Adding Glasshouse A Compact yielded two instruments, 24 HP and 408 proposed fitted parts. Reload kept all 408 unresolved. CSV and JSON matched 219 and 189. Comparing, removing Carbon and clearing left zero. Searching C5830005 and returning via the component link restored the Glasshouse A knob. Opening Carbon through the mobile sidebar worked. Simulated missing drawing, missing detail and missing index responses showed three separate unavailable states.
* All 120 projected drawings matched the input SVGs byte for byte. All 3,092 proposed CSV instances across alternatives retained HOLD and NOT RUN. The projected source URLs excluded private evidence paths. See the [circuit handoff](../C23/README.md) for reversed tracks and the fourth lamp parked before the first analog visit. On Patina, high means faster loss, so the high track end faces ground. Do not infer an increasing wiper voltage from upward motion.
