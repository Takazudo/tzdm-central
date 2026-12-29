"""Reproduce the D18 comparisons from the corresponding circuit records."""
import json
from pathlib import Path
from prototype.shared.contract import digest
from .fronts import adapter, ladder, panel, render, widths

ROOT = Path(__file__).resolve().parent


def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def generate(c, play):
    key = c["key"]
    name = "Play" if play else "Compact"
    hp, parts, intent = panel(key, play)
    screen = adapter.diagnose(c, hp, parts, intent)
    if screen.warnings or screen.failures():
        raise ValueError((key, name, screen.warnings, screen.failures()))
    margins, files = render(c, hp, parts, intent)
    layout = dict(id=name, hp=hp, width_mm=widths.WIDTHS[hp], height_mm=128.5,
                  width_source=widths.source(hp), parts=parts, margins=margins, generator_errors=[])
    layout["pass"] = True
    (ROOT / key).mkdir(exist_ok=True)
    for view, data in files.items():
        layout[view] = f"{key}/{name}-{view}.svg"
        (ROOT / layout[view]).write_bytes(data.encode())
    return layout, intent


def circuits():
    return json.loads((ROOT.parent / "C18/records.json").read_text(encoding="utf-8"))


def number(m):
    return f"{m['actual_mm']:g} / {m['required_mm']:g}"


def guide(c, result):
    from .notes import NOTES, FAMILIES
    key = c["key"]
    model, version = key.split("-")
    name, prior, lamps = FAMILIES[model]
    old = prior[("Core", "A", "B").index(version)]
    patch, benefit, test, advice, tight, open_side = NOTES[key]
    layouts, history = [], {"trials": []}
    maps = []
    for (layout, study), grouping in zip(result, (tight, open_side), strict=True):
        mode = layout["id"]
        history[mode] = study
        sockets = [p["control"][1:] for p in layout["parts"] if p["control"][0] in "io"]
        if mode == "Play":
            cable = ("Read down the left edge from " + " → ".join(sockets) +
                     ". Fit the lowest plug first. Bring upper cords forward of the plugs, then down the left seam.")
        else:
            clock = key == "P087-B"
            cable = ("Read left to right below the moving bank. " + " → ".join(sockets[int(clock):]) +
                     ". Let leads hang down so no return climbs over a cap.")
            if clock:
                cable += " Fit HIT first and lift its cord forward over IN, keeping both input legends visible."
        layout.update(grouping=grouping, cable_path=cable, reach=grouping + " " + test)
        maps.append({m["check"]: m for m in layout["margins"]})
        layouts.append(layout)
    hp, wide = [l["hp"] for l in layouts]
    lower, failures = ladder(c, layouts[0], history["Compact"])
    history["lower_hp"] = lower
    save(ROOT / key / "study.json", history)
    prior_result = f"saves {old-hp} HP against the {old} HP sketch" if old > hp else "retains the sketch width"
    choice = (f"Compact at {hp} HP {prior_result} and saves {wide-hp} HP against Play. "
              f"{tight} Play gives the timing hand more room." if model in ("P087", "P088", "P090") else
              f"Compact at {hp} HP {prior_result} and saves {wide-hp} HP against Play. {tight}")
    row = dict(scope="proposal", version=1, hold=True, tests="NOT RUN", key=key,
               family=c["family"], circuit_sha256=digest(c), gesture=patch, reject_test=test,
               layouts=layouts, selected="Compact", selection_reason=choice, rejections=failures,
               comparison=f"{key}/README.md", width_history=f"{key}/study.json")
    count = len(c["controls"])
    lines = [f"# {name} · {version}", "", "**Proposed. Physical hold. Hand and bench tests NOT RUN.**",
             "", patch, "", benefit, "", lamps, "", "**Curation.** " + advice, "",
             "## Compare the fronts", "", choice, "", "**Try both.** " + test, ""]
    for layout in layouts:
        mode = layout["id"]
        links = " · ".join(f"[{title}]({Path(layout[v]).name})" for title, v in (
            ("Bare", "visual_evidence"), ("Cutouts", "cut"), ("Plugged", "plugged"), ("1:1 sheet", "print")))
        lines.extend([f"### {mode} · {layout['hp']} HP · {layout['width_mm']} × 128.5 mm",
                      "", layout["grouping"] if mode == "Play" else layout["width_source"],
                      "", layout["cable_path"], "", links, ""])
    lines += [f"[Diagram and {count} front roles](../../C18/{key}.md) · "
              f"[{c['population']['fitted']} proposed parts](../../C18/{key}.csv) · "
              "[Contour paths and grip pairs](study.json) · [Review](../review.md)", "",
              "Each socket and moving control keeps its circuit legend. Both drawings use the same signal paths. "
              "The vertical cord model leaves all names exposed. Check diagonal leads on a mock-up.", "",
              "## Clearance ledger", "", "Actual / required in mm. The span entry is unused reach within 105 mm. "
              "Feature reports the tested print threshold. See the [screen definitions](../../panel-tools/README.md).",
              "", "| Check | Compact | Play |", "| --- | --- | --- |"]
    for test_name in sorted(maps[0].keys() | maps[1].keys()):
        vals = [f"{d[test_name]['pair']} · {number(d[test_name])}" if test_name in d else "—" for d in maps]
        lines.append(f"| {test_name} | " + " | ".join(vals) + " |")
    ports = sum(p["control"][0] in "io" and p["y"] >= 107 for p in layouts[0]["parts"])
    span = 2*5.05 + (ports-1)*9.6
    lines += ["", "## Narrower trials", "",
              f"Rear rectangle area first fits at {lower} HP on a 109.8 mm support inset 0.1 mm per side. "
              f"The {ports} low jacks alone need at least {span:g} mm across with this shallow stagger. "
              f"Even putting the outer plugs at the seam allowance exceeds {widths.WIDTHS[hp-1]} mm at {hp-1} HP. "
              "Each trial contracts only x centres. Other bank shapes remain possible.", "",
              "| HP | First limiting measurement by deficit | Actual / required mm |", "| --- | --- | --- |"]
    lines.extend(f"| {r['hp']} | {r['why']} | {number(r['limit'])} |" for r in failures)
    (ROOT / row["comparison"]).write_text("\n".join(lines)+"\n", encoding="utf-8")
    grips = [f"{d['reach']['pair']} · {number(d['reach'])}" for d in maps]
    last = failures[-1]["limit"]
    summary = (f"| [{key}]({key}/README.md) | {count} | **{hp}** | {wide} | {old-hp} | {grips[0]} | {grips[1]} "
               f"| {hp-1} HP · {last['pair']} · {number(last)} |")
    return row, summary


def assemble(studies):
    records, ledger = zip(*studies)
    save(ROOT / "records.json", records)
    lines = ["# Comparing the two fronts", "",
             "Compact is preferred in each pair. Savings compare it with the earlier sketch. "
             "Grip entries show minimum clearance and requirement in mm. The last column shows the largest deficit "
             "at one HP narrower, also actual / required in mm. Each linked comparison gives both drawings, "
             "checks against the signal diagram and all tested widths. [Review and limits](review.md). Physical hold applies.",
             "", "| Version | Roles | Compact HP | Play HP | Saved HP | Compact grip | Play grip | Rejected trial |",
             "| --- | --- | --- | --- | --- | --- | --- | --- |", *ledger]
    (ROOT / "choices.md").write_text("\n".join(lines)+"\n", encoding="utf-8")


if __name__ == "__main__":
    assemble(guide(c, [generate(c, False), generate(c, True)]) for c in circuits())
