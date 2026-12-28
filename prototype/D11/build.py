"""Generate only D11 evidence. Run python3 -m prototype.D11.build at the root."""
from pathlib import Path
import json

from prototype.shared.contract import digest
from .fronts import adapter, arrange, ladder, render, widths
from .notes import INSTRUMENTS, NOTES

ROOT = Path(__file__).resolve().parent
VIEWS = {"visual_evidence": "Bare", "cut": "Cut", "plugged": "Patched", "print": "1:1 print"}


def save(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")


def gap(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def alternate(key, points):
    """Try the six sockets again at 7 HP with closer seams and diagonal knobs."""
    if key != "P051-A":
        return []
    trial = []
    for p in points:
        cid = p["control"]
        if cid.startswith("s"):
            q = dict(p, x={"sRISE": 5.8, "sHAND": 17.5, "sTAIL": 29.2}[cid])
        elif cid in ("bDEPTH", "kSHAPE"):
            q = dict(p, x=25.9, y=73) if cid=="bDEPTH" else dict(p, x=9.3, y=64)
        else:
            q = dict(p, x=round(5.1 + (p["x"]-5.3)*(widths.WIDTHS[7]-10.2)/29.7, 3))
        trial.append(q)
    return [dict(hp=7, parts=trial)]


# The standard drape screen checks hands and labels. It cannot certify the
# depth of the cable as it passes a lower plug. Keep these holds in the guide.
CROSSINGS = {
    "P051-Core": ("GATE and MOVE", "HIT, BOW and BOTH", "0.86"),
    "P051-A": ("GATE, TAKE and MOVE", "HIT, BOW and BOTH", "1.06"),
    "P052-A": ("TRIG, SUB and CLEAR", "ENV and LIMIT", "0.86"),
    "P052-B": ("TRIG and CLEAR", "HIGH, ENV and LIMIT", "0.86"),
}


def cable_note(key, mode, leads):
    if mode == "Play":
        return f"Hang {' and '.join(leads[:2])} down the left. Take the foot row straight down."
    if key in CROSSINGS:
        upper, lower, overlap = CROSSINGS[key]
        return (f"Compact cable clearance and insertion remain unverified. In front view the Ø4 mm leads "
                f"from {upper} overlap the Ø10 mm plug outlines at {lower} by {overlap} mm. "
                "Try the lower row first, then bow the upper leads outward from the face, clear of the boots. "
                "Reverse the insertion order and try removing each plug with the others connected. "
                "Reject the arrangement if a lead bears on a boot, hides a name or blocks a grip.")
    return f"Let {' / '.join(leads)} drop between or outside the red nuts. Keep all leads below the dials."


def study(circuit):
    key = circuit["key"]
    model, version = key.split("-")
    title, old, lamps, compact, play, trade = INSTRUMENTS[int(model[1:])]
    prior = old[("Core", "A", "B").index(version)]
    patch, benefit, test, advice, left, right = NOTES[key]
    folder = ROOT/key
    folder.mkdir(exist_ok=True)
    history, layouts = {}, []
    for mode, grouping, location in (("Compact", compact, left), ("Play", play, right)):
        hp, points, intent = arrange(key, mode == "Play")
        history[mode] = intent
        report = adapter.diagnose(circuit, hp, points, intent)
        if report.failures() or report.warnings:
            raise ValueError((key, mode, report.failures(), report.warnings))
        margins, files = render(circuit, hp, points, intent)
        leads = [p["control"][1:] for p in points if p["control"][0] == "i"]
        cable = cable_note(key, mode, leads)
        layout = dict(id=mode, hp=hp, width_mm=widths.WIDTHS[hp], width_source=widths.source(hp),
                      height_mm=128.5, margins=margins, generator_errors=[], parts=points,
                      grouping=grouping+" "+location, reach=location+" "+test, cable_path=cable)
        layout["pass"] = True
        for view, data in files.items():
            path = folder/f"{mode}-{view}.svg"
            path.write_bytes(data.encode("utf-8"))
            layout[view] = path.relative_to(ROOT).as_posix()
        layouts.append(layout)
    history["trials"] = alternate(key, layouts[0]["parts"])
    lower, failures = ladder(circuit, layouts[0], history["Compact"], history["trials"])
    history["lower_hp"] = lower
    save(folder/"study.json", history)
    small, large = (l["hp"] for l in layouts)
    reason = (f"Choose Compact at {small} HP. It saves {large-small} HP against Play "
              f"and {prior-small} HP against the earlier {prior} HP sketch. {trade}")
    record = dict(scope="proposal", version=1, hold=True, tests="NOT RUN", key=key,
                  family=circuit["family"], circuit_sha256=digest(circuit), gesture=patch,
                  reject_test=test, layouts=layouts, selected="Compact", selection_reason=reason,
                  rejections=failures, width_history=f"{key}/study.json", comparison=f"{key}/README.md")
    lines = [f"# {title} · {version}", "**Proposal on physical hold. Hand and hardware tests NOT RUN.**",
             patch, benefit, lamps, "**Curation.** "+advice, "## Compare at equal scale", reason,
             f"**Try both.** {test}", f"[Signal path and {len(circuit['controls'])} controls](../../C11/{key}.md) · "
             f"[Parts](../../C11/{key}-bom.md) · [Scale and inspection](../review.md)"]
    if key in CROSSINGS:
        lines.insert(lines.index("## Compare at equal scale"), layouts[0]["cable_path"])
    for layout in layouts:
        name = layout["id"]
        links = " · ".join(f"[{label}]({Path(layout[k]).name})" for k, label in VIEWS.items())
        lines += [f"### {name} · {layout['hp']} HP", layout["grouping"]+" "+(layout["cable_path"] if key not in CROSSINGS or name=="Play" else "See the cable hold above."),
                  f"{layout['width_mm']} × 128.5 mm · {layout['width_source']}", links,
                  "Calculated limits in mm. Each entry gives the closest witness and actual / required.",
                  "| Screen | Limiting pair · mm |\n| --- | --- |\n"+"\n".join(
                      f"| {m['check']} | {gap(m)} |" for m in layout["margins"])]
    lines += ["## Narrower trials", f"The body area bound starts at {lower} HP. "
              "These are failed groupings, without scaling the hardware. [Coordinates and wiring witnesses](study.json).",
              "| HP | Trial | Actual / required mm |\n| --- | --- | --- |\n"+"\n".join(
                  f"| {f['hp']} | {f['why']} | {gap(f['limit'])} |" for f in failures)]
    (folder/"README.md").write_text("\n\n".join(lines)+"\n", encoding="utf-8")
    print(key, small, large, gap(failures[-1]["limit"]), flush=True)
    return record


def main():
    circuits = json.loads((ROOT.parent/"C11/records.json").read_text())
    rows = [study(c) for c in circuits]
    save(ROOT/"records.json", rows)
    ledger = ["# Two ways to play each contour", "",
              "Choose a guide to hear the proposed difference and inspect both fronts. "
              "All 15 selections are Compact. All proposals remain on physical hold. "
              "[Read the review method and its limits](review.md).", "",
              "The grip columns show minimum calculated gap / required gap in mm. "
              "The last column shows one failing narrower trial. Each guide includes the complete ladder.", "",
              "| Guide | Front parts | Pick HP | Play HP | Compact grip | Play grip | Rejected HP · witness |",
              "| --- | --- | --- | --- | --- | --- | --- |"]
    for row in rows:
        key = row["key"]
        a, b = row["layouts"]
        fail = row["rejections"][-1]
        def grip(lay):
            return gap(next(m for m in lay["margins"] if m["check"]=="reach"))
        name = INSTRUMENTS[int(key[1:4])][0]
        ledger.append(f"| [{key} · {name}]({key}/README.md) | {len(a['parts'])} | {a['hp']} | {b['hp']} | "
                      f"{grip(a)} | {grip(b)} | {fail['hp']} · {gap(fail['limit'])} |")
    (ROOT/"README.md").write_text("\n".join(ledger)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
