"""Regenerate or byte-compare a pair of original R fronts for every proposal."""
import csv
import json
from importlib import import_module
from pathlib import Path

from shapely.geometry import box
from shapely.ops import unary_union

from prototype.shared.contract import digest, require
from prototype.shared.designs import check_design
from .fronts import adapter, plan, widths, hands
import argparse
evidence = import_module("prototype.panel-tools.evidence")
render = import_module("prototype.panel-tools.render").render
geometry = import_module("prototype.panel-tools.geometry")


def emit(path,data):
    if CHECK:
        require(path.read_bytes()==data,f"{path} drift")
    else:
        path.write_bytes(data)


def save(target, obj):
    emit(target,(json.dumps(obj,ensure_ascii=False,indent=2)+"\n").encode())


def circuits():
    data = json.loads((C_ROOT / "records.json").read_text())
    locked = json.loads((C_ROOT / "digests.json").read_text())
    manifest = json.loads((C_ROOT / "interfaces.json").read_text())
    require(digest(locked) == REVIEWED and len(data) == 15 and
            {c["key"]: digest(c) for c in data} == locked and
            locked.keys() == manifest.keys(), "Review changed circuits before rebuilding fronts")
    for c in data:
        key = c["key"]
        with (C_ROOT / f"{key}.csv").open(newline="", encoding="utf-8") as stream:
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
    """Check the title separately from legends and measure vertical lead occlusion."""
    jacks = [p for p in panel.parts if p.kind in adapter.art.JACKS]
    names = adapter.art.title(panel)[1]
    cables = unary_union([box(p.x-2, p.y, p.x+2, panel.h) for p in jacks])
    hidden = cables.intersection(names[-1]).area / names[-1].area
    text = (f"Vertical leads cover {100*hidden:.1f}% of the bottom title ink and no control legend. "
            "Read the version before patching.")
    return text


def grouping(c, play, parts):
    focus,side,_,_,reason=hands(c["key"])
    slider,=[p for p in parts if p["control"][0]=="s"]
    thumb=slider["control"][1:]
    target,=[p for p in parts if p["group"]=="Under hand"]
    anchor,=[p["control"][1:] for p in parts if p["group"]=="Reference"]
    offset=round(target["y"]-slider["y"],2)
    relation=(f"{abs(offset):g} mm {'below' if offset>0 else 'above'} the centre of {thumb}"
              if offset else f"level with the centre of {thumb}")
    if play:
        hand="left" if side else "right"
        return (f"Set {anchor} at the top. Move {thumb} with the {hand} hand, keeping the other "
                f"hand on {focus}, {relation}. The low rail takes the leads outside both arcs.")
    bank="left" if side else "right"
    return (f"{reason} Start at {anchor}, then pinch between {thumb} and {focus} in the "
            f"{bank} finger column. Find {focus} {relation}.")


def draw(c, folder, play):
    hp, points, study = plan(c, play)
    name = "Play" if play else "Compact"
    panel, _ = adapter.build(c, hp, points, study)
    report = adapter.diagnose(c, hp, points, study)
    require(not report.warnings, f"{c['key']} {name} {report.warnings}")
    margins, svgs = render(c, hp, points, study)
    parts = [p for p in points if p["control"][0] in "io"]
    direction = "left to right below the hands" if parts[0]["group"] == "Patch rail" else ("top to bottom at right" if hands(c["key"])[1] else "top to bottom at left")
    ports = " → ".join(p["control"][1:] for p in parts)
    pairs = ", ".join(f"{a[1:]} with {b[1:]}" for a, b in study["pairs"])
    row = dict(id=name, hp=hp, width_mm=panel.w, height_mm=panel.h, width_source=widths.source(hp),
               grouping=grouping(c,play,points), generator_errors=[], margins=margins, parts=points,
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
              f"[{C_ROOT.name} signal trace](../../{C_ROOT.name}/{key}.md) · [All {c['population']['fitted']} fitted instances]"
              f"(../../{C_ROOT.name}/{key}.csv) · [BOM](../../{C_ROOT.name}/{key}-bom.md)", "",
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
    emit(ROOT / row["comparison"],("\n".join(lines)+"\n").encode())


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
    case=STUDIES.CASES[int(key[1:4])]
    variant=("Core","A","B").index(key.split("-")[1])
    gesture,action,criterion,reason=case[5+variant]
    slider=next(x["label"] for x in c["controls"] if x["id"].startswith("s"))
    partner=first["pairs"][-1][-1][1:]
    reject=f"With all leads hanging, sweep {slider} to both ends while operating {partner}. Reject a snag, hidden legend or unintended change. {criterion}"
    choice=(f"Choose Compact at {small['hp']} HP to save {large['hp']-small['hp']} HP. {small['grouping']} "
            f"Try Play for two independent hands. {large['grouping']} {reason}")
    row=dict(scope="proposal",version=1,key=key,family=c["family"],hold=True,tests="NOT RUN",
             selected="Compact",layouts=[small,large],selection_reason=choice,
             gesture=c["patch"]+" "+action,reject_test=reject,circuit_sha256=digest(c),
             comparison=f"{key}/README.md",width_history=f"{key}/study.json",rejections=failed)
    check_design(row,c)
    evidence.distinct(c,row["layouts"])
    comparison(c,row,lower,other)
    print(key,small["hp"],large["hp"],flush=True)
    return row


def main(path,reviewed):
    global ROOT,C_ROOT,REVIEWED,STUDIES,CHECK
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    CHECK=parser.parse_args().check
    ROOT=Path(path).resolve().parent
    C_ROOT=ROOT.parent/("C"+ROOT.name[1:])
    REVIEWED=reviewed
    STUDIES=import_module("prototype."+C_ROOT.name+".studies")
    rows=[version(c) for c in circuits()]
    save(ROOT/"records.json",rows)
    index=["# "+STUDIES.TITLE+" · two 3U proposals per instrument","",
           "Physical hold. Hardware, paper, bench, hand and listening tests NOT RUN. [Image inspection](review.md).",
           "", "[Grip choices](../D35/handling.md) favour one hand on Compact. The low rail on Play gives each hand a side. Check the vertical cable path before choosing Compact. Both use 128.5 mm grounded 1.5 mm black aluminium, Jost Bold white single print and the same electrical population. Measure the 50 mm reference at 100% before trusting scale.",
           "", "Use the [master envelopes](../panel-tools/README.md). Check Ø10 plugs, 4 mm leads, 9 mm knob pinch, 5.5 mm fader grip, M3 sweep, switch travel, full upward pin 3 stroke and all rear bodies. A 0.6 mm ink gap and a 0.15 mm feature pass do not prove readability. Smaller widths fail the documented compression trials only.",
           "", "| Comparison | Compact HP | Play HP |","| --- | --- | --- |"]
    for row in rows:
        key=row["key"]
        a,b=row["layouts"]
        index.append(f"| [{key}]({key}/README.md) | {a['hp']} | {b['hp']} |")
    emit(ROOT/"README.md",("\n".join(index)+"\n").encode())
