"""Private build input. Run from the repository root with python3 -B -m software.trials.source.catalogue."""
import csv
import hashlib
import json
from pathlib import Path

from prototype.shared.contract import catalog, decode, digest, require, unique

REVISION = "064c6d5260f7850a5fb2b4190850dda1d98925ce"
SOURCE = Path(__file__).resolve().parents[3] / "prototype"
BLOB = f"https://github.com/Takazudo/tzdm-central/blob/{REVISION}/prototype/"
OPTIONS = ("Core", "A", "B")
STUDIES = tuple(f"P{n:03}" for n in range(1, 131))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def keyed(rows, field, where):
    unique((r[field] for r in rows), where)
    return {r[field]: r for r in rows}


def records(root, group, expected):
    rows = decode((root / group / "records.json").read_text(encoding="utf8"))
    result = keyed(rows, "key", group)
    require(list(result) == expected, group + " record sequence")
    return result


def instrument(root, study, option, identity, circuit, design, choice, picks):
    sid = study["id"]
    key = f"{sid}-{option}"
    group = f"{1 + (int(sid[1:]) - 1) // 5:02}"
    cg, dg = "C" + group, "D" + group
    require((identity["circuit_group"], identity["design_group"]) == (cg, dg), key + " group")
    for row in (identity, circuit, design):
        require(row["key"] == key and row["family"] == study["family"], key + " identity")
    for row in (circuit, design):
        require(row["scope"] == "proposal" and row["hold"] is True and
                row["tests"] == "NOT RUN", key + " scope")
    circuit_hash = digest(circuit)
    require(design["circuit_sha256"] == circuit_hash, key + " circuit join")

    # Both options start from the original Core, including its authored order.
    delta = study[option] if option != "Core" else {"add": [], "remove": []}
    order = [i for i in study["Core"] if i not in delta["remove"]] + delta["add"]
    require(order == identity["controls"] and delta == identity["delta"] == circuit["delta"],
            key + " Core delta")
    controls = [c["id"] for c in circuit["controls"]]
    supplements = [c["id"] for c in circuit["supplemental"]]
    require(set(controls) == set(order), key + " control IDs")
    fitted = unique(controls + supplements, key)
    require([l["id"] for l in design["layouts"]] == ["Compact", "Play"], key + " fronts")
    fronts = []
    for layout in design["layouts"]:
        variant = layout["id"]
        front = f"{key}-{variant}"
        placement = [p["control"] for p in layout["parts"]]
        require(unique(placement, front) == fitted, front + " control coverage")
        drawing = f"{key}/{variant}-visual_evidence.svg"
        require(layout["visual_evidence"] == drawing, front + " source")
        fronts.append(dict(id=front, hp=layout["hp"], order=placement,
                           sha256=sha(root / dg / drawing),
                           link=f"/prototype-data/{front}-visual_evidence.svg",
                           viewer=f"/docs/prototype/panels/?front={front}"))

    analysis, guide = f"{cg}/{key}.md", f"{dg}/{key}/README.md"
    return dict(key=key, study=sid, variant=option, family=study["family"], name=study["name"],
                revision=REVISION, scope=circuit["scope"], hold=circuit["hold"],
                tests=circuit["tests"], capabilities={"playback": False},
                circuit=dict(source=BLOB + cg + "/records.json", sha256=circuit_hash),
                design=dict(source=BLOB + dg + "/records.json", sha256=digest(design),
                            circuitSha256=design["circuit_sha256"], selected=design["selected"]),
                playing=dict(source=BLOB + analysis, sha256=sha(root / analysis),
                             behaviorSha256=digest(circuit["behavior"]),
                             states={c["id"]: c["states"] for c in
                                     circuit["controls"] + circuit["supplemental"] if c["states"]}),
                guide=dict(source=BLOB + guide, sha256=sha(root / guide)),
                link=f"/docs/prototype/{sid.lower()}/?variant={option}",
                delta=delta, order=order, circuitOrder=controls, supplements=supplements,
                fronts=fronts, decision=choice[option], reason=choice["reason" + option],
                picks=picks.get(key, []))


def drift_report(register, names, identities):
    require(list(register) == list(names) and tuple(names)[:130] == STUDIES, "study sequence")
    allowed = {f"{sid}-{variant}" for sid in STUDIES for variant in OPTIONS}
    require(allowed <= identities.keys(), "missing instrument")
    return dict(excludedStudies=list(names)[130:],
                excludedInstruments=sorted(identities.keys() - allowed))


def project():
    names, identities = catalog()
    register = keyed([decode(line) for line in
                      (SOURCE / "shared/instruments.jsonl").read_bytes().splitlines()], "id", "register")
    with (SOURCE / "curation/choices.tsv").open(encoding="utf8", newline="") as file:
        reader = csv.DictReader(file, delimiter="\t")
        unique(reader.fieldnames, "choices columns")
        choices = keyed(list(reader), "id", "choices")
    sets = decode((SOURCE / "curation/sets.json").read_text(encoding="utf8"))
    picks = {}
    for group in sets:
        for index, key in enumerate(group["choices"]):
            picks.setdefault(key, []).append(dict(set=group["id"], index=index))
    drift = drift_report(register, names, identities)
    pins = decode(Path(__file__).with_name("pins.json").read_text())
    result = []
    for start in range(0, 130, 5):
        group = f"{1 + start // 5:02}"
        expected = [f"{sid}-{v}" for sid in STUDIES[start:start + 5] for v in OPTIONS]
        circuits = records(SOURCE, "C" + group, expected)
        designs = records(SOURCE, "D" + group, expected)
        for key in expected:
            sid, option = key.split("-")
            row = instrument(SOURCE, register[sid], option, identities[key], circuits[key],
                             designs[key], choices[sid], picks)
            receipt = [register[sid], choices[sid], row["circuit"]["sha256"], row["design"]["sha256"],
                       row["playing"]["sha256"], row["guide"]["sha256"],
                       [front["sha256"] for front in row["fronts"]], row["picks"]]
            require(digest(receipt) == pins[key], key + " unreviewed source drift")
            result.append(row)
    counts = dict(studies=len({r["study"] for r in result}), independentInstruments=len(result),
                  physicalLayouts=sum(len(r["fronts"]) for r in result))
    require(counts == dict(studies=130, independentInstruments=390, physicalLayouts=780), "counts")
    return dict(counts=counts, instruments=result, drift=drift)


if __name__ == "__main__":
    print(json.dumps(project(), ensure_ascii=False, separators=(",", ":")))
