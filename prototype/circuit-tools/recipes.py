"""Version 1 proposal recipes. Values in calls are design envelopes, never measurements."""
from collections import defaultdict
from pathlib import Path
from runpy import run_path
import math
import re

from prototype.shared.contract import ROLES, require, typed, unique
from prototype.shared.schema import Channels, Extra, Need, Population
from prototype.shared.circuits import by_id

ev = run_path(str(Path(__file__).with_name("evidence.py")))
PARTS = ev["register"]()["parts"]
STAGES = {
    # order code, parked state, bypass per package and rail (code, V)
    "amp": ("C2057327", "unity feedback to minus, plus at ground, output isolated",
            {"VCC": ("C14663", 12), "VEE": ("C14663", 12)}),
    "cmp": ("C2869777", "plus ground, minus CREF, collector open",
            {"VCC": ("C14663", 12)}),
    "pulse": ("C133954", "A, B and clear low, Q and /Q open, timing terminals isolated",
              {"5V": ("C14663", 5.25)}),
}
PINS = {"amp": ["1/2/3", "7/6/5", "8/9/10", "14/13/12"],
        "cmp": ["1/2/3", "7/6/5"], "pulse": ["13/1/2/3/14/15", "5/9/10/11/6/7"]}
FRONT = dict(input="i", gate="i", cv="o", audio="o", slider="s", knob="k", signed="b", toggle="t")
REQUIRES = {"gate": "threshold", "threshold": "logic", "pulse": "logic",
            "signed": "reference", "knob": "reference", "slider": "reference",
            "toggle": "processor"}
ONCE = {"power", "reference", "threshold", "logic", "processor"}


def name(value):
    typed(value, str, "id")
    require(re.fullmatch(r"[A-Za-z0-9_-]+", value), "invalid id " + value)
    return value


def processor_bypass():
    rails = {"IO": [5, 15, 24, 29, 41, 50, 60, 76], "DV": [10, 32, 51],
             "ADC": [59], "USB_OTP": [68], "QSPI": [69]}
    caps = {rail+str(n): ("C60474", 1.2 if rail == "DV" else 3.4)
            for rail, pins in rails.items() for n in pins}
    caps.update(VIN64=("C23733", 3.4), DVnear=("C23733", 1.2),
                DVfar=("C23733", 1.2), VREG61=("C23733", 3.4))
    return caps


def buck_current(vin, inductance_uH):
    """SLVSD91D equations 4–6, 4.5 V output at 100 mA, 580 kHz forced PWM."""
    ripple = 4.5 * (1 - 4.5 / vin) / (inductance_uH * .58)
    return math.sqrt(.1**2 + ripple**2/12), .1 + ripple/2


class Plan:
    def __init__(self, boards):
        self.boards = boards
        self.needs, self.channels, self.links, self.extras = [], [], [], []
        self.groups = defaultdict(list)
        self.front, self.normals, self.local = {}, {}, {}
        self.stages = defaultdict(list)
        self.services = set()

    def part(self, ref, block, code, kind, role, terminals, stress=None, control=None):
        require(block in self.boards, ref + ": missing block " + block)
        if kind == "passive":
            limits = self.local[code]["limits"] if code in self.local else PARTS[code]["limits"]
            terminals += " · screened at " + ev["screen"](limits, stress)
        if control:
            require(control not in self.front, "duplicate front " + control)
            self.front[control] = ref
        self.needs.append(dict(id=ref, block=block, kind=kind, role=role, terminals=terminals))
        self.groups[self.boards[block], kind, role, code].append((ref, control))
        return ref

    def package(self, ref, block, code, role, pins, bypass, used, unused=()):
        self.part(ref, block, code, "ic", role, pins)
        caps = [self.part(ref + "." + rail, block, cap, "passive", "local bypass",
                          ref + " " + rail + " to return", v)
                for rail, (cap, v) in bypass.items()]
        self.channels.append(dict(instance=ref, capacity=len(used)+len(unused),
                                  used=used, unused=list(unused), bypass=caps))

    def pack(self):
        for (board, family), requests in self.stages.items():
            code, park, bypass = STAGES[family]
            slots = PINS[family]
            for start in range(0, len(requests), len(slots)):
                chunk = requests[start:start+len(slots)]
                ref = f"pool.{board}.{family}.{1 + start//len(slots)}"
                used = [dict(slot=s, function=f"{b}/{r} {job}")
                        for s, (b, r, job) in zip(slots, chunk)]
                unused = [dict(slot=s, function=park) for s in slots[len(used):]]
                pins = {"amp": "OUT/−/+ per slot, 4 VCC 11 VEE",
                        "cmp": "collector/−/+ per slot, 8 VCC 4 ground",
                        "pulse": "Q/A/B/clear/CX/RXCX per slot, 16 +5 V 8 ground, /Q open"}[family]
                self.package(ref, chunk[0][0], code, family, pins, bypass, used, unused)

    def recipe(self, call):
        r, b, op = name(call["id"]), name(call["block"]), call["recipe"]
        fields = {"recipe", "id", "block"}
        if op in FRONT:
            fields.add("control")
            c = call["control"]
            require(c.startswith(FRONT[op]) and len(c) > 1, r + ": mismatched role")
        if op == "lamp":
            fields.add("control")
        if op == "stack":
            fields.update(("other", "signals"))
        if op in ("gate", "input") and "normal" in call:
            fields.update(("normal", "reason"))
            typed(call["reason"], str, "normal exception")
        require(call.keys() == fields, r + ": unexpected recipe fields")
        if op in ONCE:
            require(op not in self.services, "duplicated overhead " + op)
        self.services.add(op)

        def add(tag, code, role, terminals, stress=None, kind="passive"):
            return self.part(r+"."+tag, b, code, kind, role, terminals, stress)

        def front(code, terminals):
            self.part(r+".panel", b, code, "front", ROLES[c[0]], terminals, control=c)

        def stage(family, job):
            self.stages[self.boards[b], family].append((b, r, job))

        def ic(code, pins, bypass):
            self.package(r+".ic", b, code, op, pins, bypass, [dict(slot="1", function=op)])

        if op == "power":
            add("bus", "C7501626", "shrouded power", "1–2 negative, 3–8 ground, 9–10 positive", kind="power")
            for rail, direction in (("VCC", "anode to bus"), ("VEE", "cathode to bus")):
                add(rail+"D", "C47460", "series protection", rail+" "+direction, kind="discrete")
                add(rail+"F", "C151161", "PTC", rail+" after diode", kind="power")
                add(rail+"C", "C13585", "bulk", rail+" after PTC to ground", 12)
        elif op in ("input", "gate"):
            normal = call.get("normal", "0 V")
            typed(normal, str, "normal")
            require(normal.lower() not in ("floating", "open", "nc", "none"), r + ": empty input")
            self.normals[c] = normal
            front("C56407603", "S ground, T signal, TN " + normal)
            if op == "input":
                add("load", "C105578", "input load", "tip to ground", 12)
                add("series", "C99782", "input limit", "tip to sense", 12)
                add("clamp", "C155248", "low leakage clamp", "series pair VEE to sense to VCC", kind="discrete")
                stage("amp", "sense follower, local feedback")
            else:
                add("load", "C14675", "gate load", "tip to ground", 12)
                add("series", "C14675", "gate limit", "tip to plus", 12)
                add("clamp", "C47546", "gate clamp", "1 ground 2 VCC 3 plus", kind="discrete")
                add("hyst", "C105578", "positive feedback", "collector to plus", 12)
                add("pull", "C99782", "collector pull-up", "+5 V to collector", 5.25)
                stage("cmp", "plus conditioned tip, minus CREF, collector 5 V logic")
        elif op in ("cv", "audio"):
            front("C56407603", "T output, S ground, TN isolated")
            add("limit", "C4049550", "output limit", "driver to tip", 24)
            if op == "cv":
                add("sense", "C122538", "remote feedback", "tip to minus", 24)
                add("fast", "C163508", "local compensation", "driver to minus", 24)
                stage("amp", "plus CV, split feedback at tip and driver")
            else:
                stage("amp", "plus audio, unity feedback before limit")
        elif op == "threshold":
            add("top", "C105575", "threshold upper", "+5 V to CREF", 5.25)
            add("foot", "C98220", "threshold lower", "CREF to ground", 5.25)
            add("filter", "C14663", "threshold filter", "CREF to ground", 5.25)
        elif op == "logic":
            add("filter", "C105588", "regulator filter", "VCC to regulator input", 2)
            ic("C87360", "8 filtered VCC, 1 +5 V, 2/3/6/7 ground, 4/5 open",
               {"input": ("C15849", 12), "output": ("C13585", 5.25)})
        elif op == "pulse":
            add("timing", "C163425", "pulse timing R", "+5 V to RXCX", 5.25)
            add("timecap", "C85973", "pulse timing C", "CX to RXCX", 5.25)
            stage("pulse", "A low, B rising, clear high, true Q")
        elif op == "reference":
            ic("C194571", "2 VCC 4 ground 5 NR 6 +REF, 1/3/7/8 open", {"VCC": ("C13585", 12)})
            add("noise", "C15849", "noise filter", "NR to ground", 5.1)
            add("esr", "C137771", "output ESR", "+REF to reservoir, steady-state ripple", .2)
            add("reservoir", "C13585", "reference reservoir", "after ESR to ground", 5.1)
            add("input", "C861458", "reference input", "+REF to minus", 5.1)
            add("feedback", "C861458", "reference feedback", "−REF to minus", 5.1)
            add("comp", "C105620", "inverter compensation", "−REF to minus", 5.1)
            stage("amp", "invert +REF to −REF, plus grounded")
        elif op == "lamp":
            # Unlike the gate comparator, this window spans both rails.
            led = name(call["control"])
            require(led.startswith("extra-"), r + ": clip lamp needs supplemental ID")
            self.part(r+".led", b, "C5360599", "front", "indicator",
                      "1 cathode to both collectors, 2 anode to current limit", control=led)
            add("feed", "C14675", "sense upper", "sum to clip sense", 12)
            add("foot", "C14675", "sense lower", "clip sense to ground", 12)
            for rail in ("VCC", "VEE"):
                add(rail+"R", "C123417", "window outer", rail+" to threshold", 12)
                add(rail+"G", "C98220", "window inner", rail+" threshold to ground", 12)
            add("limit", "C114637", "lamp current", "VCC to LED anode", 24)
            self.package(r+".window", b, "C2869777", "bipolar clip window",
                         "8 VCC, 4 VEE, common collectors, OUT/−/+",
                         {"VCC": ("C14663", 12), "VEE": ("C14663", 12)},
                         [dict(slot="1/2/3", function="sense above high threshold"),
                          dict(slot="7/6/5", function="sense below low threshold")])
        elif op == "slider":
            front("C17590043", "lower ground, upper +REF, 2 wiper, B anode, E cathode, L free")
            add("sense", "C114662", "lamp current", "E to ground", 5.1)
            add("reverse", "C2500", "lamp return", "1 E, 3 B, 2 open", kind="discrete")
            stage("amp", "plus wiper, minus E, drive B")
        elif op in ("knob", "signed"):
            low = "ground" if op == "knob" else "−REF"
            front("C5830005" if op == "knob" else "C5440403", "1 "+low+", 2 wiper, 3 +REF")
            stage("amp", "unity wiper buffer")
        elif op == "toggle":
            front("C908280", "2 common to sense, 1 ground, 3 isolated")
            add("pull", "C98220", "input pull-up", "3V2 to sense", 3.4)
            add("series", "C106235", "GPIO isolation", "sense to GPIO", 3.4)
        elif op == "processor":
            self.processor(b, r, add)
        elif op == "stack":
            other, signals = name(call["other"]), call["signals"]
            typed(signals, list[str], r)
            require(1 <= len(unique(signals, r)) <= 3 and self.boards[b] != self.boards[other],
                    r + ": need 1–3 contacts across boards")
            pins = " / ".join(signals + ["NC"]*(3-len(signals)))
            first = self.part(r+".plug", b, "C41417360", "mate", "plug", pins)
            second = self.part(r+".socket", other, "C541850", "mate", "socket", pins)
            self.links.append(dict(id=r, first=first, second=second, signals=signals))
        else:
            raise ValueError("unknown recipe " + op)

    def processor(self, b, r, add):
        """Rack only. Retain boot recovery and use a separate service header for SWD."""
        def chip(tag, code, pins, caps):
            self.package(r+"."+tag, b, code, tag, pins, caps, [dict(slot="1", function=tag)])

        add("filter", "C167879", "bus isolation", "VCC to buck input", [.15, .4])
        add("en1", "C14675", "enable upper", "buck input to EN", 12)
        add("en2", "C114065", "enable lower", "EN to ground", 3)
        chip("buck", "C91301", "1 GND 2 SW 3 VIN 4 FB 5 EN 6 BST",
             {"VIN": ("C14663", 12), "bulk": ("C13585", 12)})
        add("bootcap", "C14663", "bootstrap", "BST to SW", 6)
        rms, peak = buck_current(12, 4.7 * .8)
        add("coil", "C167874", "buck energy", "SW to 4V5",
            [math.ceil(rms*100)/100, max(1, math.ceil(peak*100)/100)])
        for n in range(3):
            add("out"+str(n), "C45783", "buck reservoir", "4V5 to ground", 5)
        add("fb1", "C165749", "buck upper", "4V5 to FB", 5)
        add("fb2", "C98220", "buck lower", "FB to ground", 1)
        add("isolate", "C47460", "reverse feed isolation", "4V5 anode to LDO input cathode", kind="discrete")
        chip("ldo", "C264087", "1 input 2 GND 3 enable high 4 ADJ 5 3V2",
             {"input": ("C13585", 5), "output": ("C13585", 3.4)})
        add("adj1", "C705772", "LDO upper", "3V2 to ADJ", 3.4)
        add("adj2", "C110776", "LDO lower", "ADJ to ground", 1)
        add("adc", "C109318", "ADC isolation", "3V2 to analog rail, steady drop", .25)
        for n in range(2):
            add("adc"+str(n), "C45783", "ADC reservoir", "analog rail to ground", 3.4)
        caps = processor_bypass()
        chip("processor", "C39843328", "IO, USB_OTP and QSPI 3V2, DV 1V1, ADC filtered. "
             "62/81 ground, 64 VIN, 65 core feedback, 66/67 open. Internal flash, SWD service", caps)
        add("core", "C42411119", "core converter", "63 LX to 1V1", [.25, 1])
        add("vreg", "C138002", "VREG isolation", "3V2 to 61, steady drop", .5)
        add("clock", "C20625731", "reference crystal", "30 XIN to XTAL, case ground", kind="discrete")
        add("drive", "C106235", "crystal drive", "31 XOUT to XTAL", 3.4)
        for net in ("XIN", "XTAL"):
            add(net, "C106997", "crystal load", net+" to ground", 3.4)
        add("pull", "C98220", "reset pull-up", "3V2 to RUN 35", 3.4)
        for net in ("RUN", "BOOT"):
            add(net+"R", "C106235", "button series", net+" to service button", 3.4)
            add(net, "C318884", net+" service", net+" via resistor to ground on press", kind="other")
        add("swd", "C41417360", "programming header", "33 SWCLK, ground, 34 SWDIO", kind="other")

    def extension(self, x):
        """Explicit local obligations can supplement but never overwrite a recipe."""
        typed(x["reason"], str, "exception reason")
        typed(x["test"], str, "exception test")
        key = name(x["id"])
        require(key not in self.local and key not in PARTS, "duplicate or shadowed local part")
        self.local[key] = x
        n = x["need"]
        typed(n, Need, key)
        require(n["id"] == key and n["kind"] != "mate", key + ": use stack for mates")
        expected = {"id", "reason", "test", "need", "selection", "sources"}
        # A local role cannot quietly weaken a known manufacturer's limits.
        choice = x["selection"]
        known = PARTS.get(ev["known_code"](choice))
        if known:
            require(choice["order_code"] == ev["known_code"](choice), key + ": wrong order code")
            for field in ("manufacturer", "mpn", "package"):
                require(choice[field] == known[field], key + ": wrong " + field)
            if choice["order_code"] in {"C39843328", "C91301", "C264087", "C194571", "C87360"}:
                require(n["kind"] == "ic", key + ": IC allocation required")
            if n["kind"] == "front":
                intended = {"C56407603": {"input", "output"}, "C17590043": {"unipolar fader"},
                            "C5360599": {"indicator"}, "C908280": {"two-state toggle"},
                            "C5440403": {"centre click"}, "C5830005": {"continuous"},
                            "C318884": {"button"}}
                require(n["role"] in intended.get(choice["order_code"], set()),
                        key + ": front role conflicts with part")
            if "limits" in known:
                require(all(choice[k] == known[k] for k in ("tolerance", "rating", "value_spec")) and
                        n["kind"] == "passive" and x["limits"] == known["limits"],
                        key + ": changed passive limits")
            if choice["order_code"] in {s[0] for s in STAGES.values()}:
                require(n["kind"] == "ic" and x["allocation"]["capacity"] ==
                        next(len(PINS[f]) for f, s in STAGES.items() if s[0] == choice["order_code"]),
                        key + ": wrong channel capacity")
        if n["kind"] == "passive":
            expected.update(("limits", "stress"))
        if n["kind"] == "ic":
            expected.update(("allocation", "rails", "programming"))
            a = x["allocation"]
            typed(a, Channels, key)
            require(a["instance"] == key and a["used"] and
                    len(a["used"] + a["unused"]) == a["capacity"], key + ": channel count")
            slots = unique((s["slot"] for s in a["used"] + a["unused"]), key + " slot")
            for family, (code, _, _) in STAGES.items():
                if code == choice["order_code"]:
                    require(slots == set(PINS[family]), key + ": noncanonical package slots")
            if choice["order_code"] == "C39843328":
                require(slots == {"1"}, key + ": processor package slot")
            require(x["rails"] and list(x["rails"].values()) == a["bypass"], key + ": bypass rails")
            for rail in x["rails"]:
                typed(rail, str, "rail")
            self.channels.append(a)
        if n["kind"] == "socket":
            expected.add("installed")
        if n["kind"] == "front":
            expected.add("control")
            c = name(x["control"])
            require(n["role"] == ROLES.get(c[0]) or c.startswith("extra-"), key + ": front role")
            if n["role"] == "input":
                expected.add("normal")
                typed(x["normal"], str, key)
                require(x["normal"].lower() not in ("floating", "open", "none", "nc"), key + ": empty input")
                self.normals[c] = x["normal"]
        require(set(x) == expected, key + ": unexpected exception fields")
        self.part(key, n["block"], key, n["kind"], n["role"], n["terminals"],
                  x.get("stress"), x.get("control"))

    def local_checks(self):
        installed = set()
        for key, x in self.local.items():
            def same_board(ref, kind):
                y = self.local[ref]["need"]
                require(y["kind"] == kind and self.boards[y["block"]] == self.boards[x["need"]["block"]],
                        key + ": wrong local association " + ref)
            if "installed" in x:
                same_board(x["installed"], "ic")
                require(x["installed"] not in installed, "duplicate socket")
                installed.add(x["installed"])
            if "allocation" in x:
                for ref in x["allocation"]["bypass"]:
                    same_board(ref, "passive")
                    require(set(self.local[ref]["limits"]) == {"V"}, ref + ": need capacitor")
                code = x["selection"]["order_code"]
                expected = None
                if code == "C2057327":
                    expected = STAGES["amp"][2]
                if code == "C39843328":
                    expected = processor_bypass()
                    require(x["programming"] is not None, key + ": programming access")
                if expected:
                    require(x["rails"].keys() == expected.keys(), key + ": package supply bypass")
                    for rail, (cap, volts) in expected.items():
                        part = self.local[x["rails"][rail]]
                        require(part["selection"]["order_code"] == cap and part["stress"] >= volts,
                                key + ": bypass specification " + rail)
                if x["programming"] is not None:
                    same_board(x["programming"], "other")
                    connector = self.local[x["programming"]]
                    require(connector["selection"]["order_code"] in {"C41417360", "C541850"},
                            key + ": programming connector")
                    if code == "C39843328":
                        signals = set(re.findall(r"[A-Z0-9]+", connector["need"]["terminals"].upper()))
                        require({"SWCLK", "SWDIO"} <= signals and signals & {"GROUND", "GND"},
                                key + ": SWD signals")

    def rollup(self, csv_path):
        sources, lines = {}, []
        for (board, kind, role, code), items in self.groups.items():
            if code in self.local:
                x = self.local[code]
                fields, refs = x["selection"], x["sources"]
                require(fields.keys() == {"manufacturer", "mpn", "package", "suffix", "supplier",
                                          "order_code", "value_spec", "rating", "tolerance",
                                          "assembly", "rationale", "gaps"}, code + ": selection fields")
            else:
                fields, refs, gaps = ev["candidate"](code)
                fields["gaps"] = gaps
            line = dict(id=f"L{len(lines)+1:04}", board_role=board, description=role,
                        instances=[i for i, c in items], controls=[c for i, c in items if c],
                        qty=len(items), evidence=[s["id"] for s in refs], **fields)
            ev["evidence"](line, refs)
            for src in refs:
                require(sources.setdefault(src["id"], src) == src, code + ": source conflict")
            lines.append(line)
        pop = dict(needs=self.needs, channels=self.channels, links=self.links,
                   lines=lines, fitted=len(self.needs), extras=self.extras, csv=csv_path)
        typed(pop, Population, "population")
        by_id(self.needs, "physical instance")
        unique((i for a in self.channels for i in a["bypass"]), "allocated bypass")
        return dict(population=pop, sources=list(sources.values()), front=self.front, normals=self.normals)


def expand(plan, boards, csv_path):
    """Create a new independent ledger from one version's requests and board assignments."""
    require(set(plan) == {"version", "calls", "local", "extras"} and
            type(plan["version"]) is int and plan["version"] == 1, "recipe version or fields")
    for board in boards.values():
        name(board)
    p = Plan(boards)
    unique((call["id"] for call in plan["calls"]), "recipe invocation")
    for call in plan["calls"]:
        p.recipe(call)
    for op, service in REQUIRES.items():
        require(op not in p.services or service in p.services, op + " requires " + service)
    require("power" in p.services and p.links, "missing power or stack")
    p.pack()
    for x in plan["local"]:
        p.extension(x)
    p.local_checks()
    check_crossings(plan, boards)
    typed(plan["extras"], list[Extra], "extras")
    p.extras = plan["extras"]
    by_id(p.extras, "non-fitted items")
    require(all(x["qty"] > 0 and unique(x["controls"], "extra controls") <= p.front.keys()
                for x in p.extras), "invalid non-fitted item")
    return p.rollup(csv_path)


def check_crossings(plan, boards, edges=None):
    """Require continuous board-to-board paths, including split and daisy-chained links."""
    routes = defaultdict(set)
    services = {}
    for call in plan["calls"]:
        op, board = call["recipe"], boards[call["block"]]
        if op in ONCE:
            services[op] = board
        if op == "stack" and edges is None:
            other = boards[call["other"]]
            for signal in call["signals"]:
                routes[signal, board].add(other)
                routes[signal, other].add(board)
    if edges is not None:
        for edge in edges:
            if edge["link"] is not None:
                a, b = boards[edge["source"]], boards[edge["destination"]]
                routes[edge["signal"], a].add(b)
                if edge["signal"] == "GND":
                    routes["GND", b].add(a)

    def path(source, target, signal):
        todo, seen = [source], set()
        while todo:
            board = todo.pop()
            if board == target:
                return
            seen.add(board)
            todo.extend(routes[signal, board] - seen)
        raise ValueError(f"missing crossing {signal} from {source} to {target}")

    bus = services["power"]
    for board in set(boards.values()):
        path(bus, board, "GND")
    for call in plan["calls"]:
        op, board = call["recipe"], boards[call["block"]]
        if op in {"input", "cv", "audio", "slider", "lamp", "knob", "signed", "reference"}:
            path(bus, board, "VEE")
            path(bus, board, "VCC")
        if op in {"gate", "logic", "processor"}:
            path(bus, board, "VCC")
        if op in {"gate", "threshold", "pulse"}:
            path(services["logic"], board, "5V")
        if op == "gate":
            path(services["threshold"], board, "CREF")
        if op in {"slider", "knob", "signed"}:
            path(services["reference"], board, "+REF")
        if op == "signed":
            path(services["reference"], board, "-REF")
        if op == "toggle":
            path(services["processor"], board, "3V2")
            path(board, services["processor"], call["control"][1:])
    for x in plan["local"]:
        board = boards[x["need"]["block"]]
        code = x["selection"]["order_code"]
        if code == "C2057327":
            path(bus, board, "VCC")
            path(bus, board, "VEE")
        if code == "C39843328":
            path(services.get("processor", bus), board, "3V2")
