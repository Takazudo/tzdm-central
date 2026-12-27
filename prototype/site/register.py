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
