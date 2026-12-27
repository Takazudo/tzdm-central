"""Run from the root with python3 -m prototype.D05.build."""
import csv
import json
from importlib import import_module
from pathlib import Path

from prototype.shared.contract import digest
from .fronts import adapter, panel, widths
from .scale import dial_proof

render = import_module("prototype.panel-tools.render").render
ladder = import_module("prototype.panel-tools.evidence").ladder
ROOT = Path(__file__).resolve().parent
C05 = ROOT.parent / "C05"


def circuits():
    return json.loads((C05 / "records.json").read_text())


def check_front(c):
    """Match the port table, diagram, fitted control lines and all hand legends."""
    key = c["key"]
    with (C05 / "interfaces.csv").open(newline="") as f:
        ports = [row for row in csv.DictReader(f) if row["version"] == key]
    controls = {p["id"]: p for p in c["controls"]}
    assert not c["supplemental"]
    assert sorted(r["source"] for r in ports) == sorted(controls)
    lines = [line for line in c["population"]["lines"] if line["controls"]]
    assert sorted(k for line in lines for k in line["controls"]) == sorted(controls)
    for line in lines:
        assert line["qty"] == len(line["controls"]) == len(line["instances"])
        assert sorted(controls[k]["instance"] for k in line["controls"]) == sorted(line["instances"])
    for row in ports:
        k = row["source"]
        port = controls[k]
        line = next(line for line in lines if k in line["controls"])
        assert all(row[f] == (port[f] or "") for f in
                   ("label", "role", "block", "instance", "lamp", "priority", "function", "normal", "load", "range"))
        assert [x for x in (row["up"], row["down"]) if x] == port["states"]
        assert (line["mpn"], line["order_code"]) == (row["mpn"], row["order_code"])
        assert port["label"] == k[1:]
    return len(controls)


def draw(c):
    key = c["key"]
    folder = ROOT / key
    folder.mkdir(exist_ok=True)
    check_front(c)
    layouts, history = [], {"trials": []}
    for name in ("Compact", "Play"):
        hp, points, intent = panel(key, name == "Play")
        assert set(p["control"] for p in points) <= {k for route in intent["signal"] for k in route}
        report = adapter.diagnose(c, hp, points, intent)
        if report.failures() or report.warnings:
            raise ValueError((key, name, report.failures(), report.warnings))
        margins, files = render(c, hp, points, intent)
        layout = dict(id=name, hp=hp, width_mm=widths.WIDTHS[hp], height_mm=128.5,
                      width_source=widths.source(hp), parts=points, margins=margins, generator_errors=[])
        layout["pass"] = True
        for kind, svg in files.items():
            path = folder / f"{name}-{kind}.svg"
            path.write_bytes(svg.encode())
            layout[kind] = path.relative_to(ROOT).as_posix()
        if key.startswith("P025-"):
            proof = dial_proof(c, layout, intent, files["visual_evidence"])
            (folder / f"{name}-NEED.svg").write_bytes(proof.encode())
        layouts.append(layout)
        history[name] = intent
    # Also try the independent Play ordering at the first size below Compact.
    small, large = layouts
    trial_hp = small["hp"] - 1
    scale = widths.WIDTHS[trial_hp] / large["width_mm"]
    trial = [dict(p, x=round(p["x"] * scale, 4)) for p in large["parts"]]
    study = dict(history["Play"], faders=adapter.tracks(trial))
    failures = adapter.diagnose(c, trial_hp, trial, study).failures()
    if not failures:
        raise ValueError(f"{key} at {trial_hp} HP needs review")
    limit = min(failures, key=lambda m: m["actual_mm"]-m["required_mm"])
    lower, rejects = ladder(c, small, history["Compact"])
    history["lower_hp"] = lower
    save(folder / "study.json", history)
    return dict(version=1, key=key, family=c["family"], scope="proposal",
                hold=True, tests="NOT RUN", selected="Compact", circuit_sha256=digest(c),
                layouts=layouts, rejections=rejects, comparison=f"{key}/README.md",
                width_history=f"{key}/study.json"), limit


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")


def build():
    from .guide import describe, ledger
    records = []
    for c in circuits():
        design, other = draw(c)
        describe(ROOT, design, other)
        records.append(design)
    save(ROOT / "records.json", records)
    ledger(ROOT, records)


if __name__ == "__main__":
    build()
