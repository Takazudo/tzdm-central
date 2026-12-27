"""Count once, reload if necessary, then read the landed switch."""

V5 = {"5V": 5.25}
R10, R100, C1, C10 = "C98220", "C14675", "C163508", "C85973"
Y = "15 14 13 12 11 10 9 7".split()


def pendulum(b):
    def nand(a, c, out):
        b.job("time", "nand", a + " / " + c + " → " + out)

    def inv(a, out):
        nand(a, a, out)

    def both(a, c, out):
        nand(a, c, "n" + out)
        inv("n" + out, out)

    def delay(source, target, r, c):
        node = target + "RC"
        b.rc(target + "R", "time", r, "Schmitt delay", source + " to " + node)
        b.rc(target + "C", "time", c, "Schmitt delay", node + " to ground")
        inv(node, "n" + target)
        inv("n" + target, target)

    def register(uid, jobs):
        b.ic(
            uid,
            "time",
            "ff",
            "14 +5 V, 7 ground. /CLR,D,CLK,/PRE,Q,/Q",
            V5,
            ["1/2/3/4/5/6", "13/12/11/10/9/8"],
            jobs,
            "D and CLK low, /CLR and /PRE high, outputs open",
        )

    delay("5V", "ready", R100, "C15849")
    b.local("bleed", "time", "C47546", "discrete", "POR discharge", "1 ground, 2 5V, 3 readyRC")
    inv("RST", "nReset")
    both("ready", "nReset", "run")
    inv("CLK", "nClock")
    inv("nClock", "rise")
    delay("rise", "step", R10, C1)
    delay("rise", "land", "C114065", C10)
    b.rc("settle", "time", R100, "settling allowance", "land to settleMid")
    delay("settleMid", "send", R100, C10)
    delay("send", "end", R100, C10)
    both("rise", "nland", "blank")
    both("send", "nend", "window")
    both("window", "run", "valid")
    register(
        "motion",
        ["5V / wantR / rise / run / wentR / wentL", "run / nextTurn / land / 5V / turnParity / noTurn"],
    )
    if b.a:
        b.sense("KICK", "Rising edge inverts next travel independently of TURN", gate=True)
        delay("KICK", "kick", R10, C1)
        register("kickMemory", ["run / noKick / kick / 5V / kickParity / noKick"])
        nand("noTurn", "noKick", "nRR")
        nand("turnParity", "kickParity", "nLL")
        nand("nRR", "nLL", "wantR")
    else:
        inv("turnParity", "wantR")
    b.ic(
        "position",
        "time",
        "count",
        "16/9/4 +5 V, 8/5/3 ground, 1 PE, 10 wentR, 12/13 wentL, 15 step, 6/11/14 A/B/C, 2/7 open",
        V5,
        ["1"],
        ["binary 1–7, jam 001 or 111"],
    )
    b.ic(
        "wrap",
        "time",
        "decode",
        "16/6 +5 V, 4/5/8 ground, 1/2/3 A/B/C",
        V5,
        Y,
        ["nZero for 000 or 1000"],
        "output isolated",
    )
    delay("nZero", "notZero", "C99782", C1)
    nand("run", "notZero", "PE")
    b.ic(
        "show",
        "time",
        "decode",
        "16/6 +5 V, 4 blank, 5/8 ground, 1/2/3 A/B/C",
        V5,
        Y,
        ["Y0 open at transient zero"] + ["nS" + str(i) for i in b.lanes],
    )
    # This isolated decoder output consumes no application channel.
    alloc = b.plan["local"][-1]["allocation"]
    alloc["unused"].append(alloc["used"].pop(0))
    for k in "ABC":
        b.path("time", "hand", k, "counter bit to TURN scanner")
    b.ic(
        "turns",
        "hand",
        "scan",
        "16 5V, 6/7/8 ground, 11/10/9 A/B/C, 3 Z",
        V5,
        "14 15 12 1 5 2 4 13".split(),
        ["TURN" + str(i) for i in b.lanes],
        "Y0 ground",
    )
    for i in b.lanes:
        k = str(i)
        inv("nS" + k, "S" + k)
        b.switch(
            "TURN" + k, "Reverse on arrival at " + k, ["ON", "OFF"], "2 to Y" + k + ", 3 to +5 V, 1 open"
        )
        b.rc("throw" + k, "hand", "C114065", "down and break bias", "Y" + k + " to ground")
    b.rc("senseSeries", "hand", "C106235", "return isolation", "Z to turnSense")
    b.path("hand", "time", "turnSense", "selected 5 V contact")
    inv("turnSense", "nHit")
    inv("nHit", "hit")
    nand("hit", "noTurn", "nSet")
    nand("nHit", "turnParity", "nKeep")
    nand("nSet", "nKeep", "nextTurn")
    if b.b:
        register("catchMemory", ["run / hit / land / 5V / caught / open"])
        both("caught", "valid", "BOUNCE")
        b.event("BOUNCE", "One pulse on caught landing only")
    for side, signal in [("LEFT", "wentL"), ("RIGHT", "wentR")]:
        both(signal, "valid", side)
        b.event(side, "Pulse on move to the " + side.lower())
        cid = "extra-" + side
        b.path("time", "hand", signal, "held direction to lamp")
        b.control(
            cid,
            "hand",
            "Last travel " + side,
            "red indicator",
            "RIGHT after reset",
            "2.2 kΩ series",
            lamp="Steady until direction changes",
        )
        b.controls[cid].update(
            label=side[0],
            priority="glance",
            reason="Read the last move while both direction jacks are patched",
        )
        b.local(
            cid,
            "hand",
            "C5360599",
            "front",
            "indicator",
            "1 cathode ground, 2 anode via " + side + " resistor",
            control=cid,
        )
        b.rc(side + "Lamp", "hand", "C114662", "direction current", signal + " to " + cid + " anode")
