"""Draw D29 from the reviewed C29 circuits. Run from the repository root."""
import csv
import json
from concurrent.futures import ProcessPoolExecutor
from importlib import import_module
from pathlib import Path

from shapely.geometry import box
from shapely.ops import unary_union

from prototype.shared.contract import digest, require
from prototype.shared.designs import check_design
from .fronts import adapter, plan, trials, widths
from .playing import GROUPS, TASKS

ROOT = Path(__file__).resolve().parent
C29 = ROOT.parent / "C29"
evidence = import_module("prototype.panel-tools.evidence")
render = import_module("prototype.panel-tools.render").render
VIEWS = {"visual_evidence": "Bare", "cut": "Cuts", "plugged": "Full patch", "print": "50 mm reference sheet"}
# Digest of the circuit digests. A changed circuit needs a new look at the fronts first.
REVIEWED = "2ad11961df6c79cd846fead3f267b5e89396eb686a047d3d3b6203bf2417e647"


def save(target, obj):
    target.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def circuits():
    data, locked, faces = (json.loads((C29 / f"{name}.json").read_text(encoding="utf-8"))
                           for name in ("records", "digests", "interfaces"))
    require(digest(locked) == REVIEWED, "C29 changed. Look at the fronts again, then renew REVIEWED")
    require({c["key"]: digest(c) for c in data} == locked and locked.keys() == TASKS.keys() == faces.keys(), "C29 keys")
    for c in data:
        with (C29 / f"{c['key']}.csv").open(newline="", encoding="utf-8") as stream:
            rows = list(csv.DictReader(stream))
        front = {r["control"]: r for r in rows if r["kind"] == "front"}
        require(len(rows) == c["population"]["fitted"] and front.keys() == {p["id"] for p in c["controls"]},
                f"{c['key']} fitted parts")
        for control, face in zip(c["controls"], faces[c["key"]], strict=True):
            part = front[control["id"]]
            require(face == dict(control, mpn=part["mpn"], code=part["order_code"])
                    and part["instance"] == control["instance"], f"{c['key']} {control['id']}")
    return data


def measure(m):
    return f"{m['pair']} · {m['actual_mm']} / {m['required_mm']}"


def title_cover(panel):
    """Share of the module name behind straight hanging cables, in percent."""
    cables = unary_union([box(p.x-2, p.y, p.x+2, panel.h) for p in panel.parts if p.kind in adapter.art.JACKS])
    name = adapter.art.title(panel)[1][-1]
    return 100 * cables.intersection(name).area / name.area


def draw(c, folder, play):
    hp, points, study = plan(c, play)
    name = "Play" if play else "Compact"
    panel, _ = adapter.build(c, hp, points, study)
    report = adapter.diagnose(c, hp, points, study)
    require(not report.warnings, f"{c['key']} {name} {report.warnings}")
    margins, svgs = render(c, hp, points, study)
    jacks = " → ".join(p["control"][1:] for p in points if p["control"][0] in "io")
    pairs = ", ".join(f"{a[1:]} with {b[1:]}" for a, b in study["pairs"])
    row = dict(id=name, hp=hp, width_mm=panel.w, height_mm=panel.h, width_source=widths.source(hp),
               grouping=GROUPS[c["key"][:4]][play], generator_errors=[], margins=margins, parts=points,
               reach=f"Try {pairs}. Closest two grips in mm: {measure(report.limits['reach'])}.",
               cable_path=f"{jacks}. Cables hang straight down. They cover no control name and "
                          f"{title_cover(panel):.0f} % of the module name at the foot.")
    row["pass"] = True
    for view, svg in svgs.items():
        path = folder / f"{name}-{view}.svg"
        path.write_bytes(svg.encode("utf-8"))
        row[view] = path.relative_to(ROOT).as_posix()
    return row, study


def squeeze(c, layout, study):
    """Play may be wider than the hands strictly need, so a narrower pass is recorded, not refused."""
    result = {}
    for hp in range(max(3, layout["hp"] - 6), layout["hp"]):
        ratio = widths.WIDTHS[hp] / layout["width_mm"]
        points = [dict(p, x=round(p["x"] * ratio, 4)) for p in layout["parts"]]
        failed = adapter.diagnose(c, hp, points, study).failures()
        result[hp] = min(failed, key=lambda m: m["actual_mm"] - m["required_mm"]) if failed else None
    return result


def comparison(c, row, lower, other):
    key, layouts = c["key"], row["layouts"]
    lines = [f"# {key} · {layouts[0]['hp']} HP choice", "",
             "**Proposal on hold. Paper, fitting, hands, listening and hardware tests NOT RUN.**", "",
             row["gesture"], "", row["selection_reason"], "", "## Try to reject the choice", "", row["reject_test"], "",
             f"[What the images show](../review.md#{key.lower()}) · [All fronts](../README.md) · "
             "[Signal paths, pairs and trials](study.json)", ""]
    for x in layouts:
        lines += [f"## {x['id']} · {x['hp']} HP · {x['width_mm']} × 128.5 mm", "", x["grouping"], "", x["reach"], "",
                  x["cable_path"], "", x["width_source"], "",
                  " · ".join(f"[{label}]({Path(x[view]).name})" for view, label in VIEWS.items()), ""]
    lines += ["## Same parts on both fronts", "",
              f"[Circuit](../../C29/{key}.md) · [All {c['population']['fitted']} fitted parts](../../C29/{key}.csv) · "
              f"[BOM](../../C29/{key}-bom.md)", "",
              f"Circuit digest `{row['circuit_sha256']}`. Positions are x, y in mm. States read up, then down.", "",
              "| ID | Part | Print and states | Function | Compact | Play |", "| --- | --- | --- | --- | --- | --- |"]
    for p in c["controls"]:
        spots = [next(q for q in x["parts"] if q["control"] == p["id"]) for x in layouts]
        cells = [p["id"], p["instance"], " · ".join([p["label"], *p["states"]]), p["function"],
                 *(f"{q['x']}, {q['y']}" for q in spots)]
        lines.append("| " + " | ".join(cells) + " |")
    lines += ["", "## Smallest distances", "", "Actual / required in mm. Span is the reach left of 105 mm.", "",
              "| Check | Compact | Play |", "| --- | --- | --- |"]
    limits = [{m["check"]: measure(m) for m in x["margins"]} for x in layouts]
    lines += [f"| {n} | {limits[0].get(n, '—')} | {limits[1].get(n, '—')} |" for n in sorted(limits[0].keys() | limits[1].keys())]
    lines += ["", "## Narrower trials", "", f"The parts alone would fill {lower} HP with no space between them. "
              "Each cell shows the worst failure in mm. Below 6 HP the slots of the generator no longer reach "
              "the holes of a threaded strip, so no trial can pass there.", "",
              "| HP | Width | Compact | Play |", "| --- | --- | --- | --- |"]
    failed = {t["hp"]: t["limit"] for t in row["rejections"]}
    for hp in sorted(failed.keys() | other.keys()):
        cells = [f"{f[hp]['check']} · {measure(f[hp])}" if f.get(hp) else
                 "passes the numbers, kept wider for the hands" if f is other and hp in f else "—" for f in (failed, other)]
        lines.append(f"| {hp} | {widths.WIDTHS[hp]} mm | " + " | ".join(cells) + " |")
    (ROOT / row["comparison"]).write_text("\n".join(lines) + "\n", encoding="utf-8")


def version(c):
    key = c["key"]
    folder = ROOT / key
    folder.mkdir(exist_ok=True)
    small, first = draw(c, folder, False)
    large, second = draw(c, folder, True)
    tried = trials(c)
    lower, failed = evidence.ladder(c, small, first, tried)
    other = squeeze(c, large, second)
    save(folder / "study.json", dict(Compact=first, Play=second, lower_hp=lower, trials=tried))
    task, reject = TASKS[key]
    row = dict(scope="proposal", version=1, key=key, family=c["family"], hold=True, tests="NOT RUN",
               selected="Compact", layouts=[small, large],
               selection_reason=f"Build Compact first at {small['hp']} HP. It saves {large['hp']-small['hp']} HP. "
                                f"Take Play if this move is the centre of the set. {large['grouping']}",
               gesture=f"{c['patch']} {task}", reject_test=reject, circuit_sha256=digest(c),
               comparison=f"{key}/README.md", width_history=f"{key}/study.json", rejections=failed)
    check_design(row, c)
    evidence.distinct(c, row["layouts"])
    comparison(c, row, lower, other)
    print(key, small["hp"], large["hp"], [(t["hp"], t["limit"]["check"]) for t in failed], flush=True)
    return row


if __name__ == "__main__":
    with ProcessPoolExecutor() as pool:
        save(ROOT / "records.json", list(pool.map(version, circuits())))
