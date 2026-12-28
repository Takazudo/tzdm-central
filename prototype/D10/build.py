"""Rebuild the comparison and drawing sets with python3 -m prototype.D10.build."""
import csv
import json
from pathlib import Path

from prototype.shared.contract import digest
from .fronts import adapter, widths, front, ladder, render

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / "C10"
NAMES = ["Strike Position Bar", "Plucked Charge Line", "Sympathetic Bridge", "Bowed Mode", "Overblown Pipe"]
TYPES = {"s": "PTL30-10R0-103B2", "k": "PTV09A-4025F-B104", "b": "PTV09A-4225F-B103",
         "i": "HYCW-PJ301CM-146B", "o": "HYCW-PJ301CM-146B", "t": "2MS1T1B1M2QES-5"}


def save(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")


def check_front(c):
    key = c["key"]
    rows = {x["id"]: x for x in c["controls"]}
    with (SOURCE/f"{key}.csv").open(encoding="utf-8") as f:
        fitted = [x for x in csv.DictReader(f) if x["control"]]
    assert len(fitted) == len(rows) and not c["supplemental"]
    assert {x["control"] for x in fitted} == rows.keys()
    drawn = (SOURCE/f"{key}.md").read_text(encoding="utf-8")
    for item in fitted:
        ref = item["control"]
        x = rows[ref]
        assert x["instance"] == item["instance"] and item["mpn"] == TYPES[ref[0]]
        assert x["label"] == ref[1:] and x["centre_zero"] == ref.startswith("b")
        assert f'| {ref} | {x["label"]} | {x["function"]} |' in drawn
        assert f'|"{x["label"]}"|' in drawn
        assert bool(x["lamp"]) == ref.startswith("s")
        if x["states"]:
            assert " / ".join(x["states"]) in drawn
    for line in c["population"]["lines"]:
        if line["controls"]:
            assert line["qty"] == len(line["controls"]) == len(line["instances"])
            assert {rows[k]["instance"] for k in line["controls"]} == set(line["instances"])


def metric(m):
    return f"{m['actual_mm']:g} / {m['required_mm']:g}"


def draw(c, name, group, reject):
    hp, parts, intent = front(c, name=="Play")
    assert {p["control"] for p in parts} == {k for path in intent["signal"] for k in (path[0],path[-1])}
    report = adapter.diagnose(c, hp, parts, intent)
    if report.warnings:
        raise ValueError(report.warnings)
    margins, images = render(c, hp, parts, intent)
    jacks = [p["control"][1:] for p in parts if p["control"][0] in "io"]
    if name=="Compact":
        cut = (len(jacks)+1)//2
        gap = min(abs(p["x"]-q["x"]) for p in parts for q in parts
                  if p["control"][1:] in jacks[:cut] and q["control"][1:] in jacks[cut:]) - 7
        route = ("Fit the lower row ("+", ".join(jacks[cut:])+") first, then the upper ("+
                 ", ".join(jacks[:cut])+"). Drop the leads below the strokes. "
                 f"A straight Ø4 cord beside the nearest lower Ø10 plug leaves {gap:+.3f} mm in projection. "+
                 ("Bring the cord forward over the boot and check the bend with real leads." if gap < .1
                  else "Check clearance again with angled leads."))
    else:
        cut = sum(p["control"][0]=="i" for p in parts)
        route = ("Read "+", ".join(jacks[:cut])+" down the left. Fan cables outward from the bottom socket up. "
                 "Take "+", ".join(jacks[cut:])+" straight down from the foot, away from the input stack.")
    data = dict(id=name, hp=hp, width_mm=widths.WIDTHS[hp], width_source=widths.source(hp),
                height_mm=128.5, parts=parts, grouping=group, cable_path=route,
                reach=group+" "+reject, margins=margins, generator_errors=[])
    data["pass"] = True
    for view, svg in images.items():
        file = ROOT/c["key"]/f"{name}-{view}.svg"
        file.write_bytes(svg.encode())
        data[view] = file.relative_to(ROOT).as_posix()
    return data, intent


def study(c):
    from .notes import MUSIC
    key = c["key"]
    n, version = key.split("-")
    name = NAMES[int(n[1:])-46]
    sketch = 14 if n=="P046" or key in ("P049-B","P050-B") else 12
    gesture, benefit, reject, advice, compact, play = MUSIC[key]
    folder = ROOT/key
    folder.mkdir(exist_ok=True)
    check_front(c)
    first, small = draw(c, "Compact", compact, reject)
    second, large = draw(c, "Play", play, reject)
    low, failures = ladder(c, first, small)
    # Check the other cable arrangement throughout the same lower range.
    extra = {}
    for trial in failures:
        width = trial["hp"]
        pts = [dict(p, x=round(p["x"]*widths.WIDTHS[width]/second["width_mm"], 4))
               for p in second["parts"]]
        rejected = adapter.diagnose(c, width, pts, large).failures()
        if not rejected:
            raise ValueError(f"{key} investigate narrower Play at {width} HP")
        extra[width] = min(rejected, key=lambda m: m["actual_mm"]-m["required_mm"])
    save(folder/"study.json", dict(Compact=small, Play=large, lower_hp=low, trials=[]))
    hp = first["hp"]
    choice = (f'Choose Compact at {hp} HP. It saves {second["hp"]-hp} HP against Play and '
              f'{sketch-hp} HP against the {sketch} HP sketch. '+compact+" "+play)
    row = dict(key=key, family=c["family"], version=1, scope="proposal", hold=True, tests="NOT RUN",
               gesture=gesture, reject_test=reject, circuit_sha256=digest(c), selection_reason=choice,
               selected="Compact", layouts=[first,second], rejections=failures,
               comparison=f"{key}/README.md", width_history=f"{key}/study.json")
    hot = next(x["result"] for x in c["calculations"] if x["subject"]=="Hot hold margin")
    risk = c["behavior"]["failure"].split(" Disregard")[0]
    controls = c["controls"]
    count = len(controls)
    lamps = ", ".join(x["label"] for x in controls if x["lamp"])
    lines = [f"# {name} · {version}", "", "**Proposal on physical hold.** Hand and bench tests have not run.", "",
             gesture, "", benefit, "", f"Watch {lamps}. Each red lamp follows local travel and goes dark at the bottom. "
             "External modulation can change the sound without changing that light.", "",
             "**Risk to test**", "", risk, "",
             f"Estimated hot margin {hot:+g} mA against the proposed 96 mA screen. "+
             ("This fails the screen." if hot<0 else "Actual hot loads still need qualification.")+
             " Assembly, supply, heat and physical fit remain open.", "",
             f"**Curation**  {advice}", "", "## Which front to try", "", choice, "",
             "**Try with both fronts fully patched**", "", reject, ""]
    for layout in row["layouts"]:
        links = " · ".join(f"[{title}]({Path(layout[v]).name})" for title,v in
                           [("Bare","visual_evidence"),("Cutouts","cut"),("Plugged","plugged"),("1:1 sheet","print")])
        lines.extend([f'### {layout["id"]} · {layout["hp"]} HP', "", layout["cable_path"], "",
                      f'{layout["width_mm"]} × 128.5 mm · {layout["width_source"]}', "", links, ""])
    lines.extend(["## Trace the controls", "",
                  f"Both drawings preserve all {count} roles in the [signal diagram](../../C10/{key}.md). "
                  f"[Parts by instance](../../C10/{key}.csv) · [Paths, track ends and paired reaches](study.json) · "
                  "[Drawing review](../review.md)", "",
                  "| Legend | Role | Front instance | Action or switch up / down |","|---|---|---|---|"])
    for x in controls:
        action = " / ".join(x["states"]) or x["function"]
        lines.append(f'| {x["label"]} | {x["role"]} | {x["instance"]} | {action} |')
    lines += ["","## Limiting measurements", "",
              "Actual / required in mm. Span reports room left within 105 mm. Feature gives the checked threshold. "
              "See [measurement assumptions](../../panel-tools/README.md) and [full margins](../records.json).", "",
              "| Check | Compact | Play |", "|---|---|---|"]
    maps = [{m["check"]:m for m in layout["margins"]} for layout in row["layouts"]]
    for k in sorted(maps[0].keys() | maps[1].keys()):
        cells = [f"{d[k]['pair']} · {metric(d[k])}" if k in d else "—" for d in maps]
        lines.append(f"| {k} | "+" | ".join(cells)+" |")
    lines += ["","## Width search", "",
              f"Rear body area alone needs at least {low} HP on a 109.8 mm support inset 0.1 mm each side. "
              "From there, reduce horizontal centre spacing alone with the same control sizes and vertical positions. "
              "A failure excludes only that trial.", "",
              "| HP | Compact trial | Actual / required mm | Play trial | Actual / required mm |", "|---|---|---|---|---|"]
    for r in failures:
        m = extra[r["hp"]]
        lines.append(f'| {r["hp"]} | {r["why"]} | {metric(r["limit"])} | '
                     f'{m["pair"]} fails {m["check"]}. | {metric(m)} |')
    (folder/"README.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
    limits = [f"{d['reach']['pair']} · {metric(d['reach'])}" for d in maps]
    print(key,hp,second["hp"],flush=True)
    return row, (f'| [{key}]({key}/README.md) | {count} | **{hp}** | {second["hp"]} | {sketch-hp} | '
                 f'{limits[0]} | {limits[1]} | {hot:+g} |')


def build():
    rows, table = zip(*(study(c) for c in json.loads((SOURCE/"records.json").read_text())))
    save(ROOT/"records.json", rows)
    header = ["# Fifteen ways to play the resonators", "",
              "Bold marks the preferred HP. Savings compare with the earlier sketch. Grip and plug limits show actual / "
              "required gap in mm. Each version links both sets of drawings, the controls, narrower trials and circuit. "
              "Negative hot margins fail the provisional 96 mA screen. Physical hold applies throughout.", "",
              "| Version | Front parts | Compact HP | Play HP | Saved HP | Compact limiting pair | Play limiting pair | Hot mA left |",
              "|---|---|---|---|---|---|---|---|"]
    (ROOT/"choices.md").write_text("\n".join(header+list(table))+"\n", encoding="utf-8")


if __name__ == "__main__":
    build()
