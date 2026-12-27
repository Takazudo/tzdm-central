"""Build and byte-check all proposed circuits, their review sheets and the front handoff."""

import csv, io, json, sys
from collections import Counter
from parts import HERE, api, catalog, check_circuit
from topology import Instrument
from studies import study


def analysis(row, i, d):
    p = row["population"]
    qty = Counter()
    for line in p["lines"]:
        qty[line["mpn"]] += line["qty"]
    lamps = qty["PTL30-10R0-103B2"]
    amps = qty["OPA4197IPWR"]
    comps = qty["LM393BIPWR"]
    vca = qty["SSI2164S-TU"]
    # Allocation ceilings, deliberately independent of fitted population totals.
    positive = amps * 6 + comps * 0.8 + lamps * 3 + 20 + 6 + 10 * vca + 21 * i.cpu
    negative = amps * 6 + 6 + 10 * vca
    behavior = dict(
        timing=d["timing"],
        startup="Ignore outputs during rail rise. "
        + (
            "Arm after 20 ms stable power, debounced controls and valid ADC scan. Sample initial levels without inventing edges."
            if i.cpu
            else "READY rises after nominal 40.5 ms. Set contacts before power. No valid gate until settled."
        ),
        reset=d["reset"],
        simultaneous=d["simultaneous"],
        clipping="Only use stated jack ranges. Held highs cannot produce repeated rises. Excess voltage can inject rail current or saturate buffers. "
        + (
            "Clamp ADC codes to calibrated endpoints and reject persistent overrange."
            if i.cpu
            else "Live timing changes may cause immediate crossing."
        ),
        inactive="Ground-normal inputs, unloaded unused outputs. "
        + (
            "Idle PLAY leaves residual SEND feedthrough."
            if vca
            else "Inactive outputs target zero."
        ),
        failure=(
            "On overrun, bad ADC scan or watchdog timeout discard state and request reset. Pull-downs cannot defeat a stuck-high output."
            if i.cpu
            else "Loss of either analog rail or logic bias invalidates timers, gate levels and retained decisions. No brownout guarantee."
        ),
        recovery="Remove the fault, mute downstream, power down until storage is empty, restore both rails with inputs low and check startup. Repeat the test before use.",
        impedance="Keep wipers, ramps, collector feedback and current inputs on Front. Protected rails and returns"
        + (", buffered logic and conditioned samples" if i.cpu else "")
        + " cross. Return each link via its own GND contact.",
        depth_with_cable="Two boards. Estimate 10 + 1.6 + 12 + 1.6 + 18.1 = 43.3 mm behind panel with mated power. Allow another 10 mm nominal bend. Cable stiffness, post tolerance and actual stack depth unverified.",
        processing=None,
    )
    if i.cpu:
        slots = 32 if i.n == 21 else 0
        accent = "ACC" in d["inputs"]
        entries = 9 if accent else 5
        # Conceptual allocations only, in cycles at the unchanged system clock.
        front = 96 + 96 + 144 + 224 + 400
        common, per_case = {21: (256, 160), 23: (336, 144), 24: (192, 96)}[i.n]
        prepare = slots * 60 + 128 + common + per_case * entries + 400 + 176
        cycles = front + prepare
        veto = {21: "CLEAR", 23: "KILL", 24: "RESET"}[i.n]
        mapping = "0 1 2 3 8 8 8 8 4 5 6 7 8 8 8 8" if accent else "0 1 2 3 4 4 4 4"
        work = {
            21: "Reduce both histories to expiry masks and oldest eligible partners once for every alternative.",
            23: (
                "Resolve natural expiry and both release clocks before forming winner and interruption alternatives."
                if i.a
                else "Resolve natural expiry before forming winner and interruption alternatives."
            ),
            24: "Resolve timeout and PASS inhibition before forming symbol alternatives.",
        }[i.n]
        behavior["startup"] += (
            " Require documented A3/A4 RP2354B silicon. With isolation active, inhibit outputs, "
            "clear PDE and PUE, then enable Schmitt gate inputs and remove isolation. "
            "Keep ADC digital inputs off. Read back pad controls and prime the first complete decision table before arming."
        )
        behavior["timing"] += (
            " Keep the 150 µs input-to-command requirement. Conditional screen 140 µs at 48 MHz. "
            "Design HOLD until the receiver, fixed write phase and worst execution times are verified. "
            "Event examples specify logical ticks."
        )
        behavior["failure"] += (
            " Unknown silicon, bad pad readback or invalid rails inhibit arming. "
            "A missing, stale or incomplete table commands mute and invalidates pending starts. "
            "Fault recovery has no bounded latency guarantee."
        )
        behavior["processing"] = (
            "RP2354B at proposed 48 MHz from 12 MHz crystal. Sample GPIO together each 100 µs. Reserve 16 KiB state and 256 KiB image. Scan "
            + str(len(d["settings"]))
            + " ADC inputs every ms at 48 MHz / 96 cycles. RUN, BOOT and rack-powered 3V2 SWD only. "
            + (
                "Filtered PWM, no external DAC."
                if any(t[2] == "PWM" for t in i.pins)
                else "Binary drives only, no DAC."
            )
        )
        behavior["processing"] += (
            f" Prepare tick T from the single committed result of T−1. {work} "
            f"Select by A rise + 2 × B rise + 4 × {veto} level"
            + (" + 8 × ACC level" if accent else "")
            + f". Row indices in address order [{mapping}]. "
            + f"Row {entries-1} handles {veto} before every musical decision. "
            + "Commit exactly one row, then prepare T+1. See the command deadline in engineering.md."
        )
    row.update(
        behavior=behavior,
        patch=d["patch"],
        experiment={k: d[k] for k in ("procedure", "criterion", "risk")},
        calculations=[],
    )

    def calc(name, form, value, unit, assumption):
        row["calculations"].append(
            dict(
                subject=name,
                formula=form,
                result=round(value, 5),
                units=unit,
                assumptions=assumption,
            )
        )

    calc(*d["calc"])
    if i.n == 21 and i.a:
        calc(
            "Direction sign",
            "15 − 0",
            15,
            "ms",
            "B timestamp minus A, positive selects LEAD, negative LAG, zero neither",
        )
    if i.n == 21 and i.b:
        calc(
            "Unequal waits",
            "25 − 12",
            13,
            "ms",
            "B first leaves 13 ms slack, A first exceeds its 5 ms wait by 7 ms",
        )
    if i.n == 22 and i.a:
        calc(
            "Second beat margin",
            "400 − 200 − 50 − 8",
            142,
            "ms",
            "PLAY and full discharge must fit between beats",
        )
    if i.n == 23 and i.a:
        calc(
            "E1 at 150 ms",
            "3.2 × 128 / 256 × 100 / 101.5",
            1.6 * 100 / 101.5,
            "V",
            "Release began at 100 ms, 100 ms duration, no new A",
        )
    if i.n == 23 and i.b:
        calc("Lock remaining", "500 − 110", 390, "ms", "Second denied strike does not reset LIFE1")
    if i.n == 24 and i.a:
        calc(
            "Accent setup",
            "1 / 0.1",
            10,
            "ticks",
            "ACC held stable for 1 ms each side of the last symbol",
        )
    if i.n == 24 and i.b:
        calc(
            "Third level",
            "3.2 × 192 / 256 × 100 / 101.5",
            2.4 * 100 / 101.5,
            "V",
            "After PWM settling, 100 kΩ load",
        )
    if i.n == 25 and i.a:
        calc(
            "Fourth vote veto",
            "5 − (3.125 + 1.25)",
            0.625,
            "V",
            "65% dial and ideal rails before upper comparison attenuation",
        )
    if i.n == 25 and i.b:
        calc(
            "Unpolled interruption",
            "260 − 240",
            20,
            "ms",
            "Stored three votes stay high throughout this drop",
        )
    calc(
        "Rising gate",
        "5 × 10/30 × 1.1",
        5 * 11 / 30,
        "V",
        "Low collector ideal, source resistance negligible",
    )
    calc("Load ratio", "100 / (100 + 1.5)", 100 / 101.5, "V/V", "Single 100 kΩ destination")
    calc(
        "Lamp bank",
        f"{lamps} × 5 / 2.2",
        lamps * 5 / 2.2,
        "mA",
        "All faders up, nominal current resistors",
    )
    calc(
        "Positive rail",
        f"{amps} × 6 + {comps} × 0.8 + {lamps} × 3 + 20 + 6 + {10*vca} + {21*i.cpu}",
        positive,
        "mA",
        "Quads, dual comparators, lamps with tracks, local 5 V branch, auxiliary, cell, processor",
    )
    calc(
        "Negative rail magnitude",
        f"{amps} × 6 + 6 + {10*vca}",
        negative,
        "mA",
        "Quads, auxiliary and cell",
    )
    calc(
        "Remaining positive budget",
        "96 − " + str(round(positive, 3)),
        96 - positive,
        "mA",
        "Provisional hot PTC screen at 50 °C, no fault",
    )
    if i.cpu:
        calc("ADC top", "4096 × 2.5 / 3.2", 3200, "codes", "12-bit ideal, reference nominal")
        calc(
            "Tick capacity",
            "48 MHz × 100 µs",
            4800,
            "cycles",
            "Include worst-case simultaneous events",
        )
        calc(
            "Decision alternatives",
            f"{entries-1} input combinations + 1 veto",
            entries,
            "rows",
            "Control snapshot and previous levels fixed for this tick",
        )
        calc(
            "Decision storage",
            f"2 × (16 + {entries} × 64) + 64",
            2 * (16 + entries * 64) + 64,
            "bytes",
            "Two banks with index map, commands and deltas plus one independent mute row",
        )
        calc(
            "Sample through final write",
            "96 + 96 + 144 + 224 + 400",
            front,
            "cycles",
            "Capture, readiness, selection, front stall reserve, fixed output phase",
        )
        calc(
            "Next tick preparation",
            f"{slots} × 60 + 128 + {common} + {per_case} × {entries} + 400 + 176",
            prepare,
            "cycles",
            "Scan, controls, common state, each alternative, pack commands, back stall reserve",
        )
        calc(
            "Allocated cycles",
            f"{front} + {prepare}",
            cycles,
            "cycles",
            "Include every alternative even when only one can be used",
        )
        calc(
            "Frame spare",
            f"4800 − {cycles}",
            4800 - cycles,
            "cycles",
            "No work from this tick may spill into the next sample",
        )
        calc(
            "Conditional input to command",
            f"20 + (4800 + {front})/48",
            20 + (4800 + front) / 48,
            "µs",
            "Receiver and synchronization, worst phase, selection through last write. Unverified limits",
        )
        calc(
            "Conditional command margin",
            f"150 − 20 − (4800 + {front})/48",
            150 - 20 - (4800 + front) / 48,
            "µs",
            "Nominal clock only. No timing qualification",
        )
        calc(
            "High margin",
            "2.515 − 2.0",
            0.515,
            "V",
            "A3 or A4, no pulls. Conditional 3.3 V table screen pending verification at 3V2",
        )
        calc(
            "Low margin", "0.8 − 0.369", 0.431, "V", "Conditional sink and leakage limits, no pulls"
        )
        if any(t[2] == "PWM" for t in i.pins):
            calc("Carrier", "48000 / 256", 187.5, "kHz", "Free-running, wrap 255")
    else:
        calc(
            "Small ramp maximum",
            "−300 ln(1 − 1.1 / 1.6)",
            348.94524,
            "ms",
            "300 nF nominal, neglect bias",
        )
        if i.n == 25:
            calc(
                "Three votes",
                "3 × 5 / 4 × 100 / 101.5",
                3.75 * 100 / 101.5,
                "V",
                "Loaded COUNT at 5 V logic",
            )
        if vca:
            calc(
                "Gain control time constant",
                "(20 × 30 / 50) × 0.1",
                1.2,
                "ms",
                "100 nF nominal and resistances in kΩ",
            )
    return row


def table(head, rows):
    def fmt(values):
        return "| " + " | ".join(str(x).replace("|", "&#124;") for x in values) + " |"

    return "\n".join([fmt(head), "|" + "---|" * len(head)] + [fmt(v) for v in rows])


def interfaces(rows):
    for r in rows:
        p = r["population"]
        byid = {id: l for l in p["lines"] for id in l["instances"]}
        for c in r["controls"]:
            line = byid[c["instance"]]
            yield dict(
                version=r["key"],
                source=c["id"],
                **{
                    f: c[f]
                    for f in [
                        "label",
                        "role",
                        "priority",
                        "function",
                        "range",
                        "normal",
                        "load",
                        "lamp",
                        "block",
                        "instance",
                    ]
                },
                up=(c["states"] or [""])[0],
                down=(c["states"] or [""])[-1],
                mpn=line["mpn"],
                order_code=line["order_code"],
            )


def render(r, i, d):
    key = i.key
    p = r["population"]
    blocks = r["diagram"]["blocks"]
    edges = r["diagram"]["edges"]
    nodes = [f'  {b["id"]}["{b["board"]} · {b["purpose"]}"]' for b in blocks]
    nodes += [
        '  inputJ["' + ", ".join(d["inputs"]) + '"] -->|gate levels| receive',
        '  manual["'
        + ", ".join(x[1:] for x in d["settings"])
        + " "
        + ", ".join(d["switches"])
        + '"] -->|movement| hand',
        '  drive -->|limited outputs| outputJ["' + ", ".join(d["outputs"]) + '"]',
    ]
    if i.n == 22 and i.b:
        nodes[-3] = '  inputJ["ASK, BEAT, CANCEL"] -->|gate levels| receive'
        nodes.append('  passJ["PASS"] -->|audio| send')
    for e in edges:
        if e["signal"] != "GND":
            nodes.append(f'  {e["source"]} -->|"{e["signal"]} · {e["kind"]}"| {e["destination"]}')
    text = [
        f'# {key} · {d["name"]}',
        r["patch"],
        "**Physical hold · hardware tests NOT RUN.** One proposed instrument for either Compact or Play. [Calculation basis and exact candidate review](engineering.md) · [Expanded parts]("
        + key
        + ".csv) · [Interfaces](interfaces.csv)",
        "## Front and playing states",
        "Stable IDs retain the original role. Switch positions read up then down. Unlisted functions from the other alternative are absent.",
        table(
            ["ID", "Legend", "Action", "Range or positions", "Idle or default", "Load", "Lamp"],
            [
                (
                    c["id"],
                    c["label"],
                    c["function"],
                    " / ".join(c["states"]) or c["range"],
                    c["normal"],
                    c["load"],
                    c["lamp"] or "—",
                )
                for c in r["controls"]
            ],
        ),
        table(["Condition", "Response"], d["states"]),
        table(
            ["Boundary", "Contract"],
            [(k.replace("_", " ").capitalize(), v) for k, v in r["behavior"].items() if v],
        ),
        "## Paths and board roles",
        "```mermaid\nflowchart LR\n" + "\n".join(nodes) + "\n```",
        table(
            ["Block", "Board", "Domain", "Purpose", "Behavior", "Implementation"],
            [
                [b[k] for k in ("id", "board", "domain", "purpose", "behavior", "topology")]
                for b in blocks
            ],
        ),
        table(
            ["Plug", "Socket", "Signals in contact order"],
            [(x["first"], x["second"], ", ".join(x["signals"])) for x in p["links"]],
        ),
    ]
    if i.pins:
        text.append(table(["GPIO", "Signal", "Function"], sorted(i.pins)))
    if i.notes:
        text.append(" ".join(i.notes))
    text += [
        "## Calculated limits",
        table(
            ["Quantity", "Expression", "Result", "Basis"],
            [
                (c["subject"], c["formula"], str(c["result"]) + " " + c["units"], c["assumptions"])
                for c in r["calculations"]
            ],
        ),
        d["reject"],
        "## Test to reject the proposal",
        "**Principal risk** · " + d["risk"],
        d["procedure"],
        "**Pass condition** · " + d["criterion"],
        "## Physical packages and local support",
        "Follow each named slot to the package terminals and bypass parts. The CSV also gives every passive terminal pair and the evidence for its selection.",
        table(
            ["Package", "Capacity", "Used", "Parked", "Bypass"],
            [
                (
                    c["instance"],
                    c["capacity"],
                    *[
                        ", ".join(s["slot"] + " " + s["function"] for s in c[k]) or "—"
                        for k in ("used", "unused")
                    ],
                    ", ".join(c["bypass"]),
                )
                for c in p["channels"]
            ],
        ),
        api["table"](r),
    ]
    return "\n\n".join(text)


def summary(rows):
    out = []
    for r in rows:
        p = r["population"]
        ch = p["channels"]
        lines = p["lines"]
        key = r["key"]
        counts = [
            len(r["controls"]),
            p["fitted"],
            len(lines),
            len(ch),
            sum(len(x["used"]) for x in ch),
            sum(len(x["unused"]) for x in ch),
            len(p["links"]),
            sum(l["qty"] for l in lines if l["assembly"] == "unresolved"),
        ]
        gaps = sorted(
            {
                l["order_code"]
                for l in lines
                if any(g["field"] not in ("assembly", "application") for g in l["gaps"])
            }
        )
        out.append([f"[{key}]({key}.md)", *counts, ", ".join(gaps), r["experiment"]["risk"]])
    return (
        """# Event logic · proposed circuits

Patch a pair of drummers, hold a request, choke a voice, recognize a rhythm or count a chorus. Each row opens the playing states, electrical paths, limiting calculation, proposed experiment, channels and parts for **one** instrument. Compact and Play use the same components. All hardware tests are **NOT RUN**. Physical development remains on hold.

"""
        + table(
            [
                "Option",
                "Front",
                "Fitted",
                "Lines",
                "ICs",
                "Used",
                "Parked",
                "Mate pairs",
                "Route open × parts",
                "Further evidence gaps by code",
                "Test focus",
            ],
            out,
        )
        + """

**Design hold** · P021, P023 and P024 now prepare the next tick’s choices ahead of the input sample. The 140 µs conditional calculation leaves 10 µs against the unchanged 150 µs requirement. Receiver propagation, execution ceilings and fixed write phase are unverified. A3/A4 silicon and pull-free gate input levels also need verification. See [electrical review](engineering.md#command-deadline).

[Engineering and sourcing](engineering.md) explains the scope of each gap. All routes await assembly review. No combination is a purchase list. Socketed parts, external lamp rods, trimmers, DNP items and substitutes are absent. Each report separates its finishing sets, supports and leads.

[Editable front mapping](interfaces.csv) has one row per stable version and control. Keep source keys when changing legends. The [JSON](records.json) contains fifteen independent populations and their directed diagrams. [Recipe requests](recipes.json) preserve the pre-rollup obligations. CSV group quantities repeat on each instance, so count rows once.

Run from the repository root with Python 3.10 or later.

```sh
python3 prototype/C05/build.py --check
python3 prototype/C05/test.py
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C05
```

To rebuild after reviewing a source change, run the first command without the flag. These checks exercise the proposal and arithmetic only.
"""
    )


def files():
    rows = []
    plans = {}
    for key, spec in catalog()[1].items():
        if spec["circuit_group"] != "C05":
            continue
        i = Instrument(spec)
        d = study(i.n, i.a, i.b)
        r = analysis(i.design(d), i, d)
        check_circuit(r, spec)
        api["reconcile"](r, i.plan)
        rows.append(r)
        plans[key] = i.plan
        yield key + ".md", render(r, i, d)
        yield key + ".csv", api["expanded_csv"](r)
    assert len(rows) == 15
    yield "README.md", summary(rows)
    front = list(interfaces(rows))
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(front[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(front)
    yield "interfaces.csv", buf.getvalue()
    for filename, data in [("records", rows), ("recipes", plans)]:
        yield filename + ".json", json.dumps(data, ensure_ascii=False, indent=2) + "\n"


if __name__ == "__main__":
    for path, body in files():
        file = HERE / path
        if "--check" in sys.argv:
            if file.read_bytes() != body.encode():
                raise ValueError("drift in " + path)
        else:
            file.write_bytes(body.encode())
    print("15 event proposals · hardware tests NOT RUN")
