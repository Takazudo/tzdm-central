"""Build both hand-placed fronts of all C33 versions. Use --check to compare with the files on disk."""
import json
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from importlib import import_module
from pathlib import Path

from shapely.geometry import box
from shapely.ops import unary_union

from prototype.shared.contract import digest, require
from prototype.shared.designs import check_design
from .fronts import ZONES, adapter, plan, widths
from .playing import EXTRA, GROUPS, TASKS

HERE = Path(__file__).resolve().parent
C33 = HERE.parent / "C33"
evidence = import_module("prototype.panel-tools.evidence")
render = import_module("prototype.panel-tools.render").render
VIEWS = (("visual_evidence", "Bare"), ("plugged", "All leads in"), ("cut", "Cuts"), ("print", "Print sheet"))
# Digest of C33/digests.json at the time of the image review. Changed circuits need a new look at the fronts.
REVIEWED = "e7d4794370613b9c0fb07350afd74de2a029186e11566b88b7b8bd8d757e7cc8"


def circuits():
    rows, locked = (json.loads((C33 / f"{n}.json").read_text()) for n in ("records", "digests"))
    require({c["key"]: digest(c) for c in rows} == locked, "C33 records and digests differ")
    require(digest(locked) == REVIEWED, f"C33 changed after the image review, now {digest(locked)}")
    require([c["key"] for c in rows] == list(TASKS), "C33 versions")
    return rows


def measure(m):
    return f"{m['pair']} {m['actual_mm']} / {m['required_mm']}"


def leads(panel):
    """What straight hanging leads hide. The screen in panel-tools reports hidden legends on its own."""
    jacks = [p for p in panel.parts if p.kind in adapter.art.JACKS]
    cover = unary_union([box(p.x - 2, p.y, p.x + 2, panel.h) for p in jacks])
    title = adapter.art.title(panel)[1][-1]
    under = [p.name for p in jacks if any(q.x - 2 < p.x < q.x + 2 and q.y < p.y for q in jacks)]
    text = f"Leads that hang straight down hide no control name or number and {100 * cover.intersection(title).area / title.area:.0f} % of the module name."
    if under:
        text += f" They hang over the plugs of {', '.join(under)}. Plug from the bottom up and lead the upper cables to the left."
    return text + " A lead that leans to the right can hide a name. This was not measured."


def layout(c, folder, wide):
    name = "Play" if wide else "Compact"
    hp, points, intent = plan(c, wide)
    report = adapter.diagnose(c, hp, points, intent)
    require(not report.warnings, f"{c['key']} {name}: {report.warnings}")
    panel, _ = adapter.build(c, hp, points, intent)
    margins, svgs = render(c, hp, points, intent)
    order = " → ".join(p["control"][1:] for p in sorted((p for p in points if p["control"][0] in "io"), key=lambda p: (p["y"], p["x"])))
    row = {"id": name, "hp": hp, "width_mm": panel.w, "height_mm": panel.h, "width_source": widths.source(hp),
           "grouping": " ".join([GROUPS[c["key"][:4]][wide], *EXTRA.get(c["key"], ("", ""))[wide:wide + 1]]).strip(),
           "generator_errors": [], "margins": margins, "parts": points,
           "reach": "Tightest pair of fingers in mm, found / needed: " + measure(report.limits["reach"]) + ".",
           "cable_path": f"From the top: {order}. {leads(panel)}", "pass": True}
    for view, svg in svgs.items():
        (folder / f"{name}-{view}.svg").write_text(svg, encoding="utf-8")
        row[view] = f"{c['key']}/{name}-{view}.svg"
    return row, intent


def page(c, row, fails):
    small, large = row["layouts"]
    zones = ZONES[c["key"][:4]]
    out = [f"# {c['key']} · {small['hp']} HP or {large['hp']} HP", "",
           "**On hold. Nothing was printed, cut, fitted or played.**", "", row["gesture"], "", row["selection_reason"], "",
           f"[How it looks](../review.md#{c['key'].lower()}) · [Circuit](../../C33/{c['key']}.md) · "
           f"[Parts list](../../C33/{c['key']}-bom.md) · [Signal paths](study.json)", ""]
    for lay in row["layouts"]:
        out += [f"## {lay['id']}: {lay['hp']} HP, {lay['width_mm']} × 128.5 mm", "", f"![{lay['id']} front](./{lay['id']}-visual_evidence.svg)", "",
                lay["grouping"], "", lay["reach"], "", lay["cable_path"], "",
                " · ".join(f"[{label}](./{lay['id']}-{view}.svg)" for view, label in VIEWS), ""]
    out += ["## Try to reject it", "", row["reject_test"], "", "## Controls", "",
            "Positions are x, y in mm from the top left corner. Toggle states read from top to bottom.", "",
            "| Control | Print | Function | Compact | Play |", "| --- | --- | --- | --- | --- |"]
    for ctrl in c["controls"]:
        spots = [next(f"{p['x']}, {p['y']}" for p in lay["parts"] if p["control"] == ctrl["id"]) for lay in row["layouts"]]
        prints = " / ".join([ctrl["label"], *ctrl["states"]])
        if ctrl["id"] in zones:
            prints += " with " + ", ".join(zones[ctrl["id"]]) + " around the dial"
        out.append("| " + " | ".join([ctrl["id"], prints, ctrl["function"], *spots]) + " |")
    out += ["", "## Smallest distances", "", "Found / needed in mm.", "", "| Check | Compact | Play |", "| --- | --- | --- |"]
    limits = [{m["check"]: measure(m) for m in lay["margins"]} for lay in row["layouts"]]
    out += [f"| {k} | {limits[0].get(k, 'none')} | {limits[1].get(k, 'none')} |" for k in sorted(limits[0].keys() | limits[1].keys())]
    out += ["", "## Narrower fronts that failed", "",
            "The same placement was squeezed to every narrower width. The worst failed distance is shown, found / needed in mm.", "",
            "| HP | Compact | Play |", "| --- | --- | --- |"]
    trials = [{t["hp"]: t["limit"]["check"] + ": " + measure(t["limit"]) for t in f} for f in fails]
    out += [f"| {hp} | {trials[0].get(hp, 'drawn above' if hp == small['hp'] else 'not needed')} | {trials[1][hp]} |" for hp in sorted(trials[1])]
    return "\n".join(out) + "\n"


def version(c, root):
    key, folder = c["key"], root / c["key"]
    folder.mkdir()
    small, first = layout(c, folder, False)
    large, second = layout(c, folder, True)
    lower, fails = evidence.ladder(c, small, first)
    _, wide = evidence.ladder(c, large, second)
    (folder / "study.json").write_text(json.dumps(dict(Compact=first, Play=second, lower_hp=lower, trials=[]), ensure_ascii=False, indent=2) + "\n")
    gesture, reject = TASKS[key]
    row = dict(scope="proposal", version=1, key=key, family=c["family"], hold=True, tests="NOT RUN", selected="Compact",
               layouts=[small, large], selection_reason=f"Compact is the choice because it needs {small['hp']} HP instead of {large['hp']} HP. "
               "Take Play when two hands work at the same time.", gesture=gesture, reject_test=reject, circuit_sha256=digest(c),
               comparison=f"{key}/README.md", width_history=f"{key}/study.json", rejections=fails)
    check_design(row, c)
    evidence.distinct(c, row["layouts"])
    (folder / "README.md").write_text(page(c, row, (fails, wide)), encoding="utf-8")
    return row


def index(rows):
    names = {"P161": "Grid Pull", "P162": "Swung Catch", "P163": "Tight Loop", "P164": "Ratio Lock", "P165": "Length Ruler"}
    out = ["# Thirty fronts for five timing quantizers", "", "**On hold. Nothing was printed, cut, fitted or played.**", "",
           "The circuits are in [C33](../C33/README.md). Each version has two fronts with the same parts. Compact has one column of jacks "
           "and one lane for one hand. Play puts the jacks at the bottom and gives the hands the upper part. Numbers are Compact / Play in HP.", "",
           "| Study | Core | A | B |", "| --- | --- | --- | --- |"]
    for study, name in names.items():
        cells = [f"[{r['layouts'][0]['hp']} / {r['layouts'][1]['hp']}]({r['key']}/README.md)" for r in rows if r["key"].startswith(study)]
        out.append(f"| {study} {name} | " + " | ".join(cells) + " |")
    out += ["", "[How every front looks](review.md)", "", "## Numbers around the dials", "",
            "DIV, BARS, MIN and MAX choose from a short list, so their values are printed around the dial. The numbers stand in the middle of equal parts of the "
            "turn. The electrical turn of the potentiometer was not measured, so the marks are provisional.", "",
            "## Build", "", "```sh", "python3 -B -m prototype.D33.build --check", "python3 -B -m prototype.D33.test", "```", ""]
    return "\n".join(out)


def build(root):
    with ProcessPoolExecutor() as pool:
        rows = list(pool.map(partial(version, root=root), circuits()))
    (root / "records.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (root / "README.md").write_text(index(rows), encoding="utf-8")


def main():
    with tempfile.TemporaryDirectory() as scratch:
        root = Path(scratch)
        build(root)
        made = {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}
    if "--check" in sys.argv[1:]:
        old = {p.relative_to(HERE) for p in HERE.glob("P*/*")}
        require(old == {n for n in made if n.parent != Path(".")}, "D33 has extra or missing files")
        stale = [str(n) for n, data in made.items() if not (HERE / n).is_file() or (HERE / n).read_bytes() != data]
        require(not stale, f"rebuild D33: {stale[:5]}")
    else:
        for name, data in made.items():
            (HERE / name).parent.mkdir(exist_ok=True)
            (HERE / name).write_bytes(data)
    print(f"D33: 30 fronts, {len(made)} files, {'verified' if '--check' in sys.argv[1:] else 'written'}")


if __name__ == "__main__":
    main()
