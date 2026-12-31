# PCB tiles for prototype circuits

This tool draws small routed tiles for a part of a prototype circuit with [zudo-pcb-gen](https://github.com/Takazudo/zudo-pcb-gen/tree/50c0b4ade712a6cbda04be6f52edb3fbbc8f4893). The layout is made by hand. Values, order codes and nets come from the fitted CSV of the circuit group. **Physical work is on hold. Hardware tests are NOT RUN.** A tile is not a finished PCB.

The pinned generator can draw resistors, capacitors and test points. It has no chips, diodes, jacks, potentiometers, headers or inductors. A pin of such a part appears as a test point, and the group's README says how many fitted parts are not drawn.

## What a version needs

| Tile | Content |
| --- | --- |
| `in` | One input that matters for this instrument: load, series resistor and the parts around them |
| `out` | One output with its limit and feedback |
| `own…` | The part that makes this version different. For A and B it holds parts that Core does not have. `check.py` refuses a tile with only Core parts |

More tiles are fine. If a version has no resistor or capacitor of its own, give the reason in `NO_OWN` and draw no `own` tile. Do not add a part to the circuit just to fill a tile.

## Write a layout

A group is a folder `prototype/B29/` with one hand-written file, `layout.py`. Everything else in the folder is generated.

```python
from importlib import import_module

T = import_module("prototype.board-tools.tiles")
X, Y, SWITCH = T.X, T.Y, T.SWITCH
TITLE = "PCB tiles, P141 to P145"
INTRO = "What this group draws, and what a reader should look at."
NO_OWN = {}                       # {"P141-B": "why there is nothing of its own to draw"}


def version(key, pop):            # pop is the fitted CSV, by instance name
    tile = T.Tile("own", "Ladder", 30, 20, pop, "One sentence on what the picture shows.")
    ...
    return [note, send, tile]
```

[example.py](example.py) is a complete version with 21 parts on three tiles. Start from it.

| Call | Meaning |
| --- | --- |
| `Tile(id, title, width, height, pop, note)` | Sizes in mm. The origin is the top left corner, x to the right, y down |
| `tile.net("VREF", "+REF")` | Names a net and the CSV ends that it carries |
| `tile.net("SUM", "sum", "amp1/minus", because="…")` | Two CSV names on one net. Give the reason, because the CSV does not say so |
| `tile.part("ladder1", x, y, 90)` | Places a fitted resistor or capacitor. Returns pads `.a` and `.b` in the order of the CSV `terminals` field. At 0 degrees `.a` is left |
| `tile.point("SUM", x, y, "SUM", "pool.front.amp.2", 6)` | Test point for one pin of a fitted part that has no drawing |
| `tile.track(a, X(12), b)` | Copper through pads, `(x, y)`, `X(x)`, `Y(y)` and `SWITCH`. Straight lines only. `SWITCH` drops a via and changes the layer. Pass `net=` if no pad is in the path |
| `cv_input`, `gate_input`, `cv_output`, `audio_output` | Finished rows for the standard [circuit recipes](../circuit-tools/README.md). The call must be named like `frontiNOTE` or `frontoCV`, because the net names are cut from it |
| `bus(tile, pad, …)` | Joins pads in one column on the back |

Rules that the tool enforces:

* The `terminals` field of every resistor and capacitor in the CSV reads `A to B`, optionally followed by ` · note`. Ends of a recipe part belong to that call and are written `frontiNOTE/tip`. Rails and ground have one name on the whole tile. Local names stand alone, so use the same local name for the same net.
* At most 32 parts and 32 nets on one tile. Test points count. Split the tile if it needs more.
* Every net has at least two terminals. Add a test point where a net leaves the tile.
* An ID has at most 32 characters with the tile name in front. Pass `id=` for a long instance name. A net and a part need different names, in lower case too.
* Foreign copper stays 0.2 mm apart, copper stays 0.3 mm from the edge. Tracks are 0.3 mm. These are choices for these drawings, not fabrication rules.
* Each tile fits the board of the narrower front, and all tiles of a version together need less area than that board. The tool does not arrange them. This needs the group's D records.
* A pin of a chip stands for the same net on every tile. For an amplifier the net must also match its slot in the CSV, for example `8/9/10` with `VCF from + GND and − scaleMinus`.

## Commands

The generator is a separate checkout, outside this repository. It has no release, so use exactly this commit.

```sh
git clone https://github.com/Takazudo/zudo-pcb-gen.git "$ZPG"
git -C "$ZPG" checkout 50c0b4ade712a6cbda04be6f52edb3fbbc8f4893
npm --prefix "$ZPG" ci --ignore-scripts

python3 prototype/board-tools/build.py B29              # sources only, fast, while you draw
python3 prototype/board-tools/build.py B29 --zpg "$ZPG" # sources, views and receipt
python3 prototype/board-tools/check.py B29              # independent check, no generator needed
python3 prototype/board-tools/build.py B29 --check --zpg "$ZPG"
CHROMIUM=/path/to/chromium node prototype/board-tools/show.mjs "$ZPG" prototype/B29 "$(mktemp -d)/show"
python3 prototype/board-tools/test.py --zpg "$ZPG"      # tests of this tool
```

`show.mjs` opens every tile in the generator's own viewer and writes one screenshot per version. Look at all of them. Keep them outside Git.

## Files of a group

| File | Content |
| --- | --- |
| `layout.py` | The hand layout |
| `P141-Core/zpg.json`, `circuits/`, `boards/` | The generator project |
| `P141-Core/map.json` | Which fitted part or pin each drawn item stands for, and why joined names are one net |
| `P141-Core/view.json` | The generator's portable view of the project |
| `receipt.json` | Generator commit, and hashes that tie each view to its sources |
| `README.md` | Tiles, drawn and fitted counts, missing parts |

Changing the circuit CSV makes the tiles stale. `check.py` then fails until you build again.

## What the checks do not find

* A wrong pin number that exists on that part. The checker only knows that the pin is named in the CSV. Read each test point against the datasheet pin table.
* A bad layout. Nothing here judges loops, return paths, heat or noise.
* The real land pattern. The generator uses one synthetic land for 0402 and 0603, one for larger resistors, and one for every capacitor.
