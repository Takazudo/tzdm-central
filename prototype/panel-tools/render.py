"""Render one accepted proposal at a time. All four files are standalone SVGs."""
from dataclasses import replace
from hashlib import sha256
from html import escape

from panels import panel_art as art
from prototype.shared.contract import require
from .adapter import build
from . import sectors
from .geometry import CABLE_RADIUS, PROFILES, body, centre_marks, screen, travel


def generator_panel(panel):
    refs = {p.ref: ("RV_" + p.ref if p.window else p.ref) for p in panel.parts}
    return replace(panel, parts=[replace(p, ref=refs[p.ref]) for p in panel.parts],
                   signal=[[refs[k] for k in path] for path in panel.signal])


def overlay(panel, numbered=False):
    nuts = art.nut_colours(panel)
    items = []
    for axis in art.screw_heads(panel):
        items.append(f'<path fill="#bbb" opacity=".72" d="{art._path(axis.buffer(3))}"/>')
    for p in panel.parts:
        l, t, r, b = body(p)
        f = PROFILES[p.kind]
        x, y = p.x, p.y
        items.append(f'<g><title>{escape(p.name)}</title>'
                     f'<rect x="{l}" y="{t}" width="{r-l}" height="{b-t}" '
                     'fill="none" stroke="#64e0df" stroke-width=".24" stroke-dasharray="1 .6"/>')
        if p.ref in nuts:
            color = "#%02x%02x%02x" % nuts[p.ref]
            items.append(f'<path stroke="#8b939e" stroke-width="{2*CABLE_RADIUS:g}" opacity=".65" d="M{x} {y}V128.5"/>'
                         f'<circle cx="{x}" cy="{y}" r="5" fill="#aaa"/>'
                         f'<circle cx="{x}" cy="{y}" r="4.45" fill="{color}"/>'
                         f'<circle cx="{x}" cy="{y}" r="3" fill="#111" stroke="#aaa" stroke-width=".25"/>')
        else:
            shape = art._path(travel(p).buffer(f.finger))
            items.append(f'<path d="{shape}" fill="#ffbd53" opacity=".25"/>')
            if p.window:
                for dy in (-15.25, 0, 15.25):
                    items.append(f'<rect x="{x-1.025}" y="{y+dy-3}" width="2.05" height="6" '
                                 f'rx=".4" fill="#ff554e" opacity="{.6 if dy else 1}"/>')
            elif p.kind == "toggle":
                items.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#bbb"/>'
                             f'<path d="M{x} {y-3.2}v6.4" stroke="#222" stroke-width="2.54" stroke-linecap="round"/>')
            else:
                color = "#ff514a" if p.red else "#222"
                items.append(f'<circle cx="{x}" cy="{y}" r="{f.radius}" fill="{color}" stroke="#ddd" stroke-width=".3"/>')
                if p.kind in ("knob", "trimmer", "octave") and not (numbered and p.ref == "kLIMIT"):
                    items.append(f'<path d="M{x} {y}v{-f.radius}" stroke="white" stroke-width=".6"/>')
        items.append("</g>")
    return "".join(items)


def views(panel, warnings, sector_ink=None, *, counts=False, span=False, zones=False):
    front = art.svg(panel)
    cut = front.split('<path id="print"')[0] + '</svg>\n'
    if sector_ink is not None:
        if zones:
            description = "Provisional zone marks. Travel, pointer and zone borders unverified."
        elif span:
            description = "Provisional SPAN centres at three, four and five."
        elif counts:
            description = "Proposed count sectors. Verify after calibration."
        else:
            description = "Provisional LIMIT numbers. Travel and pointer alignment unverified."
        front = (front.split('<path id="print"')[0] +
                 f'<desc>{description}</desc>\n'
                 f'<path id="print" fill="{art.WHITE}" fill-rule="evenodd" d="{art._path(sector_ink)}"/>\n</svg>\n')
    message = escape(", ".join(warnings))
    desc = f'<desc id="cable-warning">{message}</desc>'
    plugged = front.replace("</svg>", desc+overlay(panel, sector_ink is not None and not counts and not zones)+"</svg>")
    w = max(60., panel.w+10)
    paths = front.split(">", 1)[1].rsplit("</svg>", 1)[0]
    paper = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="150mm" viewBox="0 0 {w} 150">'
             f'<g transform="translate({(w-panel.w)/2} 5)">{paths}</g>'
             '<path id="reference" d="M5 138v4m0 -2h50m0 -2v4" fill="none" stroke="black" stroke-width=".25"/>'
             '<text font-family="sans-serif" font-size="3" x="5" y="146">50 mm · print at 100%</text></svg>\n')
    return dict(visual_evidence=front, cut=cut, plugged=plugged, print=paper)


def hashes(files):
    return {name: sha256(text.encode()).hexdigest() for name, text in files.items()}


def render(circuit, hp, placements, study):
    """Return deterministic margins and SVG text. No file writes."""
    panel, rotations = build(circuit, hp, placements, study)
    panel_art = generator_panel(panel)
    try:
        report = screen(panel, rotations, study["pairs"])
        spec = study.get("sectors")
        marks = sectors.numerals(panel, report, spec) if spec else None
        require(not report.failures(), str(report.failures()))
        errors = art.check(panel_art)
        require(not errors, f"generator errors {errors}")
        ink, metal = art.draw(panel_art), art.cut(panel_art)
        require(ink.is_valid and metal.is_valid, "invalid polygons")
        if marks is not None:
            ink = sectors.apply(panel_art, ink, metal, marks, spec)
        for ref, mark in centre_marks(panel):
            # Allow only the master's 0.001 mm polygon quantisation at the edge.
            require(ink.covers(mark.buffer(-.001)), f"{ref}: missing exposed centre tick")
        l, t, r, b = ink.bounds
        report.add("print", "white / edge", min(l, t, panel.w-r, panel.h-b), .6, "draw bounds")
        report.add("feature", "white / thin", art.THINNEST, .15, "certified lower threshold of generator thin test")
        require(not report.failures(), str(report.failures()))
        return report.margins(), views(panel_art, report.warnings, ink if spec else None,
                                       counts=bool(spec and "bank" in spec),
                                       span=bool(spec and spec.get("control") == "kSPAN"),
                                       zones=bool(spec and "zones" in spec))
    except KeyError as exc:
        raise ValueError(f"unsupported glyph or control {exc}") from exc
    finally:
        # The master caches each complete drawing indefinitely. Our validator
        # runs sequentially in its own process and retains only this result.
        art._draw.cache_clear()
        art._PANELS.pop(repr(panel_art), None)
