"""Write offline comparison sheets to a fresh private directory outside Git."""
import argparse
import base64
import json
from html import escape
from pathlib import Path
from xml.etree import ElementTree as ET

from check import ROOT, collect, owned, require

REFERENCES = ("mix4", "sel-v", "ar", "vcf", "sh")

STYLE = """<meta charset="utf-8"><meta name="viewport" content="width=device-width">
<style>
:root{color-scheme:light dark;font:16px/1.45 system-ui}
body{margin:1rem auto;padding:0 1rem;max-width:86rem}
a{color:LinkText} nav{display:flex;gap:1rem;flex-wrap:wrap}
section{border-top:1px solid;padding-block:1rem}
.rail{overflow:auto;display:flex;gap:16px;padding-bottom:1rem}
figure{margin:0;flex:none}img{display:block;height:385.5px;width:auto}
figcaption{font-weight:bold;font-size:0.9rem}p{max-width:80ch;overflow-wrap:anywhere}
.notes{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,24rem),1fr));gap:1em}
@media print{nav{display:none}section{break-before:page}.rail{overflow:visible}img{height:128.5mm}
@page{size:A3 landscape;margin:10mm}}
</style>"""


def figure(path, caption):
    data = path.read_bytes()
    svg = ET.fromstring(data)
    require(svg.get("height") == "128.5mm", path.name)
    payload = base64.b64encode(data).decode()
    warning = svg.find(".//*[@id='cable-warning']")
    note = warning.text if warning is not None else ""
    return (f'<figure><figcaption>{escape(caption)}</figcaption>'
            f'<img alt="{escape(caption)}" src="data:image/svg+xml;base64,{payload}"></figure>', note or "")


def para(title, value):
    return f"<p><strong>{escape(title)}</strong> {escape(value)}</p>"


def version(row, c, d):
    key = row["key"]
    folder = ROOT / ("D%02d" % ((int(key[1:4]) - 1) // 5 + 1))
    pops = c["population"]
    controls = c["controls"]
    intent = []
    for role in ("live", "glance", "setup", "secondary", "patch"):
        labels = [x["label"] for x in controls if x["priority"] == role]
        if labels:
            intent.append(role + " — " + ", ".join(labels))
    change = " · ".join(sign + x for kind, sign in (("add", "+"), ("remove", "−"))
                        for x in c["delta"][kind])
    figures, notes = [], []
    study = json.loads(owned(folder, d["width_history"]).read_text())
    for layout in sorted(d["layouts"], key=lambda l: l["id"]):
        title = layout["id"]
        label = f"{title} {layout['hp']} HP"
        art, warning = figure(owned(folder, layout["plugged"]), label)
        figures.append(art)
        pairs = ", ".join(" + ".join(p) for p in study[title]["pairs"])
        notes.append("<div>" + para(label, layout["grouping"]) + para("Leads", layout["cable_path"])
                     + (para("Try together", pairs) if pairs else "")
                     + (para("Check occlusion", warning) if warning else "") + "</div>")
    gaps = sorted({gap["field"] for l in pops["lines"] for gap in l["gaps"]})
    return (f'<section id="{key}"><h2>{key} · {row["decision"]}</h2>'
            + para("Why", row["reason"]) + para("Play", c["patch"])
            + para("Interface", (change + " · " if change else "") + " / ".join(intent))
            + '<div class="rail">' + "".join(figures) + '</div><div class="notes">' + "".join(notes)
            + "</div>" + para(d["selected"], d["selection_reason"]) + para("Gesture", d["gesture"])
            + para("Rehearse the hand motion first", d["reject_test"]) + para("Difficulty", c["experiment"]["risk"])
            + para("Later criterion", c["experiment"]["criterion"])
            + para("Evidence", f'{row["fitted"]} fitted positions, {row["packagesWithChannels"]} packages with channel records, '
                   f'{row["reuseCandidates"]} catalog matches, {row["newCandidates"]} new candidates, '
                   f'{row["unresolvedLines"]} uncertain identity lines, {row["openLines"]} lines with gaps. '
                   + ("New MPNs to check — " + ", ".join(row["newParts"]) + ". " if row["newParts"] else "")
                   + "Open fields — " + ", ".join(gaps)) + "</section>")


def write(directory):
    directory = directory.resolve()
    require(not any((p / ".git").is_file() or (p / ".git/HEAD").exists() for p in (directory, *directory.parents)), "outside Git only")
    directory.mkdir(mode=0o700)
    refs = "".join(figure(ROOT.parent / f"doc/public/panels/tzdm-{r}-3u.svg", r.upper())[0]
                   for r in REFERENCES)
    index = []
    for row, c, d in collect():
        key, branch = row["key"].split("-")
        peer = row["relative"]
        if branch == "Core":
            title = key + " · " + escape(row["name"])
            index.append(f'<li><a href="{key}.html">{title}</a></li>')
            page = (f'<!doctype html><html lang="en"><title>{title}</title>' + STYLE
                    + f'<nav><a href="index.html">All studies</a><a href="{peer}.html">Compare {peer}</a>'
                    + "".join(f'<a href="#{key}-{v}">{v}</a>' for v in ("Core", "A", "B"))
                    + f'</nav><h1>{title}</h1><p>Physical hold · Tests not run. Compare at 3 px/mm. '
                    + 'Rehearse the gestures on paper before considering any signal test. '
                    + 'Use the original scale print for calibration.</p><div class="rail">' + refs + '</div>')
        page += version(row, c, d)
        if branch == "B":
            (directory / f"{key}.html").write_text(page + "</html>", encoding="utf-8")
    (directory / "index.html").write_text('<!doctype html><html lang="en"><title>Instrument studies</title>'
        + STYLE + '<h1>Instrument studies</h1><p>Proposals only · Physical hold. Compare each pair fully patched.'
        + ' Catalog matches are identity leads only. Confirm roles and evidence separately.</p><ol>'
        + "".join(index) + '</ol></html>', encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    write(parser.parse_args().directory)
