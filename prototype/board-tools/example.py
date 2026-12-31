"""P069-Core as a worked layout. test.py uses it. Nothing from it is committed."""
from importlib import import_module

T = import_module("prototype.board-tools.tiles")
X, Y, SWITCH = T.X, T.Y, T.SWITCH
KEY = "P069-Core"
TITLE = "Example tiles"
INTRO = "One existing version, drawn to try the tool."


def version(key, pop):
    note = T.Tile("in", "NOTE input", 19, 9, pop, "Load and series resistor in front of the clamp and follower.")
    note.net("GND", "GND")
    T.cv_input(note, "frontiNOTE", .5, ("pool.front.amp.2", 3))

    send = T.Tile("out", "TUNED and ERROR outputs", 20, 24, pop,
                  "Both outputs sense the tip behind the 1.5 kΩ limit, with 1 nF straight across the amplifier.")
    T.cv_output(send, "frontoTUNED", 0, ("pool.front.amp.2", 7), ("pool.front.amp.2", 6))
    T.cv_output(send, "frontoERROR", 12, ("pool.front.amp.2", 8), ("pool.front.amp.2", 9))

    own = T.Tile("own", "Converter reference and input scaling", 34, 30, pop,
                 "Five equal resistors make 4 V from the 5 V reference. Eight equal arms move NOTE into the "
                 "converter range, so one part value sets both.")
    own.net("GND", "GND")
    own.net("VREF", "+REF")
    own.net("NOTE", "NOTE")
    own.net("MEAN", "mean")
    for i in range(1, 5):
        own.net(f"TAP{i}", f"tap{i}")
    left = [own.part(f"average{i}", 7, 4 + 3 * i) for i in range(4)]
    right = [own.part(f"average{i + 4}", 13, 4 + 3 * i, 180) for i in range(4)]
    own.track(own.point("NOTE", 2, 4, "NOTE", "mate13.socket", "NOTE"), left[0].a)
    ref = own.point("VREF", 2, 13, "VREF", "reference.ic", 6)
    own.track(ref, left[3].a)
    own.track((4.5, 13), Y(7), left[1].a, net="VREF")
    own.track((4.5, 10), left[2].a, net="VREF")
    mean = own.point("ACQ.plus", 10, 17, "MEAN", "pathamp1", 5)
    own.track((10, 4), mean)
    for a, b in zip(left, right):
        own.track(a.b, b.b)
        own.track(b.a, X(15.5))
    ground = own.point("GND", 19, 4, "GND", "reference.ic", 4)
    own.track(right[0].a, ground)
    chain = [own.part(f"ref{i}", 5 + 6 * i, 24) for i in range(5)]
    own.track((15.5, 4), Y(20), X(chain[0].a.x), chain[0].a, net="GND")
    for a, b in zip(chain, chain[1:]):
        own.track(a.b, b.a)
    tap = own.point("V4.plus", 26, 27.5, "TAP4", "pathamp1", 3)
    own.track((26, 24), tap)
    own.track((4.5, 13), Y(15), SWITCH, X(30), Y(21), SWITCH, chain[4].b, net="VREF")
    return [note, send, own]
