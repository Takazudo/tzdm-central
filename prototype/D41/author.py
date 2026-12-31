"""Regenerate only Effects from the reviewed CROOT contract and hand-placed studies."""
import csv
import json
from importlib import import_module
from pathlib import Path

from shapely.geometry import box
from shapely.ops import unary_union

from prototype.shared.contract import digest, require
from prototype.shared.designs import check_design
from .fronts import adapter, plan, widths, GRIPS
import argparse

evidence = import_module("prototype.panel-tools.evidence")
render = import_module("prototype.panel-tools.render").render
geometry = import_module("prototype.panel-tools.geometry")
def emit(target, data):
    if CHECK:
        require(target.read_bytes()==data, str(target)+" drift")
    else:
        target.write_bytes(data)


def save(target, obj):
    emit(target, (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode())


def circuits():
    data = json.loads((CROOT / "records.json").read_text())
    locked = json.loads((CROOT / "digests.json").read_text())
    manifest = json.loads((CROOT / "interfaces.json").read_text())
    require(digest(locked) == REVIEWED and len(data) == 15 and
            {c["key"]: digest(c) for c in data} == locked and
            locked.keys() == manifest.keys(), "Review changed CROOT before rebuilding Effects")
    for c in data:
        key = c["key"]
        with (CROOT / f"{key}.csv").open(newline="", encoding="utf-8") as stream:
            rows = list(csv.DictReader(stream))
        front = {r["control"]: r for r in rows if r["kind"] == "front"}
        require(len(rows) == len({r["instance"] for r in rows}) == c["population"]["fitted"],
                f"{key} fitted ledger")
        require(not c["supplemental"] and len(front) == len(c["controls"]), key)
        for ctrl, item in zip(c["controls"], manifest[key], strict=True):
            ref = ctrl["id"]
            part = front[ref]
            require(ctrl["label"] == ref[1:] and not ctrl["role_alias"] and
                    item == dict(ctrl, mpn=part["mpn"], code=part["order_code"]) and
                    part["instance"] == ctrl["instance"] and part["block"] == ctrl["block"],
                    f"{key} {ref} interface")
    return data


def measure(m):
    return f"{m['pair']} · {m['actual_mm']} / {m['required_mm']}"


def cable_review(panel):
    """Check the title separately from legends and measure full patches."""
    jacks = [p for p in panel.parts if p.kind in adapter.art.JACKS]
    names = adapter.art.title(panel)[1]
    cables = unary_union([box(p.x-2, p.y, p.x+2, panel.h) for p in jacks])
    hidden = cables.intersection(names[-1]).area / names[-1].area
    text = (f"Vertical leads cover {100*hidden:.1f}% of the bottom title ink and no control legend. "
            "Read the version before patching.")
    return text


def draw(c, folder, play):
    hp, points, study = plan(c, play)
    name = "Play" if play else "Compact"
    panel, _ = adapter.build(c, hp, points, study)
    report = adapter.diagnose(c, hp, points, study)
    require(not report.warnings, f"{c['key']} {name} {report.warnings}")
    margins, svgs = render(c, hp, points, study)
    parts = [p for p in points if p["control"][0] in "io"]
    direction = "left to right below the hands" if parts[0]["group"] == "Patch rail" else "top to bottom at left"
    ports = " → ".join(p["control"][1:] for p in parts)
    pairs = ", ".join(f"{a[1:]} with {b[1:]}" for a, b in study["pairs"])
    row = dict(id=name, hp=hp, width_mm=panel.w, height_mm=panel.h, width_source=widths.source(hp),
               grouping=grouping(c, play), generator_errors=[], margins=margins, parts=points,
               reach=f"Try {pairs}. Release the grip to read the marks. " +
                     "Closest simultaneous clearance in mm is " + measure(report.limits["reach"]) + ".",
               cable_path=f"Patch {direction}. {ports}. Drop leads vertically. " + cable_review(panel))
    row["pass"] = True
    for view, svg in svgs.items():
        path = folder / f"{name}-{view}.svg"
        emit(path,svg.encode("utf-8"))
        row[view] = path.relative_to(ROOT).as_posix()
    return row, study


def comparison(c, row, lower, other):
    key = c["key"]
    lines = [f"# {key} · {row['layouts'][0]['hp']} HP choice", "",
             "**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**", "",
             row["gesture"], "", row["selection_reason"], "",
             "## Try to reject the choice", "", row["reject_test"], "",
             f"[Image assessment](../review.md#{key.lower()}) · [Hand model](../README.md) · "
             "[Paths, grips and track ends](study.json)", ""]
    for layout in row["layouts"]:
        lines += [f"## {layout['id']} · {layout['hp']} HP · {layout['width_mm']} × 128.5 mm", "",
                  layout["grouping"], "", layout["reach"], "", layout["cable_path"], "",
                  layout["width_source"], "",
                  " · ".join(f"[{label}]({Path(layout[view]).name})" for view, label in
                             (("visual_evidence", "Bare"), ("cut", "Cuts"), ("plugged", "Full patch"),
                              ("print", "50 mm reference sheet"))), ""]
    lines += ["## Same fitted population", "",
              f"[{CROOT.name} signal trace](../../{CROOT.name}/{key}.md) · [All {c['population']['fitted']} fitted instances]"
              f"(../../{CROOT.name}/{key}.csv) · [BOM](../../{CROOT.name}/{key}-bom.md)", "",
              f"Parsed circuit digest `{row['circuit_sha256']}`. No aliases. Positions are x, y in mm. "
              "Every part is upright. States read up then down.", "",
              "| ID | Instance | Print and states | Function | Compact | Play |",
              "| --- | --- | --- | --- | --- | --- |"]
    for ctrl in c["controls"]:
        ref = ctrl["id"]
        pos = [next(p for p in layout["parts"] if p["control"] == ref) for layout in row["layouts"]]
        cells = [ref, ctrl["instance"], " · ".join([ctrl["label"], *ctrl["states"]]), ctrl["function"]]
        lines.append("| " + " | ".join(cells + [f"{p['x']}, {p['y']}" for p in pos]) + " |")
    lines += ["", "## Limiting distances", "", "Actual / required mm. Span is unused reach inside 105 mm. "
              "Feature reports the certified threshold. See records.json for each basis.", "",
              "| Screen | Compact | Play |", "| --- | --- | --- |"]
    limits = [{m["check"]: measure(m) for m in layout["margins"]} for layout in row["layouts"]]
    for name in sorted(limits[0].keys() | limits[1].keys()):
        lines.append(f"| {name} | {limits[0].get(name, '—')} | {limits[1].get(name, '—')} |")
    lines += ["", "## Smaller widths", "", f"The optimistic rear-area bound is {lower} HP. "
              "Both arrangements were compressed separately along x only. A failure excludes that placement. "
              "Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.", "",
              "| HP | Width and source | Compact | Play |", "| --- | --- | --- | --- |"]
    failures = [{t["hp"]: t["limit"] for t in group} for group in (row["rejections"], other)]
    for hp in sorted(failures[1]):
        results = [f"{f[hp]['check']} · {measure(f[hp])}" if hp in f else "See chosen front above" for f in failures]
        lines.append(f"| {hp} | {widths.WIDTHS[hp]} mm · {widths.source(hp)} | " + " | ".join(results) + " |")
    emit(ROOT/row["comparison"], ("\n".join(lines)+"\n").encode())


def version(c):
    key = c["key"]
    folder = ROOT / key
    if not CHECK:
        folder.mkdir(exist_ok=True)
    small, first = draw(c, folder, False)
    large, second = draw(c, folder, True)
    lower, failed = evidence.ladder(c, small, first)
    other_lower, other = evidence.ladder(c, large, second)
    require(lower == other_lower and small["hp"] < large["hp"], key)
    save(folder / "study.json", dict(Compact=first, Play=second, lower_hp=lower, trials=[]))
    intent = GRIPS[int(key[1:4])][-1]
    task = intent+" Trace the cable path first. "+small["reach"]
    reject = "Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. "+c["experiment"]["criterion"]
    choice = (f"Choose Compact at {small['hp']} HP. It saves {large['hp']-small['hp']} HP. "
              f"{small['grouping']} Play changes the grip sequence. {large['grouping']}")
    row = dict(scope="proposal", version=1, key=key, family=c["family"], hold=True, tests="NOT RUN",
               selected="Compact", layouts=[small, large], selection_reason=choice,
               gesture=c["patch"]+" "+task, reject_test=reject,
               circuit_sha256=digest(c), comparison=f"{key}/README.md", width_history=f"{key}/study.json",
               rejections=failed)
    check_design(row, c)
    evidence.distinct(c, row["layouts"])
    comparison(c, row, lower, other)
    print(key, small["hp"], large["hp"], flush=True)
    return row



def grouping(c, play):
    _, pts, study = plan(c,play)
    stroke, dial = study["pairs"][0]
    other = study["pairs"][1][1]
    if other=="kMIX":
        if play:
            return "Sweep FADE between DELAY at upper left and MIX at lower right. Patch the return below both."
        return "Sweep FADE beside RET, above the send hand. Reach down the right column from DELAY to MIX."
    if play:
        return f"Straddle {stroke[1:]} with {dial[1:]} and {other[1:]}. Ride the stroke with a thumb and reach right for MIX above the leads."
    return f"Run a finger up {stroke[1:]} beside the cable column. Pinch {dial[1:]} then {other[1:]} on the right and descend to MIX."


def main(file, lock):
    global ROOT,CROOT,REVIEWED,CHECK
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    CHECK=parser.parse_args().check
    ROOT=Path(file).resolve().parent
    CROOT=ROOT.parent / ("C"+ROOT.name[1:])
    REVIEWED=lock
    save(ROOT / "records.json", [version(c) for c in circuits()])
