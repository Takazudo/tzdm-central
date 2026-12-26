"""Prototype v1 wire types. Every field is required, including nullable fields."""
from typing import Literal, TypedDict


class Delta(TypedDict):
    add: list[str]
    remove: list[str]


class Instrument(TypedDict):
    id: str
    name: str
    family: str
    Core: list[str]
    A: Delta
    B: Delta


class Identity(TypedDict):
    key: str
    family: str
    controls: list[str]
    delta: Delta
    circuit_group: str
    design_group: str


class Study(TypedDict):
    scope: Literal["proposal", "fixture"]
    version: Literal[1]
    key: str
    family: str
    hold: Literal[True]
    tests: Literal["NOT RUN"]


class Control(TypedDict):
    id: str
    label: str
    role: str
    role_alias: str | None
    reason: str | None
    function: str
    priority: Literal["live", "secondary", "setup", "glance", "patch"]
    range: str
    normal: str
    load: str
    states: list[str]
    lamp: str | None
    centre_zero: bool
    block: str
    instance: str


class Block(TypedDict):
    id: str
    board: str
    domain: Literal["analog", "logic", "mixed", "power", "passive"]
    purpose: str
    behavior: str
    topology: str
    instances: list[str]


class Edge(TypedDict):
    source: str
    destination: str
    signal: str
    kind: str
    output: str
    input: str
    link: str | None


class Diagram(TypedDict):
    drawing: str
    blocks: list[Block]
    edges: list[Edge]


class Experiment(TypedDict):
    risk: str
    procedure: str
    criterion: str


class Behavior(TypedDict):
    timing: str
    startup: str
    reset: str
    simultaneous: str
    clipping: str
    inactive: str
    failure: str
    recovery: str
    impedance: str
    depth_with_cable: str
    processing: str | None


class Calculation(TypedDict):
    subject: str
    formula: str
    result: float
    units: str
    assumptions: str


class Need(TypedDict):
    id: str
    block: str
    role: str
    kind: Literal["front", "passive", "ic", "mate", "discrete", "power", "socket", "other"]
    terminals: str


class Channel(TypedDict):
    slot: str
    function: str


class Channels(TypedDict):
    instance: str
    capacity: int
    used: list[Channel]
    unused: list[Channel]
    bypass: list[str]


class Link(TypedDict):
    id: str
    first: str
    second: str
    signals: list[str]


class Source(TypedDict):
    id: str
    authority: Literal["manufacturer", "supplier", "project"]
    url: str
    revision: str
    locator: str
    date: str
    conditions: str
    verdict: Literal["PASS - primary-source confirmed", "CONFIRMED - distributor identity only",
                     "BLOCKER - deterministic spec violation", "NEEDS BENCH", "UNSOURCED",
                     "NOT APPLICABLE"]


class Gap(TypedDict):
    field: str
    consequence: str
    resolve: str


class Line(TypedDict):
    id: str
    board_role: str
    description: str
    value_spec: str
    tolerance: str
    rating: str
    package: str | None
    suffix: str | None
    manufacturer: str | None
    mpn: str | None
    supplier: str | None
    order_code: str | None
    assembly: Literal["standard", "global", "consigned", "hand", "unresolved"]
    rationale: str
    evidence: list[str]
    gaps: list[Gap]
    instances: list[str]
    qty: int
    controls: list[str]


class Extra(TypedDict):
    id: str
    category: Literal["dnp", "alternate", "finish", "lead", "mechanical"]
    description: str
    qty: int
    controls: list[str]


class Population(TypedDict):
    needs: list[Need]
    channels: list[Channels]
    links: list[Link]
    lines: list[Line]
    fitted: int
    extras: list[Extra]
    csv: str


class Circuit(Study):
    delta: Delta
    patch: str
    controls: list[Control]
    supplemental: list[Control]
    diagram: Diagram
    behavior: Behavior
    calculations: list[Calculation]
    experiment: Experiment
    population: Population
    sources: list[Source]
    analysis: str


class Placement(TypedDict):
    control: str
    x: float
    y: float
    rotation: float
    group: str


class Margin(TypedDict):
    check: str
    pair: str
    actual_mm: float
    required_mm: float
    basis: str


Layout = TypedDict("Layout", {
    "id": Literal["Compact", "Play"], "hp": int, "width_mm": float, "height_mm": float,
    "width_source": str, "grouping": str, "cable_path": str, "reach": str,
    "visual_evidence": str, "cut": str, "plugged": str, "print": str,
    "pass": Literal[True], "generator_errors": list[str], "margins": list[Margin],
    "parts": list[Placement],
})


class Rejection(TypedDict):
    hp: int
    why: str
    limit: Margin


class Design(Study):
    circuit_sha256: str
    gesture: str
    reject_test: str
    layouts: list[Layout]
    selected: Literal["Compact", "Play"]
    selection_reason: str
    rejections: list[Rejection]
    width_history: str
    comparison: str


class IndexEntry(Study):
    name: str
    path: str
    circuit_group: str
    design_group: str
    selected: str
    hp: int
    fitted: int
    open_lines: int
