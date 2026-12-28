"""Rebuild the two proposals per version using the approved circuit population."""
import csv
import json
from pathlib import Path

from prototype.shared.contract import digest, require
from prototype.shared.designs import check_design
from .fronts import adapter, arrange, evidence, render, widths
from .playing import GUIDES, MODELS

HERE = Path(__file__).resolve().parent
CIRCUITS = HERE.parent / "C14"
TRADE = {
    "P066": "A straight return from FLOOR to correction saves space. Play makes the fine adjustment a second-hand gesture.",
    "P067": "Close parallel tracks make matching easy. Choose Play for independent hands or frequent pitch swaps.",
    "P068": "The contiguous contour survives the reduction. Play gives each fingertip extra lateral room while crossing.",
    "P069": "Keep the short reach to the lever for one-hand changes. Play gives the origin its own vertical lane and a clearer approach to GRID.",
    "P070": "Every voice reads straight down. Play separates the input fan from the outputs when frequent repatching matters.",
}


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def reconcile(c):
    key = c["key"]
    with (CIRCUITS / c["population"]["csv"]).open(newline="", encoding="utf-8") as fp:
        front = [r for r in csv.DictReader(fp) if r["control"]]
    controls = c["controls"] + c["supplemental"]
    by_id = {r["control"]: r for r in front}
    require(len(front) == len(controls) == len(by_id), key + " front count")
    for part in controls:
        r = by_id[part["id"]]
        require(r["instance"] == part["instance"] and r["role"] == part["role"], key + " front role")
        require(r["board_role"] == "front" and r["kind"] == "front", key + " board role")
        if part["lamp"]:
            require(all(x in r["terminals"] for x in ("B anode", "E cathode", "L ")), key + " lamp")
    return by_id


def measure(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def pair(c):
    key = c["key"]
    model, v = key.split("-")
    title, prior, lights, compact, play = MODELS[model]
    patch, benefit, reject, advice, first, second = GUIDES[key]
    old = prior[("Core", "A", "B").index(v)]
    front = reconcile(c)
    folder = HERE / key
    folder.mkdir(exist_ok=True)
    history, layouts, limits = {"trials": []}, [], []
    for name, route, landmark in (("Compact", compact, first), ("Play", play, second)):
        hp, points, intent = arrange(key, name == "Play")
        history[name] = intent
        report = adapter.diagnose(c, hp, points, intent)
        require(not report.warnings, f"{key} {name} cable overlap {report.warnings}")
        require(not report.failures(), f"{key} {name} {report.failures()}")
        margins, views = render(c, hp, points, intent)
        limits.append({m["check"]: m for m in margins})
        layout = dict(id=name, hp=hp, width_mm=widths.WIDTHS[hp], height_mm=128.5,
                      width_source=widths.source(hp), parts=points, margins=margins,
                      grouping=route+" "+landmark, reach=landmark+" "+reject,
                      cable_path=route, generator_errors=[])
        layout["pass"] = True
        for view, svg in views.items():
            path = folder / f"{name}-{view}.svg"
            path.write_bytes(svg.encode())
            layout[view] = path.relative_to(HERE).as_posix()
        layouts.append(layout)

    chosen, alternative = layouts
    lower, failed = evidence.ladder(c, chosen, history["Compact"])
    history["lower_hp"] = lower
    save(folder / "study.json", history)
    hp = chosen["hp"]
    large = alternative["hp"]
    choice = (f"Compact at {hp} HP saves {large-hp} HP against Play and {old-hp} HP against "
              f"the earlier {old} HP sketch. " + TRADE[model])
    row = dict(key=key, scope="proposal", version=1, family=c["family"], hold=True,
               tests="NOT RUN", circuit_sha256=digest(c), gesture=patch, reject_test=reject,
               selection_reason=choice, selected="Compact", layouts=layouts, rejections=failed,
               width_history=f"{key}/study.json", comparison=f"{key}/README.md")
    check_design(row, c)
    evidence.distinct(c, layouts)

    lines = [f"# {title} · {v}", "", "**Proposal on physical hold. All listening and hand tests remain unrun.**",
             "", patch, "", benefit, "", lights, "", "**Curation.** "+advice,
             "", "## Compare at the same scale", "", choice, "", "**Try both fronts.** "+reject, ""]
    for layout in layouts:
        name = layout["id"]
        lines.extend([f"### {name} · {layout['hp']} HP", "", layout["grouping"], "",
                      f"{layout['width_mm']} × 128.5 mm · {layout['width_source']}", "",
                      " · ".join(f"[{label}]({Path(layout[k]).name})" for k, label in
                                 (("visual_evidence", "Print artwork"), ("cut", "Cutouts"),
                                  ("plugged", "Leads and movement"), ("print", "1:1 with ruler"))), ""])
    lines.extend(["## Front and signal check", "",
                  f"[Circuit and signal diagram](../../C14/{key}.md) · [Population](../../C14/{key}.csv) · "
                  "[Contour paths and track ends](study.json) · [Drawing review](../review.md)", "",
                  f"Both retain the same {len(front)} fitted controls and sockets. Coordinates below are x, y in mm "
                  "from the upper left. Parentheses give track rotation. Switch captions read top to bottom.", "",
                  "| ID | Print | Function | Range | MPN | Compact | Play |",
                  "| --- | --- | --- | --- | --- | --- | --- |"])
    for part in c["controls"]:
        ref = part["id"]
        label = " · ".join([part["label"], *part["states"]])
        locations = []
        for layout in layouts:
            p = next(item for item in layout["parts"] if item["control"] == ref)
            rotation = f" ({p['rotation']}°)" if ref.startswith("s") else ""
            locations.append(f"{p['x']:g}, {p['y']:g}{rotation}")
        lines.append("| " + " | ".join([ref, label, part["function"], part["range"],
                                        front[ref]["mpn"], *locations]) + " |")
    lines.extend(["", "## Limiting pairs", "",
                  "Actual / required mm using the [review model](../../panel-tools/README.md). "
                  "Span is room remaining inside 105 mm. Feature is the generator test threshold. "
                  "Both pass the drawing check with no vertical cable warning.", "",
                  "| Screen | Compact | Play |", "| --- | --- | --- |"])
    for check in sorted(set(limits[0]) | set(limits[1])):
        lines.append(f"| {check} | " + " | ".join(measure(m[check]) if check in m else "—" for m in limits) + " |")
    lines.extend(["", "## Narrower trials", "",
                  f"Rear rectangles first fit by area alone at {lower} HP. Below that bound the support is too small. "
                  "Each row reduces x spacing at fixed y without reducing parts, letters or hands. "
                  "The last column repeats the trial with the Play grouping. Only these arrangements are ruled out.", "",
                  "| HP | Width and first limit | Compact actual / required mm | Play actual / required mm |",
                  "| --- | --- | --- | --- |"])
    for f in failed:
        n = f["hp"]
        ratio = widths.WIDTHS[n] / alternative["width_mm"]
        trial = [dict(p, x=round(p["x"]*ratio, 4)) for p in alternative["parts"]]
        failures = adapter.diagnose(c, n, trial, history["Play"]).failures()
        require(failures, f"{key} reconsider Play at {n} HP")
        limit = min(failures, key=lambda m: m["actual_mm"]-m["required_mm"])
        lines.append(f"| {n} | {f['why']} | {measure(f['limit'])} | {limit['check']} · {measure(limit)} |")
    (folder / "README.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
    grips = " | ".join(measure(m["reach"]) for m in limits)
    summary = (f"| [{key}]({key}/README.md) | {len(front)} | **{hp}** | {large} | {old-hp} | "
               f"{grips} | {hp-1} HP · {measure(failed[-1]['limit'])} |")
    print(key, hp, large, flush=True)
    return row, summary


def write_results(pairs):
    records, summaries = zip(*pairs)
    save(HERE / "records.json", records)
    header = ["# Register, contour and shared motion", "",
              "Bold widths are preferred for these proposals. Savings compare with the earlier sketch. "
              "Measurements give limiting pairs and actual / required mm. Open a version for signal and label "
              "checks, both 1:1 sheets, every margin and the full width search. [Review notes](review.md). "
              "Physical development remains on hold.", "",
              "| Version | Front | Compact HP | Play HP | Saved HP | Compact grip | Play grip | Narrower failure |",
              "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    (HERE / "choices.md").write_text("\n".join(header+list(summaries))+"\n", encoding="utf-8")


if __name__ == "__main__":
    circuits = json.loads((CIRCUITS / "records.json").read_text())
    require(len(circuits) == 15 and {c["key"] for c in circuits} == GUIDES.keys(), "wrong group")
    write_results([pair(c) for c in circuits])
