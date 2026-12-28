"""Check the proposed populations and regenerate the two playable fronts per option."""
from collections import Counter
from importlib import import_module
import json
from pathlib import Path
import sys

from prototype.shared.contract import digest, require
from prototype.shared.designs import check_design
from .fronts import adapter, arrange, widths
from .playing import NOTES

ROOT = Path(__file__).resolve().parent
CIRCUITS = ROOT.parent / "C17"
evidence = import_module("prototype.panel-tools.evidence")
VIEWS = ("visual_evidence", "cut", "plugged", "print")
TITLES = ("Common Ground", "Hinge Stereo", "Parallel Returns", "Turntable Field", "Queue Mixer")
SKETCH = ((12,12,12), (10,14,18), (14,14,18), (10,12,12), (12,14,14))
FRONT = {
    "s": ("PTL30-10R0-103B2","C17590043"),
    "k": ("PTV09A-4025F-B104","C5830005"),
    "b": ("PTV09A-4225F-B103","C5440403"),
    "i": ("HYCW-PJ301CM-146B","C56407603"),
    "o": ("HYCW-PJ301CM-146B","C56407603"),
    "t": ("2MS1T1B1M2QES-5","C908280"),
}
LIMITS = (
    "Set levels first. All three subtraction paths use one reference amount. AVG precedes that amount. Leave 40 ms for contact changes and keep each difference within ±9 V.",
    "Limit L, R and any SIDEIN to ±2 V peak including DC and transients. Attenuate ±5 V upstream to 0.4 or less. Start TRIM at or below 55% electrical travel. Keep WIDTH within 0–5 V. Positive CV narrows both bands. SIDE stays live through MONO, which defeats LEAN as well as spread.",
    "SEND drives both loops. ALEV and BLEV set send levels. FXA and FXB bring the signed returns back at SUM alongside DRY. On INVA and INVB, NOR keeps the return polarity and INV reverses it. Allow 80 ms per throw. The upper legend assumes throw 3 open, the lower throw 1 grounded. Confirm both contact assignments and lever direction on a sample.",
    "CURVE lengthens the glide. Wait a second at each endpoint. Both banks invert the audio. The orbit clamps at each end and needs another ramp for another turn.",
    "Use 0/5 V requests at least 2 ms long. HOLD extends requests. FADE has two speeds with hysteresis near noon, fast below and slow above. BED raises the losers. Full BED can mask a change in winner. Hotter enclosures remain on hold.",
)


def inputs():
    circuits = json.loads((CIRCUITS/"records.json").read_text())
    manifest = json.loads((CIRCUITS/"interfaces.json").read_text())
    require([c["key"] for c in circuits] == list(NOTES), "version order")
    for c in circuits:
        key, pop = c["key"], c["population"]
        expected = {}
        for control in c["controls"]:
            ident = control["id"]
            mpn, code = FRONT[ident[0]]
            require(control["label"] == ident[1:] and control["centre_zero"] == ident.startswith("b"), ident)
            require(bool(control["lamp"]) == ident.startswith("s"), ident)
            if ident in ("tINVA", "tINVB"):
                require(control["states"] == ["NOR", "INV"], f"{key} {ident} polarity order")
            expected[ident] = dict(control, mpn=mpn, code=code)
        require(not c["supplemental"] and list(expected.values()) == manifest[key], key)
        found = Counter()
        for line in pop["lines"]:
            if not line["controls"]:
                continue
            require(len(line["controls"]) == line["qty"] == len(line["instances"]), line["id"])
            for ident in line["controls"]:
                require(expected[ident]["instance"] in line["instances"], ident)
                require((line["mpn"],line["order_code"]) == FRONT[ident[0]], ident)
                found[ident] += 1
        require(found == Counter(expected.keys()), key)
        extras = {r["id"]:r for r in pop["extras"]}
        for item, kinds in dict(knobs="bk", black="i", red="o", rings="io", switchNut="t",
                                switchPost="t", switchRing="t").items():
            ids = sorted(i for i in expected if i[0] in kinds)
            row = extras.get(item, dict(controls=[], qty=0))
            require(sorted(row["controls"]) == ids and row["qty"] == len(ids), item)
        require(extras["panel"]["qty"] == 1 and extras["rackScrews"]["qty"] == 2, key)
    return circuits


def measure(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def guide(c, d, history, number, sketch):
    key = c["key"]
    note = NOTES[key]
    lines = [f"# {key} · {TITLES[number]}", "**Proposed front · Physical hold · Hardware and hand tests NOT RUN**",
             note.listen, note.gesture, LIMITS[number],
             "The red lamps follow manual travel only, up to a proposed 2.31 mA. Read the fader position independently of the sound.",
             "**Curation.** " + note.choice, "Try to disprove it. " + note.reject,
             "## Compare at equal scale", d["selection_reason"],
             f"[Circuit and signal flow](../../C17/{key}.md) · [Population](../../C17/{key}.csv) · "
             "[Paths and track directions](study.json) · [Review method](../README.md)",
             "Use both print sheets at 100%. Check each 50 mm reference before touching the mock-up. "
             "Values below are calculated actual / required in mm. Negative values indicate overlap."]
    for layout in d["layouts"]:
        lines += [f"### {layout['id']} · {layout['hp']} HP · {layout['width_mm']} mm",
                  layout["width_source"], layout["grouping"], layout["cable_path"], layout["reach"],
                  " · ".join(f"[{label}]({Path(layout[k]).name})" for k,label in
                             zip(VIEWS, ("Bare", "Cut", "Plugged", "Print"))),
                  "| Check | Limiting pair and mm | Basis |\n| --- | --- | --- |\n" +
                  "\n".join(f"| {m['check']} | {measure(m)} | {m['basis']} |" for m in layout["margins"])]
    lines += ["## Front audit",
              f"{len(c['controls'])} mapped controls among {c['population']['fitted']} proposed fitted items in either layout. "
              "Switch states read up / down. Each identifier retains its literal legend after the initial kind letter.",
              "| ID | Action | State or role | Instance | Compact group | Play group |\n| --- | --- | --- | --- | --- | --- |"]
    groups = [{p["control"]:p["group"] for p in l["parts"]} for l in d["layouts"]]
    for x in c["controls"]:
        i = x["id"]
        lines[-1] += f"\n| {i} | {x['function']} | {' / '.join(x['states']) or x['role']} | {x['instance']} | {groups[0][i]} | {groups[1][i]} |"
    lines += ["## Narrower trials",
              f"The starting sketch was {sketch} HP. Even gapless body rectangles require at least {history['lower_hp']} HP. "
              "These trials reduce horizontal pitch while preserving body dimensions, strokes, type and grip sizes.",
              "| HP | Trial | Limiting pair and mm |\n| --- | --- | --- |\n"+
              "\n".join(f"| {r['hp']} | {r['why']} | {measure(r['limit'])} |" for r in d["rejections"])]
    return "\n\n".join(lines)+"\n"


def build_one(c, emit):
    key = c["key"]
    number = int(key[1:4])-81
    sketch = SKETCH[number][("Core","A","B").index(key[5:])]
    note = NOTES[key]
    layouts = []
    history = dict(trials=[])
    for name in ("Compact","Play"):
        play = name == "Play"
        hp, parts, study = arrange(key, play)
        history[name] = study
        require({p["control"] for p in parts} <= {k for path in study["signal"] for k in path}, key)
        report = adapter.diagnose(c, hp, parts, study)
        require(not report.warnings, f"{key} {name} {report.warnings}")
        margins, files = evidence.render(c, hp, parts, study)
        links = {k:f"{key}/{name}-{k}.svg" for k in VIEWS}
        for k in VIEWS:
            emit(links[k], files[k])
        ports = [p["control"][1:] for p in sorted(parts, key=lambda p:(-p["y"],p["x"])) if p["control"][0] in "io"]
        path = ("Dress the patch down the left, keeping the stroke side free. " if play else
                "Drop the leads below the bank to keep the fader paths clear. ")
        if play and number == 3:
            path = "Run source cables down the left and drop corner leads below the map. "
        pairs = " · ".join(" + ".join(i[1:] for i in pair) for pair in study["pairs"])
        layout = dict(id=name, hp=hp, width_mm=widths.WIDTHS[hp], height_mm=128.5,
                      width_source=widths.source(hp), grouping=note.play if play else note.compact,
                      cable_path=path+"Fit the lowest sockets first. Follow "+" → ".join(ports)+".",
                      reach="Try these pairs through both stops. "+pairs+". "+note.reject,
                      parts=parts, margins=margins, generator_errors=[], **links)
        layout["pass"] = True
        layouts.append(layout)
    evidence.distinct(c, layouts)
    compact, play = layouts
    lower, failed = evidence.ladder(c, compact, history["Compact"])
    history["lower_hp"] = lower
    limit = failed[-1]["limit"]
    hp = compact["hp"]
    reason = (f"Prefer Compact at {hp} HP. It saves {sketch-hp} HP against the first sketch and "
              f"{play['hp']-hp} HP against Play. {note.compact} {note.play} "
              f"The {hp-1} HP trial fails {limit['check']} ({measure(limit)} mm actual / required).")
    d = dict(key=key, version=1, scope="proposal", family=c["family"], hold=True, tests="NOT RUN",
             circuit_sha256=digest(c), gesture=note.gesture, reject_test=note.reject,
             layouts=layouts, selected="Compact", selection_reason=reason, rejections=failed,
             width_history=f"{key}/study.json", comparison=f"{key}/README.md")
    check_design(d,c)
    emit(d["width_history"], history)
    emit(d["comparison"], guide(c,d,history,number,sketch))
    return d


def build(check):
    def emit(relative, value):
        path = ROOT / relative
        data = (value if isinstance(value,str) else json.dumps(value,ensure_ascii=False,indent=2)+"\n").encode()
        if check:
            require(path.read_bytes() == data, relative)
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data)

    rows = []
    for c in inputs():
        rows.append(build_one(c,emit))
        print(c["key"], flush=True)
    emit("records.json",rows)


if __name__ == "__main__":
    require(sys.argv[1:] in ([],["--check"]), "use --check or no arguments")
    build("--check" in sys.argv)
