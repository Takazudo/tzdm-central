"""Render only editorial and electrical fields intended for the instrument guide."""
from collections import defaultdict
from urllib.parse import quote
import json
import re

from prototype.site.compiler import BASE, DATA, static_version, text
from .procedures import PROCEDURES
from . import drums, quantizers

PARTS = "/docs/research/prototype-parts/"
GUIDE = BASE + "first-picks/"
NAV = f"[Choose a first patch]({GUIDE}) · [Prototype panel viewer]({BASE}panels/) · [Browse families]({BASE}#families) · [Research parts]({PARTS})"
STATUS = "**Physical hold · Hardware tests NOT RUN.** Each list covers one instrument with either front."


def page(title, description, body):
    return f"""---
title: {json.dumps(title, ensure_ascii=False)}
description: {json.dumps(description, ensure_ascii=False)}
wide: true
hide_sidebar: true
hide_toc: true
---

{body.strip()}
"""


def address(key, query=""):
    return f"{BASE}{key[:4].lower()}/?variant={key[5:]}" + query


def collection(studies):
    families = defaultdict(list)
    for key, rows in studies.items():
        row = rows[0]
        families[row["family"].replace("-", " ")].append(
            f"[{key} · {text(row['name'])}]({row['path']})")
    sections = [f"### [{family.capitalize()}]({BASE}?family={quote(family)})\n\n" + " · ".join(links)
                for family, links in families.items()]
    return page("Prototype", f"Try {len(studies)} gestures across {len(families)} families of proposed 3U instruments.", f"""
Start with [one fader]({BASE}p061/) or [compare three shortlists]({GUIDE}). Core, A and B change what you can play. Compact and Play change where your hands land.

{NAV} · [Start with the quantizers](#from-a-loose-voltage-to-a-chosen-note) · [Trace the drum studies and sources](#from-a-dry-hit-to-a-delayed-swell)

<PrototypeViewer />

## Three listening questions on paper

These are proposals. Physical development is on hold. Bench and listening tests are NOT RUN.

- **Resonance, P171–P200.** [P046]({BASE}p046/) moves the strike along a bar. On [Split Gong]({BASE}p171/?compare=variants), keep the strike fixed and count beats as Core separates two modes around one pitch. A lets a voltage change their separation and exposes one mode on EVEN. B tests whether a hand choke can end the tail without a click. Follow the gesture to [Latch Chime]({BASE}p200/).
- **Effects, P201–P230.** [P091]({BASE}p091/) hands an echo between destinations. [Skip Stone]({BASE}p203/?compare=variants) leaves the feedback running while Core omits a return. A resets the pattern and sends TAP to a second channel. B fills the gap and tests whether a late reply still sounds like a missing beat. Compare [Corner Echo]({BASE}p201/) and [Return Ticket]({BASE}p230/).
- **Digital instruments, P231–P260.** [P036]({BASE}p036/) separates harmonics. Feed [Missing Root]({BASE}p234/?compare=variants) three partials and remove one. Core can withhold the inferred bass, A holds it and reports lock, and B lets the player bias the octave at the risk of a wrong note. Compare [Peak Orchard]({BASE}p231/) and [Difference Atlas]({BASE}p260/).

{quantizers.START}

{drums.REHEARSAL}

## Plain guide and downloads

{STATUS} Follow an instrument for both panel arrangements, signal paths, calculations and individual parts. A and B each change Core independently.

## Families

""" + "\n\n".join(sections))


def diagram(circuit):
    # Parallel wires share an arrow. Keep individual terminals in the table.
    graph = circuit["diagram"]
    blocks = {b["id"]: b for b in graph["blocks"]}
    bundles = defaultdict(list)
    paths = ["| From | To | Signal | Domain |", "| --- | --- | --- | --- |"]
    for e in graph["edges"]:
        bundles[e["source"], e["destination"], e["kind"]].append(e["signal"])
        paths.append("| " + " | ".join(text(e[k]) for k in ("output", "input", "signal", "kind")) + " |")

    def terminal(key):
        b = blocks[key]
        return (f'<span><strong>{text(key)}</strong><small>{text(b["board"])} · '
                f'{text(b["domain"])}</small></span>')

    flow = []
    for (start, end, domain), wires in bundles.items():
        flow.append(f'<div class="prototype-signal">{terminal(start)}<span>{text(", ".join(wires))}'
                    f'<small>{text(domain)}</small></span>{terminal(end)}</div>')
    return "\n\n".join([*flow, "\n".join(paths)])


def engineering(circuit, decision):
    key = decision["key"]
    rows = [f"#### {key} signal flow", diagram(circuit), f"#### {key} calculations",
            "Calculated proposals only. The full JSON includes terminal functions, channel assignments, unused states and source limits."]
    for c in circuit["calculations"]:
        assumption = re.sub(r"(engineering|evidence)\.md", "the electrical study", c["assumptions"])
        rows.append(f"- **{text(c['subject'])}** · {text(c['formula'])} = {c['result']} {text(c['units'])}. {text(assumption)}")
    return "\n\n".join(rows[:4] + ["\n".join(rows[4:])])


def detail(versions, names):
    row, decision, _ = versions[0]
    key, peer = row["key"][:4], decision["relative"]
    sections = [f"[All proposals]({BASE}) · Compare [{peer} · {text(names[peer])}]({BASE}{peer.lower()}/) · [Candidate evidence]({PARTS})",
                "<PrototypeViewer />", "## Plain guide and downloads", STATUS]
    if key in drums.NOTES:
        sections.insert(1, drums.introduction(key))
    for v, choice, appendix in versions:
        k = v["key"]
        guide = static_version(v)
        if key in drums.NOTES:
            guide = guide.replace(f"### {k}\n\n", f"### {k}\n\n{drums.stages(k)}\n\n", 1)
        sections += [guide,
                     f"[Compare {k} with the other versions]({address(k, '&compare=variants&view=plugged')})",
                     f"**{text(choice['decision'].capitalize())}** · {text(choice['reason'])}",
                     f"**Risk** · {text(choice['difficulty'])}",
                     f"**Cable path** · {text(choice['cables'])}",
                     f"**Next rehearsal** · {text(choice['nextTest'])}", appendix]
    if key in PROCEDURES:
        sections.append(PROCEDURES[key].guide)
    return page(key + " · " + row["name"] + (" study" if key in drums.NOTES else ""), row["patch"], "\n\n".join(sections))


def picks(sets, index, totals):
    sections = [f"""[Browse all instruments]({BASE}) · [Check candidate parts]({PARTS})

## Start with one stroke

Sketch a slow rise and a fast fall on [Fader Velocity]({BASE}p061/?view=plugged). Predict when position, direction and attack should change. A noisy contact could masquerade as an accent. Trace the entire stroke with POS, UP and DOWN patched. Try the 12 HP Play front if a cord cuts across the 8 HP Compact stroke.

{STATUS} This is a desk review. Each set assumes external clocks, voices and monitoring as needed. Open a set to compare the fronts at equal scale, replace a version or export the selection. The calculator counts one version per instrument. Its quantity excludes finishing hardware and leads. Assembly routes remain proposals.

## Three different questions

The narrowest set leaves every assembly route unresolved. Even the familiar parts in the third set need a fresh check of suffix, package, operating conditions and service."""]

    for group in sets:
        keys = group["choices"]
        selection = ",".join(k + "-" + index[k]["selected"] for k in keys)
        count, mpns, unresolved = totals[group["id"]]
        sections.append(f"### {group['title']}")
        sections.append(f"[Open the {group['hp']} HP set]({BASE}?set={selection}) · {count} proposed fitted parts · {mpns} distinct full MPNs · {unresolved} instances with unresolved assembly")
        sections.append("\n".join(f"- [{text(index[k]['name'])} · {k}]({address(k)}) — {text(note)}"
                                  for k, note in keys.items()))
    sections.append(f"""## Play the same move twice

- Swap two heights halfway through a lap. [P006]({BASE}p006/) sorts pitches. [Rank]({BASE}p106/?variant=A) keeps a trigger attached to each source and lets you prepare a new order behind a freeze cue.
- Put a short peak between clocks. [Peak Loop]({BASE}p007/) should remember the peak. [Carbon]({BASE}p111/) samples the visit instead.
- Set two adjacent turns. Compare [Fork Map]({BASE}p008/) changing stride at a threshold with [Pendulum]({BASE}p126/) turning at a marked landing.

## When to wait

[Hem]({BASE}p110/?compare=variants) stays on editorial hold across Core, LOCK and PAIR. A cut followed by a full-length fade can request two starts at the same instant. One NEXT wire cannot deliver two simultaneous rising edges. Keep both fronts for each version while that timing requirement is unresolved.

**Advance** means rehearse next. **Develop further** asks for a specific uncertainty to be resolved first. **Combine** suggests a comparison with a related idea. **Hold** flags an obstacle. All four decisions retain the physical hold.""")
    return page("Which gesture would you miss?", "Compare three proposed sets by hand movement, width and assembly uncertainty.", "\n\n".join(sections))


def research(candidates):
    sections = [f"""[Prototype]({BASE}) · [Compare shortlists]({GUIDE}) · [Current module usage](/docs/project/catalog/)

## Follow a proposed part

The 780 alternatives across 260 studies contain 118,240 grouped lines and 151,926 proposed instances. Of those instances, 150,287 have open fields. Select one version per instrument before counting a set. Compare [Split Gong A]({address('P171-A')}), [Corner Echo Core]({address('P201-Core')}) and [Peak Orchard B]({address('P231-B')}) to see how the input and output count changes.

Open an example to see its grouped bill of materials filtered to one line. Expand that line to check instance IDs, tolerance, rating, assembly rationale, unresolved fields and dated evidence. Choose the MPN to search across versions. A search includes partial matches. Use the exact route and the quantity in its version column for accounting.

{STATUS} These {len(candidates)} manufacturer, package and supplier combinations cover 130 full ordering strings. Of those, 57 appear in both the inventory and current designs, 37 only in current designs, one only in the inventory and 35 in neither. Even a familiar part can have an unresolved assembly route. No stock, price or substitution is assumed.

[Candidate details]({DATA}candidates.csv) · [Exact quantities per option]({DATA}where-used.csv) · [Open fields and next checks]({DATA}gaps.csv) · [Reuse by study]({DATA}reuse.csv)

### Test the identity before reusing it

- **One device, two suppliers.** Compare DAC80502DRXT under [C2861168 in P117-Core · L0106]({address('P117-Core', '&part=L0106')}) and [296-DAC80502DRXTTR-ND in P069-Core · L0089]({address('P069-Core', '&part=L0089')}). Keep DRXR separate.
- **PLL capture.** Check the capture range of [CD4046BPWR in P012-Core · L0051]({address('P012-Core', '&part=L0051')}) independently of DAC settling.
- **Missing code.** SSI2164S-TU in [P026]({BASE}p026/) still needs an exact tube label, supplier code and service decision. Retain the counted packages. A different 2164 designation cannot resolve those fields.
- **Installed device and socket.** In [P038]({BASE}p038/) check the programmed NOISE2 label, insertion direction and power-up current separately from the socket. A service that fits the socket leaves the installation question open.
- **A DAC that stays at 0 V.** The quantizers use DAC80501, DAC80502, DAC80504 and DAC80508 with their internal 2.5 V reference. On a 3.2 V supply this works only with REF-DIV and BUFF-GAIN set to 1. See [P151-Core]({address('P151-Core', '&part=DAC80504RTET')}).
- **A branch changes the research.** [P011-B]({address('P011-B', '&part=AD734ANZ')}) introduces AD734ANZ. Confirm the N-14 package and supplier reference before evaluating divider error.

## Candidate register

| Manufacturer and MPN | Package | Supplier and code | Example | Open fields |
| --- | --- | --- | --- | --- |"""]
    for r in sorted(candidates, key=lambda r: (r["manufacturer"], r["mpn"], r["route"])):
        mpn, k, line = r["mpn"], r["example_version"], r["example_line"]
        gaps = ", ".join(json.loads(r["open_fields"])) or "No declared gap"
        sections.append(f"| {text(r['manufacturer'])} [{text(mpn)}]({BASE}?component={quote(mpn, safe='')}) | "
                        f"{text(r['package'])} | {text(r['supplier'])} {text(r['order_code'] or 'Unresolved')} | "
                        f"[{k} · {line}]({address(k, '&part=' + quote(line))}) | {text(gaps)} |")
    return page("Prototype parts", "Check the evidence for a proposed use and trace it to the individual instrument.", "\n".join(sections))
