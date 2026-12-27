"""Exercise the master at every supported width, independent of the design data."""
from panels import panel_art as art
from .widths import WIDTHS, fasteners, source


def run():
    for hp, width in WIDTHS.items():
        x = width / 2
        panel = art.Panel("mix5", width, 128.5, [
            art.Part("J1", "in", x, 40., "IN"),
            art.Part("J2", "out", x, 60., "OUT")], [["J1", "J2"]])
        play = fasteners(panel)
        assert source(hp) and play >= (-.066 if hp < 6 else 0), (hp, play)
        assert not (errors := art.check(panel)), (hp, errors)
        assert art.cut(panel).is_valid and art.draw(panel).is_valid
        assert art.svg(panel).startswith(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm"')
        art._draw.cache_clear()
        art._PANELS.clear()
    print(f"PASS {len(WIDTHS)} standard and proposed widths, slots and strip play")
