"""Regenerate the proposed fronts from the reviewed C13 manifest."""
import json
from pathlib import Path

from prototype.shared.contract import digest
from .fronts import adapter, ladder, panel, render, widths
from .notes import FRONTS, NOTES, LANDMARK

ROOT = Path(__file__).resolve().parent
VIEWS = dict(visual_evidence="Bare", cut="Cut", plugged="Plugged", print="1:1 sheet")


def save(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")


def metric(m):
    return f"{m['actual_mm']:g} / {m['required_mm']:g}"


def build(c):
    key = c["key"]
    model, version = key.split("-")
    title, prior, small, large, light = FRONTS[model]
    old = prior[("Core", "A", "B").index(version)]
    gesture, distinction, reject, advice = NOTES[key]
    folder = ROOT/key
    folder.mkdir(exist_ok=True)
    layouts, history, limits = [], {"trials": []}, []
    for i, (name, (group, cable)) in enumerate(zip(("Compact", "Play"), (small, large))):
        hp, points, intent = panel(key, bool(i))
        report = adapter.diagnose(c, hp, points, intent)
        if report.warnings:
            raise ValueError((key, name, report.warnings))
        margins, files = render(c, hp, points, intent)
        grouping = (group+" "+LANDMARK.get(key, ("", ""))[i]).strip()
        layout = dict(id=name, hp=hp, width_mm=widths.WIDTHS[hp], height_mm=128.5,
                      width_source=widths.source(hp), parts=points, margins=margins,
                      grouping=grouping, reach=grouping+" "+reject, cable_path=cable, generator_errors=[])
        layout["pass"] = True
        for view in VIEWS:
            path = folder/f"{name}-{view}.svg"
            path.write_bytes(files[view].encode())
            layout[view] = str(path.relative_to(ROOT))
        history[name] = intent
        layouts.append(layout)
        limits.append({m["check"]: m for m in margins})
    lower, trials = ladder(c, layouts[0], history["Compact"])
    history["lower_hp"] = lower
    save(folder/"study.json", history)
    narrow, wide = [x["hp"] for x in layouts]
    delta = f"saves {old-narrow} HP against the {old} HP sketch" if old > narrow else "keeps the earlier width"
    decision = (f"Compact preserves the full gesture at {narrow} HP in the screen. It {delta} "
                f"and saves {wide-narrow} HP against Play. "+small[0]+" Play offers another reach. "+large[0])
    design = dict(scope="proposal", version=1, key=key, family=c["family"], circuit_sha256=digest(c),
                  hold=True, tests="NOT RUN", gesture=gesture, reject_test=reject, selection_reason=decision,
                  selected="Compact", layouts=layouts, rejections=trials, comparison=f"{key}/README.md",
                  width_history=f"{key}/study.json")
    controls = c["controls"]
    lines = [f"# {title} · {version}", "", "**Proposed · physical hold · hand and bench tests NOT RUN**", "",
             gesture, "", distinction, "", light, "", "**Curation.** "+advice, "",
             "## Compare at equal height", "", decision, "", "**Try both.** "+reject, ""]
    for layout in layouts:
        links = " · ".join(f"[{label}]({Path(layout[v]).name})" for v, label in VIEWS.items())
        lines += [f"### {layout['id']} · {layout['hp']} HP", "", layout["grouping"], "", layout["cable_path"], "",
                  f"{layout['width_mm']} × 128.5 mm · {layout['width_source']}", "", links, ""]
    lines += ["## Follow the signal", "",
              f"[Circuit and playing states](../../C13/{key}.md) · [Population](../../C13/{key}.csv) · "
              "[Paths and polarity](study.json) · [Review](../review.md)", "",
              "Both drawings keep each legend and all switch positions. Arrows list upper then lower states. "
              "No label ink lies beneath the modelled vertical leads. Test oblique drape separately.", "",
              "| Control | Legend | Function |", "| --- | --- | --- |"]
    for p in controls:
        label = " · ".join(filter(None, [p["label"], " → ".join(p["states"])]))
        lines.append(f"| {p['id']} | {label} | {p['function']} |")
    lines += ["", "## Limiting dimensions", "",
              "Actual / required in mm. Span shows room remaining within 105 mm. Feature is a checked threshold. "
              "See [screen assumptions](../../panel-tools/README.md) for the proposed envelopes.", "",
              "| Screen | Compact | Play |", "| --- | --- | --- |"]
    for kind in sorted(limits[0].keys() | limits[1].keys()):
        cells = [f"{m[kind]['pair']} · {metric(m[kind])}" if kind in m else "—" for m in limits]
        lines.append(f"| {kind} | "+" | ".join(cells)+" |")
    lines += ["", "## Narrower trials", "",
              f"At {lower} HP the sum of the rear rectangles first fits by area on a support inset 0.1 mm "
              "each side and 109.8 mm high. Hold y, part sizes, type and hand reserves fixed. Reduce only "
              "the x coordinates in proportion to width. Each failure rejects that arrangement alone.", "",
              "| HP | Trial | Actual / required mm |", "| --- | --- | --- |"]
    lines.extend(f"| {t['hp']} | {t['why']} | {metric(t['limit'])} |" for t in trials)
    (folder/"README.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
    grips = [m["reach"] for m in limits]
    last = trials[-1]["limit"]
    cells = [f"[{key}]({key}/README.md)", str(len(controls)), f"**{narrow}**", str(wide), str(old-narrow),
             *(m["pair"]+" · "+metric(m) for m in grips), last["pair"]+" · "+metric(last)]
    return design, "| "+" | ".join(cells)+" |"


if __name__ == "__main__":
    rows, ledger = zip(*(build(c) for c in json.loads((ROOT.parent/"C13/records.json").read_text())))
    save(ROOT/"records.json", rows)
    header = ["# Compare fifteen instruments", "", "Bold marks the chosen HP. Savings are against the earlier "
              "sketch. Grip and rejected constraints show actual / required mm. Follow each version for all "
              "four views, the label and path checks, reach test and full ladder. [Review](review.md) · Physical hold.",
              "", "| Instrument | Roles | Compact | Play | Saved | Compact grip | Play grip | One HP less |",
              "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    (ROOT/"choices.md").write_text("\n".join(header+list(ledger))+"\n", encoding="utf-8")
