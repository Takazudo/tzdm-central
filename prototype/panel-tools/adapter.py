"""Join a circuit and a proposed layout. Never infer wiring from spatial order."""
from typing import TypedDict

from panels import panel_art as art
from prototype.shared.contract import require, typed
from prototype.shared.schema import Placement
from .widths import WIDTHS
from . import sectors
from .geometry import screen


class Fader(TypedDict):
    control: str
    high: int
    low: int
    positive: str
    negative: str
    dummy: str


class Offset(TypedDict):
    control: str
    dx: float
    dy: float


class Study(TypedDict):
    signal: list[list[str]]
    pairs: list[list[str]]
    faders: list[Fader]
    offsets: list[Offset]


KINDS = {"input": "in", "output": "out", "continuous": "knob", "centre click": "knob",
         "two-state toggle": "toggle", "unipolar fader": "window", "trim": "trimmer",
         "indicator": "lamp", "button": "button", "selector": "octave"}
BORES = {"lamp": 3.4, "button": 4.3, "octave": 10., "toggle": 5.8}
OCTAVES = ["−2", "−1", "0", "+1", "+2", "+3"]


def check_profile(key, kind, mpn, signed):
    # An unresolved population uses the documented trial envelope. Once a
    # part is named never silently give a different package the same envelope.
    if not mpn:
        return
    supported = {
        "in": {"HYCW-PJ301CM-146B"}, "out": {"HYCW-PJ301CM-146B"},
        "window": {"PTL30-10R0-103B2"}, "toggle": {"2MS1T1B1M2QES-5"},
        "knob": {"PTV09A-4225F-B103", "PTV09A-4225F-B104"} if signed else
                {"PTV09A-4025F-B103", "PTV09A-4025F-B104"},
        "trimmer": {"RV09AF-40-25K-B10K-0C99", "RV09AF-40-25K-B100K-0C85"} if signed else
                   {"RV09AF-40-25K-B10K-0085", "RV09AF-40-25K-B100K-0085"},
        "button": {"PTS645SM13SMTR92 LFS"}, "lamp": {"APG1005SEC/E-T"},
        "octave": {"SRBV160803"},
    }
    require(mpn in supported[kind], f"{key}: no matching {kind} profile for {mpn}")


def tracks(placements):
    """Generate the proposed lamp and track witness, to reconcile with circuit notes."""
    return [dict(control=p["control"], high=1 if p["rotation"] else 3,
                 low=3 if p["rotation"] else 1, positive="B", negative="E", dummy="L")
            for p in placements if p["control"].startswith("s")]


def signal_paths(circuit, controls, paths):
    edges = {(e["source"], e["destination"]) for e in circuit["diagram"]["edges"]}
    blocks = {b["id"] for b in circuit["diagram"]["blocks"]}
    # Only accept direct control-to-control segments within a block or along
    # a directed path. Intermediate entries can be explicit circuit block IDs.
    require(paths, "missing functional signal paths")
    lines = []
    for path in paths:
        require(len(path) >= 2 and path[0] in controls and path[-1] in controls, "signal endpoints")
        line = []
        prior = None
        for key in path:
            if key in controls:
                line.append(key)
                block = controls[key]["block"]
            else:
                require(key in blocks, f"{key}: unknown signal block")
                block = key
            require(prior in (None, block) or (prior, block) in edges,
                    f"{prior} to {block}: missing directed signal edge")
            prior = block
        require(len(set(line)) == len(line), "repeated signal point")
        for start, end in zip(line, line[1:]):
            require(controls[start]["role"] != "output" and controls[end]["role"] != "input",
                    f"backwards signal {start} to {end}")
        lines.append(line)
    return lines


def build(circuit, hp, placements, study):
    typed(sectors.base_study(study), Study, "study")
    typed(placements, list[Placement], "placements")
    require(type(hp) is int and hp in WIDTHS, f"unsupported HP {hp}")
    controls = {c["id"]: c for c in circuit["controls"] + circuit["supplemental"]}
    rotations = {p["control"]: p["rotation"] for p in placements}
    require(len(rotations) == len(placements) and rotations.keys() == controls.keys(), "placement set")
    offsets = {p["control"]: p for p in study["offsets"]}
    require(len(offsets) == len(study["offsets"]) and offsets.keys() <= controls.keys(), "offset set")
    require(study["faders"] == tracks(placements), "PTL30 track direction, B+/E− or dummy L")
    lines = signal_paths(circuit, controls, study["signal"])
    mpns = {key: line["mpn"] or "" for line in circuit["population"]["lines"] for key in line["controls"]}
    if "sectors" in study:
        sectors.check_target(circuit, controls, mpns, study["sectors"])
    parts = []
    for p in sorted(placements, key=lambda v: v["control"]):
        key = p["control"]
        c = controls[key]
        kind = KINDS[c["role"]]
        if kind == "knob" and mpns[key].startswith("RV09AF-40-"):
            kind = "trimmer"
        if kind == "trimmer":
            require(c["priority"] in ("secondary", "setup"), f"{key}: exposed trim is secondary")
        check_profile(key, kind, mpns[key], c["centre_zero"])
        require(p["rotation"] == 0 or kind == "window" and p["rotation"] == 180, f"{key}: rotation")
        if kind == "octave":
            require(c["states"] == OCTAVES, f"{key}: unsupported selector scale")
        if kind == "toggle":
            require(len(c["states"]) == 2 and all(len(s) <= 7 for s in c["states"]),
                    f"{key}: two short physical state labels required")
        if kind == "window":
            require(c["lamp"] and not c["centre_zero"], f"{key}: unipolar illuminated track")
        require(not c["centre_zero"] or kind in ("knob", "trimmer"), f"{key}: centre mark")
        # Keep logical IDs until the renderer assigns RV references.
        dx = offsets.get(key, {}).get("dx", 0.)
        dy = offsets.get(key, {}).get("dy", 21. if kind == "window" else None)
        require(abs(dx) <= 12 and (dy is None or abs(dy) <= (24 if kind == "window" else 12)),
                f"{key}: detached legend")
        parts.append(art.Part(key, kind, p["x"], p["y"], c["label"], BORES.get(kind, 7.),
                              bipolar=c["centre_zero"], ends=tuple(c["states"]) if kind == "toggle" else (),
                              red=kind == "lamp", dx=dx, dy=dy,
                              window=(3., 38., 1.5) if kind == "window" else ()))
    for pair in study["pairs"]:
        require(len(pair) == 2 and len(set(pair)) == 2 and set(pair) <= controls.keys(),
                "invalid paired gesture")
    panel = art.Panel(circuit["key"].lower(), WIDTHS[hp], 128.5, parts, signal=lines)
    return panel, rotations


def diagnose(circuit, hp, placements, study):
    panel, rotations = build(circuit, hp, placements, study)
    try:
        report = screen(panel, rotations, study["pairs"])
        if "sectors" in study:
            sectors.numerals(panel, report, study["sectors"])
        return report
    except KeyError as exc:
        raise ValueError(f"unsupported Jost glyph {exc}") from exc
