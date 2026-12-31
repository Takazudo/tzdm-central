"""Draw both fronts of all fifteen versions from the reviewed C32 records."""
import json
from concurrent.futures import ProcessPoolExecutor
from importlib import import_module
from pathlib import Path

from shapely.geometry import box
from shapely.ops import unary_union

from prototype.C09.build import table
from prototype.shared.contract import digest, require
from prototype.shared.designs import check_design

from .fronts import adapter, plan, widths
from .playing import HANDS, TASKS

ROOT = Path(__file__).resolve().parent
C32 = ROOT.parent/"C32"
evidence = import_module("prototype.panel-tools.evidence")
render = import_module("prototype.panel-tools.render").render
# Digest of the C32 digest map whose fronts were looked at. Renew it only after a new look.
REVIEWED = "c978efd067a4c6800df7c684974aeb104c1a32f7b1fed99da714f59a1fe925ff"

VIEWS = (("visual_evidence", "Bare"), ("plugged", "All cables"), ("cut", "Cuts"), ("print", "Print sheet"))


def circuits():
    rows = json.loads((C32/"records.json").read_text("utf-8"))
    locked = json.loads((C32/"digests.json").read_text("utf-8"))
    require({r["key"]: digest(r) for r in rows} == locked and digest(locked) == REVIEWED, "C32 changed, look at the fronts again")
    require(set(locked) == set(TASKS), "version set")
    return rows


def hidden_title(panel):
    """Share of the module name at the bottom that hanging cables cover, in percent."""
    name = adapter.art.title(panel)[1][-1]
    cables = unary_union([box(p.x-2, p.y, p.x+2, panel.h) for p in panel.parts if p.kind in adapter.art.JACKS])
    return 100*cables.intersection(name).area/name.area


def squeeze(points, hp, narrower):
    """A real try one size down: jacks to the edge, every other control as far left as it has to go."""
    room = {"s": 5.55, "t": 4.55, "k": 10.4, "b": 9.05}
    w = widths.WIDTHS[narrower]
    found = []
    for p in points:
        kind = p["control"][0]
        if kind in "io":
            x = 5.06 if p["x"] < 10 else w-9.6
        else:
            x = min(p["x"], w-room[kind])
        found.append(dict(p, x=round(x, 3)))
    return found


def draw(c, play):
    name = "Play" if play else "Compact"
    hp, points, study = plan(c, play)
    panel, _ = adapter.build(c, hp, points, study)
    report = adapter.diagnose(c, hp, points, study)
    require(not report.warnings, f"{c['key']} {name} {report.warnings}")
    margins, svgs = render(c, hp, points, study)
    jacks = " ".join(p["control"][1:] for p in points if p["control"][0] in "io")
    reach = report.limits["reach"]
    hidden = hidden_title(panel)
    row = dict(id=name, hp=hp, width_mm=panel.w, height_mm=panel.h, width_source=widths.source(hp),
               grouping=HANDS[c["key"][:4]][play], generator_errors=[], margins=margins, parts=points,
               reach=f"Tightest grip: {reach['pair']}, {reach['actual_mm']:.2f} mm left between two fingers.",
               cable_path=f"Jacks in the order {jacks}. Cables hang straight down and cover no control name. "
                          f"They cover {hidden:.0f}% of the module name at the bottom.")
    row["pass"] = True
    for view, svg in svgs.items():
        path = ROOT/c["key"]/f"{name}-{view}.svg"
        path.write_text(svg, encoding="utf-8")
        row[view] = path.relative_to(ROOT).as_posix()
    return row, study


def sheet(c, row, lower, trials, others):
    key = c["key"]
    small, large = row["layouts"]
    out = [f"# {key} · {small['hp']} HP or {large['hp']} HP", row["gesture"],
           "**Proposal on physical hold. Print, fitting and hand tests NOT RUN.** "
           f"[Circuit](../../C32/{key}.md) · [What the pictures show](../review.md#{key.lower()}) · [Intents and trials](study.json)"]
    for layout in (small, large):
        out += [f"## {layout['id']}: {layout['hp']} HP, {layout['width_mm']} mm", layout["grouping"], layout["reach"], layout["cable_path"],
                " · ".join(f"[{label}]({Path(layout[view]).name})" for view, label in VIEWS)]
    out += ["## Choice", row["selection_reason"], "**Trial that could reject it.** "+row["reject_test"], "## Positions"]
    spots = [{p["control"]: f"{p['x']:g}, {p['y']:g}"+(" turned" if p["rotation"] else "") for p in layout["parts"]}
             for layout in row["layouts"]]
    out += ["x, y in mm from the upper left corner. States read top, then bottom. A turned fader still rises upwards, its track ends are swapped.",
            table(["Control", "Printed", "Does", "Compact", "Play"],
                  [(p["id"], " / ".join([p["label"], *p["states"]]), p["function"], spots[0][p["id"]], spots[1][p["id"]])
                   for p in c["controls"]])]
    margins = [{m["check"]: f"{m['actual_mm']:g} / {m['required_mm']:g}" for m in layout["margins"]} for layout in row["layouts"]]
    out += ["## Closest distances", "Actual / required, mm.",
            table(["Check", "Compact", "Play"], [(k, margins[0].get(k, "—"), margins[1].get(k, "—")) for k in sorted(margins[0])]),
            "## Narrower trials failed", f"The parts alone would need {lower} HP. The {small['hp']-1} HP trial of Compact is placed again by hand, "
            "with the jacks at the edge and each control as far right as it may go. All others are the same front with less room between columns. "
            "A failure rejects the trial, not every possible front."]
    bad = lambda trial: f"{trial['limit']['pair']}: {trial['limit']['check']} {trial['limit']['actual_mm']:g} / {trial['limit']['required_mm']:g}"
    first, second = ({t["hp"]: bad(t) for t in group} for group in (trials, others))
    out.append(table(["HP", "Compact", "Play"], [(hp, first.get(hp, "chosen or wider"), second[hp]) for hp in sorted(second)]))
    (ROOT/row["comparison"]).write_text("\n\n".join(out)+"\n", encoding="utf-8")


def version(c):
    key = c["key"]
    (ROOT/key).mkdir(exist_ok=True)
    (small, first), (large, second) = draw(c, False), draw(c, True)
    trials = [dict(hp=small["hp"]-1, parts=squeeze(small["parts"], small["hp"], small["hp"]-1))]
    lower, failed = evidence.ladder(c, small, first, trials)
    _, others = evidence.ladder(c, large, second)
    (ROOT/key/"study.json").write_text(
        json.dumps(dict(Compact=first, Play=second, lower_hp=lower, trials=trials), ensure_ascii=False, indent=1)+"\n", encoding="utf-8")
    task, reject = TASKS[key]
    why = HANDS[key[:4]][2]
    row = dict(scope="proposal", version=1, key=key, family=c["family"], hold=True, tests="NOT RUN", selected="Compact",
               layouts=[small, large], selection_reason=f"Compact. {why} It saves {large['hp']-small['hp']} HP. Take Play if two hands are free.",
               gesture=task, reject_test=reject, circuit_sha256=digest(c), comparison=f"{key}/README.md",
               width_history=f"{key}/study.json", rejections=failed)
    check_design(row, c)
    evidence.distinct(c, row["layouts"])
    sheet(c, row, lower, failed, others)
    print(key, small["hp"], large["hp"], flush=True)
    return row


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as pool:
        rows = list(pool.map(version, circuits()))
    (ROOT/"records.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1)+"\n", encoding="utf-8")
