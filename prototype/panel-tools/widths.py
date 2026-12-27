"""Study sizes, in mm. No change to the module width table."""
from prototype.shared.designs import WIDTHS as PROJECT
from prototype.shared.contract import require
from panels import panel_art as art

TABLE = {16: 80.9, 18: 91.3, 20: 101.3, 21: 106.3, 22: 111.4, 28: 141.9}
WIDTHS = {hp: PROJECT.get(hp, TABLE.get(hp, round(5.08 * hp - .4, 2)))
          for hp in range(2, 33)}


def source(hp):
    if hp in PROJECT:
        return "architecture/dimensions.mdx · project panel table"
    if hp in TABLE:
        return "https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width"
    return "Proposed 5.08 × HP less 0.40 mm total relief · verify on strip"


def fasteners(panel):
    """Check the two independent datum dimensions, including full slot travel."""
    wide = panel.w >= 30
    side, length = (6.045, 10.28) if wide else (3.505, 5.2)
    require(not panel.screw and not panel.holes and panel.h == 128.5, "nonstandard fixing")
    expected = [(round(panel.w-side, 3), 3., length, 3.2), (side, 125.5, length, 3.2)]
    require(art.screws(panel) == expected, "moved screw")
    for (x, y, length, _), path in zip(expected, art.screw_heads(panel), strict=True):
        half = (length - 3) / 2
        require(list(path.coords) == [(x-half, y), (x+half, y)], "screw sweep")
    return art.strip_play(panel)
