"""Build with python3 -m prototype.D03.build, or compare bytes with --check."""
import argparse
import json
from collections import Counter
from pathlib import Path

from prototype.shared.contract import digest, require
from .fronts import adapter, evidence, front, renderer, widths
from .music import GUIDES, LIGHT, NAMES, SKETCH

ROOT = Path(__file__).resolve().parent
VIEWS = dict(visual_evidence="Bare", cut="Cutouts", plugged="Plugged", print="1:1 sheet")


def number(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def validate(c, panel, study):
    key = c["key"]
    controls = {p["id"]: p for p in c["controls"]}
    require(not c["supplemental"], key)
    lines = [l for l in c["population"]["lines"] if l["controls"]]
    require(Counter(k for l in lines for k in l["controls"]) == Counter(controls.keys()), key)
    for line in lines:
        require(len(line["controls"]) == line["qty"], key)
        for k in line["controls"]:
            require(controls[k]["instance"] in line["instances"], k)
    labels = adapter.art.labels(panel)
    covered = {p for path in study["signal"] for p in path}
    for k, control in controls.items():
        names = [text for part, x, y, text, size in labels if part.ref == k]
        marks = ["−", "+"] if control["centre_zero"] else []
        require(names == [control["label"], *control["states"], *marks] and k in covered, k)


def build(check):
    def emit(path, value):
        if not isinstance(value, str):
            value = json.dumps(value, indent=2, ensure_ascii=False)+"\n"
        if check:
            require((ROOT/path).read_bytes() == value.encode(), f"stale {path}")
        else:
            (ROOT/path).parent.mkdir(exist_ok=True)
            (ROOT/path).write_bytes(value.encode())

    circuits = json.loads((ROOT.parent/"C03/records.json").read_text())
    require(len(circuits) == len(GUIDES) == 15, "incomplete rhythm group")
    designs = []
    index = ["# Five ways to play time", "",
             "Choose a version for its sound. Open its name to compare both fronts at equal height, "
             "trace each output and see every failed narrower trial. Bold HP marks the preferred study. "
             "Grip entries give the tightest pair and actual / required gap in mm with both hands modelled. "
             "[Method and limits](README.md) · [Visual review](review.md). Physical hold applies.", "",
             "| Version | Front parts | Compact HP | Play HP | HP saved vs sketch | Compact grip | Play grip |",
             "|---|---:|---:|---:|---:|---|---|"]
    for c in circuits:
        key = c["key"]
        model, change = key.split("-")
        gesture, reject, advice, compact, play = GUIDES[key]
        layouts, history, maps = [], {"trials": []}, []
        for i, (title, grouping) in enumerate(zip(("Compact", "Play"), (compact, play))):
            hp, parts, intent = front(key, bool(i))
            panel, _ = adapter.build(c, hp, parts, intent)
            validate(c, panel, intent)
            require(not adapter.diagnose(c, hp, parts, intent).warnings, key+" cord over ink")
            margins, art = renderer.render(c, hp, parts, intent)
            maps.append({m["check"]: m for m in margins})
            history[title] = intent
            column = [p["control"][1:] for p in parts if p["control"][0] in "io"]
            if model == "P013":
                cable = ("Let "+", ".join(column[:-4])+" fall down the left. "
                         "Drop ONE through FOUR below their own tracks so the wire never crosses the scale.")
            elif (model == "P015") == bool(i):
                cable = "Dress the left stack straight down, top to foot in this order — "+", ".join(column)+"."
            else:
                cable = ("Take the lower leads straight out below the sweep. Read left to right — "
                         +", ".join(column)+".")
            layout = dict(id=title, hp=hp, width_source=widths.source(hp), width_mm=panel.w,
                          height_mm=panel.h, parts=parts, grouping=grouping, cable_path=cable,
                          reach=grouping+" "+reject, generator_errors=[], margins=margins)
            layout["pass"] = True
            for view, svg in art.items():
                layout[view] = f"{key}/{title}-{view}.svg"
                emit(layout[view], svg)
            layouts.append(layout)
        lower, failures = evidence.ladder(c, layouts[0], history["Compact"])
        history["lower_hp"] = lower
        narrow, wide = [l["hp"] for l in layouts]
        old = SKETCH[key]
        reason = (f"Compact saves {wide-narrow} HP against Play and {old-narrow} HP against "
                  f"the {old} HP sketch. "+compact+" "+play)
        record = dict(key=key, version=1, family=c["family"], scope="proposal", hold=True,
                      tests="NOT RUN", circuit_sha256=digest(c), gesture=gesture, reject_test=reject,
                      layouts=layouts, selected="Compact", selection_reason=reason, rejections=failures,
                      comparison=f"{key}/README.md", width_history=f"{key}/study.json")
        designs.append(record)
        emit(record["width_history"], history)
        count = len(c["controls"])
        index.append(f"| [{key}]({record['comparison']}) | {count} | **{narrow}** | {wide} | {old-narrow} | "
                     f"{number(maps[0]['reach'])} | {number(maps[1]['reach'])} |")
        page = [f"# {NAMES[model]} · {change}", "", "**Proposal on physical hold. All hand and bench tests unrun.**",
                "", gesture, "", LIGHT[model], "", "**Curation.** "+advice, "", "## Compare the same patch", "",
                f"Prefer Compact at {narrow} HP. "+reason.split(". ")[0]+".", "",
                "**Try on both fronts.** "+reject, ""]
        for layout in layouts:
            links = " · ".join(f"[{label}]({Path(layout[v]).name})" for v, label in VIEWS.items())
            page += [f"### {layout['id']} · {layout['hp']} HP", "", layout["grouping"], "",
                     layout["cable_path"], "", f"{layout['width_mm']} × 128.5 mm · {layout['width_source']}",
                     "", links, ""]
        page += [f"[Flow and operating limits](../../C03/{key}.md) · [Parts](../../C03/{key}.csv) · "
                 "[Paths, fingers and track ends](study.json) · [Review](../review.md)", "",
                 f"Both views keep all {count} front parts. Each path includes the relevant circuit blocks. "
                 "The print uses these circuit names without aliases. Read switch positions from top to bottom.", "",
                 "| Legend | Function | States |", "|---|---|---|"]
        for ctrl in c["controls"]:
            page.append(f"| {ctrl['label']} | {ctrl['function']} | {' / '.join(ctrl['states']) or '—'} |")
        page += ["", "## Tightest clearances", "",
                 "Actual / required mm. Span gives room left inside a 105 mm reach. Feature gives the thin-print "
                 "screen threshold. [Model, tolerances and limits](../../panel-tools/README.md).", "",
                 "| Screen | Compact | Play |", "|---|---|---|"]
        for screen in sorted(maps[0].keys() | maps[1].keys()):
            page.append("| "+screen+" | "+" | ".join(number(m[screen]) if screen in m else "—" for m in maps)+" |")
        page += ["", "## Narrower trials", "",
                 f"Rear area alone needs at least {lower} HP with 109.8 mm available height. "
                 "Compress the Compact x centres in proportion to width, keeping y, legends and hardware sizes fixed. "
                 "Each rejection applies only to this trial.", "",
                 "| HP | Limiting check | Actual / required mm |", "|---:|---|---|"]
        page += [f"| {r['hp']} | {r['why']} | {number(r['limit'])} |" for r in failures]
        emit(record["comparison"], "\n".join(page)+"\n")
        print(key, narrow, wide, count, flush=True)
    emit("choices.md", "\n".join(index)+"\n")
    emit("records.json", designs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    build(parser.parse_args().check)
