"""Rebuild both fronts of every version: python3 -B -m prototype.D34.build [--check]"""
import csv
import json
import sys
import tempfile
from multiprocessing import Pool
from pathlib import Path

from prototype.shared.contract import digest, require
from prototype.shared.designs import check_design
from .fronts import adapter, arrange, evidence, render, widths
from .playing import STUDIES, VERSIONS

HERE = Path(__file__).resolve().parent
CIRCUITS = HERE.parent / "C34"
VIEWS = [("visual_evidence", "Bare"), ("cut", "Cutouts"), ("plugged", "Leads and hands"), ("print", "1:1 with ruler")]


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def front_parts(c):
    with (CIRCUITS / c["population"]["csv"]).open(newline="", encoding="utf-8") as fp:
        rows = {r["control"]: r for r in csv.DictReader(fp) if r["control"]}
    require(not c["supplemental"] and rows.keys() == {p["id"] for p in c["controls"]}, c["key"] + " front set")
    for p in c["controls"]:
        r = rows[p["id"]]
        require((r["instance"], r["role"], r["kind"], r["board_role"]) == (p["instance"], p["role"], "front", "front"),
                f"{c['key']} {p['id']} differs from its part")
    return rows


def measure(m):
    return f"{m['pair']} · {m['actual_mm']:.2f} / {m['required_mm']:g}"


def title_cover(c, layout, intent):
    from shapely.geometry import box
    from shapely.ops import unary_union
    panel, _ = adapter.build(c, layout["hp"], layout["parts"], intent)
    leads = unary_union([box(p.x-2, p.y, p.x+2, panel.h) for p in panel.parts if p.kind in adapter.art.JACKS])
    name = adapter.art.title(panel)[1][-1]
    return 100 * leads.intersection(name).area / name.area


def pair(job):
    c, out = job
    key = c["key"]
    title, compact, play, lamps = STUDIES[key[:4]]
    task, reject, reason = VERSIONS[key]
    parts = front_parts(c)
    folder = out / key
    folder.mkdir(parents=True, exist_ok=True)
    history, layouts = {}, []
    for name, words in (("Compact", compact), ("Play", play)):
        hp, points, intent = arrange(key, name == "Play")
        history[name] = intent
        report = adapter.diagnose(c, hp, points, intent)
        require(not report.failures() and not report.warnings, f"{key} {name} {report.failures()} {report.warnings}")
        margins, views = render(c, hp, points, intent)
        layout = dict(id=name, hp=hp, width_mm=widths.WIDTHS[hp], height_mm=128.5, width_source=widths.source(hp),
                      grouping=words, parts=points, margins=margins, generator_errors=[])
        order = [p["control"][1:] for p in points if p["control"][0] in "io"]
        layout["reach"] = task + " Closest pair of grips " + measure(report.limits["reach"]) + " mm."
        cover = title_cover(c, layout, intent)
        layout["cable_path"] = (f"{', '.join(order)}. Hanging leads hide no name of a control and "
                                f"{cover:.0f}% of the module name at the foot. A lead that leans sideways can hide more.")
        layout["pass"] = True
        for view, svg in views.items():
            path = folder / f"{name}-{view}.svg"
            path.write_bytes(svg.encode())
            layout[view] = path.relative_to(out).as_posix()
        layouts.append(layout)
    small, large = layouts
    lower, failed = evidence.ladder(c, small, history["Compact"])
    _, other = evidence.ladder(c, large, history["Play"])
    save(folder / "study.json", dict(history, lower_hp=lower, trials=[]))
    choice = f"Compact, {small['hp']} HP. It saves {large['hp']-small['hp']} HP. {reason}"
    row = dict(scope="proposal", version=1, key=key, family=c["family"], hold=True, tests="NOT RUN",
               circuit_sha256=digest(c), gesture=task, reject_test=reject, layouts=layouts, selected="Compact",
               selection_reason=choice, rejections=failed, width_history=f"{key}/study.json",
               comparison=f"{key}/README.md")
    check_design(row, c)
    evidence.distinct(c, layouts)

    lines = [f"# {key} {title}: {small['hp']} or {large['hp']} HP", "",
             "**Drawing only. Paper, fit, hand and hardware tests are NOT RUN.**", "",
             c["patch"], "", "**Try this on both.** " + task, "", "**" + reject.split(" if ")[0] + "** if "
             + reject.split(" if ", 1)[1], "", reason, "", lamps, ""]
    for x in layouts:
        lines += [f"## {x['id']}: {x['hp']} HP, {x['width_mm']} mm", "", x["grouping"], "",
                  x["reach"][len(task)+1:], "", "Jacks in order: " + x["cable_path"], "",
                  " · ".join(f"[{label}]({Path(x[view]).name})" for view, label in VIEWS), ""]
    lines += [f"## Both carry the same {len(parts)} parts", "",
              f"[Circuit](../../C34/{key}.md) · [Parts](../../C34/{key}.csv) · [What the review saw](../review.md#{key[:4].lower()})",
              "", "x, y in mm from the top left. Switch states read from top to bottom.", "",
              "| ID | Print | Function | Range | MPN | Compact | Play |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for p in c["controls"]:
        ref = p["id"]
        spots = [next(q for q in x["parts"] if q["control"] == ref) for x in layouts]
        at = [f"{q['x']:g}, {q['y']:g}" + (" turned" if q["rotation"] else "") for q in spots]
        lines.append("| " + " | ".join([ref, " · ".join([p["label"], *p["states"]]), p["function"], p["range"],
                                        parts[ref]["mpn"], *at]) + " |")
    if any(q["rotation"] for x in layouts for q in x["parts"]):
        lines += ["", "A turned fader has its terminals 1 and 3 swapped, so that up is still more."]
    limits = [{m["check"]: m for m in x["margins"]} for x in layouts]
    lines += ["", "## Tightest places", "", "Actual / required, mm.", "", "| Check | Compact | Play |", "| --- | --- | --- |"]
    for check in sorted(limits[0].keys() | limits[1].keys()):
        lines.append(f"| {check} | " + " | ".join(measure(m[check]) if check in m else "—" for m in limits) + " |")
    lines += ["", "## Narrower ones that failed", "",
              f"By area alone the parts would need {lower} HP. Each trial squeezes the arrangement sideways and keeps "
              "parts, letters and hands at full size. It rules out this arrangement, not every other.", "",
              "| HP | Compact | Play |", "| --- | --- | --- |"]
    found = [{t["hp"]: t["limit"] for t in group} for group in (failed, other)]
    for hp in sorted(found[1]):
        cells = [f"{f[hp]['check']} · {measure(f[hp])}" if hp in f else "chosen" if hp == small["hp"] else "not needed"
                 for f in found]
        lines.append(f"| {hp} | " + " | ".join(cells) + " |")
    (folder / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    nearest = " | ".join(measure(m["reach"]) for m in limits)
    return row, f"| [{key}]({key}/README.md) | {title} | {len(parts)} | **{small['hp']}** | {large['hp']} | {nearest} |"


def build(out):
    circuits = json.loads((CIRCUITS / "records.json").read_text())
    locked = json.loads((CIRCUITS / "digests.json").read_text())
    require({c["key"]: digest(c) for c in circuits} == locked and locked.keys() == VERSIONS.keys(), "circuit group")
    with Pool() as pool:
        rows, table = zip(*pool.map(pair, [(c, out) for c in circuits], chunksize=1))
    save(out / "records.json", rows)
    head = ["# Widths of the thirty fronts", "", "Bold is the choice. Grip gives the closest two hands or plugs, actual / required mm.",
            "", "| Version | Name | Parts | Compact HP | Play HP | Compact grip | Play grip |",
            "| --- | --- | --- | --- | --- | --- | --- |"]
    (out / "choices.md").write_text("\n".join(head + list(table)) + "\n", encoding="utf-8")


def compare(new):
    made = {p.relative_to(new) for p in new.rglob("*") if p.is_file()}
    kept = {p.relative_to(HERE) for p in HERE.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    source = {Path(n) for n in ("fronts.py", "playing.py", "build.py", "test.py", "README.md", "review.md")}
    wrong = sorted(str(p) for p in (kept - source) ^ made)
    wrong += sorted(str(p) for p in kept & made if (HERE / p).read_bytes() != (new / p).read_bytes())
    require(not wrong, f"stale: {wrong[:5]}")


if __name__ == "__main__":
    if "--check" in sys.argv:
        with tempfile.TemporaryDirectory() as tmp:
            build(Path(tmp))
            compare(Path(tmp))
        print("30 fronts rebuild to the same bytes")
    else:
        build(HERE)
        print("30 fronts written")
