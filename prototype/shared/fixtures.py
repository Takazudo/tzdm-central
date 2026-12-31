"""Synthetic join tests only. No device, layout or source here is a proposal."""
import copy
import json
import tempfile
from pathlib import Path

from .check import require_manifests
from .circuits import check_circuit
from .contract import GROUPS, ROLES, decode, digest, expand, parse_register, require
from .designs import MINIMUM, check_design
from .groups import load_all, load_group, owned

TEST = "Synthetic contract test only"
PILOTS = {
    "P001": (["tTIE1", "tTIE2", "tTIE3", "tTIE4"], ["iSTART", "tONCE", "oDONE"]),
    "P061": (["oLAST", "iCLEAR"], ["oSTILL", "kDWELL"]),
    "P106": (["iFREEZ"], ["oRANK"]),
    "P130": (["iONCE"], ["tREV"]),
}
REMOVALS = {"P021": ("sWINDOW", ["sWINA", "sWINB"]), "P055": ("iPACE", ["iHI", "iLO"]),
            "P059": ("sOPEN", ["sRATE", "sSPAN"]), "P069": ("sPULL", ["sUP", "sDOWN"]),
            "P080": ("oCLAP", ["kPAN", "oL", "oR"])}
GROUP_CONTROLS = (
    199, 211, 157, 159, 173, 188, 159, 149, 158, 166, 153, 153, 130, 137,
    130, 158, 201, 144, 178, 164, 253, 286, 205, 233, 248, 271, 131, 192,
    142, 145, 140, 147, 126, 131,  # P141–P170
    119, 116, 125, 128, 119, 125,  # Resonators
    128, 131, 134, 128, 128, 131,  # Effects
    116, 125, 125, 131, 137, 122,  # DSP
)


def fixture(identity):
    key = identity["key"]
    header = dict(scope="fixture", version=1, hold=True, tests="NOT RUN", key=key, family=identity["family"])
    controls, needs, lines = [], [], []

    def add(instance, block, kind, role, panel):
        needs.append(dict(id=instance, block=block, role=role, kind=kind, terminals=TEST))
        fields = ["manufacturer", "mpn", "suffix", "package", "supplier", "order_code", "assembly"]
        gaps = [dict(field=k, consequence=TEST, resolve=TEST) for k in fields]
        lines.append(dict(id="line-" + instance, board_role=block, description=TEST,
                          value_spec=TEST, tolerance=TEST, rating=TEST, manufacturer=None,
                          mpn=None, package=None, suffix=None, supplier=None, order_code=None,
                          assembly="unresolved", rationale=TEST, evidence=["test"], gaps=gaps,
                          instances=[instance], qty=1, controls=panel))

    for i, k in enumerate(identity["controls"] + ["extra-status"]):
        role = ROLES.get(k[0], "indicator")
        label = "LEGEND" if i == 0 else k[1:]
        controls.append(dict(id=k, label=label, role=role, role_alias=None, reason=TEST, function=TEST,
                             priority="live", range=TEST, normal=TEST, load=TEST, lamp=TEST,
                             states=["low", "high"] if k.startswith("t") else [],
                             centre_zero=k.startswith("b"), block="front", instance=f"p{i}"))
        add(f"p{i}", "front", "front", role, [k])
    for part, block, kind in [("cap", "rear", "passive"), ("chip", "rear", "ic"),
                              ("a", "front", "mate"), ("b", "rear", "mate")]:
        add(part, block, kind, TEST, [])
    blocks = [dict(id=k, board=k, domain="mixed", purpose=TEST, behavior=TEST, topology=TEST,
                   instances=[n["id"] for n in needs if n["block"] == k]) for k in ("front", "rear")]
    edge = dict(source="front", destination="rear", signal="test", kind=TEST,
                output="send", input="receive", link="ab")
    diagram = dict(blocks=blocks, edges=[edge], drawing="diagram.svg")
    link = dict(id="ab", first="a", second="b", signals=["test"])
    chip = dict(instance="chip", capacity=2, used=[dict(slot="A", function="buffer")],
                unused=[dict(slot="B", function="parked")], bypass=["cap"])
    population = dict(needs=needs, lines=lines, channels=[chip], links=[link], fitted=len(needs),
                      extras=[dict(id="knob", category="finish", description=TEST, qty=1,
                                   controls=[controls[0]["id"]])], csv=key + ".csv")
    source = dict(id="test", authority="project", url="https://example.invalid/test", revision="test",
                  date="2000-01-01", locator=TEST, conditions=TEST, verdict="UNSOURCED")
    behavior = dict.fromkeys("timing startup reset simultaneous clipping inactive failure recovery "
                             "impedance depth_with_cable processing".split(), TEST)
    circuit = dict(**header, delta=copy.deepcopy(identity["delta"]), patch=TEST,
                   controls=controls[:-1], supplemental=controls[-1:], population=population,
                   sources=[source], analysis="analysis.md", diagram=diagram, behavior=behavior,
                   calculations=[dict(subject=TEST, formula="1 + 1", result=2, units=TEST,
                                      assumptions=TEST)],
                   experiment=dict(risk=TEST, procedure=TEST, criterion=TEST))
    layouts = []
    for name, cols in [("Compact", 5), ("Play", 4)]:
        points = [dict(control=k["id"], x=6 + i % cols * 12, y=8 + i // cols * 13,
                       rotation=0, group=TEST) for i, k in enumerate(controls)]
        margins = [dict(check=k, pair=TEST, required_mm=v, actual_mm=v+1, basis=TEST)
                   for k, v in MINIMUM.items()]
        views = {k: name + "-" + k + ".svg" for k in ("visual_evidence", "cut", "plugged", "print")}
        layouts.append(dict(id=name, hp=14, width_mm=70.8, height_mm=128.5, width_source=TEST,
                            grouping=name, cable_path=TEST, reach=TEST, margins=margins,
                            generator_errors=[], parts=points, **views, **{"pass": True}))
    limit = dict(check="body", pair=TEST, required_mm=0, actual_mm=-1, basis=TEST)
    design = dict(**header, circuit_sha256=digest(circuit), gesture=TEST, reject_test=TEST,
                  layouts=layouts, selected="Compact", selection_reason=TEST,
                  rejections=[dict(hp=12, why=TEST, limit=limit)], width_history="history.md",
                  comparison="comparison.md")
    return circuit, design


def reject(reason, operation):
    try:
        operation()
    except ValueError as error:
        if reason in str(error):
            return
        raise
    raise RuntimeError(f"accepted invalid fixture: {reason}")


def combine(circuit, first, second):
    lines = circuit["population"]["lines"]
    a, b = [next(line for line in lines if i in line["instances"]) for i in (first, second)]
    a["instances"].extend(b["instances"])
    a["controls"].extend(b["controls"])
    a["qty"] += b["qty"]
    lines.remove(b)


def set_toggle(circuit, states):
    switch = next(c for c in circuit["controls"] if c["id"] == "tTIE1")
    switch["states"] = states


REGRESSIONS = [
    ("mixed physical kinds", lambda c: combine(c, "cap", "chip")),
    ("mixed physical kinds", lambda c: combine(c, "p0", "a")),
    ("different front roles", lambda c: combine(c, "p0", "p4")),
    ("toggle meanings", lambda c: set_toggle(c, ["On", "on"])),
    ("toggle meanings", lambda c: set_toggle(c, ["On", "Ｏｎ"])),
    ("toggle meanings", lambda c: set_toggle(c, ["Hold now", "Hold   now"])),
]


def mutations(identity):
    circuit, design = fixture(identity)
    compatible = copy.deepcopy(circuit)
    combine(compatible, "p0", "p1")
    check_circuit(compatible, identity)
    bad_circuits = [
        *REGRESSIONS,
        ("printed labels", lambda c: c["controls"][1].update(label="legend")),
        ("missing or extra", lambda c: c["diagram"].pop("edges")),
        ("connector signals", lambda c: c["diagram"]["edges"].clear()),
        ("stale delta", lambda c: c["delta"]["add"].pop()),
        ("fitted ledger", lambda c: c["population"]["lines"].pop(-4)),
        ("block ledger", lambda c: c["population"]["needs"].pop(-4)),
        ("IC capacity", lambda c: c["population"]["channels"][0]["used"].append(dict(slot="C", function=TEST))),
        ("channel slot", lambda c: c["population"]["channels"][0]["unused"][0].update(slot="A")),
        ("alias reason", lambda c: c["controls"][0].update(reason=None)),
        ("connector end", lambda c: c["population"]["links"][0].update(second="a")),
        ("control assignment", lambda c: c["population"]["lines"][0].update(controls=[])),
        ("front role", lambda c: c["controls"][0].update(role="output")),
        ("quantity", lambda c: c["population"]["lines"][0].update(qty=2)),
        ("expected", lambda c: c.update(hold=False)),
        ("expected", lambda c: c.update(hold=1)),
        ("extra", lambda c: c.update(released=True)),
    ]
    def move_accessory_only(d):
        compact, play = d["layouts"]
        play["parts"] = copy.deepcopy(compact["parts"])
        play["parts"][-1]["x"] += 2

    def rescale(d):
        compact, play = d["layouts"]
        play["parts"] = copy.deepcopy(compact["parts"])
        for point in play["parts"]:
            point["x"] = point["x"] * 0.9 + 1

    bad_designs = [
        ("mixed record scope", lambda d: d.update(scope="proposal")),
        ("cloned layout", move_accessory_only),
        ("cloned layout", rescale),
        ("cloned layout", lambda d: d["layouts"][1].update(parts=d["layouts"][0]["parts"])),
        ("insufficient margin", lambda d: d["layouts"][0]["margins"][0].update(actual_mm=0.59)),
        ("missing margins", lambda d: d["layouts"][1].update(margins=[])),
        ("finite", lambda d: d["layouts"][0]["parts"][0].update(y=float("nan"))),
        ("generator errors", lambda d: d["layouts"][0]["generator_errors"].append("collision")),
        ("panel set", lambda d: d["layouts"][0]["parts"].pop()),
        ("wider selection", lambda d: d["layouts"][0].update(hp=16, width_mm=81)),
        ("stale circuit", lambda d: d.update(circuit_sha256="wrong")),
        ("expected", lambda d: d.update(tests="PASSED")),
    ]
    for reason, mutate in bad_circuits:
        c = copy.deepcopy(circuit)
        mutate(c)
        reject(reason, lambda: check_circuit(c, identity))
    for reason, mutate in bad_designs:
        d = copy.deepcopy(design)
        mutate(d)
        reject(reason, lambda: check_design(d, circuit))
    print(f"Rejected {len(bad_circuits) + len(bad_designs)} circuit and design mutations")


def write_csv(directory, c):
    pop = c["population"]
    csv = "instance,line\n" + "".join(f"{i},{line['id']}\n" for line in pop["lines"]
                                      for i in line["instances"])
    (directory / pop["csv"]).write_text(csv, encoding="utf-8")


def collection_mutations(root, data):
    """Keep the CSV, quantities and circuit hash consistent so only the intended check fails."""
    c_path, d_path = root / "C01/records.json", root / "D01/records.json"
    circuits = decode(c_path.read_text(encoding="utf-8"))
    designs = decode(d_path.read_text(encoding="utf-8"))
    original = next(c for c in circuits if c["key"] == "P001-A")
    design = next(d for d in designs if d["key"] == original["key"])

    def install(circuit):
        c_path.write_text(json.dumps([circuit if c is original else c for c in circuits]),
                          encoding="utf-8")
        write_csv(c_path.parent, circuit)
        design["circuit_sha256"] = digest(circuit)
        d_path.write_text(json.dumps(designs), encoding="utf-8")

    for reason, mutate in REGRESSIONS:
        circuit = copy.deepcopy(original)
        mutate(circuit)
        install(circuit)
        reject(reason, lambda: load_all(root, data, fixtures=True))
    compatible = copy.deepcopy(original)
    combine(compatible, "p0", "p1")
    install(compatible)
    _, projected = load_group(root, data, "D01", fixtures=True)
    variant = next(row for row in projected if row["key"] == original["key"])
    require(any(line["instances"] == ["p0", "p1"] and line["qty"] == 2
                for line in variant["lines"]), "compatible faders lost from projection")
    install(original)
    print(f"Rejected {len(REGRESSIONS)} reconciled collection mutations and retained paired faders")


def populate(root, identities):
    for tool in ("circuit-tools", "panel-tools"):
        (root / tool).mkdir()
        (root / tool / "validate.py").write_text(
            "def validate_group(directory, circuits, designs):\n"
            "    if len(circuits) != 15 or len(designs) != (15 if directory.name[0]=='D' else 0):\n"
            "        raise ValueError('plugin arguments')\n", encoding="utf-8")
    groups = {}
    for identity in identities.values():
        c, d = fixture(identity)
        for group, row in [(identity["circuit_group"], c), (identity["design_group"], d)]:
            folder = root / group
            if group not in groups:
                folder.mkdir()
                groups[group] = []
                files = [c["analysis"], c["diagram"]["drawing"]] if row is c else [
                    d["width_history"], d["comparison"],
                    *(x[k] for x in d["layouts"] for k in ("visual_evidence", "cut", "plugged", "print"))]
                for path in files:
                    (folder / path).write_text(TEST, encoding="utf-8")
            groups[group].append(row)
        write_csv(root / identity["circuit_group"], c)
    for group, rows in groups.items():
        (root / group / "records.json").write_text(json.dumps(rows), encoding="utf-8")


def extension_mutations(identities):
    raw = Path(__file__).with_name("instruments.jsonl").read_bytes()
    lines = raw.splitlines(keepends=True)
    reject("instrument lock changed through P140", lambda: parse_register(raw.replace(b"Rumble Press", b"Rumble Grid")))
    reject("instrument lock changed through P170", lambda: parse_register(raw.replace(b"Twelve Doors", b"Twelve Gates")))
    reject("instrument lock", lambda: parse_register(raw + lines[-1]))
    reject("instrument lock", lambda: parse_register(b"".join(lines[:-1])))
    reject("instrument lock", lambda: parse_register(raw.replace(b'"P260"', b'"P259"')))
    last = decode(lines[-1])
    for key in ("P000", "P261", "P01"):
        reject("study out of range", lambda: expand(dict(last, id=key)))
    for extra in ("iA", "kA"):
        reject("duplicate", lambda: expand(dict(last, Core=last["Core"] + [extra])))
    lines[-2], lines[-1] = lines[-1], lines[-2]
    reject("instrument lock", lambda: parse_register(b"".join(lines)))
    reject("instrument lock", lambda: parse_register(raw.replace(b"Scale Sweep", b"Scale Sweeq")))

    require(len(GROUPS) == len(GROUP_CONTROLS) == 52, "group coverage")
    for n, count in enumerate(GROUP_CONTROLS, 1):
        members = [identities[f"P{i:03}-{v}"] for i in range(n * 5 - 4, n * 5 + 1)
                   for v in ("Core", "A", "B")]
        require(all(v["circuit_group"] == f"C{n:02}" and v["design_group"] == f"D{n:02}"
                    for v in members) and sum(len(v["controls"]) for v in members) == count,
                f"group {n} ownership or control count")

    for study in ("P141", "P170", "P171", "P201", "P231", "P260"):
        for version, other in (("A", "B"), ("B", "A")):
            expected = identities[f"{study}-{version}"]
            circuit, _ = fixture(expected)
            circuit["delta"] = identities[f"{study}-{other}"]["delta"]
            reject("stale delta", lambda: check_circuit(circuit, expected))

    expected = identities["P140-B"]
    circuit, _ = fixture(expected)
    reject("identity", lambda: check_circuit(circuit, identities["P139-B"]))
    reject("identity", lambda: check_circuit(dict(circuit, family="drum-circuits"), expected))
    wrong = dict(circuit, delta=identities["P140-A"]["delta"])
    reject("stale delta", lambda: check_circuit(wrong, expected))
    reject("expected (1,)", lambda: check_circuit(dict(circuit, version=2), expected))
    reject("scope: expected", lambda: check_circuit(dict(circuit, scope="test"), expected))
    for study in ("P139", "P140"):
        for version in ("Core", "A", "B"):
            identity = identities[f"{study}-{version}"]
            controls = identity["controls"].copy()
            controls.remove("kDUCK")
            missing, _ = fixture(dict(identity, controls=controls))
            reject("front set", lambda: check_circuit(missing, identity))

    last = identities["P170-B"]
    circuit, _ = fixture(last)
    check_circuit(circuit, last)
    reject("identity", lambda: check_circuit(circuit, identities["P169-B"]))
    reject("identity", lambda: check_circuit(dict(circuit, family="time-quantizers"), last))
    reject("stale delta", lambda: check_circuit(dict(circuit, delta=identities["P170-A"]["delta"]), last))
    for version in ("Core", "A", "B"):
        identity = identities[f"P170-{version}"]
        missing, _ = fixture(dict(identity, controls=[c for c in identity["controls"] if c != "oPITCH"]))
        reject("front set", lambda: check_circuit(missing, identity))


def self_test(data):
    _, identities = data
    for study, changes in PILOTS.items():
        for version, additions in zip(("A", "B"), changes):
            require(identities[f"{study}-{version}"]["delta"] == dict(add=additions, remove=[]),
                    f"{study} pilot")
    for study, (old, additions) in REMOVALS.items():
        require(identities[study + "-B"]["delta"] == dict(add=additions, remove=[old]),
                f"{study} removal")
    extension_mutations(identities)
    mutations(identities["P001-A"])
    reject("duplicate", lambda: decode('{"hold":false,"hold":true}'))
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        populate(root, identities)
        require_manifests(root)
        reject("wrong record scope", lambda: load_all(root, data))
        collection_mutations(root, data)
        index, rows = load_all(root, data, fixtures=True)
        require(len(index) == len(rows) == 780, "projection")
        for count, controls, fitted in ((420, 5086, 7186), (510, 5917, 8467), (780, 8185, 12085)):
            prefix = rows[:count]
            require(sum(len(r["controls"]) for r in prefix) == controls and
                    sum(r["fitted"] for r in prefix) == fitted and
                    sum(len(r["layouts"]) for r in prefix) == count * 2, f"{count} fixture totals")
        for group in ("C00", "D00", "C53", "D53"):
            reject("unknown group", lambda: load_group(root, data, group, fixtures=True))
        for group in ("C28", "D28", "C34", "D34", "C52", "D52"):
            last = root / group / "records.json"
            saved = last.read_bytes()
            last.unlink()
            reject(f"{group}/records.json", lambda: require_manifests(root))
            reject(f"{group}/records.json", lambda: load_all(root, data, fixtures=True))
            last.write_bytes(saved)
        load_group(root, data, "C01", fixtures=True)
        reject("unsafe path", lambda: owned(root, "C01/../D01/records.json"))
        first = root / "C01/records.json"
        rows_c = decode(first.read_text(encoding="utf-8"))
        first.write_text(json.dumps(rows_c[:-1]), encoding="utf-8")
        reject("exactly its 15", lambda: load_all(root, data, fixtures=True))
        first.write_text(json.dumps(rows_c), encoding="utf-8")
        (root / "panel-tools/validate.py").write_text("def validate_group(*a): return False\n")
        reject("must raise", lambda: load_group(root, data, "D01", fixtures=True))
        (root / "panel-tools/validate.py").unlink()
        reject("missing or empty", lambda: load_group(root, data, "D01", fixtures=True))
        csv_path = root / "C01/P001-Core.csv"
        saved = csv_path.read_bytes()
        csv_path.write_text("instance,line\n", encoding="utf-8")
        reject("CSV differs", lambda: load_group(root, data, "C01", fixtures=True))
        csv_path.write_bytes(saved)
        (root / "C01/diagram.svg").unlink()
        reject("missing or empty", lambda: load_group(root, data, "C01", fixtures=True))
    print("Verified pilot changes, ownership, plugin failure, JSON keys, paths and partial rejection")
    return rows
