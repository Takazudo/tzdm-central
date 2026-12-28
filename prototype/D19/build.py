"""Rebuild the comparison pages and all four views with python3 -m prototype.D19.build."""
import csv
import json
from pathlib import Path
from importlib import import_module

from prototype.shared.contract import digest
from .fronts import adapter, plan, widths
from .music import GUIDES, MODELS

render = import_module("prototype.panel-tools.render").render
ladder = import_module("prototype.panel-tools.evidence").ladder
ROOT = Path(__file__).resolve().parent
CIRCUIT = ROOT.parent / "C19"


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def verify_front(circuit, manifest):
    with (CIRCUIT / (circuit["key"] + ".csv")).open(newline="") as stream:
        parts = [r for r in csv.DictReader(stream) if r["kind"] == "front"]
    assert len(parts) == len(manifest) == len(circuit["controls"])
    by_id = {p["control"]: p for p in parts}
    for control, record in zip(circuit["controls"], manifest, strict=True):
        part = by_id[control["id"]]
        assert control["label"] == control["id"][1:]
        assert all(record[k] == v for k, v in control.items())
        assert record["instance"] == part["instance"]
        assert record["mpn"] == part["mpn"] and record["code"] == part["order_code"]
        assert control["block"] == part["block"]


def measure(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def drawing(c, folder, play, grouping, test):
    name = "Play" if play else "Compact"
    hp, parts, intent = plan(c["key"], play)
    labels = [p["control"][1:] for p in parts if p["control"][0] in "io"]
    rail = "bottom, left to right" if parts[0]["group"] == "Patch rail" else "left, top to bottom"
    cable = f"Patch {rail} in this order. {' → '.join(labels)}. Drop leads straight down."
    paths = {k for route in intent["signal"] for k in route}
    assert all(p["control"] in paths for p in parts)
    assert not adapter.diagnose(c, hp, parts, intent).warnings
    margins, views = render(c, hp, parts, intent)
    row = dict(id=name, hp=hp, width_mm=widths.WIDTHS[hp], width_source=widths.source(hp),
               height_mm=128.5, parts=parts, margins=margins, generator_errors=[],
               grouping=grouping, reach=test, cable_path=cable)
    row["pass"] = True
    for view, svg in views.items():
        target = folder / f"{name}-{view}.svg"
        target.write_bytes(svg.encode("utf-8"))
        row[view] = target.relative_to(ROOT).as_posix()
    return row, intent


def play_screen(c, layout, intent, lower):
    """Explore the second hierarchy too, without awarding a geometry trial a drawing pass."""
    result = []
    for hp in range(lower, layout["hp"]):
        ratio = widths.WIDTHS[hp] / layout["width_mm"]
        pts = [dict(p, x=round(p["x"] * ratio, 4)) for p in layout["parts"]]
        failures = adapter.diagnose(c, hp, pts, intent).failures()
        reason = "Clear at this screen only"
        if failures:
            m = min(failures, key=lambda v: v["actual_mm"] - v["required_mm"])
            reason = f"{m['check']} · {measure(m)}"
        result.append(f"| {hp} | {widths.WIDTHS[hp]} | {reason} |")
    return result


def version(c):
    key = c["key"]
    folder = ROOT / key
    folder.mkdir(exist_ok=True)
    name, prior, compact, play, look, lamp, bound = MODELS[int(key[1:4])]
    gesture, contrast, test, advice, trade = GUIDES[key]
    layouts, study = [], {"trials": []}
    for i, grouping in enumerate((compact, play)):
        if key == "P094-B" and not i:
            grouping = ("Patch ANCHOR above IN and CV. Leave the bottom right clear for INVERT below MIX. "
                        "The two dials stack to the left of the lever.")
        row, intent = drawing(c, folder, bool(i), grouping, test)
        study[row["id"]] = intent
        layouts.append(row)
    lower, rejected = ladder(c, layouts[0], study["Compact"])
    study["lower_hp"] = lower
    save(folder / "study.json", study)
    small, large = (r["hp"] for r in layouts)
    sketch = prior[("Core", "A", "B").index(key[5:])]
    choice = (f"Choose Compact at {small} HP. It saves {large-small} HP against Play "
              f"and {sketch-small} HP against the {sketch} HP sketch. {trade}")
    row = dict(key=key, family=c["family"], scope="proposal", hold=True, tests="NOT RUN",
               version=1, circuit_sha256=digest(c), layouts=layouts, selected="Compact",
               selection_reason=choice, gesture=gesture, reject_test=test, rejections=rejected,
               comparison=f"{key}/README.md", width_history=f"{key}/study.json")
    intro = [f"# {name} · {key}", "**Proposal on physical hold. Hand, print and signal tests remain open.**",
             gesture, contrast, look, lamp, "**Curation.** " + advice, "## Compare both fronts", choice,
             "**Reject either front if this fails.** " + test]
    margins = []
    for layout in layouts:
        links = " · ".join(f"[{label}]({Path(layout[k]).name})" for k, label in
                           (("visual_evidence", "White print"), ("cut", "Cut"), ("plugged", "Plugged"),
                            ("print", "1:1 sheet")))
        intro += [f"### {layout['id']} · {layout['hp']} HP · {layout['width_mm']} × 128.5 mm",
                  layout["grouping"] + " " + layout["cable_path"], layout["width_source"], links]
        margins.append({m["check"]: measure(m) for m in layout["margins"]})
    controls = c["controls"]
    legend = ", ".join(x["label"] + (" (" + " up / ".join(x["states"]) + " down)" if x["states"] else "")
                       for x in controls)
    intro += ["## Cross-check", f"Both fronts retain all {len(controls)} C19 roles and legends. {legend}.",
              f"[Signal flow](../../C19/{key}.md) · [Instances](../../C19/{key}.csv) · "
              "[Contour paths, grips and track ends](study.json) · [Review](../review.md)",
              "## Margins in mm",
              "Each cell shows the limiting pair and actual / required allowance. Span reports unused reach "
              "inside 105 mm. Feature is the checked threshold. A dash means the screen does not apply. "
              "See the [model and limits](../../panel-tools/README.md)."]
    table = ["| Check | Compact | Play |", "| --- | --- | --- |"]
    for check in sorted(margins[0].keys() | margins[1].keys()):
        table.append(f"| {check} | " + " | ".join(m.get(check, "—") for m in margins) + " |")
    table += ["", "## Width search", "", f"Rear area alone excludes widths below {lower} HP. {bound}",
              "Each trial keeps full-size controls and y positions while compressing x coordinates. "
              "A failure rejects only that arrangement.", "", "| HP | Screen | Actual / required mm |",
              "| --- | --- | --- |"]
    for fail in rejected:
        table.append(f"| {fail['hp']} | {fail['why']} | {measure(fail['limit'])} |")
    table += ["", "### Play at reduced pitch", "",
              "Same compression and width sources as Compact. The wider drawing keeps the reach and "
              "cable separation described above. A clear screen here still needs full print review. "
              "None beats the selected width.", "",
              "| HP | Width in mm | First limiting test or screen result |", "| --- | --- | --- |"]
    table += play_screen(c, layouts[1], study["Play"], lower)
    (folder / "README.md").write_text("\n\n".join(intro)+"\n\n"+"\n".join(table)+"\n", encoding="utf-8")
    return row, (f"| [{key}]({key}/README.md) | {len(controls)} | **{small}** | {large} | {sketch-small} "
                 f"| {margins[0]['reach']} | {margins[1]['reach']} |")


def build():
    manifest = json.loads((CIRCUIT / "interfaces.json").read_text())
    records, lines = [], ["# Delay and ambience · panel ledger", "",
                          "Compare both at 4 px/mm. Bold marks the proposed choice. Savings refer to the sketch. "
                          "Each link includes the gesture, legends, circuit, views and narrower rejections. "
                          "Grip values give the limiting pair and actual / required gap in mm. "
                          "See the [visual review](review.md). Physical hold applies throughout.", "",
                          "| Version | Roles | Compact HP | Play HP | Saved HP | Compact grip | Play grip |",
                          "| --- | --- | --- | --- | --- | --- | --- |"]
    for c in json.loads((CIRCUIT / "records.json").read_text()):
        verify_front(c, manifest[c["key"]])
        row, entry = version(c)
        records.append(row)
        lines.append(entry)
        print(c["key"], flush=True)
    save(ROOT / "records.json", records)
    (ROOT / "choices.md").write_text("\n".join(lines)+"\n", encoding="utf-8")


if __name__ == "__main__":
    build()
