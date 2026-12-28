"""Rebuild the panel ledger, comparisons and proofs from the accepted C24 records."""
import json
from pathlib import Path

from prototype.shared.contract import digest, require
from .fronts import adapter, ladder, panel, rendering, widths
from .scale import proofs

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / "C24"


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")


def draw(c):
    key = c["key"]
    print(key, flush=True)
    folder = ROOT / key
    folder.mkdir(exist_ok=True)
    layouts = []
    history = {"trials": []}
    for name in ("Compact", "Play"):
        hp, points, intent = panel(key, name == "Play")
        report = adapter.diagnose(c, hp, points, intent)
        require(not report.warnings, (key, name, report.warnings))
        margins, views = rendering.render(c, hp, points, intent)
        layout = dict(id=name, hp=hp, width_mm=widths.WIDTHS[hp], height_mm=128.5,
                      width_source=widths.source(hp), parts=points, margins=margins, generator_errors=[])
        layout["pass"] = True
        for view, data in views.items():
            file = folder / f"{name}-{view}.svg"
            file.write_bytes(data.encode())
            layout[view] = str(file.relative_to(ROOT))
        if key.startswith("P117"):
            for view, data in proofs(c, hp, points, intent):
                (folder / f"{name}-marked-{view}.svg").write_bytes(data.encode())
        history[name] = intent
        layouts.append(layout)
    history["lower_hp"], trials = ladder(c, layouts[0], history["Compact"])
    save(folder / "study.json", history)
    return dict(scope="proposal", key=key, family=c["family"], version=1, hold=True,
                tests="NOT RUN", circuit_sha256=digest(c), selected="Compact", layouts=layouts,
                rejections=trials, comparison=f"{key}/README.md", width_history=f"{key}/study.json")


def build():
    circuits = json.loads((SOURCE / "records.json").read_text())
    designs = [draw(c) for c in circuits]
    from .guide import write
    write(circuits, designs)
    save(ROOT / "records.json", designs)


if __name__ == "__main__":
    build()
