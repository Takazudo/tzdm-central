"""Compare a proposal's words with its own panel and the two sibling panels."""
import re


def check_option(row, ids):
    key = row["key"]
    fitted = {ref[1:] for ref in ids[key]["controls"]}
    others = {ref[1:] for v in ("Core", "A", "B") for ref in ids[key[:5]+v]["controls"]}
    texts = dict(row["behavior"], patch=row["patch"], **row["experiment"])
    for control in row["controls"]:
        label = control["id"]
        texts[label+" normal"] = control["normal"]
        texts[label+" function"] = control["function"]
    for name, sentence in texts.items():
        unavailable = (others - fitted).intersection(re.findall(r"\b[A-Z][A-Z0-9]*\b", sentence))
        if unavailable:
            raise ValueError(f"{key} {name} names absent {sorted(unavailable)}")
    for control in row["controls"]:
        if control["id"].startswith("o") and control["normal"] != "TN open, " + row["behavior"]["inactive"]:
            raise ValueError(f"{key} mismatched inactive output")


def exercise(rows, ids, refuse):
    mutations = 0
    for row in rows:
        check_option(row, ids)
        key = row["key"]
        fitted = ids[key]["controls"]
        for version in ("A", "B"):
            for extra in ids[key[:5]+version]["delta"]["add"]:
                if extra in fitted:
                    continue
                for name in ("inactive", "simultaneous"):
                    bad = dict(row, behavior={**row["behavior"], name: "Latch "+extra[1:]+" first."})
                    if name == "inactive":
                        # Even consistent state and jack text must reject an unfitted legend.
                        bad["controls"] = [
                            dict(c, normal="TN open, " + bad["behavior"]["inactive"])
                            if c["id"].startswith("o") else c for c in row["controls"]
                        ]
                    refuse(lambda: check_option(bad, ids))
                    mutations += 1
                controls = [dict(c) for c in row["controls"]]
                output = next(c for c in controls if c["id"].startswith("o"))
                output["normal"] += " on "+extra[1:]
                refuse(lambda: check_option(dict(row, controls=controls), ids))
                mutations += 1
    assert mutations == 120
    print("PASS 15 independent option states and", mutations, "rejected state or jack mutations")
