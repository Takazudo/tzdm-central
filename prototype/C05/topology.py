"""Separate signal paths for timestamped events, queued beats and held majorities."""

from parts import Ledger, ROLES, R1, R4, R10, R20, R51, R100, R1M, C1, C10, C100, C1U


class Instrument(Ledger):
    def front(self, c, b, action, span, normal, load, states=()):
        self.controls.append(
            dict(
                id=c,
                label=c[1:],
                role=ROLES[c[0]],
                role_alias=None,
                reason=None,
                block=b,
                function=action,
                range=span,
                normal=normal,
                load=load,
                states=list(states),
                lamp=(
                    "Red intensity follows upward setting, independent of event state"
                    if c.startswith("s")
                    else None
                ),
                centre_zero=False,
                priority=(
                    "patch"
                    if c[0] in "io"
                    else "setup" if c.startswith("tKEY") else "secondary" if c[0] == "k" else "live"
                ),
            )
        )

    def pin(self, gpio, signal, role):
        self.pins.append((gpio, signal, role))

    def receiver(self, s, job, index):
        c = "i" + s
        if s == "PASS":
            self.call("input", "send", c, control=c)
            self.front(c, "send", job, "±5 V audio, DC coupled", "0 V", "1 MΩ, source ≤1 kΩ")
            return
        self.call("gate", "receive", c, control=c)
        self.front(
            c,
            "receive",
            job,
            "Low 0–0.5 V, high 3–8 V",
            "0 V",
            "100 kΩ shunt plus 100 kΩ series and 1 MΩ feedback, source ≤100 Ω",
        )
        if self.cpu:
            for n, code, start, end in [
                ("top", R20, s + " collector", s + " pad"),
                ("mid", R20, s + " pad", s + " knee"),
                ("foot", R10, s + " knee", "GND"),
            ]:
                self.rc(s + n, "receive", code, "5 V logic attenuation", start + " to " + end)
            self.add(
                s + "Clamp",
                "engine",
                "C47546",
                "discrete",
                "pad clamp",
                "1 GND 2 3V2 3 " + s + " pad",
            )
            self.pin(index, s, "A3/A4 only · Schmitt input, output disabled, no pulls after reset")
        self.path(
            "receive",
            "engine" if self.cpu else "decision",
            s,
            "conditioned edge or level, "
            + ("2.74 V nominal high, both pulls off" if self.cpu else "5 V logic"),
        )

    def travel(self, c, job, span, index):
        s = c[1:]
        slide = c[0] == "s"
        if c == "kNEED":
            self.add(
                c,
                "hand",
                "C5830005",
                "front",
                ROLES["k"],
                "1 GND, 2 to NEED buffer, 3 logic 5V for ratiometric voting",
                control=c,
            )
            self.job("hand", "amp", "NEED wiper unity follower to dial")
        else:
            self.call("slider" if slide else "knob", "hand", c, control=c)
        self.front(
            c,
            "hand",
            job,
            span + (" upward" if slide else " clockwise") + ", continuous without detent",
            "Physical position, start at minimum",
            "10 kΩ track with integral lamp" if slide else "100 kΩ buffered track",
        )
        if self.cpu:
            if slide:
                self.job("hand", "amp", s + " wiper unity follower, separate from lamp")
            self.rc(s + "Scale", "hand", R10, "ADC divider", s + " buffer to sample")
            self.rc(s + "Foot", "hand", R10, "ADC divider", s + " sample to GND")
            self.rc(s + "Hold", "engine", C10, "ADC reservoir", s + " ADC to GND", 3.4)
            self.add(
                s + "Guard",
                "engine",
                "C47546",
                "discrete",
                "ADC overrange",
                "1 GND 2 ADC_AVDD 3 " + s + " ADC",
            )
            self.pin(40 + index, s, "ADC" + str(index))
        self.path(
            "hand",
            "engine" if self.cpu else "decision",
            s,
            "filtered ADC 0–2.5 V" if self.cpu else "buffered 0–5 V",
        )

    def lever(self, s, job, states, index):
        c = "t" + s
        self.front(
            c,
            "hand",
            job,
            "Maintained up / down",
            (
                "Start down, return down to rearm"
                if s == "ARM"
                else "Read stable contact, down selects " + states[1]
            ),
            "10 kΩ pull to 3V2" if self.cpu else "100 kΩ pull to 5 V, RC to Schmitt input",
            states,
        )
        if self.cpu:
            self.call("toggle", "hand", c, control=c)
            self.pin(4 + index, s, "up low, down high")
        else:
            self.add(
                c,
                "hand",
                "C908280",
                "front",
                ROLES["t"],
                "2 via 10 kΩ to filter, 1 ground on up, 3 isolated",
                control=c,
            )
            self.rc(s + "Contact", "hand", R10, "switch surge limit", "2 to " + s + " filter")
            self.rc(s + "Pull", "hand", R100, "switch idle", "5V to " + s + " filter")
            self.rc(s + "Cap", "hand", C100, "contact filter", s + " filter to GND")
            self.inv(s + " filter", s, "hand")
        self.path(
            "hand",
            "engine" if self.cpu else "decision",
            s,
            "active-low GPIO" if self.cpu else "Schmitt high on up",
        )

    def output(self, s, job, index):
        c = "o" + s
        self.call("audio", "drive", c, control=c)
        span = "0 / 3.2 V" if self.cpu else "0 / 5 V"
        src = "engine" if self.cpu else "decision"
        if s == "SEND":
            span, src = "±5 V audio", "send"
        if s == "COUNT":
            span = "0 to 5 V in nominal 1.25 V steps"
        if s in ("E1", "E2", "STEP"):
            span = "0–3.19 V CV" if s != "STEP" else "0, 0.8, 1.6, 2.4 V CV"
            for t, signal in [("First", s + " PWM"), ("Second", s + " intermediate")]:
                self.rc(s + t + "R", "drive", R4, "PWM low pass", signal + " to " + s + t, 3.4)
                self.rc(s + t + "C", "drive", C10, "PWM low pass", s + t + " to ground", 3.4)
            self.job(
                "drive",
                "amp",
                s
                + "First unity follower to "
                + s
                + " intermediate. Second node to output follower",
            )
        if self.cpu:
            pwm = s in ("E1", "E2", "STEP")
            self.pin(12 + index, s, "PWM" if pwm else "push-pull")
            self.rc(s + "Idle", "drive", R100, "reset default", s + " incoming GPIO to ground", 3.4)
        self.front(
            c,
            "drive",
            job,
            span + " before 1.5 kΩ",
            "0 V target, residual feedthrough" if s == "SEND" else "0 V",
            "One ≥100 kΩ load, cable ≤500 pF",
        )
        self.path(src, "drive", s, "187.5 kHz PWM" if s in ("E1", "E2", "STEP") else span)

    def nand(self, x, y, z, b="decision"):
        self.job(b, "nand", f"{z} = NAND({x}, {y})")

    def inv(self, x, z, b="decision"):
        self.nand(x, x, z, b)

    def both(self, x, y, z):
        self.nand(x, y, "not" + z)
        self.inv("not" + z, z)

    def compare(self, name, plus, minus):
        self.job("decision", "cmp", f"{name} collector, minus {minus}, plus {plus}")
        self.rc(name + "Bias", "decision", R10, "collector bias", "5V to " + name)

    def pulse(self, name, trigger):
        self.call("pulse", "decision", name)
        self.notes.append(f"{name} uses {trigger} at B, A low and clear high. Take true Q.")

    def reset(self):
        self.rc("readyR", "decision", R100, "startup delay", "5V to POR")
        self.rc("readyC", "decision", C1U, "startup delay", "POR to GND")
        self.add(
            "readyD", "decision", "C47546", "discrete", "restart discharge", "1 POR, 2 and 3 to 5V"
        )
        self.compare("warm", "POR", "CREF")
        self.inv("warm", "cold")
        self.inv("cold", "ready")

    def timer(self, s, clear):
        b = "decision"
        self.job("hand", "amp", s + " wiper unity follower to " + s + " setting")
        for tag, code, start in [
            ("Set", R10, s + " setting"),
            ("Floor", R100, "+REF"),
            ("Ceiling", R20, "ground"),
        ]:
            self.rc(s + tag, b, code, "threshold shaping", start + " to " + s + " target")
        self.rc(s + "Feed", b, R1M, "timebase", "+REF to " + s + " ramp")
        for i in range(1 if s == "EXPIRE" else 3):
            self.rc(
                s + "Time" + str(i),
                b,
                C1U if s == "EXPIRE" else C100,
                "elapsed charge",
                s + " ramp to GND",
            )
        self.rc(s + "Dump", b, "z", "discharge limit", s + " ramp to " + s + " dump")
        self.job(b, "mux", s + " dump, " + clear + ", GND")
        self.compare(s + "Done", s + " ramp", s + " target")
        if s != "DWELL":
            self.inv(s + "Done", s + "Running")

    def queued(self):
        self.reset()
        self.inv("CANCEL", "noCancel")
        self.both("ready", "noCancel", "run")
        for x in ("ASK", "ARM"):
            self.pulse(x + "Edge", x)
            self.inv(x + "Edge", "no" + x)
        self.nand("noASK", "noARM", "request")
        self.both("run", "EXPIRERunning", "allow")
        self.both("allow", "keep", "pendingClearN")
        self.job("decision", "ff", "pendingClearN, high, request, high, PEND, empty")
        # Sample pending exactly at BEAT, then self-clear the capture after a Schmitt delay.
        self.inv("BEAT", "beatLow")
        self.inv("beatLow", "beatClock")
        self.both("PEND", "playIdle", "eligible")
        self.rc("captureR", "decision", R10, "sample hold", "sample to delayed")
        self.rc("captureC", "decision", C1, "sample hold", "delayed to GND")
        self.inv("delayed", "beforeAck")
        self.both("allow", "beforeAck", "sampleClearN")
        self.job("decision", "ff", "sampleClearN, eligible, beatClock, high, sample, isolated")
        self.pulse("take", "sample")
        self.both("run", "LENGTHRunning", "playClearN")
        self.job("decision", "ff", "playClearN, high, take, high, PLAY, playIdle")
        if self.a:
            self.both("TWICE", "first", "more")
            self.job("decision", "ff", "PEND, more, take, high, second, first")
            self.rc("ackR", "decision", R10, "let counter settle", "take to afterCount")
            self.rc("ackC", "decision", C1, "let counter settle", "afterCount to GND")
            self.nand("afterCount", "first", "keep")
            self.inv("empty", "busyRequest")
            self.nand("busyRequest", "first", "dumpExpire")
        else:
            self.inv("take", "keep")
        self.timer("EXPIRE", "dumpExpire" if self.a else "empty")
        self.timer("LENGTH", "playIdle")
        self.pulse("lateEdge", "EXPIREDone")
        self.both("run", "lateEdge", "LATE")
        if self.b:
            self.audio()

    def audio(self):
        b = "send"
        self.block(
            b,
            "analog",
            "Admit a prepared source",
            "PLAY removes attenuation gradually",
            "One class AB cell and bipolar current receiver",
        )
        self.path("decision", b, "playIdle", "5 V complementary gate")
        self.path("receive", b, "audio supplies", "VCC, VEE, GND")
        self.rc("slewTop", b, R20, "gain smoothing", "playIdle to soft")
        self.rc("slewMid", b, R20, "gain smoothing", "soft to lower")
        self.rc("slewEnd", b, R10, "gain smoothing", "lower to ground")
        self.rc("slewC", b, C100, "gain smoothing", "soft to ground")
        self.job(b, "amp", "soft unity follower to VC")
        self.rc("cellR", b, R51, "current scale", "PASS follower to IIN", 12)
        self.rc("cellZ", b, "z", "stabilization", "IIN to knee", 1)
        self.rc("cellC", b, "zc", "stabilization", "knee to GND", 12)
        self.job(b, "vca", "IIN, VC, IOUT")
        for name, node, src in [
            ("transimpedance", "IOUT", "cell"),
            ("restore", "sum", "transimpedance"),
        ]:
            if name == "restore":
                self.rc("invertR", b, R51, "polarity gain", src + " to sum", 12)
            self.job(
                b,
                "amp",
                name
                + " out, minus "
                + node
                + ", plus ground"
                + (" to SEND follower" if name == "restore" else ""),
            )
            self.rc(name + "R", b, R51, "local feedback", name + " to " + node, 12)
            self.rc(name + "C", b, "C105620", "phase compensation", name + " to " + node, 12)

    def vote(self):
        self.reset()
        if self.b:
            self.inv("POLL", "pollLow")
            self.inv("pollLow", "clock")
        for i in "1234":
            if self.b:
                self.job("decision", "ff", f"ready, G{i}, clock, high, held{i}, isolated")
            self.both(("held" if self.b else "G") + i, "USE" + i, "vote" + i)
            self.rc("weight" + i, "decision", R51, "equal contribution", "vote" + i + " to mean")
        self.job("decision", "amp", "mean unity follower to COUNT")
        for tag, code, start in [
            ("Upper", R100, "5V"),
            ("Lower", R100, "GND"),
            ("Dial", R10, "dial"),
        ]:
            self.rc(
                "need" + tag, "decision", code, "guard extreme positions", start + " to needTarget"
            )
        self.job("decision", "amp", "needTarget unity follower to threshold")
        self.rc("voteSense", "decision", R4, "threshold isolation", "COUNT to quorumSense")
        self.rc("voteHyst", "decision", R1M, "quorum hysteresis", "enough collector to quorumSense")
        self.compare("enough", "quorumSense", "threshold")
        if self.a:
            for name, start, end in [("limit", "threshold", "5V"), ("actual", "COUNT", "GND")]:
                for i in range(4):
                    self.rc(name + str(i), "decision", R51, "four shares", start + " to " + name)
                self.rc(name + "Offset", "decision", R51, "one share", end + " to " + name)
            self.rc(
                "excessHyst", "decision", R1M, "upper hysteresis", "belowNext collector to limit"
            )
            self.compare("belowNext", "limit", "actual")
            self.inv("belowNext", "excess")
            self.nand("excess", "EXACT", "allowed")
            self.both("enough", "allowed", "valid")
        else:
            self.both("enough", "ready", "valid")
        self.inv("valid", "drop")
        self.nand("ready", "valid", "dumpDwell")
        self.both("drop", "GROUP", "fall")
        self.inv("fall", "dumpHang")
        self.timer("DWELL", "dumpDwell")
        self.timer("HANG", "dumpHang")
        self.both("ready", "HANGRunning", "maintain")
        self.both("maintain", "valid", "canSet")
        self.nand("canSet", "DWELLDone", "setN")
        self.job("decision", "ff", "maintain, low, low, setN, GROUP, isolated")
        self.pulse("arrival", "GROUP")
        self.both("ready", "arrival", "JOIN")

    def design(self, d):
        self.notes = []
        self.block(
            "power",
            "power",
            "Accept rack power",
            "Separate protected rails with local storage",
            "Keyed 10-pin, two series barriers and two resettable fuses",
        )
        self.call("power", "power", "rack")
        self.block(
            "receive",
            "mixed",
            "Recognize " + ", ".join(x for x in d["inputs"] if x != "PASS"),
            "Compare against a shared filtered threshold",
            "Ground normal, BAT54S clamp, LM393B positive feedback and local 5 V",
        )
        self.call("logic", "receive", "reg")
        self.call("threshold", "receive", "trip")
        self.block(
            "hand",
            "mixed",
            "Set " + ", ".join(k[1:] for k in d["settings"]),
            "Separate manual changes from incoming triggers",
            "Buffered timing tracks, REF5050, integral current feedback lamps"
            + (" and maintained contacts" if d["switches"] else ""),
        )
        self.call("reference", "hand", "ref")
        self.block(
            "drive",
            "analog",
            "Drive " + ", ".join(d["outputs"]),
            "Isolate each patch lead",
            "OPA4197 local feedback followed by individual 1.5 kΩ limits",
        )
        for rail in ["VCC", "VEE"]:
            self.path("power", "receive", rail, "protected rail")
        for b in ["hand", "drive"]:
            self.path("receive", b, "supplies", "VCC, VEE and GND")
        if self.cpu:
            self.block(
                "engine",
                "logic",
                d["job"],
                d["logic"],
                "RP2354B timers, input snapshots and separate output bits",
            )
            self.call("processor", "engine", "clock")
            self.path("power", "engine", "rack feed", "VCC and GND")
            if d["switches"]:
                self.path("engine", "hand", "3V2", "toggle pull-up supply")
        else:
            self.block(
                "decision",
                "mixed",
                d["job"],
                d["logic"],
                "HC Schmitt qualification, stored state and two separately discharged timing capacitors",
            )
            self.path("receive", "decision", "supplies", "VCC, VEE, GND, 5V, CREF")
            self.path("receive", "hand", "logic", "5V")
            self.path("hand", "decision", "+REF", "5 V timing source")
            if self.n == 22:
                self.queued()
            else:
                self.vote()
        for index, (s, job) in enumerate(d["inputs"].items()):
            self.receiver(s, job, index)
        for index, (s, (job, span)) in enumerate(d["settings"].items()):
            self.travel(s, job, span, index)
        for index, (s, (job, up, down)) in enumerate(d["switches"].items()):
            self.lever(s, job, [up, down], index)
        for index, (s, job) in enumerate(d["outputs"].items()):
            self.output(s, job, index)
        return self.finish()
