"""Draw D31 from the reviewed C31 circuits: python -B -m prototype.D31.build [--check]. Needs panels/requirements.txt."""

import json
import sys
from concurrent.futures import ProcessPoolExecutor
from importlib import import_module
from pathlib import Path

from shapely.geometry import box
from shapely.ops import unary_union

from prototype.shared.contract import digest, require
from prototype.shared.designs import check_design

from .fronts import adapter, plan, widths
from .playing import GROUPS, SPECIAL, TASKS

ROOT = Path(__file__).resolve().parent
C31 = ROOT.parent / "C31"
evidence = import_module("prototype.panel-tools.evidence")
render = import_module("prototype.panel-tools.render").render
VIEWS = (("visual_evidence", "Bare"), ("cut", "Cut"), ("plugged", "Plugged"), ("print", "Paper print with 50 mm scale"))


def circuits():
    rows = json.loads((C31 / "records.json").read_text(encoding="utf-8"))
    locked = json.loads((C31 / "digests.json").read_text())
    require({c["key"]: digest(c) for c in rows} == locked and locked.keys() == TASKS.keys(), "rebuild C31 first")
    return rows


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def measure(m):
    return f"{m['pair']}: {m['actual_mm']:.2f} of {m['required_mm']} mm"


def cables(panel):
    """Control names must stay free of hanging cables. The module name at the bottom may be covered in part."""
    name = adapter.art.title(panel)[1][-1]
    jacks = [p for p in panel.parts if p.kind in adapter.art.JACKS]
    leads = unary_union([box(p.x - 2, p.y, p.x + 2, panel.h) for p in jacks])
    for p, x, y, text, size in adapter.art.labels(panel):
        require(adapter.art.text(x, y, text, size).disjoint(leads), f"a cable hangs over {text} of {p.name}")
    hidden = leads.intersection(name).area / name.area
    return f"No cable hangs over a control name. Cables hide {100 * hidden:.0f}% of the module name at the bottom edge."


def squeeze(c, layout, study):
    """The Play arrangement at every narrower width. It may fit: Play spends width on hand room."""
    panel, _ = adapter.build(c, layout["hp"], layout["parts"], study)
    found = {}
    for hp in range(evidence.lower_bound(panel), layout["hp"]):
        ratio = widths.WIDTHS[hp] / panel.w
        points = [dict(p, x=round(p["x"] * ratio, 4)) for p in layout["parts"]]
        bad = adapter.diagnose(c, hp, points, dict(study, faders=adapter.tracks(points))).failures()
        found[hp] = min(bad, key=lambda m: m["actual_mm"] - m["required_mm"]) if bad else None
    return found


def draw(c, wide):
    key, name = c["key"], "Play" if wide else "Compact"
    hp, points, study = plan(c, wide)
    panel, _ = adapter.build(c, hp, points, study)
    report = adapter.diagnose(c, hp, points, study)
    require(not report.warnings, f"{key} {name} {report.warnings}")
    margins, svgs = render(c, hp, points, study)
    order = [p["control"][1:] for p in sorted((p for p in points if p["control"][0] in "io"), key=lambda p: (p["y"], p["x"]))]
    layout = dict(
        id=name, hp=hp, width_mm=panel.w, height_mm=panel.h, width_source=widths.source(hp),
        grouping=SPECIAL.get((key, int(wide)), GROUPS[key[:4]][wide]), generator_errors=[], margins=margins, parts=points,
        reach="Two fingers together: " + ", ".join(f"{a[1:]} with {b[1:]}" for a, b in study["pairs"]) +
              ". Closest grips, " + measure(report.limits["reach"]) + ".",
        cable_path="Jacks from top to bottom: " + ", ".join(order) + ". " + cables(panel))
    layout["pass"] = True
    files = {}
    for view, svg in svgs.items():
        layout[view] = f"{key}/{name}-{view}.svg"
        files[layout[view]] = svg
    return layout, study, files


def gap(layout):
    """Smallest sideways distance of two jacks in one row."""
    jacks = [p for p in layout["parts"] if p["control"][0] in "io"]
    return min(abs(a["x"] - b["x"]) for i, a in enumerate(jacks) for b in jacks[:i] if a["y"] == b["y"])


def page(c, row, lower, other):
    key, (small, large) = c["key"], row["layouts"]
    lines = [f"# {key} · Compact {small['hp']} HP, Play {large['hp']} HP", "",
             "**Proposal on hold. Paper fit, real hands and hardware tests NOT RUN.**", "",
             row["gesture"], "", row["selection_reason"], "", "**Try to reject it.** " + row["reject_test"], "",
             f"[What the images show](../review.md#{key.lower()}) · [Circuit](../../C31/{key}.md) · [Grips, paths and tracks](study.json)", ""]
    for layout in row["layouts"]:
        lines += [f"## {layout['id']}, {layout['hp']} HP", "", layout["grouping"], "", layout["reach"], "", layout["cable_path"], "",
                  f"{layout['width_mm']} × 128.5 mm, width from {layout['width_source']}.", "",
                  " · ".join(f"[{label}]({Path(layout[view]).name})" for view, label in VIEWS), ""]
    lines += ["## Positions", "", f"Both fronts carry the same {c['population']['fitted']} fitted parts. x and y in mm, 180° is a fader turned upside down.", "",
              "| ID | Printed | Compact | Play |", "| --- | --- | --- | --- |"]
    for control in c["controls"]:
        spots = [next(p for p in l["parts"] if p["control"] == control["id"]) for l in row["layouts"]]
        lines.append(f"| {control['id']} | {' · '.join([control['label'], *control['states']])} | " +
                     " | ".join(f"{p['x']:g}, {p['y']:g}" + (" · 180°" if p["rotation"] else "") for p in spots) + " |")
    lines += ["", "## Tightest places", "", "| Check | Compact | Play |", "| --- | --- | --- |"]
    limits = [{m["check"]: measure(m) for m in l["margins"]} for l in row["layouts"]]
    lines += [f"| {name} | {limits[0].get(name, '—')} | {limits[1].get(name, '—')} |" for name in sorted(limits[0] | limits[1])]
    lines += ["", "## Narrower trials", "",
              f"Both arrangements were squeezed in x to every width down to {lower} HP, where the parts alone would fill the area. "
              "A failure rejects this arrangement at that width, not every possible one.", "",
              "| HP | Compact | Play |", "| --- | --- | --- |"]
    failed = {t["hp"]: t["limit"] for t in row["rejections"]}
    fail = lambda m: f"fails {m['check']}, {measure(m)}" if m else "fits"
    lines += [f"| {hp} | {fail(failed[hp]) if hp in failed else '—'} | {fail(other[hp])} |" for hp in other]
    fits = [hp for hp, m in other.items() if m is None]
    if fits:
        lines += ["", f"Play would fit from {fits[0]} HP. It stays at {large['hp']} HP to keep the jacks {gap(large):.1f} mm apart "
                  f"instead of {gap(large) * widths.WIDTHS[fits[0]] / large['width_mm']:.1f} mm."]
    return "\n".join(lines) + "\n"


def version(c):
    key = c["key"]
    small, first, files = draw(c, False)
    large, second, more = draw(c, True)
    files |= more
    lower, failed = evidence.ladder(c, small, first)
    require(small["hp"] < large["hp"], key)
    other = squeeze(c, large, second)
    gesture, reject = TASKS[key]
    row = dict(
        scope="proposal", version=1, key=key, family=c["family"], hold=True, tests="NOT RUN", selected="Compact",
        layouts=[small, large], gesture=c["patch"] + " " + gesture, reject_test=reject,
        selection_reason=f"Compact is selected because it saves {large['hp'] - small['hp']} HP. Play is the better choice when "
                         + {"P151": "both hands work at once.", "P152": "STRICT is played all the time.",
                            "P153": "the four outputs are repatched often.", "P154": "one hand plays the three faders as a keyboard.",
                            "P155": "two sequencers stand left and right of the module."}[key[:4]],
        circuit_sha256=digest(c), comparison=f"{key}/README.md", width_history=f"{key}/study.json", rejections=failed)
    check_design(row, c)
    evidence.distinct(c, row["layouts"])
    files[f"{key}/study.json"] = dump(dict(Compact=first, Play=second, lower_hp=lower, trials=[]))
    files[f"{key}/README.md"] = page(c, row, lower, other)
    return row, files


def main(check):
    rows, files = [], {}
    with ProcessPoolExecutor() as pool:
        for row, drawn in pool.map(version, circuits()):
            rows.append(row)
            files |= drawn
    files["records.json"] = dump(rows)
    for name, text in files.items():
        path = ROOT / name
        if check:
            require(path.read_bytes() == text.encode(), name + " differs from its source")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(text.encode())
    print(" · ".join(f"{r['key']} {r['layouts'][0]['hp']}/{r['layouts'][1]['hp']}" for r in rows), "HP", "checked" if check else "written")


if __name__ == "__main__":
    main(sys.argv[1:] == ["--check"])
