"""Compile validated proposals into small search records and per-version assets."""
from concurrent.futures import ProcessPoolExecutor
from collections import Counter, defaultdict
from html import escape
import csv
import json
from pathlib import Path
import re
import shutil
from xml.etree import ElementTree

from prototype.shared.contract import GROUPS, catalog, decode, require
from prototype.shared.groups import load_group, owned, records
from prototype.site.drawings import drawing

SOURCE = Path(__file__).resolve().parents[1]
BASE = "/docs/prototype/"
DATA = "/prototype-data/"
PILOTS = ("01", "22")
QUANTIZERS = ("D29", "D30", "D31", "D32", "D33", "D34")
VIEWS = ("visual_evidence", "plugged", "cut", "print")


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")


def guide(path):
    # Both front guides open with authored listening and curation notes.
    intro = re.split(r"^## (?:Compare |Image assessment$|Try to reject the choice$)", path.read_text(encoding="utf-8"), 1, flags=re.M)[0]
    return [p.replace("**", "").strip() for p in intro.strip().split("\n\n")[2:]
            if not p.startswith(("#", "|"))]


def opening_notes(path, design, patch):
    """These guides go straight on with positions and links, so only their opening is prose for a player."""
    opening = path.read_text(encoding="utf-8").partition("\n## ")[0]
    prose = (p.replace("**", "").strip() for p in opening.strip().split("\n\n")[1:])
    shown = (patch, design["gesture"], design["selection_reason"])
    return [p for p in prose if p not in shown and "](" not in p and "NOT RUN" not in p
            and not p.startswith(("On hold. ", "Try to reject", "Reject it"))]


def expanded_csv(path, key, population):
    # Keep the public spreadsheet narrow. Full evidence and channels live in the version JSON.
    fields = ("board_role", "description", "value_spec", "tolerance", "rating", "manufacturer",
              "mpn", "suffix", "package", "supplier", "order_code", "assembly")
    needs = {n["id"]: n for n in population["needs"]}
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["key", "instance", "line", "block", "role", *fields, "open_fields",
                         "source_ids", "physical_hold", "hardware_tests"])
        for line in population["lines"]:
            for instance in line["instances"]:
                need = needs[instance]
                writer.writerow([key, instance, line["id"], need["block"], need["role"],
                                 *(line[k] or "Unresolved" for k in fields),
                                 ", ".join(g["field"] for g in line["gaps"]),
                                 ", ".join(line["evidence"]), "HOLD", "NOT RUN"])


def public_sources(sources):
    # The central selection governs its own IDs. Prototype-specific citations
    # (including pinned design references) keep their existing destinations.
    policy = decode((SOURCE.parent / "circuit/publication/selection.json").read_text(encoding="utf-8"))
    metadata_only = set(policy["sourceIds"]) - set(policy["linkableSourceIds"])
    for source in sources:
        private = "/.claude/" in source["url"]
        if private:
            require(source["verdict"] == "UNSOURCED", "review non-public evidence link")
        if private or source["id"] in metadata_only:
            yield {**source, "url": None}
        else:
            yield source


def project(entry, circuit, design, destination):
    key = entry["key"]
    ddir = SOURCE / entry["design_group"]
    pop = circuit["population"]
    pop.pop("csv")
    expanded_csv(destination / f"{key}.csv", key, pop)
    circuit["sources"] = list(public_sources(circuit["sources"]))
    # Only wire data intended for readers. Local evidence paths do not resolve on the site.
    circuit.pop("analysis")
    circuit["diagram"].pop("drawing")
    comparison = owned(ddir, design.pop("comparison"))
    use_opening = entry["design_group"] in QUANTIZERS or key >= "P171"
    notes = opening_notes(comparison, design, circuit["patch"]) if use_opening else guide(comparison)
    recommendation = next((p.removeprefix("Curation. ") for p in notes if p.startswith("Curation. ")),
                          notes[0] if notes else design["selection_reason"])
    if use_opening:
        recommendation = design["selection_reason"]
    if entry["design_group"] in ("D27", "D28"):
        # In these guides the opening restates the patch. The second paragraph
        # gives the actual trade-off between Compact and Play.
        require(len(notes) == 2 and notes[1].startswith("Choose "), key + " front advice")
        recommendation = notes[1]
    design.pop("width_history")
    panels = {}
    for layout in design["layouts"]:
        name = layout["id"]
        panels[name] = {k: layout[k] for k in ("hp", "width_mm", "height_mm")}
        for view in VIEWS:
            path = owned(ddir, layout.pop(view))
            (destination / f"{key}-{name}-{view}.svg").write_bytes(drawing(key, path.read_bytes()))
            if view == "plugged":
                warning = ElementTree.parse(path).find(".//*[@id='cable-warning']")
                require(warning is not None, f"{key}: missing cable diagnostics")
                layout["warning"] = warning.text or ""
    write_json(destination / f"{key}.json", dict(circuit=circuit, design=design, notes=notes))
    burden = Counter()
    terms = set()
    for line in pop["lines"]:
        burden[line["assembly"]] += line["qty"]
        terms.update(line[k] for k in ("description", "manufacturer", "mpn", "order_code",
                                       "package", "value_spec") if line[k])
    require(sum(burden.values()) == entry["fitted"], f"{key}: population mismatch")
    summary = {k: entry[k] for k in ("key", "name", "path", "family", "selected", "fitted", "open_lines")}
    return dict(summary, panels=panels, burden=burden, patch=circuit["patch"], gesture=design["gesture"],
                delta=circuit["delta"], recommendation=recommendation, hold=circuit["behavior"]["timing"] if key.startswith("P110-") else "",
                parts=sorted(terms), blocks=circuit["diagram"]["blocks"])


def text(value):
    # Treat prose as literal text, never as MDX.
    return re.sub(r"[][{}*_~|`\\]", lambda m: f"&#{ord(m[0])};", escape(value, quote=False))


def document(path, title, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"""---
title: {json.dumps(title, ensure_ascii=False)}
description: "Compare proposed 3U instruments, playing gestures, front panels and parts."
wide: true
hide_sidebar: true
hide_toc: true
---

<PrototypeViewer />

## Plain guide and downloads

**Physical hold · Hardware tests NOT RUN.** Each parts list covers one proposed instrument with either front.

{content}

""", encoding="utf-8")


def static_version(row):
    key = row["key"]
    body = [f"### {key}", text(row["patch"]), text(row["gesture"]), text(row["recommendation"]), text(row["hold"])]
    drum = row["family"] in ("drum-circuits", "kick-rumble")
    require(not drum or row["gesture"].startswith(row["patch"]), key + " patch missing from gesture")
    if drum or key >= "P141" and row["gesture"].startswith(row["patch"]):
        body = [body[0], text(row["gesture"]), text(row["recommendation"])]
    for name, size in row["panels"].items():
        root = f"{DATA}{key}-{name}"
        body.append(f"[{name} · {size['hp']} HP]({root}-visual_evidence.svg) · "
                    f"[Plugged]({root}-plugged.svg) · [Cutouts]({root}-cut.svg) · "
                    f"[Print with 50 mm ruler]({root}-print.svg)")
    body.append(f"Preferred front · {row['selected']}. {row['fitted']} proposed fitted parts. "
                f"[Expanded CSV]({DATA}{key}.csv) · [Architecture, parts and trials in JSON]({DATA}{key}.json)")
    body.append("\n".join(f"- **{text(b['purpose'])}** · {text(b['behavior'])}" for b in row.pop("blocks")))
    return "\n\n".join(filter(None, body))


def compile_group(group, assets):
    entries, _ = load_group(SOURCE, catalog(), "D" + group)
    keys = [e["key"] for e in entries]
    circuits, designs = (records(SOURCE, kind + group, keys) for kind in "CD")
    rows = [project(e, circuits[e["key"]], designs[e["key"]], assets) for e in entries]
    print(f"D{group} validated and compiled", flush=True)
    return rows


def compile_site(doc, *, pilots=False):
    """Use a fresh, unregistered output tree. Full mode never discovers subsets."""
    doc = Path(doc)
    pages = doc / "src/content/docs/prototype"
    assets = doc / "public/prototype-data"
    require(not pages.exists() and not assets.exists(), "use a clean Prototype destination")
    if pilots:
        require(not doc.resolve().is_relative_to(SOURCE.parent), "pilots require a disposable copy")
    assets.mkdir(parents=True)
    studies = defaultdict(list)
    groups = PILOTS if pilots else GROUPS
    with ProcessPoolExecutor(max_workers=2) as pool:
        for rows in pool.map(compile_group, groups, [assets] * len(groups)):
            for row in rows:
                studies[row["key"][:4]].append(row)
    require(len(studies) == (10 if pilots else 260), "incomplete collection")
    links, index, dictionary = [], [], {}
    for study, versions in studies.items():
        first = versions[0]
        title = study + " · " + first["name"]
        links.append(f"- [{title}]({first['path']}) · {first['family'].replace('-', ' ')}")
        intro = f"[All proposals]({BASE})"
        body = "\n\n".join([intro, *map(static_version, versions)])
        document(pages / study.lower() / "index.mdx", title, body)
        for version in versions:
            version["parts"] = [dictionary.setdefault(t, len(dictionary)) for t in version["parts"]]
            index.append(version)
    document(pages / "index.mdx", "Prototype", "\n".join(links))
    write_json(assets / "index.json", dict(versions=index, terms=list(dictionary)))
    print(f"{len(studies)} studies · {len(index)} versions · {2*len(index)} fronts", flush=True)
    return [row["key"] for row in index]
