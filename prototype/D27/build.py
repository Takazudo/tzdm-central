"""Rebuild the 30 author-reviewed candidates with the repository panel adapter."""
import csv
from importlib import import_module
import json
from math import hypot
from pathlib import Path

from shapely.geometry import box
from shapely.ops import unary_union

from prototype.shared.contract import catalog, decode, digest, require, unique
from prototype.shared.designs import check_design
from .fronts import adapter, evidence, plan, render, widths
from .review import NOTES, REFERENCES

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / "C27"
ART = adapter.art
GEO = import_module("prototype.panel-tools.geometry")
# digest(C27/digests.json) at eae23cab12b6b5a4235a477217ce490b76f25e50
ACCEPTED = "4aa85772b951c51c72de7376614eea0de9bb57496a283f2f8714090b07ad2687"
PROFILES = {
    "i": ("HOAUC", "HYCW-PJ301CM-146B", "C56407603"),
    "o": ("HOAUC", "HYCW-PJ301CM-146B", "C56407603"),
    "k": ("Bourns", "PTV09A-4025F-B104", "C5830005"),
    "s": ("Bourns", "PTL30-10R0-103B2", "C17590043"),
}
VIEWS = {"visual_evidence": "Bare", "cut": "Cut", "plugged": "Plugged", "print": "Print"}


def read(path):
    return decode(path.read_text(encoding="utf-8"))


def save(path, value):
    path.write_bytes((json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode())


def verify(c, manifest):
    key, pop = c["key"], c["population"]
    require(not c["supplemental"] and c["hold"] and c["tests"] == "NOT RUN", key)
    with (SOURCE / pop["csv"]).open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    require(len(unique((r["instance"] for r in rows), key)) == pop["fitted"], key)
    front = {r["control"]: r for r in rows if r["kind"] == "front"}
    ids = [v["id"] for v in c["controls"]]
    require(set(front) == set(ids), key + " panel BOM")
    for v, m in zip(c["controls"], manifest, strict=True):
        ref = v["id"]
        item = front[ref]
        manufacturer, mpn, code = PROFILES[ref[0]]
        require(m == dict(**v, mpn=mpn, code=code), key + " profile " + ref)
        require(v["label"] == ref[1:] and not (v["role_alias"] or v["states"] or v["centre_zero"]), ref)
        for field, expected in dict(key=key, instance=v["instance"], block=v["block"],
                                    manufacturer=manufacturer, mpn=mpn, order_code=code).items():
            require(item[field] == expected, key + " " + field + " " + ref)
    extras = {x["id"]: x for x in pop["extras"]}
    for kind, prefixes in dict(black="i", red="o", knobs="k", rings="io", patch="io").items():
        targets = {i for i in ids if i[0] in prefixes}
        require(extras[kind]["qty"] == len(targets) and set(extras[kind]["controls"]) == targets, kind)
    require(extras["rackScrews"]["qty"] == 2, key + " rack screws")


def accepted():
    names, register = catalog()
    rows = read(SOURCE / "records.json")
    hashes = read(SOURCE / "digests.json")
    interfaces = read(SOURCE / "interfaces.json")
    require(digest(hashes) == ACCEPTED, "C27 changed. Review the new circuit before regenerating.")
    require(len(rows) == 15 and {c["key"]: digest(c) for c in rows} == hashes, "C27 digest mismatch")
    require(hashes.keys() == interfaces.keys() == NOTES.keys(), "study set")
    for c in rows:
        key = c["key"]
        require([v["id"] for v in c["controls"]] == register[key]["controls"], key)
        verify(c, interfaces[key])
        yield c, names[key[:4]]


def visibility(panel):
    """Separate static cable occlusion from transient grip occlusion."""
    jacks = [p for p in panel.parts if p.kind in ART.JACKS]
    cables = unary_union([box(p.x-2, p.y, p.x+2, panel.h) for p in jacks])
    title = ART.title(panel)[1][-1]
    hits = []
    for p in panel.parts:
        if p in jacks:
            continue
        grip = GEO.travel(p).buffer(GEO.PROFILES[p.kind].finger)
        hidden = [label for _, x, y, label, size in ART.labels(panel)
                  if label != p.name and grip.intersection(ART.text(x, y, label, size)).area > 0]
        if hidden:
            hits.append(p.name + " over " + ", ".join(hidden))
    foot = "cross the title" if title.intersection(cables).area else "leave the title visible"
    extra = ("Also watch for " + " and ".join(hits) + "." if hits else
             "The model leaves neighbouring names visible.")
    return (f"Straight leads {foot}. All control names clear those leads. "
            "Each grip can hide its own name. Read after release. " + extra)


def reaches(pts, pairs):
    xy = {p["control"]: (p["x"], p["y"]) for p in pts}
    spans = []
    for a, b in pairs:
        x, y = xy[a]
        u, v = xy[b]
        dy = abs(y-v) + (15.25 if a.startswith("s") else 0)
        spans.append(f"{a[1:]} and {b[1:]} up to {hypot(x-u, dy):.2f} mm")
    return "Try " + ", then ".join(spans) + " centre to centre with one hand. Repeat fully patched."


def cable_path(pts, name):
    sockets = [p for p in pts if p["control"][0] in "io"]
    if name == "Play":
        start = "Patch down the left column"
    else:
        start = "Patch from left to right across the staggered foot"
        if len(sockets) > 3:
            start = "Patch the upper row first, then the lower, left to right"
            sockets.sort(key=lambda p: (p["y"], p["x"]))
    return start + ". " + " → ".join(p["control"][1:] for p in sockets) + ". Drop leads straight down."


def draw(c, name, folder, grouping):
    hp, pts, intent = plan(c, name)
    panel, _ = adapter.build(c, hp, pts, intent)
    require(not adapter.diagnose(c, hp, pts, intent).warnings, c["key"] + " covered name")
    margins, files = render(c, hp, pts, intent)
    row = dict(id=name, hp=hp, width_mm=panel.w, width_source=widths.source(hp), height_mm=128.5,
               parts=pts, grouping=grouping, reach=reaches(pts, intent["pairs"]),
               cable_path=cable_path(pts, name), margins=margins, generator_errors=[])
    row["pass"] = True
    for kind, svg in files.items():
        path = folder / f"{name}-{kind}.svg"
        path.write_bytes(svg.encode())
        row[kind] = path.relative_to(ROOT).as_posix()
    return row, intent, visibility(panel)


def measure(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def comparison(c, name, design, history, reviews, trials):
    key = c["key"]
    a, b, note = REFERENCES[key[:4]]
    variant = key[4:]
    experiment = c["experiment"]
    paragraphs = [
        f"# {name} · {key}",
        "**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**",
        design["gesture"], design["selection_reason"],
        "## Image assessment",
        f"D27 author review at 4 px/mm against [D16 {a+variant}](../../D16/{a+variant}/README.md) "
        f"and [D19 {b+variant}](../../D19/{b+variant}/README.md). {note}",
        "Both bare views and sheets retain the same names and contours. The single rounded slot "
        "in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. "
        "Check it on paper before trying the reach.",
    ]
    positions, margins = [], []
    for layout, visibility_note in zip(design["layouts"], reviews, strict=True):
        positions.append({p["control"]: f"{p['x']:g}, {p['y']:g}" for p in layout["parts"]})
        margins.append({m["check"]: measure(m) for m in layout["margins"]})
        links = " · ".join(f"[{label}]({Path(layout[k]).name})" for k, label in VIEWS.items())
        paragraphs += [f"### {layout['id']} · {layout['hp']} HP · {layout['width_mm']} × 128.5 mm",
                       links, layout["width_source"], layout["grouping"], layout["reach"],
                       layout["cable_path"], visibility_note]
    paragraphs += ["## Reject on a mock-up", design["reject_test"],
                   "## Separate C27 experiment · NOT RUN",
                   experiment["procedure"] + " " + experiment["criterion"],
                   "## Shared hardware and printed names",
                   f"[Circuit and traces](../../C27/{key}.md) · [All {c['population']['fitted']} fitted "
                   f"instances](../../C27/{key}.csv) · [Paths and upright track](study.json)",
                   f"Parsed C27 digest `{design['circuit_sha256']}`. Positions are x, y in mm from top left. "
                   "Every rotation is 0°. The red lamp follows manual travel only. Push up for more."]
    table = ["| ID | Instance | Print | Function | Compact | Play |", "|---|---|---|---|---|---|"]
    for v in c["controls"]:
        ref = v["id"]
        table.append(f"| {ref} | {v['instance']} | {v['label']} | {v['function']} | "
                     f"{positions[0][ref]} | {positions[1][ref]} |")
    paragraphs += ["\n".join(table), "## Limiting pairs · actual / required mm",
                   "Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. "
                   "See the [screen assumptions](../../panel-tools/README.md)."]
    table = ["| Check | Compact | Play |", "|---|---|---|"]
    for k in sorted(margins[0].keys() | margins[1].keys()):
        table.append(f"| {k} | {margins[0].get(k, '—')} | {margins[1].get(k, '—')} |")
    area = sum(9.5*45.5 if v["id"][0] == "s" else 11.7*13.35 if v["id"][0] == "k"
               else 9.5*13.68 for v in c["controls"])
    lower = history["lower_hp"]
    paragraphs += ["\n".join(table), "## Width history",
                   f"The rear rectangles need {area:.3f} mm² before gaps. The first width with "
                   f"(width − 0.2) × 109.8 mm² at least that large is {lower} HP. "
                   "Reduce only x pitch from each accepted layout. Every row rejects just that geometry. "
                   "The 7 and 9 HP widths use proposed relief. Confirm on a strip."]
    table = ["| Layout | HP | Width mm | Limit | Actual / required mm |", "|---|---|---|---|---|"]
    for layout, failures in zip(design["layouts"], trials, strict=True):
        for r in failures:
            m = r["limit"]
            table.append(f"| {layout['id']} | {r['hp']} | {widths.WIDTHS[r['hp']]} | {m['check']} | {measure(m)} |")
    return "\n\n".join(paragraphs + ["\n".join(table)]) + "\n"


def build():
    designs = []
    for c, title in accepted():
        key = c["key"]
        folder = ROOT / key
        folder.mkdir(exist_ok=True)
        history = {"trials": []}
        layouts, reviews, trials = [], [], []
        for name, grouping in zip(("Compact", "Play"), NOTES[key][:2], strict=True):
            row, intent, assessment = draw(c, name, folder, grouping)
            history[name] = intent
            layouts.append(row)
            reviews.append(assessment)
            lower, failures = evidence.ladder(c, row, intent)
            require(history.setdefault("lower_hp", lower) == lower, key)
            trials.append(failures)
        small, large = (r["hp"] for r in layouts)
        gaps = [next(m for m in r["margins"] if m["check"] == "reach") for r in layouts]
        reason = (f"Choose Compact at {small} HP. It saves {large-small} HP with the leads below the stroke. "
                  f"The tightest grip gap is {gaps[0]['actual_mm']:g} mm between "
                  f"{gaps[0]['pair'].replace(' / ', ' and ')}. "
                  f"Play at {large} HP leaves {gaps[1]['actual_mm']:g} mm at its tightest pair "
                  f"and moves the cables left for a low approach.")
        design = dict(scope="proposal", key=key, version=1, family=c["family"], tests="NOT RUN",
                      hold=True, circuit_sha256=digest(c), selected="Compact", selection_reason=reason,
                      layouts=layouts, gesture=c["patch"], reject_test=NOTES[key][2],
                      width_history=f"{key}/study.json", comparison=f"{key}/README.md", rejections=trials[0])
        check_design(design, c)
        evidence.distinct(c, layouts)
        designs.append(design)
        save(ROOT / design["width_history"], history)
        (ROOT / design["comparison"]).write_bytes(comparison(c, title, design, history, reviews, trials).encode())
        print(key, small, large, flush=True)
    save(ROOT / "records.json", designs)


if __name__ == "__main__":
    build()
