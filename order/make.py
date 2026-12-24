#!/usr/bin/env python3
"""Order files of one tzdm board and its aluminium panel, from a committed module checkout.

    /usr/bin/python3 order/make.py ../tzdm-p-mult/hardware/tzdm-p-mult-1u --code WQP518MA=C53058333 --marking silkscreen=1 --out <folder>

Needs KiCad 10.0.9, ezdxf, matplotlib and what panels/README.md lists. It orders nothing. See order/README.md.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import zipfile

sys.dont_write_bytecode = True
STAMP = (2026, 1, 1, 0, 0, 0)       # fixed file times, so that two runs give the same bytes
# How the artwork gets on the metal: file name, layer of the DXF file, order text, colour in the picture
MARKINGS = {
    'silkscreen': ('silkscreen-white', 'PRINT_WHITE', 'WHITE SILKSCREEN', 'white silkscreen print', None),
    'laser': ('laser', 'LASER_MARK', 'LASER MARKING', 'laser marking, as light as possible, no ink', '#b4b4b4'),
}
POINT = re.compile(r"CARTESIAN_POINT\('',\(([^(),]*,[^(),]*,[^(),]*)\)\)")


def stop(message):
    raise SystemExit('FAIL ' + message)


def run(*args) -> str:
    r = subprocess.run([str(a) for a in args], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else stop(f'{args[0]}: {r.stdout}{r.stderr}')


def pack(out: Path, files: list[Path]) -> None:
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for f in sorted(files):
            z.writestr(zipfile.ZipInfo(f.name, STAMP), f.read_bytes(), zipfile.ZIP_DEFLATED)


def board(cad: Path, name: str, out: Path, codes: dict[str, str]) -> None:
    """Gerbers, parts list and placement file with the column names JLCPCB asks for."""
    out.mkdir(parents=True)
    gerbers = [f for f in (cad / 'fab/gerber').iterdir() if f.suffix != '.gbrjob']
    if not {'.gtl', '.gbl', '.gts', '.gbs', '.gto', '.gbo', '.gm1', '.drl'} <= {f.suffix for f in gerbers}:
        stop(f'a layer is missing in {cad / "fab/gerber"}')
    pack(out / f'{name}-gerber.zip', gerbers)
    parts, listed, missing = list(csv.DictReader((cad / f'fab/{name}-bom.csv').open())), [], []
    with (out / f'{name}-bom-jlcpcb.csv').open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['Comment', 'Designator', 'Footprint', 'JLCPCB Part #'])
        for p in parts:
            code = codes.pop(p['MPN'], '') or p['LCSC']
            listed += p['Designator'].split(',')
            missing += [] if code else [p['MPN']]
            w.writerow([p['MPN'], p['Designator'], p['Footprint'], code])
    if missing or codes:
        stop(f'no order code for {missing}, or a code for a part that is not on the board: {list(codes)}')
    placed = (cad / f'fab/{name}-placement.csv').read_text()
    if sorted(r['Designator'] for r in csv.DictReader(placed.splitlines())) != sorted(listed):
        stop('the placement file and the parts list differ')
    (out / f'{name}-cpl-jlcpcb.csv').write_text(placed)


def step(pcb: Path, out: Path, face, thickness: float, panel_art) -> None:
    """Metal without print. Origin at the lower left corner of the front view, Z up to the front."""
    run('kicad-cli', 'pcb', 'export', 'step', '--board-only', '--force', f'--user-origin=100x{100 + face.h}mm', '-o', out, pcb)
    text = re.sub(r"FILE_NAME\('[^']*',\s*'[^']*'", f"FILE_NAME('{out.name}','2026-01-01T00:00:00'", out.read_text())
    # KiCad leaves copper and mask out of the body, so a 1.5 mm panel comes out thinner. Its two faces are the only heights in the file.
    heights = sorted({float(m.split(',')[2]) for m in POINT.findall(text)} - {0.0})
    if len(heights) != 2:
        stop(f'{pcb.name} is not a flat plate: heights {heights}')
    level = {heights[0]: '0.', heights[1]: f'{thickness:g}'}
    text = POINT.sub(lambda m: f"CARTESIAN_POINT('',({m[1].rsplit(',', 1)[0]},{level.get(float(m[1].rsplit(',', 1)[1]), '0.')}))", text)
    out.write_text(text)
    points = [[float(v) for v in m.split(',')] for m in POINT.findall(text)]
    size = [(min(p[i] for p in points), max(p[i] for p in points)) for i in range(3)]
    for (low, high), want in zip(size, (face.w, face.h, thickness)):
        if abs(low) > 0.002 or abs(high - want) > 0.002:
            stop(f'{out.name} spans {size}, the panel is {face.w} x {face.h} x {thickness}')
    slots = panel_art.screws(face) + face.holes
    want = sorted([round(p.bore / 2, 3) for p in face.parts if not p.window] + [round(h / 2, 3) for *_, l, h in slots for _ in range(2 if l > h else 1)])
    have = sorted(round(float(r), 3) for r in re.findall(r"CYLINDRICAL_SURFACE\('',#\d+,([\d.]+)\)", text))
    if not any(p.window for p in face.parts) and have != want:
        stop(f'{out.name} has holes with the radii {have}, the panel has {want}')


def dxf(out: Path, face, mark: str, panel_art) -> None:
    """Front view in mm, Y up: metal on OUTLINE and HOLES, borders of the marked areas on the layer `mark`."""
    import ezdxf
    from shapely.geometry import Polygon
    ezdxf.options.write_fixed_meta_data_for_testing = True      # no time stamps in the file
    doc = ezdxf.new('R2000', units=4)
    for layer, colour in (('OUTLINE', 7), ('HOLES', 1), (mark, 5)):
        doc.layers.add(layer, color=colour)
    space, h = doc.modelspace(), face.h

    def ring(points, layer):
        space.add_lwpolyline([(round(x, 4), round(h - y, 4)) for x, y in points], close=True, dxfattribs={'layer': layer})

    ring([(0, 0), (face.w, 0), (face.w, h), (0, h)], 'OUTLINE')
    for p in face.parts:
        if p.window:
            ring(list(panel_art._opening(p).exterior.coords)[:-1], 'HOLES')
        else:
            space.add_circle((p.x, h - p.y), p.bore / 2, dxfattribs={'layer': 'HOLES'})
    for x, y, length, width in panel_art.screws(face) + face.holes:
        k, r, y = (length - width) / 2, width / 2, h - y
        if k > 0:
            space.add_lwpolyline([(x - k, y - r, 0), (x + k, y - r, 1), (x + k, y + r, 0), (x - k, y + r, 1)], format='xyb', close=True, dxfattribs={'layer': 'HOLES'})
        else:
            space.add_circle((x, y), r, dxfattribs={'layer': 'HOLES'})
    art = panel_art.draw(face)
    for p in panel_art.polygons(art):
        for r in (p.exterior, *p.interiors):
            ring(list(r.coords)[:-1], mark)
    doc.saveas(out)
    # Read it back: the marked area must be the one that was drawn
    area = Polygon()
    for e in ezdxf.readfile(out).modelspace().query(f'LWPOLYLINE[layer=="{mark}"]'):
        area = area.symmetric_difference(Polygon(e.get_points('xy')).buffer(0))
    if abs(area.area - art.area) > 0.02:
        stop(f'{out.name} prints {area.area:.3f} mm2, the panel {art.area:.3f} mm2')


def sheet(out: Path, face, name: str, thickness: float, marking: str, quantity: str, panel_art) -> None:
    """One A4 page for the panel maker: the look, the main sizes and the order text."""
    import matplotlib
    matplotlib.use('pdf')
    import matplotlib.pyplot as plt
    from matplotlib.patches import PathPatch
    from matplotlib.path import Path as Curve
    _, layer, title, text, colour_of_mark = MARKINGS[marking]
    fig = plt.figure(figsize=(210 / 25.4, 297 / 25.4))

    def view(left, bottom, scale):
        ax = fig.add_axes([left / 210, bottom / 297, face.w * scale / 210, face.h * scale / 297])
        ax.set(xlim=(0, face.w), ylim=(face.h, 0))
        ax.axis('off')
        for shape, colour in ((panel_art.cut(face), panel_art.BLACK), (panel_art.draw(face), colour_of_mark or panel_art.WHITE)):
            for p in panel_art.polygons(shape):
                points, codes = [], []
                for r in (p.exterior, *p.interiors):
                    points += list(r.coords)
                    codes += [Curve.MOVETO] + [Curve.LINETO] * (len(r.coords) - 2) + [Curve.CLOSEPOLY]
                ax.add_patch(PathPatch(Curve(points, codes), facecolor=colour, linewidth=0))
        return ax

    def write(x, y, value, **style):
        fig.text(x / 210, y / 297, value, va='top', **{'fontsize': 9, **style})

    scale = min(3.0, 155 / face.h, 110 / face.w)
    big, slots = view(20, 112, scale), panel_art.screws(face) + face.holes
    for p in face.parts:
        if not p.window:
            big.text(p.x, p.y, f'\u00d8{p.bore:g}', fontsize=7, ha='center', va='center')
    for x, y, length, width in slots:
        big.text(x, y, f'{length:g} x {width:g}', fontsize=6, ha='center', va='center')
    write(20, 288, f'{name} front panel', fontsize=15, weight='bold')
    write(20, 279, title + (f'   -   QUANTITY {quantity}' if quantity else ''), fontsize=13, weight='bold', color='white', bbox={'facecolor': 'black', 'pad': 4})
    write(20, 109, f'Front view, {scale:.3g}:1.  Outline {face.w:g} x {face.h:g} x {thickness:g} mm')
    view(150, 112, 1)
    write(150, 109, '1:1')
    write(20, 99, '\n'.join([
        f'Material: aluminium 5052, {thickness:g} mm, flat, laser cut, edges deburred. No bending, no thread.',
        'Finish: black anodising on all sides.',
        f'Marking: {text}. Front only, after anodising.',
        f'The marked areas are the closed curves of layer {layer} in the DXF file.',
        'The front is the side shown here. Do not mirror it. Nothing on the rear.',
        'The narrow metal beside the two screw slots is intended.',
        'The STEP file decides the metal, the DXF file decides the marking, this page shows the look.']))
    centres = [f'{p.ref}: X {p.x:.3f}  Y {face.h - p.y:.3f}  \u00d8{p.bore:g}' for p in face.parts if not p.window]
    centres += [f'Slot: X {x:.3f}  Y {face.h - y:.3f}  {a:g} x {b:g}' for x, y, a, b in slots]
    rows = -(-len(centres) // 3)
    write(20, 66, 'Centres from the lower left corner, mm', fontsize=8, weight='bold')
    for i in range(3):
        write(20 + 58 * i, 61, '\n'.join(centres[i * rows:(i + 1) * rows]), fontsize=7)
    fig.savefig(out, metadata={'CreationDate': None, 'ModDate': None, 'Title': f'{name} front panel'})


def panel(cad: Path, name: str, out: Path, markings: dict[str, str]) -> None:
    root = next(p for p in cad.parents if (p / '.git').exists())
    sys.path[:0] = [str(cad), str(root / 'hardware/shared/panel')]
    import layout
    import panel_art
    from panel import PANEL as face
    if faults := panel_art.check(face):
        stop('; '.join(faults))
    for marking, quantity in markings.items():
        file = f'{name}-panel-{MARKINGS[marking][0]}' + (f'-qty{quantity}' if quantity else '')
        folder = out / file         # one folder and one zip for each marking, so that two orders cannot be mixed up
        folder.mkdir(parents=True)
        step(cad / f'{name}-panel.kicad_pcb', folder / f'{file}.step', face, layout.PANEL_T, panel_art)
        dxf(folder / f'{file}.dxf', face, MARKINGS[marking][1], panel_art)
        sheet(folder / f'{file}.pdf', face, name, layout.PANEL_T, marking, quantity, panel_art)
        pack(out / f'{file}.zip', list(folder.iterdir()))


def main() -> None:
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('variant', type=Path, help='folder of the board in the module, the one that holds cad/')
    a.add_argument('--code', action='append', default=[], metavar='MPN=CODE', help='JLCPCB code of a part whose code is not adopted in the module')
    a.add_argument('--marking', action='append', default=[], metavar='HOW[=QUANTITY]', help='silkscreen (default) or laser; give it twice for one set of files each')
    a.add_argument('--out', type=Path, required=True)
    a = a.parse_args()
    variant = a.variant.resolve()
    if dirty := run('git', '-C', variant, 'status', '--porcelain', '--', '.'):
        stop('commit the module first:\n' + dirty)
    markings = {m.partition('=')[0]: m.partition('=')[2] for m in a.marking or ['silkscreen']}
    if not markings.keys() <= MARKINGS.keys() or not all(q == '' or re.fullmatch('[1-9][0-9]*', q) for q in markings.values()):
        stop(f'--marking takes {" or ".join(MARKINGS)}, with =QUANTITY or without')
    if a.out.exists():
        stop(f'{a.out} exists already')
    board(variant / 'cad', variant.name, a.out / 'pcb', dict(c.split('=', 1) for c in a.code))
    panel(variant / 'cad', variant.name, a.out / 'panel', markings)
    files = sorted(f for f in a.out.rglob('*') if f.is_file())
    lines = [f'{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(a.out).as_posix()}' for f in files]
    commit = run('git', '-C', variant, 'rev-parse', 'HEAD').strip()
    (a.out / 'SHA256SUMS').write_text(f'# {variant.name} at commit {commit}\n' + '\n'.join(lines) + '\n')
    print(f'PASS {len(files)} files for {variant.name} at {commit[:7]}')


if __name__ == '__main__':
    main()
