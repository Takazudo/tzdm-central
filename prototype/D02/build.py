"""Rebuild from C02 and the playing notes. Run from the project root."""
import argparse
from collections import Counter
from importlib import import_module
import json
from pathlib import Path

from prototype.shared.contract import catalog, decode, digest, require
from prototype.shared.designs import check_design
from prototype.site.compiler import guide as viewer_notes
from .fronts import adapter, panel, widths
from .playing import NOTES

ROOT = Path(__file__).resolve().parent
OWNER = ROOT.parent / "C02"
NAMES, IDS = catalog()
FRONTS = decode((OWNER / "interfaces.json").read_text())
CIRCUITS = decode((OWNER / "records.json").read_text())
evidence = import_module("prototype.panel-tools.evidence")
render = import_module("prototype.panel-tools.render").render
VIEWS = {"visual_evidence": "Bare", "cut": "Cutouts", "plugged": "Plugged", "print": "1∶1"}


def join(c):
    k = c["key"]
    controls = c["controls"] + c["supplemental"]
    require(set(IDS[k]["controls"]) == {item["id"] for item in c["controls"]}, k)
    if k.startswith("P008-"):
        hit, = [p for p in controls if p["id"] == "oHIT"]
        require(("forced return" in hit["function"]) == (k == "P008-B"), k + " HIT scope")
    if k.startswith("P009-"):
        bits = [p for p in controls if p["id"].startswith("tBIT")]
        require(len(bits) == 4 and all(p["states"] == ["LO", "HI"] for p in bits), k + " bit order")
    pop = c["population"]
    require(Counter(q["id"] for q in controls) == Counter(
        name for line in pop["lines"] for name in line["controls"]), k + " fitted controls")
    for q in controls:
        ref = q["id"]
        item, = [r for r in FRONTS[k] if r["id"] == ref]
        line, = [r for r in pop["lines"] if ref in r["controls"]]
        require(all(item[key] == val for key, val in q.items()), ref + " interface")
        require(q["instance"] in line["instances"] and line["mpn"] == item["mpn"]
                and line["order_code"] == item["code"], ref + " population")
    for name, prefixes in {"knobs": "kb", "black": "i", "red": "o", "rings": "io",
                           "switchNut": "t", "switchRing": "t", "switchPost": "t"}.items():
        expected = {q["id"] for q in controls if q["id"][0] in prefixes}
        extras = [r for r in pop["extras"] if r["id"] == name]
        require(sum(r["qty"] for r in extras) == len(expected)
                and {id_ for r in extras for id_ in r["controls"]} == expected, k + " " + name)


def inspect(c, hp, points, intent):
    front, _ = adapter.build(c, hp, points, intent)
    refs = {name for path in intent["signal"] for name in path}
    if c["key"] == "P008-A":
        feedback = [path[0] for path in intent["signal"] if path[0].startswith("sV")
                    and path[1:] == ["path", "time", "oLEAP"]]
        require(sorted(feedback) == ["sV1", "sV2", "sV3", "sV4"], "incomplete SELF feedback")
        require(["bBIAS", "sV2"] in intent["pairs"], "missing V2 bias gesture")
    labels = adapter.art.labels(front)
    for q in c["controls"]:
        ref = q["id"]
        legends = [(part.y, y, text) for part, _, y, text, _ in labels if part.ref == ref]
        require(ref in refs and legends[0][2] == q["label"], ref + " signal or legend")
        if q["states"]:
            require([text for _, _, text in legends[1:]] == q["states"]
                    and legends[1][1] < legends[0][0] < legends[2][1], ref + " throws")
    report = adapter.diagnose(c, hp, points, intent)
    require(not report.warnings, str(report.warnings))
    require(not report.failures(), str(report.failures()))


def encode(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def study(c):
    key = c["key"]
    note = NOTES[key]
    join(c)
    data = {field: c[field] for field in ("scope", "version", "key", "family", "hold", "tests")}
    history = dict(trials=[])
    files, layouts, ladders = {}, [], {}
    for name, group, leads in [("Compact", note.compact, note.compact_leads),
                               ("Play", note.play, note.play_leads)]:
        hp, points, intent = panel(key, name == "Play")
        inspect(c, hp, points, intent)
        history[name] = intent
        layout = dict(id=name, hp=hp, width_mm=widths.WIDTHS[hp], height_mm=128.5,
                      width_source=widths.source(hp), parts=points, grouping=group,
                      cable_path=leads, generator_errors=[])
        if name == "Compact":
            layout["cable_path"] += " " + cable_trial(layout)
        elif "forward" not in leads:
            layout["cable_path"] += " Carry upper leads forward of any plugs below."
        layout["cable_path"] += (
            " The overlay skips cable contact with plugs. Test bend radius, strain relief and insertion "
            "access with all leads fitted. Reject a blocked release or a hidden control name.")
        lower, trials = evidence.ladder(c, layout, intent)
        ladders[name] = trials
        history["lower_hp"] = lower
        margins, views = render(c, hp, points, intent)
        for kind in VIEWS:
            layout[kind] = f"{key}/{name}-{kind}.svg"
            files[layout[kind]] = views[kind]
        grip, = [m for m in margins if m["check"] == "reach"]
        labels = {q["id"]: q["label"] for q in c["controls"]}
        first, second = [labels[ref] for ref in grip["pair"].split(" / ")]
        layout["reach"] = (f"Check {first} and {second} together. Their calculated grip gap is "
                           f"{grip['actual_mm']:g} mm against a {grip['required_mm']:g} mm minimum.")
        layout.update({"pass": True, "margins": margins})
        layouts.append(layout)
    small, large = [x["hp"] for x in layouts]
    reason = (f"Compact saves {large-small} HP against Play and {note.earlier-small} HP "
              f"against the earlier {note.earlier} HP sketch. {note.trade}")
    data.update(circuit_sha256=digest(c), gesture=note.gesture, reject_test=note.reject,
                layouts=layouts, selected="Compact", selection_reason=reason,
                rejections=ladders["Compact"], width_history=key+"/study.json", comparison=key+"/README.md")
    check_design(data, c)
    evidence.distinct(c, layouts)
    files[data["width_history"]] = encode(history)
    files[data["comparison"]] = guide(c, data, lower, ladders)
    return data, files


def measure(m):
    return f"{m['pair']} · {m['actual_mm']} / {m['required_mm']}"


def cable_trial(layout):
    sockets = [p for p in layout["parts"] if p["control"][0] in "io"]
    bottom = max(p["y"] for p in sockets)
    row = sorted((p["x"], p["control"][1:]) for p in sockets if p["y"] == bottom)
    if len(row) == len(sockets):
        return "The Compact sockets share a single tier."
    pitch, left, right = min((round(b-a, 3), left, right)
                             for (a, left), (b, right) in zip(row, row[1:]))
    gap = round(pitch-10, 3)
    return (f"Compact’s closest lower plugs are {left} and {right}. At {pitch:g} mm pitch, "
            f"Ø10 mm bodies leave {gap:g} mm in projection. " +
            (f"A Ø4 mm cord would need another {4-gap:g} mm to pass through that gap."
             if gap < 4 else "That spacing alone cannot establish a cable route."))


def fixed_column(c, play):
    """Repeat the one-HP reduction with the incoming stack held at its datum."""
    hp, points, intent = panel(c["key"], True)
    ratio = widths.WIDTHS[hp-1] / widths.WIDTHS[hp]
    trial = [p if p["group"] == "Incoming leads" else dict(p, x=round(p["x"]*ratio, 4))
             for p in points]
    inspect(c, hp-1, trial, intent)
    description = (f"At {hp-1} HP, hold the incoming sockets at x = 5.4 mm. Multiply every other "
                   "Play x by the trial width divided by the Play width and round to four decimal places. ")
    try:
        margins, _ = render(c, hp-1, trial, intent)
    except ValueError as exc:
        if not (c["key"].startswith("P007-") and "iRESET RESET: 0.00 mm to RV_sGAIN1" in str(exc)):
            raise
        return description + "The generator rejects RESET lettering at 0.00 mm from the GAIN1 opening."
    require(c["key"].startswith("P006-"), "revisit the narrower Play fit")
    grip, = [m for m in margins if m["check"] == "reach"]
    retained, = [m for m in play["margins"] if m["check"] == "reach"]
    require(grip["pair"] == retained["pair"], "revisit the Play grip comparison")
    task = "switching banks beside SPAN" if c["key"] == "P006-B" else "crossing adjacent pitches"
    return (description + f"All four views render. The {grip['pair']} grip gap is {grip['actual_mm']} mm. "
            f"Keep the wider Play comparison for {task}. Its extra HP opens that gap to "
            f"{retained['actual_mm']} mm. The narrower arrangement remains viable on screen.")


def guide(c, data, lower, ladders):
    key = c["key"]
    note = NOTES[key]
    lines = [f"# {NAMES[key[:4]]} · {key}", "", "**Physical hold · Hardware tests NOT RUN**",
             "", note.choose, "", "## Try this phrase", "", note.patch, "", note.gesture,
             "", "## Compare fronts", "", data["selection_reason"], "",
             "| Arrangement | Width | Equal scale views |", "| --- | --- | --- |"]
    for side in data["layouts"]:
        links = " · ".join(f"[{title}]({Path(side[kind]).name})" for kind, title in VIEWS.items())
        lines.append(f"| {side['id']} | {side['hp']} HP · {side['width_mm']} mm | {links} |")
    lines += ["", "## What to reach for"]
    for side in data["layouts"]:
        lines += ["", f"**{side['id']}**", "", side["grouping"], "", side["reach"], "", side["cable_path"]]
    lines += ["", "**Proposed rejection test**", "", note.reject, "",
              f"Both arrangements use the same {len(c['controls'])} controls. Read switch positions from top to bottom. "
              "The percentages and voltages in the patch are proposed settings or ideal results.", "",
              "| Group in Compact | Printed control | Function | Group in Play |", "| --- | --- | --- |"]
    groups = [{p["control"]: p["group"] for p in layout["parts"]} for layout in data["layouts"]]
    for q in c["controls"]:
        ref = q["id"]
        mark = " · " + " / ".join(q["states"]) if q["states"] else ""
        function = q["function"]
        lines.append(f"| {groups[0][ref]} | {q['label']}{mark} | {function} | {groups[1][ref]} |")
    lines += ["", f"[Signal diagram and timing](../../C02/{key}.md) · "
              f"[Parts for one instrument](../../C02/{key}-bom.md) · [Individual parts](../../C02/{key}.csv)",
              "", "## Margins in mm", "",
              "Read each pair as actual / required. Span gives the remaining allowance within 105 mm. "
              "The feature row reports the generator threshold. See the [screen assumptions](../README.md#method).",
              "", "| Check | Compact | Play |", "| --- | --- | --- |"]
    a, b = [{m["check"]: m for m in side["margins"]} for side in data["layouts"]]
    for check in sorted(a.keys() | b.keys()):
        lines.append(f"| {check} | {measure(a[check]) if check in a else '—'} | "
                     f"{measure(b[check]) if check in b else '—'} |")
    lines += ["", "## Width trials", "",
              f"The rear rectangles alone first fit by area at {lower} HP. Each trial compresses only horizontal "
              "spacing in the named arrangement. Different groupings can change these results. "
              "The largest deficit in each trial appears below. Find the exact positions and sources in "
              "[the records](../records.json) and [the width table](../../panel-tools/widths.py).",
              "", "| HP | Width in mm | Compact limit in mm | Play limit in mm |", "| --- | --- | --- | --- |"]
    limits = {}
    for name, trials in ladders.items():
        for t in trials:
            m = t["limit"]
            limits[name, t["hp"]] = m["check"]+" · "+measure(m)
    for hp in range(lower, data["layouts"][1]["hp"]):
        lines.append(f"| {hp} | {widths.WIDTHS[hp]} | {limits.get(('Compact',hp), '—')} | {limits['Play',hp]} |")
    if key.startswith(("P006-", "P007-")):
        lines += ["", "**Fixed timing column**", "", fixed_column(c, data["layouts"][1])]
    lines += ["", "[Gesture pairs and track polarity](study.json) · [Comparison ledger](../README.md)"]
    return "\n".join(lines).replace("  \n", "\n\n") + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    records = []

    def save(path, text):
        file = ROOT / path
        if args.check:
            require(file.read_bytes() == text.encode(), f"stale {path}")
        else:
            file.parent.mkdir(exist_ok=True)
            file.write_bytes(text.encode())

    for c in CIRCUITS:
        data, files = study(c)
        records.append(data)
        for path, text in files.items():
            save(path, text)
        note = NOTES[c["key"]]
        require(viewer_notes(ROOT / data["comparison"]) == [note.choose, note.patch, note.gesture],
                c["key"] + " playing guide must contain only recommendation, patch and gesture")
        print(c["key"], len(c["controls"]), "assignments and eight views", flush=True)
    require(len(records) == 15 and {r["key"] for r in records} == set(NOTES), "version coverage")
    save("records.json", encode(records))
    print("15 versions · Physical hold")


if __name__ == "__main__":
    main()
