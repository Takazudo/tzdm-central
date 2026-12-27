"""Regenerate drawing evidence and playing pages from the accepted timbre interfaces."""
import json
from pathlib import Path

from prototype.shared.contract import digest
from .fronts import adapter, front, ladder, render, widths

ROOT = Path(__file__).resolve().parent
CIRCUITS = ROOT.parent / "C09"
VIEWS = {"visual_evidence": "Bare print", "plugged": "Patched", "cut": "Openings", "print": "1:1 sheet"}


def save(file, content):
    file.write_text(json.dumps(content, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")


def draw(circuit, folder, play):
    title = "Play" if play else "Compact"
    hp, points, intent = front(circuit["key"], play)
    report = adapter.diagnose(circuit, hp, points, intent)
    if report.warnings:
        raise ValueError((folder.name, title, report.warnings))
    margins, images = render(circuit, hp, points, intent)
    layout = dict(id=title, hp=hp, width_mm=widths.WIDTHS[hp], width_source=widths.source(hp),
                  height_mm=128.5, margins=margins, generator_errors=[], parts=points)
    layout["pass"] = True
    for view in VIEWS:
        path = folder / f"{title}-{view}.svg"
        path.write_bytes(images[view].encode("utf-8"))
        layout[view] = path.relative_to(ROOT).as_posix()
    return layout, intent


def generate(circuit):
    key = circuit["key"]
    folder = ROOT / key
    folder.mkdir(exist_ok=True)
    compact, first = draw(circuit, folder, False)
    play, second = draw(circuit, folder, True)
    lower, rejected = ladder(circuit, compact, first)
    save(folder / "study.json", dict(Compact=first, Play=second, lower_hp=lower, trials=[]))
    return dict(scope="proposal", version=1, key=key, hold=True, tests="NOT RUN",
                family=circuit["family"], circuit_sha256=digest(circuit),
                selected="Compact", layouts=[compact, play], rejections=rejected,
                comparison=f"{key}/README.md", width_history=f"{key}/study.json")


def build():
    from .pages import publish
    circuits = json.loads((CIRCUITS / "records.json").read_text())
    records = [generate(c) for c in circuits]
    publish(circuits, records)
    save(ROOT / "records.json", records)


if __name__ == "__main__":
    build()
