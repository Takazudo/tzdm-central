"""Generate the drawings with the project renderer. Run python3 -m prototype.D25.build."""
import json

from prototype.shared.contract import digest, require
from .fronts import CIRCUITS, ROOT, adapter, evidence, panel, render, widths
from .span import proof


def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")


def draw(circuit):
    key = circuit["key"]
    folder = ROOT/key
    folder.mkdir(exist_ok=True)
    layouts = []
    history = {"trials": []}
    for mode in ("Compact", "Play"):
        hp, points, intent = panel(key, mode == "Play")
        report = adapter.diagnose(circuit, hp, points, intent)
        require(not report.warnings, f"{key} {mode} lead over ink {report.warnings}")
        margins, views = render.render(circuit, hp, points, intent)
        layout = dict(id=mode, hp=hp, parts=points, margins=margins, generator_errors=[],
                      width_mm=widths.WIDTHS[hp], height_mm=128.5, width_source=widths.source(hp))
        layout["pass"] = True
        for kind, svg in views.items():
            file = folder/f"{mode}-{kind}.svg"
            file.write_bytes(svg.encode())
            layout[kind] = file.relative_to(ROOT).as_posix()
        if key.startswith("P122"):
            for kind, svg in proof(circuit, hp, points, intent, views):
                (folder/f"{mode}-span-{kind}.svg").write_bytes(svg.encode())
        history[mode] = intent
        layouts.append(layout)
    history["lower_hp"], failures = evidence.ladder(circuit, layouts[0], history["Compact"])
    save(folder/"study.json", history)
    return dict(key=key, circuit_sha256=digest(circuit), family=circuit["family"], version=1,
                scope="proposal", hold=True, tests="NOT RUN", selected="Compact", layouts=layouts,
                width_history=f"{key}/study.json", rejections=failures, comparison=f"{key}/README.md")


if __name__ == "__main__":
    from .guide import publish
    publish([draw(c) for c in CIRCUITS.values()])
