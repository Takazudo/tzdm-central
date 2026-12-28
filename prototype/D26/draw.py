"""Rebuild the comparison plates, using the shared renderer without modifying its output."""
import json
from .fronts import ROOT, CIRCUITS, adapter, widths, renderer, ladder


def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def draw(c, front):
    folder = ROOT / c["key"]
    folder.mkdir(exist_ok=True)
    history = {"trials": []}
    layouts = []
    for name in ("Compact", "Play"):
        hp, pts, intent = front(c, name == "Play")
        report = adapter.diagnose(c, hp, pts, intent)
        if report.warnings or report.failures():
            raise ValueError((c["key"], name, report.warnings, report.failures()))
        layout = dict(id=name, hp=hp, width_mm=widths.WIDTHS[hp], height_mm=128.5,
                      width_source=widths.source(hp), parts=pts, generator_errors=[])
        if name == "Compact":
            history["lower_hp"], failures = ladder(c, layout, intent)
        history[name] = intent
        layout["margins"], files = renderer.render(c, hp, pts, intent)
        for role, svg in files.items():
            path = folder / f"{name}-{role}.svg"
            path.write_bytes(svg.encode())
            layout[role] = str(path.relative_to(ROOT))
        layout["pass"] = True
        layouts.append(layout)
        print(c["key"], name, hp, flush=True)
    save(folder / "study.json", history)
    return layouts, failures
