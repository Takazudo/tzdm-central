"""Offline Prototype v1 plugin and builders. Load using runpy.run_path."""
import csv
import io
import json
from pathlib import Path
from runpy import run_path

from prototype.shared.circuits import by_id, check_population, check_sources
from prototype.shared.contract import decode, require, typed, unique
from prototype.shared.groups import owned
from prototype.shared.schema import Circuit, Design, Population, Source

recipes = run_path(str(Path(__file__).with_name("recipes.py")))


candidate = recipes["ev"]["candidate"]
screen = recipes["ev"]["screen"]


def expand(plan, boards, csv_path):
    try:
        return recipes["expand"](plan, boards, csv_path)
    except (TypeError, AttributeError, KeyError, IndexError, OverflowError) as exc:
        raise ValueError(f"invalid recipe data: {exc}") from exc


def expanded_csv(row):
    """One row per physical obligation. Group quantity is never a multiplier."""
    pop = row["population"]
    needs = by_id(pop["needs"], "need")
    allocations = {x["instance"]: x for x in pop["channels"]}
    controls = {x["instance"]: x["id"] for x in row["controls"] + row["supplemental"]}
    sources = by_id(row["sources"], "source")
    buf = io.StringIO(newline="")
    writer = csv.writer(buf, lineterminator="\n")
    fields = ("board_role", "description", "value_spec", "tolerance", "rating", "package",
              "suffix", "manufacturer", "mpn", "supplier", "order_code", "assembly", "rationale")
    writer.writerow(["key", "instance", "line", "group_qty", "block", "role", "kind", "terminals",
                     "control", *fields, "channels", "evidence", "gaps", "hold", "hardware_tests"])
    for line in pop["lines"]:
        for ref in line["instances"]:
            part = needs[ref]
            details = [allocations.get(ref), [sources[s] for s in line["evidence"]], line["gaps"]]
            writer.writerow([row["key"], ref, line["id"], line["qty"], part["block"], part["role"],
                             part["kind"], part["terminals"], controls.get(ref), *(line[k] for k in fields),
                             *(json.dumps(v, ensure_ascii=False, sort_keys=True) for v in details),
                             row["hold"], row["tests"]])
    return buf.getvalue()


def table(row):
    """Human-readable grouped register. Detailed evidence is in the expanded CSV."""
    def cells(values):
        return "| " + " | ".join(str(x or "open").replace("|", "&#124;").replace("\n", " ")
                                  for x in values) + " |"
    out = ["## " + row["key"] + " · proposed population", "",
           "Physical hold. Hardware tests NOT RUN. One instrument, either front.", "",
           cells(["Board", "Role", "Value", "Tolerance", "Rating", "Manufacturer", "MPN", "Package",
                  "Code", "Route", "Qty", "Instances", "Open fields"]), "|" + "---|"*13]
    for line in row["population"]["lines"]:
        out.append(cells([*(line[k] for k in ("board_role", "description", "value_spec", "tolerance",
                                             "rating", "manufacturer", "mpn", "package", "order_code",
                                             "assembly", "qty")), ", ".join(line["instances"]),
                          ", ".join(g["field"] for g in line["gaps"]) or "source reviewed"]))
    out.extend(["", "Proposed fitted total " + str(row["population"]["fitted"]), ""])
    for x in row["population"]["extras"]:
        out.append(f"- Separate {x['category']} · {x['qty']} × {x['description']}")
    return "\n".join(out) + "\n"


def reconcile(row, plan):
    """Reconstruct from independent obligations. F has already checked the whole circuit."""
    pop = row["population"]
    typed(pop, Population, "population")
    blocks = by_id(row["diagram"]["blocks"], "block")
    boards = {k: b["board"] for k, b in blocks.items()}
    expected = expand(plan, boards, pop["csv"])
    recipes["check_crossings"](plan, boards, row["diagram"]["edges"])
    controls = row["controls"] + row["supplemental"]
    by_id(controls, "controls")
    front = {c["id"]: c["instance"] for c in controls}
    require(front == expected["front"], "control physical assignment")
    require({c["id"]: c["normal"] for c in controls if c["role"] == "input"} ==
            expected["normals"], "empty input normal")
    if (any(c["recipe"] == "processor" for c in plan["calls"]) or
            any(x.get("programming") is not None for x in plan["local"])):
        require(row["behavior"]["processing"], "processor requirements")
    needs = by_id(pop["needs"], "needs")
    for c in controls:
        require(needs[c["instance"]]["role"] == c["role"], c["id"] + ": mismatched role")
    check_population(pop, blocks, needs, {v: k for k, v in front.items()})
    typed(row["sources"], list[Source], "sources")
    check_sources(row["sources"], pop["lines"])
    src = by_id(row["sources"], "sources")
    for line in pop["lines"]:
        recipes["ev"]["evidence"](line, [src[k] for k in line["evidence"]])
    for key in ("needs", "channels", "lines", "links", "extras", "sources"):
        actual, wanted = (row, expected) if key == "sources" else (pop, expected["population"])
        field = "instance" if key == "channels" else "id"
        unique((x[field] for x in actual[key]), key)
        index = {x[field]: x for x in actual[key]}
        for item in wanted[key]:
            ref = item[field]
            require(index.pop(ref, None) == item, key + ": missing or changed " + ref)
        require(not index, f"{key}: extra {list(index)}")


def validate_group(directory: Path, circuits: list[Circuit], designs: list[Design]) -> None:
    require(not designs and circuits, "circuit group expected")
    plans = decode(owned(directory, "recipes.json").read_text(encoding="utf-8"))
    require(type(plans) is dict and plans.keys() == unique((c["key"] for c in circuits), "key"),
            "recipe keys differ from circuit keys")
    for row in circuits:
        key = row["key"]
        try:
            reconcile(row, plans[key])
            path = owned(directory, row["population"]["csv"])
            require(path.read_text(encoding="utf-8") == expanded_csv(row), "expanded CSV drift")
        except (ValueError, KeyError, TypeError, AttributeError, IndexError) as exc:
            raise ValueError(f"{key}: {exc}") from exc
