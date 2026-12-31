"""Draw D30 from the reviewed C30 records. `--check` compares every file and writes nothing."""
import argparse
import json
from importlib import import_module
from pathlib import Path

from shapely.geometry import box
from shapely.ops import unary_union

from prototype.shared.contract import digest, require
from prototype.shared.designs import check_design

from .fronts import adapter, plan, widths
from .playing import CHOICE, HANDS, TASKS

ROOT = Path(__file__).resolve().parent
C30 = ROOT.parent / "C30"
evidence = import_module("prototype.panel-tools.evidence")
render = import_module("prototype.panel-tools.render").render
CHECK = False


def save(path, body):
    data = body.encode("utf-8")
    if CHECK:
        require(path.read_bytes() == data, f"{path.relative_to(ROOT)} differs from the build")
    else:
        path.write_bytes(data)


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def circuits():
    data = json.loads((C30 / "records.json").read_text(encoding="utf-8"))
    known = json.loads((C30 / "digests.json").read_text(encoding="utf-8"))
    require(len(data) == 15 and {c["key"]: digest(c) for c in data} == known and known.keys() == TASKS.keys(),
            "C30 records and digests differ")
    return data


def limit(m):
    return f"{m['pair']} · {m['actual_mm']} / {m['required_mm']}"


def title_cover(panel):
    """The module name stands at the bottom right, where cables hang."""
    jacks = [p for p in panel.parts if p.kind in adapter.art.JACKS]
    cables = unary_union([box(p.x - 2, p.y, p.x + 2, panel.h) for p in jacks])
    name = adapter.art.title(panel)[1][-1]
    return 100 * cables.intersection(name).area / name.area


def cable_path(panel, points):
    jacks = [p for p in points if p["control"][0] in "io"]
    order = " → ".join(p["control"][1:] for p in jacks)
    behind = sum(any(q["x"] == p["x"] and q["y"] < p["y"] for q in jacks) for p in jacks)
    stacked = f"{behind} plugs sit behind a cable from a jack above them, so bend that cable aside to reach them. " if behind else ""
    return (f"{order}. Cables hang straight down. {stacked}No printed control name is under a cable. "
            f"They cover {title_cover(panel):.0f} % of the module name at the bottom right.")


def draw(c, folder, second):
    hp, points, intent = plan(c, second)
    name = "Play" if second else "Compact"
    panel, _ = adapter.build(c, hp, points, intent)
    report = adapter.diagnose(c, hp, points, intent)
    require(not report.warnings, f"{c['key']} {name} {report.warnings}")
    margins, files = render(c, hp, points, intent)
    hands = HANDS[c["key"][:4]]
    layout = dict(
        id=name, hp=hp, width_mm=panel.w, height_mm=panel.h, width_source=widths.source(hp), grouping=hands[second],
        generator_errors=[], margins=margins, parts=points,
        reach=f"{hands[2 + second]} Tightest place for two fingers, in mm: {limit(report.limits['reach'])}.",
        cable_path=cable_path(panel, points))
    layout["pass"] = True
    for view, svg in files.items():
        path = folder / f"{name}-{view}.svg"
        save(path, svg)
        layout[view] = path.relative_to(ROOT).as_posix()
    return layout, intent


def page(c, row, lower, other):
    key = c["key"]
    lines = [f"# {key} · {row['layouts'][0]['hp']} HP or {row['layouts'][1]['hp']} HP", "",
             "**Physical hold. Paper, hand, cable and hardware tests NOT RUN.**", "", row["gesture"], "",
             row["selection_reason"], "", "**Reject it if:** " + row["reject_test"], "",
             f"[What the pictures showed](../review.md#{key.lower()}) · [Circuit](../../C30/{key}.md) · [Paths and marks](study.json)", ""]
    for x in row["layouts"]:
        lines += [f"## {x['id']} · {x['hp']} HP · {x['width_mm']} × 128.5 mm", "", x["grouping"], "", x["reach"], "", x["cable_path"], "",
                  "Width: " + x["width_source"], "",
                  " · ".join(f"[{label}]({Path(x[view]).name})" for view, label in
                             (("visual_evidence", "Bare"), ("plugged", "All cables"), ("cut", "Cut lines"), ("print", "Paper test, 50 mm line"))), ""]
    lines += ["## Same parts on both fronts", "", f"Circuit digest `{row['circuit_sha256']}`. Positions are x, y in mm from the upper left.", "",
              "| ID | Printed | Compact | Play |", "| --- | --- | --- | --- |"]
    for ctrl in c["controls"]:
        spots = [next(p for p in x["parts"] if p["control"] == ctrl["id"]) for x in row["layouts"]]
        lines.append(f"| {ctrl['id']} | {' / '.join([ctrl['label'], *ctrl['states']])} | " + " | ".join(
            f"{p['x']:g}, {p['y']:g}" + (" turned 180°" if p["rotation"] else "") for p in spots) + " |")
    lines += ["", "## Tightest distances", "", "Found / needed, in mm.", "", "| Check | Compact | Play |", "| --- | --- | --- |"]
    found = [{m["check"]: limit(m) for m in x["margins"]} for x in row["layouts"]]
    lines += [f"| {n} | {found[0].get(n, '—')} | {found[1].get(n, '—')} |" for n in sorted(found[0].keys() | found[1].keys())]
    lines += ["", "## Narrower widths that failed", "",
              f"Below {lower} HP the parts do not fit behind the panel. At each width above, the arrangement was squeezed sideways and checked again. "
              "The table names the first broken distance.", "", "| HP | Width | Compact | Play |", "| --- | --- | --- | --- |"]
    trials = [{t["hp"]: t["limit"] for t in g} for g in (row["rejections"], other)]
    lines += [f"| {hp} | {widths.WIDTHS[hp]} mm | " + " | ".join(f"{t[hp]['check']}: {limit(t[hp])}" if hp in t else "this front" if hp == x["hp"] else "wider than this front"
              for t, x in zip(trials, row["layouts"])) + " |"
              for hp in sorted(trials[0].keys() | trials[1].keys())]
    save(ROOT / row["comparison"], "\n".join(lines) + "\n")


def version(c):
    key = c["key"]
    folder = ROOT / key
    folder.mkdir(exist_ok=True)
    small, first = draw(c, folder, False)
    large, second = draw(c, folder, True)
    lower, failed = evidence.ladder(c, small, first)
    _, other = evidence.ladder(c, large, second)
    save(folder / "study.json", dump(dict(Compact=first, Play=second, lower_hp=lower, trials=[])))
    task, reject = TASKS[key]
    chosen, why = CHOICE[key[:4]]
    row = dict(scope="proposal", version=1, key=key, family=c["family"], hold=True, tests="NOT RUN", selected=chosen,
               layouts=[small, large], selection_reason=f"Proposed: {chosen}. {why}", gesture=task, reject_test=reject,
               circuit_sha256=digest(c), comparison=f"{key}/README.md", width_history=f"{key}/study.json",
               rejections=failed if chosen == "Compact" else other)
    check_design(row, c)
    evidence.distinct(c, row["layouts"])
    page(c, dict(row, rejections=failed), lower, other)
    print(key, small["hp"], large["hp"], flush=True)
    return row


def main():
    global CHECK
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--only", nargs="*", default=[], help="draw these versions, leave records.json alone")
    args = parser.parse_args()
    CHECK = args.check
    rows = [version(c) for c in circuits() if not args.only or c["key"] in args.only]
    if not args.only:
        save(ROOT / "records.json", dump(rows))


if __name__ == "__main__":
    main()
