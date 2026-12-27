"""Run python3 -m prototype.D15.build from the hub to regenerate the study."""
from collections import Counter
import json
from pathlib import Path

from prototype.shared.contract import digest, require
from .fronts import adapter, arrange, ladder, render, widths
from .notes import LISTEN, ROUTES, TITLES

ROOT = Path(__file__).resolve().parent


def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def measure(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def audit(c):
    controls = c["controls"]
    lines = [line for line in c["population"]["lines"] if line["controls"]]
    ids = Counter(p["id"] for p in controls)
    require(not c["supplemental"] and ids == Counter(k for line in lines for k in line["controls"]), c["key"])
    require(len(set(p["instance"] for p in controls)) == len(controls), "shared front instance")
    for p in controls:
        k = p["id"]
        line, = [l for l in lines if k in l["controls"]]
        require(p["instance"] in line["instances"] and len(line["controls"]) == line["qty"], k)
        require(k[1:] == p["label"] and p["centre_zero"] == k.startswith("b"), k)
        require(bool(p["lamp"]) == k.startswith("s"), k)
        require(p["states"] == (["BOTH", "UP"] if k == "tUP" else []), k)
    return lines


def study(c):
    key = c["key"]
    name, previous = TITLES[int(key[1:4])]
    version = key[5:]
    old = previous[("Core", "A", "B").index(version)]
    patch, benefit, test, advice = LISTEN[key]
    folder = ROOT/key
    folder.mkdir(exist_ok=True)
    lines = audit(c)
    history = {"trials": []}
    layouts, limits = [], []
    for i, title in enumerate(("Compact", "Play")):
        hp, pts, intent = arrange(key, bool(i))
        history[title] = intent
        ids = {p["control"] for p in pts}
        require(ids <= set(sum(intent["signal"], [])), key+" missing signal")
        report = adapter.diagnose(c, hp, pts, intent)
        require(not report.warnings, str(report.warnings))
        margins, files = render(c, hp, pts, intent)
        sockets = [p for p in pts if p["control"][0] in "oi"]
        side = len({p["x"] for p in sockets}) == 1
        order = " → ".join(p["control"][1:] for p in sorted(sockets, key=lambda p: p["y" if side else "x"]))
        cable = (f"Read down the left edge ({order}). Patch from the bottom up, dressing each upper cord left of the next plug."
                 if side else f"Read across the foot ({order}). Hang leads below the row so the full bank above stays open.")
        group = ROUTES[key][i]
        layout = dict(id=title, hp=hp, width_mm=widths.WIDTHS[hp], height_mm=128.5,
                      width_source=widths.source(hp), grouping=group, cable_path=cable,
                      reach=group+" "+test, generator_errors=[], margins=margins, parts=pts)
        layout["pass"] = True
        for view, svg in files.items():
            path = folder/f"{title}-{view}.svg"
            path.write_bytes(svg.encode())
            layout[view] = str(path.relative_to(ROOT))
        layouts.append(layout)
        lower, failed = ladder(c, layout, intent)
        if not i:
            history["lower_hp"] = lower
            rejections = failed
        else:
            play_trials = failed
        limits.append(report.limits["reach"])
    save(folder/"study.json", history)
    small, large = [l["hp"] for l in layouts]
    choice = (f"Choose Compact at {small} HP. It saves {old-small} HP against the {old} HP sketch "
              f"and {large-small} HP against Play. {ROUTES[key][0]} For more room, {ROUTES[key][1][0].lower()+ROUTES[key][1][1:]}")
    row = dict(scope="proposal", version=1, key=key, hold=True, tests="NOT RUN", family=c["family"],
               circuit_sha256=digest(c), gesture=patch, reject_test=test, selected="Compact",
               selection_reason=choice, comparison=f"{key}/README.md", width_history=f"{key}/study.json",
               layouts=layouts, rejections=rejections)
    notes = [f"# {name} · {version}", "", "**Proposal on physical hold. Hand and hardware tests NOT RUN.**", "",
             patch, "", benefit, "", "**Curation.** "+advice, "",
             "Watch "+", ".join(p["label"] for p in c["controls"] if p["lamp"])+
             ". Each red lamp follows its own fader position from dark to about 2.3 mA. Read events and voltages at the destinations.", "",
             "## Compare at the same scale", "", choice, "", "**Try on both.** "+test, "",
             "Simultaneous reaches through full travel · "+" and ".join(" + ".join(k[1:] for k in pair)
                                                                      for pair in history["Compact"]["pairs"])+".", ""]
    if key == "P072-B":
        notes += ["The UP at the right names the switch. Read BOTH at the upper end and UP at the lower end. "
                  "Test the distinction with the lever in each position before accepting this legend.", ""]
    for layout in layouts:
        title = layout["id"]
        links = " · ".join(f"[{label}]({Path(layout[field]).name})" for field, label in
                           [("visual_evidence", "Bare"), ("cut", "Openings"), ("plugged", "Leads and hands"), ("print", "1:1 sheet")])
        notes += [f"### {title} · {layout['hp']} HP · {layout['width_mm']} × 128.5 mm", "",
                  layout["grouping"]+" "+layout["cable_path"], "", layout["width_source"], "", links, ""]
    notes += ["## Check the front", "",
              f"[Signal diagram and patch limits](../../C15/{key}.md) · [Parts](../../C15/{key}.csv) · "
              "[Control paths and fader terminals](study.json) · [Review](../review.md)", "",
              f"Both drawings use the same {len(c['controls'])} front instances. Each name follows the circuit label. "
              "Every path includes the intermediate electrical stages in the study file. No legend ink intersects the vertical cable model.", "",
              "| Front identity | Count | Legends |", "| --- | ---: | --- |"]
    notes += [f"| {l['mpn']} | {l['qty']} | {', '.join(k[1:] for k in l['controls'])} |" for l in lines]
    notes += ["", "## Limiting dimensions", "",
              "Each entry shows the limiting pair and actual / required mm. Span reports reserve from 105 mm. "
              "Feature reports the tested threshold. See the [model assumptions](../../panel-tools/README.md).", "",
              "| Screen | Compact | Play |", "| --- | --- | --- |"]
    maps = [{m["check"]: m for m in l["margins"]} for l in layouts]
    for field in sorted(maps[0].keys() | maps[1].keys()):
        notes.append(f"| {field} | "+" | ".join(measure(mm[field]) if field in mm else "—" for mm in maps)+" |")
    notes += ["", "## Width history", "",
              f"Rear body area alone first fits at {lower} HP. Each trial scales x centres to the listed width "
              "without moving y or shrinking controls. These are rejections of particular arrangements.", "",
              "| Bank | HP | Failure | Actual / required mm |", "| --- | ---: | --- | --- |"]
    for title, trials in [("Compact", rejections), ("Play", play_trials)]:
        notes += [f"| {title} | {r['hp']} | {r['why']} | {measure(r['limit'])} |" for r in trials]
    if key == "P075-A":
        notes += ["", "An extra 8 HP trial held the LOW and HIGH centres at (5.58, 82) and (16.72, 82), "
                  "BIAS at (31.2, 64.5) and LOCK at (31.2, 89). The LOCK pinch and HIGH stroke overlap by 0.02 mm "
                  "against a required 0.10 mm gap. Keep the extra width and raise the destinations to clear the lower legends."]
    (folder/"README.md").write_text("\n".join(notes)+"\n")
    ledger = (f"| [{key}]({key}/README.md) | {len(c['controls'])} | {old} | **{small}** | {large} | "
              f"{measure(limits[0])} | {measure(limits[1])} | {measure(rejections[-1]['limit'])} |")
    return row, ledger


def main():
    circuits = json.loads((ROOT.parent/"C15/records.json").read_text())
    require({c["key"] for c in circuits} == LISTEN.keys() == ROUTES.keys() and len(circuits) == 15, "coverage")
    records, ledger = zip(*(study(c) for c in circuits))
    save(ROOT/"records.json", records)
    (ROOT/"choices.md").write_text("\n".join([
        "# Width and reach ledger", "",
        "All widths in HP. Bold selects Compact. Each grip or failure gives actual / required mm. "
        "Open the version for both scale sheets, diagram, front counts, legends, margin basis, full width history and review. "
        "These are calculated screens only. All physical checks remain open.", "",
        "| Version | Roles | Sketch | Compact | Play | Compact grip | Play grip | One HP below Compact |",
        "| --- | ---: | ---: | ---: | ---: | --- | --- | --- |", *ledger, ""]))


if __name__ == "__main__":
    main()
