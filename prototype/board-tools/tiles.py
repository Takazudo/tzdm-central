"""Hand layout of one small routed tile. Every net and value is taken from the fitted CSV."""
import re
from dataclasses import dataclass

from prototype.shared.contract import require
from .population import ends, short

LIMIT = 32          # parts and nets on one board of the pinned generator
WIDTH, VIA, DRILL = .3, .8, .4
SWITCH = "via"      # path entry: drop a via here and change copper layer
# Synthetic lands of the pinned generator: pad offset, width, height.
LANDS = {"R_Narrow": (1, .8, 1), "R_Wide": (1.5, 1, 1.5), "C_Narrow": (1, .8, 1.2), "TestPad": (0, 1.5, 1.5)}


@dataclass(frozen=True)
class Pad:
    x: float
    y: float
    net: str


@dataclass(frozen=True)
class Two:
    a: Pad          # first end named in the CSV terminals field
    b: Pad


class X(float):
    """Path entry: move horizontally to this x."""


class Y(float):
    """Path entry: move vertically to this y."""


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def turn(x, y, clockwise):
    for _ in range(clockwise // 90):
        x, y = -y, x
    return x, y


def number(n):
    return format(round(float(n), 4) + 0, ".4f").rstrip("0").rstrip(".")


class Tile:
    def __init__(self, ident, title, width, height, population, note):
        require(re.fullmatch("[a-z][a-z0-9]{0,7}", ident), "tile ID")
        # The pinned generator's rule for a sheet title. Its own message does not name the field.
        require(re.fullmatch("[A-Za-z0-9][A-Za-z0-9 _.()-]{0,63}", title), f"{ident}: title {title!r} has a character "
                "that the generator refuses, use letters, digits, space and _ . ( ) -")
        self.id, self.title, self.size, self.pop, self.note = ident, title, (width, height), population, note
        self.nets, self.names, self.parts, self.points = {}, {}, [], []
        self.placements, self.segments, self.vias, self.count = [], [], [], {}

    def net(self, name, *ends, because=None):
        """Declare a net by the CSV end names it carries.

        Recipe ends read 'invocation/tip', rails and local names stand alone. Joining
        several names on one net is a claim of the circuit analysis and needs `because`.
        """
        require(re.fullmatch("[A-Z][A-Z0-9_]{0,9}", name) and name not in self.nets, f"{self.id}: net name {name}")
        require(ends, f"{name}: name the CSV ends")
        require(len(ends) == 1 or because, f"{name}: explain why {', '.join(ends)} are one net")
        for end in ends:
            require(end not in self.names, f"{self.id}: {end} is already on {self.names.get(end)}")
            self.names[end] = name
        self.nets[name] = dict(ends=list(ends), because=because, terminals=[])

    def _component(self, ident, ref, value, land, x, y, clockwise, nets):
        require(len(f"b{len(self.id)}-{self.id}-{ident}") <= 32, f"{ident}: pass a shorter id=")
        require(all(p["component"] != ident for p in self.placements), f"{self.id}: duplicate {ident}")
        self.count[ref] = self.count.get(ref, 0) + 1
        offset = LANDS[land][0]
        pads = []
        for i, name in enumerate(nets):
            dx, dy = turn(-offset if i == 0 else offset, 0, clockwise) if len(nets) == 2 else (0, 0)
            pads.append(Pad(round(x + dx, 4), round(y + dy, 4), name))
            self.nets[name]["terminals"].append(dict(component=ident, pin="ab"[i] if len(nets) == 2 else "tip"))
        self.placements.append(dict(component=ident, at=[number(x), number(y)], clockwise=clockwise))
        return dict(id=ident, ref=f"{ref}{self.count[ref]}", value=value, land=land), pads

    def part(self, instance, x, y, clockwise=0, id=None):
        """Place one fitted resistor or capacitor. Returns its two pads as .a and .b."""
        row = self.pop.get(instance)
        require(row and row["draw"], f"{self.id}: {instance} is no drawable fitted resistor or capacitor")
        found = ends(row)
        for end in found:
            require(end in self.names, f"{self.id}/{instance}: declare a net for the CSV end {end!r}")
        nets = [self.names[end] for end in found]
        require(nets[0] != nets[1], f"{instance}: both ends on {nets[0]}")
        kind = row["draw"]
        land = "C_Narrow" if kind == "capacitor" else "R_Narrow" if row["package"] in ("0402", "0603") else "R_Wide"
        ident = id or slug(instance.removeprefix("front"))
        component, pads = self._component(ident, "RC"[kind == "capacitor"], short(kind, row["value"]), land,
                                          x, y, clockwise, nets)
        self.parts.append(dict(component, instance=instance, line=row["line"], mpn=row["mpn"], nets=nets))
        return Two(*pads)

    def point(self, name, x, y, net, instance, pin):
        """A test point for one pin of a fitted part that cannot be drawn. Never counted as fitted."""
        row = self.pop.get(instance)
        require(row and not row["draw"], f"{self.id}/{name}: {instance} must be a fitted part that is not drawn")
        require(re.fullmatch("[A-Za-z0-9][A-Za-z0-9_+.%/-]{0,15}", name), f"{name}: up to 16 plain characters")
        require(net in self.nets, f"{name}: unknown net {net}")
        require(all((p["instance"], p["pin"]) != (instance, str(pin)) for p in self.points), f"{name}: repeated pin")
        component, pads = self._component("tp-" + slug(name), "TP", name, "TestPad", x, y, 0, [net])
        self.points.append(dict(component, instance=instance, pin=str(pin), net=net))
        return pads[0]

    def track(self, *path, width=WIDTH, layer="F.Cu", net=None):
        """Orthogonal copper through pads, (x, y), X(x), Y(y) and SWITCH entries, by hand."""
        nets = {p.net for p in path if isinstance(p, Pad)} | ({net} if net else set())
        require(len(nets) == 1, f"{self.id}: a track joins {sorted(nets) or 'no net'}")
        name = nets.pop()
        require(name in self.nets, f"{self.id}: unknown net {name}")
        here = None
        for step in path:
            if step == SWITCH:
                require(here, "start a track at a position")
                self.vias.append(dict(id=f"v{len(self.vias) + 1}", net=slug(name), at=[number(n) for n in here],
                                      diameter=number(VIA), drill=number(DRILL)))
                layer = "B.Cu" if layer == "F.Cu" else "F.Cu"
                continue
            there = ((step.x, step.y) if isinstance(step, Pad) else (float(step), here[1]) if isinstance(step, X)
                     else (here[0], float(step)) if isinstance(step, Y) else tuple(step))
            if here and here != there:
                require(here[0] == there[0] or here[1] == there[1],
                        f"{self.id}/{name}: no straight track from {here} to {there}")
                self.segments.append(dict(id=f"s{len(self.segments) + 1}", net=slug(name), layer=layer,
                                          start=[number(n) for n in here], end=[number(n) for n in there],
                                          width=number(width)))
            here = there

    def resources(self):
        """Circuit JSON v1 and Layout v1 for the pinned generator."""
        components = self.parts + self.points
        same = {slug(n) for n in self.nets} & {c["id"] for c in components}
        require(not same, f"{self.id}: {', '.join(sorted(same))} names a net and a part, pass another id= to the part")
        require(self.parts, f"{self.id}: a tile needs a fitted part")
        require(len(components) <= LIMIT and len(self.nets) <= LIMIT, f"{self.id}: over {LIMIT} parts or nets")
        for name, net in self.nets.items():
            require(len(net["terminals"]) >= 2, f"{self.id}/{name}: a net needs two terminals, add a test point")
        kinds = {"resistor": ("ab", "12"), "capacitor": ("ab", "12"), "testpoint": (("tip",), "1")}
        used = {c["land"] for c in components}
        kind = lambda land: {"R": "resistor", "C": "capacitor", "T": "testpoint"}[land[0]]
        circuit = dict(
            version="1", project=self.id,
            symbols=[dict(id=k, kind=k, pins=[dict(id=p, number=n, type="passive") for p, n in zip(*v)])
                     for k, v in kinds.items() if k in {kind(x) for x in used}],
            footprints=[dict(id=slug(x), libraryId="ZudoSynthetic:" + x, pads=list(kinds[kind(x)][1]))
                        for x in LANDS if x in used],
            components=[dict(id=c["id"], ref=c["ref"], value=c["value"], symbol=kind(c["land"]),
                             footprint=slug(c["land"])) for c in components],
            nets=[dict(id=slug(k), name=k, terminals=v["terminals"]) for k, v in self.nets.items()], constraints=[])
        board = dict(version=1, outline=dict(start=["0", "0"], end=[number(n) for n in self.size]),
                     stackup=dict(layers=["F.Cu", "B.Cu"], thickness="1.6"),
                     placements=self.placements, segments=self.segments, vias=self.vias)
        return circuit, board

    def mapping(self):
        return dict(id=self.id, title=self.title, note=self.note, size=list(self.size),
                    parts=[{k: p[k] for k in ("id", "instance", "line", "mpn", "value", "nets")} for p in self.parts],
                    points=[{k: p[k] for k in ("id", "instance", "pin", "net")} for p in self.points],
                    nets=[dict(name=k, ends=v["ends"], because=v["because"]) for k, v in self.nets.items()])


# Rows for the standard recipes in circuit-tools. `call` is the invocation ID in the
# CSV, for example "frontiIN" for frontiIN.series. `amp` is the (package, pin) that
# follows. Each returns the pads that a neighbouring track may want. Several rows share
# ground and rails through bus().
def bus(tile, *pads):
    """Join pads in one column on the back copper: 1.5 mm down, a via, then straight along x."""
    pads = sorted(pads, key=lambda p: p.y)
    for pad in pads:
        tile.track((pad.x, pad.y), Y(pad.y + 1.5), SWITCH, net=pad.net)
    for a, b in zip(pads, pads[1:]):
        tile.track((a.x, a.y + 1.5), Y(b.y + 1.5), layer="B.Cu", net=a.net)


def _ground(tile, call, jack, pad, y, column):
    tp = tile.point(jack + ".S", 2, y, "GND", call + ".panel", "S")
    tile.track(tp, pad)
    return Pad(column, y, "GND")


def cv_input(tile, call, y, amp, clamp=True, column=4):
    """'input' recipe: load, series resistor, clamp and follower. 18 x 8.5 mm from y."""
    tag = call.removeprefix("front")
    tip, sense = tag[1:].replace("-", "")[:6] + "_T", tag[1:].replace("-", "")[:6] + "_S"
    tile.net(tip, call + "/tip")
    tile.net(sense, call + "/sense")
    jack = tile.point(tag + ".T", 2, y + 2, tip, call + ".panel", "T")
    load = tile.part(call + ".load", 6, y + 5, 90)
    series = tile.part(call + ".series", 10, y + 2)
    out = tile.point(tag + ".amp", 16, y + 2, sense, *amp)
    tile.track(jack, series.a)
    tile.track((load.a.x, y + 2), load.a, net=tip)
    tile.track(series.b, out)
    if clamp:
        tp = tile.point(tag + ".clamp", 13, y + 5, sense, call + ".clamp", "sense")
        tile.track((13, y + 2), tp)
    return dict(sense=out, ground=_ground(tile, call, tag, load.b, y + 6, column))


def gate_input(tile, call, y, cmp, out, column=4):
    """'gate' recipe: load, series, hysteresis and pull-up. 27 x 8.5 mm from y. Declares its own nets.

    `cmp` and `out` are the (package, pin) of the plus input and the collector. The caller
    declares net "V5" with end "5V" once and joins the returned `rail` pads.
    """
    tag = call.removeprefix("front")
    stem = tag[1:].replace("-", "")[:6]
    for suffix, end in (("_T", "tip"), ("_P", "plus"), ("_Q", "collector")):
        tile.net(stem + suffix, f"{call}/{end}")
    jack = tile.point(tag + ".T", 2, y + 2, stem + "_T", call + ".panel", "T")
    load = tile.part(call + ".load", 6, y + 5, 90)
    series = tile.part(call + ".series", 10, y + 2)
    hyst = tile.part(call + ".hyst", 15, y + 2, 180)
    pull = tile.part(call + ".pull", 20, y + 2, 180)
    plus = tile.point(tag + ".plus", 12.5, y + 5, stem + "_P", *cmp)
    logic = tile.point(tag + ".out", 17.5, y + 5, stem + "_Q", *out)
    tile.track(jack, series.a)
    tile.track((load.a.x, y + 2), load.a, net=stem + "_T")
    tile.track(series.b, hyst.b)
    tile.track((12.5, y + 2), plus)
    tile.track(hyst.a, pull.b)
    tile.track((17.5, y + 2), logic)
    tile.track(pull.a, X(23))
    return dict(logic=logic, rail=Pad(23, y + 2, pull.a.net), ground=_ground(tile, call, tag, load.b, y + 6, column))


def cv_output(tile, call, y, driver, minus):
    """'cv' recipe: limit, remote sense and fast local feedback. 19 x 12 mm from y."""
    tag = call.removeprefix("front")
    stem = tag[1:].replace("-", "")[:6]
    for suffix, end in (("_D", "driver"), ("_T", "tip"), ("_M", "minus")):
        tile.net(stem + suffix, f"{call}/{end}")
    drive = tile.point(tag + ".drv", 2, y + 2, stem + "_D", *driver)
    limit = tile.part(call + ".limit", 9, y + 2)
    tip = tile.point(tag + ".T", 17, y + 2, stem + "_T", call + ".panel", "T")
    fast = tile.part(call + ".fast", 6, y + 5.5)
    sense = tile.part(call + ".sense", 12, y + 5.5, 180)
    summing = tile.point(tag + ".minus", 9, y + 9, stem + "_M", *minus)
    tile.track(drive, limit.a)
    tile.track((fast.a.x, y + 2), fast.a, net=stem + "_D")
    tile.track(limit.b, tip)
    tile.track((sense.a.x, y + 2), sense.a, net=stem + "_T")
    tile.track(fast.b, sense.b)
    tile.track((9, y + 5.5), summing)
    return dict(driver=drive, tip=tip, minus=summing)


def audio_output(tile, call, y, driver):
    """'audio' recipe: one series limit after a unity driver. 19 x 4 mm from y."""
    tag = call.removeprefix("front")
    stem = tag[1:].replace("-", "")[:6]
    tile.net(stem + "_D", call + "/driver")
    tile.net(stem + "_T", call + "/tip")
    drive = tile.point(tag + ".drv", 2, y + 2, stem + "_D", *driver)
    limit = tile.part(call + ".limit", 9, y + 2)
    tip = tile.point(tag + ".T", 17, y + 2, stem + "_T", call + ".panel", "T")
    tile.track(drive, limit.a)
    tile.track(limit.b, tip)
    return dict(driver=drive, tip=tip)
