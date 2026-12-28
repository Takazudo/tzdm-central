"""Screen every arrangement, including fixed switch ink at both ends of the throw."""
from panels import panel_art as art
from shapely.geometry import box

from .build import inputs
from .fronts import adapter, arrange
from importlib import import_module

geometry = import_module("prototype.panel-tools.geometry")


def main():
    count = 0
    for c in inputs():
        for play in (False, True):
            key = c["key"]
            hp, placements, intent = arrange(key, play)
            panel, rotations = adapter.build(c, hp, placements, intent)
            report = geometry.screen(panel, rotations, intent["pairs"])
            failures = report.failures()
            count += bool(failures or report.warnings)
            print(key, "Play" if play else "Compact", hp, "HP", failures, report.warnings)
            for p, x, y, text, size in art.labels(panel):
                if p.kind == "toggle" and text in p.ends:
                    glyph = box(*art.text(x, y, text, size).bounds)
                    gap = glyph.distance(geometry.travel(p)) - geometry.PROFILES[p.kind].radius
                    print(f"  {p.name} {text} · own tip gap {gap:.6f} mm")
    if count:
        raise SystemExit(f"{count} fronts need review")


if __name__ == "__main__":
    main()
