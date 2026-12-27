# Circuit recipes v1

One call describes one required function. Expansion assigns a physical home to every package, allocates its channels and bypass capacitors, then groups identical parts by board, physical kind and role. The proposed population is for **one instrument** with either front. Every hardware test is **NOT RUN**. Physical development remains on hold.

Start with [the v1 contract](../README.md), the [worked circuits and failure cases](research.md), the [candidate register](candidates.json) and [executable examples](test.py). Nothing here changes a placement, an order, a release count or a catalog entry.

## Author a version

Keep a JSON object called `recipes.json` beside your group's `records.json`. Its keys are exactly the same 15 version IDs. Each entry is a separate plan. Rebuild A and B from Core independently, applying the registered removals as well as additions. Use the actual playing event to choose calls. For example, a CV and an audio output both begin with an o, but use different feedback.

This is the complete electrical request for the precision fixture. Its IDs are illustrative. It has no study number.

```json
{
  "version": 1,
  "calls": [
    {"recipe":"power", "block":"supply", "id":"rack"},
    {"recipe":"input", "block":"panel", "id":"pitch", "control":"iNOTE"},
    {"recipe":"cv", "block":"panel", "id":"send", "control":"oCV"},
    {"recipe":"stack", "block":"panel", "other":"supply", "id":"rails", "signals":["VCC","VEE","GND"]}
  ],
  "local": [],
  "extras": [
    {"id":"nuts","category":"finish","description":"Black and red jack nut and washer sets","controls":["iNOTE","oCV"],"qty":2},
    {"id":"plate","category":"mechanical","description":"3U panel","controls":[],"qty":1},
    {"id":"power","category":"lead","description":"Keyed ribbon","controls":[],"qty":1},
    {"id":"posts","category":"mechanical","description":"12 mm threaded posts","controls":[],"qty":2},
    {"id":"screws","category":"mechanical","description":"Stack screws","controls":[],"qty":4}
  ]
}
```

Use unique short invocation IDs and block IDs with letters, digits, underscore or hyphen. Board keys use the same alphabet. Calls run in order. The first requester on a board owns each newly opened shared IC. Other users are named in its slots. Draw every inter-block path, including shared functions. If pooling would force a sensitive path across a boundary, use a separately justified local package. Always count its bypass.

| Recipe | Control or parameter | What it adds |
| --- | --- | --- |
| power | Once | Keyed bus, two diodes, two PTCs and two reservoirs |
| input | i | Switched precision input, load, limit, clamp and follower |
| cv | o | Slow feedback from tip, fast local compensation and current limit |
| audio | o | Unity driver and series limit outside the loop |
| logic | Once if needed | Filtered local +5 V regulator and both capacitors |
| threshold | Needs logic | One filtered comparator reference for all gate calls |
| gate | i, needs threshold | Switched input, divider load, clamp, hysteresis, collector pull-up and comparator |
| pulse | Needs logic | One edge-triggered timer section, timing resistor and capacitor |
| reference | Once if needed | Filtered +5 V reference and matched-value −5 V inverter |
| knob / signed | k / b, need reference | Continuous 100 kΩ or centre-click 10 kΩ divider and wiper buffer |
| slider | s, needs reference | 10 kΩ track, integral wiper meter, amplifier, current resistor and return diode |
| lamp | extra- indicator | Separate bipolar clip window, current limit and red LED. Add a light guide to extras |
| processor | Once if needed | Rack-powered 3.2 V controller, clock, core and ADC supplies, SWD and service switches |
| toggle | t, needs processor | Active-low mode switch, pull-up and GPIO series resistor |
| stack | other block and signals | One three-contact plug and one socket. List one to three signals in physical order, including power and returns. Repeat for more contacts |

For input and gate, omit both optional fields for a grounded switch contact. A different normal takes both `normal` and `reason` strings. The control must repeat that normal exactly. Account separately for any source buffer, level conversion and insertion detection. A plugged 0 V is valid data. For example, a wait input normalled to a clock can pass the clock when empty. A lamp that reports a cable's presence needs an independent sensor.

The checker traces required signals across contacts and directed diagram edges. Use `GND` on every board and `VCC` and `VEE` from the protected supply wherever dual-rail amplifiers are used. The return can run in either direction. Supply paths follow the source towards the load. Use `5V`, `CREF`, `+REF` and `-REF` when the corresponding service crosses boards. A remote toggle takes `3V2` from the processor board and returns the stable control ID without its leading t, for example `MODE` for `tMODE`. Multiple links and a third board may carry the path. Explicitly review every additional local signal and current return.

## Callable API

Run Python 3.10+ from the repository root. This example assumes the author has already defined a circuit row, diagram, controls, operating analysis and plan. The caller owns writing its group files.

```python
from runpy import run_path
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog

api = run_path("prototype/circuit-tools/validate.py")
boards = {b["id"]: b["board"] for b in row["diagram"]["blocks"]}
out = api["expand"](plan, boards, row["key"] + ".csv")
row.update(population=out["population"], sources=out["sources"])
for block in row["diagram"]["blocks"]:
    block["instances"] = [n["id"] for n in row["population"]["needs"]
                          if n["block"] == block["id"]]
for control in row["controls"] + row["supplemental"]:
    control["instance"] = out["front"][control["id"]]
    if control["role"] == "input":
        control["normal"] = out["normals"][control["id"]]
check_circuit(row, catalog()[1][row["key"]])
api["reconcile"](row, plan)
csv_text = api["expanded_csv"](row)
markdown = api["table"](row)
```

Save the CSV as UTF-8 with LF endings at the declared relative path. Each row is **one** package. Never sum the repeated group quantity. The CSV includes terminal functions, channel assignments, complete evidence and gaps. Put the visible table in the version report with the labelled flow diagram, calculations, rejected options and experiment. The full JSON lives in the F records. The fixed plugin `validate_group(directory, circuits, designs)` receives an empty designs list, reconstructs all 15 plans and compares every ledger field, source and CSV value. It raises ValueError on drift. The shared checker runs the graph, identity and file checks first.

## Local exceptions

Own exceptions in the affected version's `local` array. They are data. No scripts run from group files. Use a distinct ID for **each** new physical obligation. For a different topology, replace the corresponding call with its full local obligations. A local row cannot subtract or override another call's passives. Keep the common power and interconnect calls when using these fixtures. Request a coordinated extension for a different bus or mate family.

This example adds one capacitor for a slow control. Its conditions and justification belong to that circuit. Return the resulting plan as JSON with no callable code.

```python
fields, sources, gaps = api["candidate"]("C14663")
plan["local"].append(dict(
    id="filter", reason="Limit control bandwidth before sampling",
    test="Reject if the level differs by over 1 percent after 10 ms",
    need=dict(id="filter", block="panel", kind="passive", role="control filter",
              terminals="buffered control through series resistor to return"),
    limits=dict(V=50), stress=5, selection=dict(**fields, gaps=gaps), sources=sources))
```

Count the example's series resistor separately. For a new part, provide `selection` with manufacturer, mpn, package, suffix, supplier, order_code, value_spec, rating, tolerance, assembly, rationale and gaps. Supply the exact v1 Source records in `sources`. One local part gets one line. Use identical records for repeated source IDs. Role, board, kind, quantity and control links come from obligations. Add these fields by physical kind.

* **passive** uses `limits` and `stress` in SI units. Capacitors use V and peak volts. Resistors use V, W, ohm and pct with the adverse voltage. Inductors use I and peak with [RMS, peak] amperes. `screen(limits, stress)` returns the screened stress string or raises. Include capacitance at bias and temperature separately.
* **ic** takes the v1 `allocation`, a `rails` object from each distinct supply pin or rail label to a local capacitor ID in bypass order, and `programming`. Use null for fixed logic or the ID of a local service connector of kind other. Specify all used and parked sections. Check service voltage, programming state and reset in the analysis. A socket gets its own kind socket row with `installed` pointing at the device.
* **front** takes a `control` ID and the exact canonical role. An input also takes `normal`. The local reason explains the exception. Include each supplemental role in the circuit and both fronts.
* **other, discrete and power** take the common fields only. Keep alternate, DNP, mechanical and finishing items and leads as v1 extras. Include knobs, rings, nuts, washers, lamp rods, screws, spacers and leads separately where applicable. If a spacer is soldered, count it as a proposed other part and exclude it from mechanical totals.

### Matching a local part

For a registered code or MPN start with `candidate(code)`. Preserve all source objects, ordering fields, ratings, passive limits and retained component gaps. A documented proposed assembly route can replace the assembly gap. A supplier spelling change never relaxes the checks. Do not edit source claims to describe a new role. Use the local reason and test.

For new identities with confirmed claims, provide exact `field=value` entries separated by ` · ` in the source conditions along with the actual test conditions. Primary claims identify manufacturer, mpn, package, suffix, value_spec, tolerance and rating. Supplier claims identify manufacturer, mpn, package, supplier and order_code. Never borrow registered source IDs. A research lead can stay open with an explicit gap, its consequence and next test. An order listing alone is insufficient.

For OPA4197IPWR allocate exactly `1/2/3`, `7/6/5`, `8/9/10`, `14/13/12` in OUT/−/+ order across used and parked slots. Assign distinct C14663 capacitors to `VCC` and `VEE` at 12 V stress each. For local RP2354B use slot `1`, the 18 supply labels and minimum stresses from `processor_bypass()` in [recipes.py](recipes.py), and a separate service header or socket (C41417360 or C541850). Its terminals must name SWCLK, GND and SWDIO. Explain reset, timing and programming in the circuit's processing field. Prefer the complete processor recipe, which also accounts for regulators and clock. A local package alone does not provide those functions.

## Check before handoff

```sh
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --self-test
python3 prototype/shared/check.py --circuit C01
```

Replace C01 with your own group. The third command needs its real records. The first two exercise isolated fixtures only. A checker cannot infer an omitted musical function from a plan, decide whether a circuit is stable, verify the interpretation of a source, or qualify a proposed assembly. Independent review must trace the actual patch and changes through the diagram to the obligations, including unused paths, return currents, bypass, inactive states, startup and recovery.
