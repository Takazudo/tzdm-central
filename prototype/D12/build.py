"""Regenerate the independent study records, drawings and playing guides."""
import json
from pathlib import Path
from prototype.shared.contract import digest
from .fronts import adapter, ladder, panel, render, widths
from .playing import PLAY

ROOT = Path(__file__).resolve().parent
CIRCUITS = ROOT.parent / "C12" / "records.json"
VIEWS = {"visual_evidence": "Bare", "cut": "Cut", "plugged": "Plugged", "print": "Scale sheet"}

# Name, previous widths, Compact role, Play role, recommendation boundary.
BANKS = {
    "P056": ("Rotating Ellipse", (10, 10, 10),
             "Find the two aligned radii to the right of the slightly raised RATE. ROUND and LEAN sit below the bank.",
             "RATE drops by 20 mm relative to the radii. Find LEAN below HEIGHT and step down left to ROUND.",
             "Use the short reach across the radii for flattening. Play gives the speed hand a separate starting height."),
    "P057": ("Spring Return", (12, 14, 16),
             "KICK starts the row. RATE and DAMP sit together. Leave DRAG at the left and feel for FORCE on the right.",
             "KICK sits high on the left of the tracks. DAMP ends the right pair above the low FORCE dial. DRAG is higher and further left.",
             "The lower FORCE click stays above the leads. Play separates it further from DRAG for a broad grip."),
    "P058": ("Crest Relay", (12, 12, 12),
             "Match the first two stops as a pair. OVER starts higher on the right above ROUND.",
             "Find the rate pair at the top. OVER starts 26 mm lower at the outer right, across from ROUND.",
             "The step distinguishes the overlap within one short sweep. Prefer Play when the third track still reads as speed."),
    "P059": ("Landing Vibrato", (16, 18, 18),
             "The high FAST and SLOW pair leads into a lower timing bank. SKEW sits under the speeds and DEPTH under timing.",
             "The speed pair sits a full 24 mm above the timing pair. Reach down from the first pair to SKEW and from WAIT to DEPTH.",
             "The step keeps both pairs in one field of view. Play gives the delay hand a deeper starting position."),
    "P060": ("Reversible Contour", (10, 10, 10),
             "Set SPEED first and shape the KNEE and PEAK pair. Below them BRAKE and DRIVE share a baseline, with the click on the right.",
             "Set BRAKE above SPEED. DRIVE moves to the top over the contour pair, accessible without passing the sockets.",
             "The low DRIVE is close to MOVE for setting cancellation. Play keeps the whole signed sweep above the shape settings."),
}
DETAIL = {
    "P056-A": ("REV ends the upper row.", "REV follows SYNC above X."),
    "P056-B": ("DIAG follows X and Y on the lower row.", "DIAG finishes the output column."),
    "P057-A": ("BRAKE sits on the input row beyond PUSH.", "BRAKE separates PUSH from POS."),
    "P057-B": ("WALL follows DAMP above the HIT end of the outputs.", "WALL joins KICK as a separate upper pair. HIT is last on the left."),
    "P058-A": ("LEAD sits left of ROUND above RESET.", "LEAD is tucked under RATEA with ROUND lower and to its right."),
    "P058-B": ("OPPOSE is third along the upper row.", "OPPOSE is the last black socket above A."),
    "P059-A": ("TAIL rises again at the right above the OFF switch.", "TAIL stands high above OFF, outside the lower timing pair."),
    "P059-B": ("WAIT, RATE and SPAN form the lower trio.", "Read RATE and SPAN together to the right of WAIT on the lower line."),
    "P060-A": ("BACK sits in a dip between the main grips.", "BACK sits high at the far right above PEAK."),
    "P060-B": ("TURN sits lower between the two grips.", "TURN continues the top row beyond DRIVE."),
}


def save(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")


def measure(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def study(c):
    key = c["key"]
    model, version = key.split("-")
    name, prior, compact, play, advice = BANKS[model]
    earlier = prior[("Core", "A", "B").index(version)]
    patch, difference, test, curate = PLAY[key]
    directory = ROOT / key
    directory.mkdir(exist_ok=True)
    history, layouts = {"trials": []}, []
    matrix = {}
    for i, title in enumerate(("Compact", "Play")):
        hp, parts, intent = panel(key, bool(i))
        history[title] = intent
        report = adapter.diagnose(c, hp, parts, intent)
        if report.warnings:
            raise ValueError((key, title, report.warnings))
        margins, files = render(c, hp, parts, intent)
        matrix[title] = {m["check"]: m for m in margins}
        group = ((compact, play)[i]+" "+DETAIL.get(key, ("", ""))[i]).strip()
        ports = [" → ".join(p["control"][1:] for p in parts if p["control"].startswith(prefix))
                 for prefix in "io"]
        route = (f"Patch down the left edge, inputs {ports[0]}, then outputs {ports[1]}. Dress the bundle left and down before reaching right."
                 if i else f"Read each row left to right. Inputs {ports[0]} sit above outputs {ports[1]}. Fit the outputs first. Drop the upper leads through the gaps beside the lower names to keep the sweep clear.")
        layout = dict(id=title, hp=hp, width_mm=widths.WIDTHS[hp], width_source=widths.source(hp),
                      height_mm=128.5, parts=parts, grouping=group, margins=margins,
                      cable_path=route, generator_errors=[])
        tasks = ", ".join(" + ".join(cid[1:] for cid in pair) for pair in intent["pairs"])
        layout["reach"] = f"Pair {tasks}. {group} {test}"
        layout["pass"] = True
        for kind, svg in files.items():
            path = directory / f"{title}-{kind}.svg"
            path.write_bytes(svg.encode())
            layout[kind] = path.relative_to(ROOT).as_posix()
        layouts.append(layout)

    history["lower_hp"], rejects = ladder(c, layouts[0], history["Compact"])
    save(directory/"study.json", history)
    small, large = (l["hp"] for l in layouts)
    delta = (f"saves {earlier-small} HP over the earlier {earlier} HP sketch" if earlier > small else
             "retains the earlier width to separate the returning shoulder from the two live grips")
    choice = f"Compact at {small} HP saves {large-small} HP against Play and {delta}. {advice}"
    row = dict(key=key, version=1, family=c["family"], scope="proposal", tests="NOT RUN",
               hold=True, circuit_sha256=digest(c), gesture=patch, reject_test=test,
               selection_reason=choice, selected="Compact", layouts=layouts, rejections=rejects,
               comparison=f"{key}/README.md", width_history=f"{key}/study.json")
    lamps = ", ".join(p["control"][1:] for p in layouts[0]["parts"] if p["control"].startswith("s"))
    lines = [f"# {name} · {version}", "", "**Proposal on physical hold. Hand and hardware tests NOT RUN.**",
             "", patch, "", difference, "",
             f"Glance at {lamps}. Each red lever lamp brightens with its own setting from dark toward 2.3 mA. Read the electrical result at the outputs.",
             "", "**Curation.** "+curate, "", "## Compare at equal height", "", choice, "",
             f"**Hand trial on both fronts.** Pair {tasks}. {test}", ""]
    for layout in layouts:
        lines += [f"### {layout['id']} · {layout['hp']} HP", "", layout["grouping"], "", layout["cable_path"],
                  "", f"{layout['width_mm']} × 128.5 mm · {layout['width_source']}", "",
                  " · ".join(f"[{title}]({Path(layout[k]).name})" for k, title in VIEWS.items()), ""]
    lines += [f"[Signal diagram](../../C12/{key}.md) · [Parts](../../C12/{key}.csv) · [Paths and track ends](study.json) · [Drawing review](../review.md)", "",
              f"Both arrangements carry all {len(c['controls'])} functions under the same legends. No name intersects a vertical 4 mm lead in the model. Check angled plugs and sideways strain separately.",
              "", "| Front role | Legend and states | Instance | Order code |", "| --- | --- | --- | --- |"]
    part = {cid: line for line in c["population"]["lines"] for cid in line["controls"]}
    for ctl in c["controls"]:
        name = " · ".join([ctl["label"]]+ctl["states"])
        lines.append(f"| {ctl['role']} | {name} | {ctl['instance']} | {part[ctl['id']]['order_code']} |")
    lines += ["", "## Limiting dimensions", "", "Actual / required in mm. Span is room left within 105 mm. Feature is the generator threshold. See the [model and assumptions](../README.md).",
              "", "| Check | Compact | Play |", "| --- | --- | --- |"]
    for check in sorted(set(matrix["Compact"]) | set(matrix["Play"])):
        cells = [measure(m[check]) if check in m else "—" for m in matrix.values()]
        lines.append(f"| {check} | "+" | ".join(cells)+" |")
    lines += ["", "## Width history", "",
              f"The body area alone needs at least {history['lower_hp']} HP. Below, only x positions contract. See the [width method](../README.md).",
              "", "| HP | Limiting test | Actual / required (mm) |", "| --- | --- | --- |"]
    lines += [f"| {r['hp']} | {r['why']} | {measure(r['limit'])} |" for r in rejects]
    (directory/"README.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
    return row


def main():
    save(ROOT/"records.json", [study(c) for c in json.loads(CIRCUITS.read_text())])


if __name__ == "__main__":
    main()
