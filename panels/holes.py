#!/usr/bin/env python3
"""Drawings of the screw hole rule for the style guide: /usr/bin/python3 panels/holes.py. Every size comes from panel_art.py."""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import panel_art as A  # noqa: E402

IMG = Path(__file__).resolve().parents[1] / 'doc/public/img'
WIDTHS = {2: 9.8, 3: 14.9, 4: 20.0, 5: 25.0, 6: 30.0, 8: 40.3, 10: 50.5, 12: 60.6}
PAPER, INK, HOLE, LINE, ZONE = '#e8e7e3', '#2a2b2e', '#e8e7e3', '#8a8a86', '#55565a'


def num(v):
    return f'{v:.3f}'.rstrip('0').rstrip('.')


def say(x, y, value, size, anchor='middle', fill=INK, weight=400):
    return f'<text x="{num(x)}" y="{num(y)}" font-size="{num(size)}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}">{value}</text>'


def slot(x, y, length, height, fill=HOLE, extra=''):
    return f'<rect x="{num(x - length / 2)}" y="{num(y - height / 2)}" width="{num(length)}" height="{num(height)}" rx="{num(height / 2)}" fill="{fill}"{extra}/>'


def line(x1, y1, x2, y2, stroke=INK, width=0.15, extra=''):
    return f'<path d="M{num(x1)} {num(y1)}L{num(x2)} {num(y2)}" stroke="{stroke}" stroke-width="{num(width)}" fill="none"{extra}/>'


def across(x1, x2, y, value, size=1.3, tick=0.6):
    """Dimension from x1 to x2."""
    return line(x1, y, x2, y) + line(x1, y - tick, x1, y + tick) + line(x2, y - tick, x2, y + tick) + say((x1 + x2) / 2, y - 0.8, value, size)


def down(y1, y2, x, value, size=1.3, tick=0.6):
    return line(x, y1, x, y2) + line(x - tick, y1, x + tick, y1) + line(x - tick, y2, x + tick, y2) + say(x + 1.0, (y1 + y2) / 2 + size * 0.35, value, size, 'start')


def page(w, h, scale, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(w * scale)}" height="{round(h * scale)}" viewBox="0 0 {num(w)} {num(h)}" '
            f'font-family="Futura, Jost, Helvetica, Arial, sans-serif">\n<title>{title}</title>\n<rect width="{num(w)}" height="{num(h)}" fill="{PAPER}"/>\n' + '\n'.join(body) + '\n</svg>\n')


def by_width() -> str:
    """Panels of every width with the holes that belong to them."""
    x, top, out, groups = 8.0, 20.0, [], {}
    for hp, w in WIDTHS.items():
        panel = A.Panel('', w, A.H_3U, [])
        out.append(f'<rect x="{num(x)}" y="{num(top)}" width="{num(w)}" height="{num(A.H_3U)}" fill="{INK}"/>')
        out += [slot(x + hx, top + hy, length, height) for hx, hy, length, height in A.screws(panel)]
        out.append(say(x + w / 2, top + A.H_3U + 10, f'{hp}HP', 7))
        g = groups.setdefault(A.screw_kind(w), [x, x])
        g[1] = x + w
        x += w + (18 if hp == A.WIDE_FROM - 1 else 8)
    words = {'slot': f'Below {A.WIDE_FROM}HP: short slot', 'wide': f'{A.WIDE_FROM}HP and wider: wide slot'}
    for kind, (a, b) in groups.items():
        out += [say((a + b) / 2, 10, words[kind], 7.6, weight=700), line(a, 14.5, b, 14.5, width=0.5)]
    return page(x, top + A.H_3U + 15, 3, 'Which screw holes belong to which panel width', out)


def shapes() -> str:
    """The three holes with their sizes, at the lower left corner of a panel."""
    out, x = [], 6.0
    rows = {'wide': ('Wide slot', f'{A.WIDE_FROM}HP and wider', 15.0), 'slot': ('Short slot', f'below {A.WIDE_FROM}HP', 11.0), 'fit': ('Round hole', 'if no slot fits', 11.0)}
    top, foot = 14.0, 25.0
    for kind, (name, use, w) in rows.items():
        length, height, side = A.SCREW_HOLES[kind]
        y = foot - A.SCREW_Y
        out.append(f'<path d="M{num(x)} {num(top)}H{num(x + w)}V{num(foot)}H{num(x)}z" fill="{INK}"/>')
        out.append(slot(x + side, y, length, height))
        out.append(line(x + side - 0.7, y, x + side + 0.7, y, LINE) + line(x + side, y - 0.7, x + side, y + 0.7, LINE))
        out.append(line(x + side, y + height / 2 + 0.2, x + side, foot + 4.2, LINE, 0.1) + line(x, foot, x, foot + 4.2, LINE, 0.1))
        near = 'about ' if kind == 'fit' else ''
        out.append(line(x, foot + 3.6, x + side, foot + 3.6) + line(x, foot + 3.0, x, foot + 4.2) + line(x + side, foot + 3.0, x + side, foot + 4.2)
                   + say(x, foot + 6.8, f'{near}{num(side)}', 2.2, 'start'))
        size = f'Ø{num(height)}' if kind == 'fit' else f'{num(length)} × {num(height)}'
        out.append(say(x, 5.0, name, 2.5, 'start', weight=700) + say(x, 8.2, use, 2.2, 'start') + say(x, 12.0, size, 2.5, 'start'))
        out.append(line(x + side, y, x + w + 2.4, y, LINE, 0.1) + line(x + w, foot, x + w + 2.4, foot, LINE, 0.1) + down(y, foot, x + w + 1.8, f'{A.SCREW_Y:.1f}', 2.2))
        x += w + 10
    return page(x, foot + 9, 14, 'The three screw holes and their sizes', out)


def zones() -> str:
    """What a wide slot leaves for the logo and the name on the narrowest panel that has one."""
    w, x, out = WIDTHS[A.WIDE_FROM], 8.0, []
    panel = A.Panel('mix5', w, 34.0, [])
    look = A.Panel('mix5', w, A.H_3U, [])
    top = 9.0
    art = A.title(look)[1]
    path = lambda shape, dy: f'<path transform="translate({num(x)} {num(top + dy)})" fill="{A.WHITE}" fill-rule="evenodd" d="{A._path(shape)}"/>'
    out.append(f'<rect x="{num(x)}" y="{num(top)}" width="{num(w)}" height="{num(panel.h)}" fill="{INK}"/>')
    out += [path(art[0], 0), path(art[1], panel.h - A.H_3U)]
    for (hx, hy, length, height), way in zip(A.screws(panel), A.screw_heads(panel)):
        a, _, b, _ = way.bounds
        out.append(slot(x + hx, top + hy, b - a + A.SCREW_HEAD, A.SCREW_HEAD, 'none', f' stroke="{A.WHITE}" stroke-width="0.2" stroke-dasharray="0.8 0.6"'))
        out.append(slot(x + hx, top + hy, length, height))
        out.append(f'<circle cx="{num(x + hx)}" cy="{num(top + hy)}" r="{num(A.SCREW_HEAD / 2)}" fill="{ZONE}"/>')
    note = x + w + 5
    for y, value in ((3.2, 'Dashed: where the'), (5.8, 'screw head can stand'), (10.2, 'Logo: up to there'),
                     (panel.h - 2.2, 'Name: from there')):
        out.append(say(note, top + y, value, 2.2, 'start'))
    out.append(across(x, x + w, 5.5, f'{A.WIDE_FROM}HP, {w} mm', 2.2))
    return page(note + 25, top + panel.h + 4, 11, 'Room for the logo and the name beside wide slots', out)


DRAWINGS = {'panel-screw-width.svg': by_width, 'panel-screw-shapes.svg': shapes, 'panel-screw-room.svg': zones}

if __name__ == '__main__':
    for file, make in DRAWINGS.items():
        (IMG / file).write_text(make())
        print(IMG / file)
