"""The three additive registration points for the documentation owner."""
from pathlib import Path


def register(doc: Path):
    changes = {}
    for file, marker, addition in [
        ("zfb.config.ts", '        { label: "Panel viewer", path: "/docs/panels", categoryMatch: "panels" },',
         '        { label: "Prototype", path: "/docs/prototype", categoryMatch: "prototype" },'),
        ("src/styles/global.css", '@import "./playground.css";', '@import "./prototype.css";'),
    ]:
        path = doc / file
        source = path.read_text()
        if source.count(marker) != 1 or addition in source:
            raise ValueError(f"Review the registration point in {file}")
        changes[path] = source.replace(marker, marker + "\n" + addition)
    path = doc / "src/chrome-bindings.tsx"
    source = path.read_text()
    start = source.index("function PanelViewerIsland()")
    end = source.index("\n}", start) + 2
    wrapper = source[start:end].replace("PanelViewer", "PrototypeViewer")
    marker = "PanelViewer: PanelViewerIsland,"
    if source.count(marker) != 1 or "PrototypeViewer" in source:
        raise ValueError("Review MDX bindings")
    changes[path] = ('import PrototypeViewer from "./components/prototype/index";\n' +
                     source[:end] + "\n\n" + wrapper + source[end:]).replace(
                         marker, marker + " PrototypeViewer: PrototypeViewerIsland,")
    for path, content in changes.items():
        path.write_text(content, encoding="utf-8")


def register_assets(doc: Path, keys):
    """Name only the compiler outputs for the explicitly validated proposals."""
    import json
    from prototype.site.compiler import VIEWS
    path = doc.parent / "circuit/publication/assets.json"
    manifest = json.loads(path.read_text())
    entries = {"index.json": "Search fields for the proposed instruments."}
    for key in keys:
        entries[f"{key}.json"] = f"{key} proposed behavior, parts and panel comparison."
        entries[f"{key}.csv"] = f"{key} expanded proposed fitted parts for one instrument."
        for layout in ("Compact", "Play"):
            for view in VIEWS:
                entries[f"{key}-{layout}-{view}.svg"] = f"{key} {layout} front drawing for gesture comparison."
    if set(entries) != {p.name for p in (doc / "public/prototype-data").iterdir()}:
        raise ValueError("unexpected Prototype public assets")
    manifest["assets"].extend({"path": "prototype-data/" + name, "reason": entries[name]}
                              for name in sorted(entries))
    path.write_text(json.dumps(manifest, indent=2) + "\n")
