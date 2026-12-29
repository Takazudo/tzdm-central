"""Rebuild fitted views first, then the comparison ledger and patch cards."""
import json
from collections import Counter
from pathlib import Path

from prototype.shared.contract import digest
from .fronts import adapter, ladder, panel, render, widths

ROOT = Path(__file__).resolve().parent
CIRCUITS = json.loads((ROOT.parent / 'C21/records.json').read_text())


def save(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + '\n')


def fit(c):
    key = c["key"]
    print(key, flush=True)
    folder = ROOT/key
    folder.mkdir(exist_ok=True)
    history = dict(trials=[])
    layouts = []
    for title in ("Compact", "Play"):
        hp, parts, intent = panel(key, title == "Play")
        history[title] = intent
        report = adapter.diagnose(c, hp, parts, intent)
        if report.warnings:
            raise ValueError((key, title, report.warnings))
        margins, files = render(c, hp, parts, intent)
        layout = dict(id=title, hp=hp, width_mm=widths.WIDTHS[hp], height_mm=128.5,
                      width_source=widths.source(hp), parts=parts, generator_errors=[], margins=margins)
        layout["pass"] = True
        for view, svg in files.items():
            path = folder/f"{title}-{view}.svg"
            path.write_bytes(svg.encode())
            layout[view] = str(path.relative_to(ROOT))
        layouts.append(layout)
    history["lower_hp"], rejections = ladder(c, layouts[0], history["Compact"])
    save(folder/"study.json", history)
    return dict(scope="proposal", version=1, key=key, family=c["family"], circuit_sha256=digest(c),
                selected="Compact", layouts=layouts, rejections=rejections, hold=True, tests="NOT RUN",
                comparison=f"{key}/README.md", width_history=f"{key}/study.json")


def value(m):
    return f"{m['pair']} · {m['actual_mm']:g} / {m['required_mm']:g}"


def publish(rows):
    from .notes import BANK, NOTES
    from .scale import guide
    ledger = ["# Which front fits?", "",
              "Both rows of sockets are in reach on Compact. Play puts common cables on the left. "
              "Click a version for the patch, gesture, matched artwork, exact limits and narrower trials. "
              "The two grip columns give the closest pair and actual / required gap in mm. "
              "All 30 drawings clear the generator and straight cable tests. "
              "See [review](review.md) for the provisional LIMIT scale and physical holds.", "",
              "| Version | Controls | Preferred Compact HP | Play HP | Earlier HP | Compact grip | Play grip |",
              "| --- | --- | --- | --- | --- | --- | --- |"]
    for row, c in zip(rows, CIRCUITS, strict=True):
        key = row["key"]
        assert key == c["key"] and row["circuit_sha256"] == digest(c)
        model, variant = key.split("-")
        name, prior, lamp, hands = BANK[model]
        old = prior[("Core", "A", "B").index(variant)]
        gesture, benefit, test, low, side = NOTES[key]
        # Relay Core needs two independent setups because NEXT ends the hold.
        reject = test if key == "P101-Core" else f"{hands} {test}"
        compact, play = row["layouts"]
        hp = compact["hp"]
        diff = f"saves {old-hp} HP against the earlier {old} HP sketch" if hp < old else "keeps the earlier width"
        choice = (f"Compact at {hp} HP {diff} and saves {play['hp']-hp} HP against Play. "
                  + { "P101": "It keeps the advance cable below the playing hand. Choose Play for repeated cue swaps.",
                      "P102": "The straight line makes it easy to sweep back to dry. Play singles out five for changes by touch.",
                      "P103": "The first two weights stay within one short reach. Play gives a lower target for frequent substitutions.",
                      "P104": "One downward move reaches permission before the request jack. Play clears a path from above for rapid voting.",
                      "P105": "The six depths share one baseline with IN outside the key row. Play puts the audio even farther from the third pull."
                    }[model])
        row.update(gesture=gesture, reject_test=reject, selection_reason=choice)
        tally = Counter(x["role"] for x in c["controls"])
        names = ", ".join(f"{v} × {k}" for k, v in tally.items())
        history = json.loads((ROOT/row["width_history"]).read_text())
        lines = [f"# {name} · {variant}", "", "**Physical hold. All playing and bench checks are proposals.**",
                 "", gesture, "", lamp, "", "**Curation.** " + benefit, "", "## Compare the reach", "", choice, "", reject, ""]
        if key == "P101-B":
            for front in ("Compact", "Play"):
                (ROOT/key/f"{front}-limit.svg").write_text(guide(c, front == "Play"))
            lines += ["[Eight-sector LIMIT guide](../limit.md) · The bare, plugged and print views show provisional numbers on both fronts. Pointer alignment and electrical travel remain unverified.", ""]
        screens = []
        for layout, route in zip(row["layouts"], (low, side)):
            title = layout["id"]
            group = ("Two rows below the bank. " if title == "Compact" else "Timing above shared signals at left. ") + route
            targets = " · ".join(f"{a[1:]} with {b[1:]}" for a,b in history[title]["pairs"])
            layout.update(grouping=group, cable_path=route, reach=targets+". "+reject)
            views = " · ".join(f"[{label}]({Path(layout[field]).name})" for label,field in
                               (("Bare","visual_evidence"), ("Cut","cut"), ("Plugged","plugged"), ("1:1 sheet","print")))
            lines += [f"### {title} · {layout['hp']} HP", "", group, "", f"Paired reach · {targets}", "",
                      f"{layout['width_mm']} × 128.5 mm · {layout['width_source']}", "", views, ""]
            screens.append({m["check"]: m for m in layout["margins"]})
        lines += ["## Check the interface", "", names+". Both arrangements keep the same control IDs and legends.", "",
                  f"[Signal diagram](../../C21/{key}.md) · [Instance list](../../C21/{key}.csv) · "
                  "[Paths and track directions](study.json) · [Visual review](../review.md) · [All versions](../choices.md)",
                  "", "## Limiting pairs", "",
                  "Actual / required in mm using the [panel screens](../../panel-tools/README.md). "
                  "Span gives room left in a 105 mm reach. Feature gives the tested threshold.",
                  "", "| Screen | Compact | Play |", "| --- | --- | --- |"]
        for metric in sorted(set().union(*screens)):
            lines.append(f"| {metric} | "+" | ".join(value(s[metric]) if metric in s else "—" for s in screens)+" |")
        lines += ["", "## Width search", "",
                  f"Rear body area alone needs at least {history['lower_hp']} HP. "
                  "Below the choice, compress x positions only, retaining full size parts and grips. "
                  "Each failure applies to this arrangement only.", ""]
        for r in row["rejections"]:
            lines.append(f"- {r['hp']} HP · {r['why']} {value(r['limit'])} mm.")
        # Preserve the outside lanes relative to the service stack and right edge.
        sliders = [p for p in play["parts"] if p["control"].startswith("s")]
        target = 16 if model == "P104" else 14
        lines += ["", "### Play spacing", "",
                  "Keep the left lane at 23 mm and the last nominal lane 8 mm from the right edge. "
                  "The extra split in Keyholes shifts its right trio another 1.8 mm to the right. "
                  "For this wider gesture allow 3 mm between 11 mm grips, or 5 mm on Guest List "
                  "to distinguish four lever targets by touch. These are proposed comfort goals.", "",
                  f"Axis pitch test · {sliders[0]['control']} / {sliders[1]['control']} · target {target} mm.", ""]
        for trial in range(hp, play["hp"]+1):
            pitch = (widths.WIDTHS[trial]-31)/(len(sliders)-1)
            assert (pitch >= target) == (trial == play["hp"])
            lines.append(f"- {trial} HP · {pitch:.3f} mm · " + ("meets target" if pitch >= target else "too close"))
        (ROOT/row["comparison"]).write_text("\n".join(lines)+"\n")
        ledger.append(f"| [{key}]({key}/README.md) | {len(c['controls'])} | **{hp}** | {play['hp']} | {old} | "
                      + " | ".join(value(s["reach"]) for s in screens)+" |")
    (ROOT/"choices.md").write_text("\n".join(ledger)+"\n")
    save(ROOT/"records.json", rows)


if __name__ == "__main__":
    publish([fit(c) for c in CIRCUITS])
