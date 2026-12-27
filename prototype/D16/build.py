"""Regenerate only these proposals, or check their notes against verified drawings."""
import json
from collections import Counter
from importlib import import_module
from pathlib import Path
from sys import argv

from prototype.shared.contract import digest, require
from prototype.shared.designs import check_design
from .fronts import adapter, arrange, widths
from .playing import TRIALS

ROOT = Path(__file__).resolve().parent
render = import_module("prototype.panel-tools.render").render
ladder = import_module("prototype.panel-tools.evidence").ladder
KINDS = ("visual_evidence", "cut", "plugged", "print")
OLD = [12,14,16, 10,10,14, 10,10,10, 12,12,12, 12,12,14]
MPN = dict(s="PTL30-10R0-103B2", k="PTV09A-4025F-B104", t="2MS1T1B1M2QES-5",
           i="HYCW-PJ301CM-146B", o="HYCW-PJ301CM-146B")
FINISH = dict(knobs="k", black="i", red="o", rings="io", switchNut="t", switchRing="t", switchPost="t")


def reconcile(c):
    pop = c["population"]
    controls = {x["id"]: x for x in c["controls"]}
    fitted = Counter()
    for row in pop["lines"]:
        if not row["controls"]:
            continue
        require(len(row["controls"]) == row["qty"] == len(row["instances"]), row["id"])
        for key in row["controls"]:
            x = controls[key]
            require(row["mpn"] == MPN[key[0]] and x["instance"] in row["instances"], key)
            require(x["label"] == key[1:] and not x["centre_zero"], key)
            fitted[key] += 1
    require(fitted == Counter(controls.keys()) and not c["supplemental"], c["key"])
    finish = {a["id"]: a for a in pop["extras"]}
    for item, roles in FINISH.items():
        needed = sorted(key for key in controls if key[0] in roles)
        row = finish.get(item, dict(controls=[], qty=0))
        require(sorted(row["controls"]) == needed and row["qty"] == len(needed), item)
    require(finish["panel"]["qty"] == 1 and finish["rackScrews"]["qty"] == 2, c["key"])


def measurement(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def guide(c, design, history, old):
    key = c["key"]
    trial = TRIALS[key]
    out = [f"# {key} · {c['name']}",
           "**Proposed 3U front · Physical hold · Hardware and hand tests NOT RUN**",
           trial.patch, trial.gesture, "**Curation.** " + trial.recommendation,
           "Red light follows each manual fader setting from dark to a proposed 2.3 mA. "
           "Read the cap position for the setting and the outputs for events and external offsets.",
           "Reject trial. " + trial.reject,
           "## Compare at equal height", design["selection_reason"],
           f"[Circuit and behavior](../../C16/{key}.md) · [Parts](../../C16/{key}.csv) · "
           "[Control paths and track direction](study.json) · [Review conditions](../README.md)",
           "Use a 100% print and check the 50 mm line before trying the reach. "
           "The following distances are calculated actual / required in mm. Negative gaps mean overlap."]
    for layout in design["layouts"]:
        label = layout["id"]
        out += [f"### {label} · {layout['hp']} HP · {layout['width_mm']} mm",
                layout["grouping"] + " " + layout["cable_path"],
                " · ".join(f"[{title}]({label}-{kind}.svg)" for title, kind in
                           zip(["Bare", "Cut", "Plugged", "Scale print"], KINDS)),
                "| Check | Limiting pair · mm / minimum |\n| --- | --- |\n" +
                "\n".join(f"| {m['check']} | {measurement(m)} |" for m in layout["margins"])]
    out += ["## Controls and rear hardware", "Each line maps to one proposed instance in either arrangement.",
            "| ID | Legend | Direction or upper / lower state | Part instance | Compact group | Play group |\n"
            "| --- | --- | --- | --- | --- | --- |"]
    groups = [{p["control"]: p["group"] for p in layout["parts"]} for layout in design["layouts"]]
    for x in c["controls"]:
        ident = x["id"]
        sense = " / ".join(x["states"]) or x["role"]
        out[-1] += f"\n| {ident} | {x['label']} | {sense} | {x['instance']} | {groups[0][ident]} | {groups[1][ident]} |"
    out += ["## Narrowing the bank",
            f"The earlier sketch allowed {old} HP. The rear body area alone rules out widths below "
            f"{history['lower_hp']} HP. Each trial below retains full-size hardware.",
            "| HP | Trial | Limit · mm / minimum |\n| --- | --- | --- |\n" +
            "\n".join(f"| {r['hp']} | {r['why']} | {measurement(r['limit'])} |" for r in design["rejections"])]
    return "\n\n".join(out)+"\n"


def build(check=False):
    def emit(path, value):
        data = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2)+"\n"
        path = ROOT / path
        if check:
            require(path.read_bytes() == data.encode(), f"stale {path.name}")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data.encode())

    cs = json.loads((ROOT.parent/"C16/records.json").read_text())
    require([c["key"] for c in cs] == list(TRIALS), "review order and set")
    designs = []
    for c, old in zip(cs, OLD, strict=True):
        key = c["key"]
        trial = TRIALS[key]
        reconcile(c)
        layouts, history = [], dict(trials=[])
        for name in ("Compact", "Play"):
            play = name == "Play"
            hp, points, study = arrange(key, play)
            history[name] = study
            report = adapter.diagnose(c, hp, points, study)
            require(not report.warnings, f"{key} {report.warnings}")
            margins, files = render(c, hp, points, study)
            links = {kind:f"{key}/{name}-{kind}.svg" for kind in KINDS}
            for kind in KINDS:
                emit(links[kind], files[kind])
            ports = [p["control"][1:] for p in points if p["control"][0] in "io"]
            path = ("Plug from the top down on the left and dress leads down the edge. " if play else
                    "Exit below the strokes to keep hanging leads out of the bank. Plug the low row first. ")
            layout = dict(id=name, hp=hp, width_mm=widths.WIDTHS[hp], height_mm=128.5,
                          width_source=widths.source(hp), grouping=trial.play if play else trial.compact,
                          cable_path=path+"Trace "+" → ".join(ports)+".",
                          reach=trial.gesture+" "+trial.reject, generator_errors=[], margins=margins,
                          parts=points, **links)
            layout["pass"] = True
            layouts.append(layout)
        lower, refused = ladder(c, layouts[0], history["Compact"])
        history["lower_hp"] = lower
        a, b = layouts
        reason = (f"Keep Compact at {a['hp']} HP. It saves {old-a['hp']} HP over the sketch and "
                  f"{b['hp']-a['hp']} HP over Play. {trial.compact} "
                  f"At {a['hp']-1} HP the {refused[-1]['limit']['check']} check fails "
                  f"({measurement(refused[-1]['limit'])} mm actual / required).")
        d = dict(key=key, version=1, scope="proposal", family=c["family"], hold=True, tests="NOT RUN",
                 circuit_sha256=digest(c), gesture=trial.gesture, reject_test=trial.reject,
                 layouts=layouts, selected="Compact", selection_reason=reason, rejections=refused,
                 width_history=f"{key}/study.json", comparison=f"{key}/README.md")
        check_design(d,c)
        emit(d["width_history"], history)
        emit(d["comparison"], guide(dict(c,name=NAMES[key[:4]]), d, history, old))
        designs.append(d)
        print(key, a["hp"], b["hp"], "HP", flush=True)
    emit("records.json", designs)


NAMES = dict(P076="Heel & Toe", P077="Wire Drag", P078="Grain Spill", P079="Rim Distance", P080="Clap Room")
if __name__ == "__main__":
    require(argv[1:] in ([], ["--check"]), "use --check or no arguments")
    build("--check" in argv)
