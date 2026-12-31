"""Offline gate for the reviewed W1 projections. No checkout or non-stdlib dependencies."""
import argparse
import json
import re
from pathlib import Path
from tempfile import TemporaryDirectory

from prototype.index.build import RECEIPT, FRONTS, render
from prototype.shared.contract import decode, digest, require, unique, LOCK
from prototype.shared.groups import owned
from .source import ROOT, P001, inventory, sha

HERE = Path(__file__).resolve().parent
PACK = "9263dd0e6eb6f611cb715e826babf851a2cbdcc8acb4ffef477005791bc1dffb"
PACKAGE = "5818bf5c7017eed7729250990e7b7dd8b38a323f3063406bb76af95ac192ce68"
PIN = "50c0b4ade712a6cbda04be6f52edb3fbbc8f4893"
BASE = "/prototype-pcb/v1/"
PUBLIC = ("mount.js", "viewer.css", "LICENSE.zfb.txt")
MODES = ("pcb", "schematic", "parts", "checks")
STATES = {"pcb-partial", "schematic-only", "missing-source", "unsupported",
          "not-yet-evaluated", "invalid", "complete"}


def encode(value):
    return json.dumps(value, separators=(",", ":"), allow_nan=False).encode()


def assets():
    folder = HERE / "viewer"
    require({p.name for p in folder.iterdir()} == {*PUBLIC, "assets.json", "package.json"}, "viewer files")
    index = owned(folder, "assets.json").read_bytes()
    require(sha(index) == PACK and sha(owned(folder, "package.json").read_bytes()) == PACKAGE, "pack pin")
    files = {}
    for name in PUBLIC:
        data = owned(folder, name).read_bytes()
        require(dict(bytes=len(data), sha256=sha(data)) == decode(index.decode())["assets"][name], name)
        files[PACK + "/" + name] = data
    return files


def validate_view(source, receipt, data):
    key = source["key"]
    require(receipt == dict(**source, view=sha(data), revision=receipt["revision"]), key + " stale receipt")
    view = decode(data.decode())
    revision = view["revision"]
    require(view["version"] == 1 and receipt["revision"] == revision and
            revision == dict(project=key.lower() + "-unrouted", sequence=0, epoch=0,
                             manifest=revision["manifest"]) and re.fullmatch("[a-f0-9]{64}", revision["manifest"]),
            key + " wrong view")
    board, = view["boards"]
    sheet, = view["sheets"]
    require(board["id"] == "candidate" and sheet["id"] == "outputs" and view["assembly"] is None
            and all(m["state"] == "missing" for m in board["models"]) and all(c["kind"] == "pad" for c in board["copper"]), key + " geometry")
    parts = {p["id"]: p for p in view["parts"]}
    require(len(parts) == len(view["parts"]) == len(source["parts"]) and set(sheet["parts"]) == parts.keys()
            and len(board["copper"]) == 2*len(parts), key + " modeled count")
    for expected in source["parts"]:
        part = parts["send:" + expected["id"]]
        member = "C_Narrow" if expected["instance"].endswith(".fast") else "R_Narrow"
        require(part["value"] == expected["value"] and part["footprint"] == "ZudoSynthetic:" + member and
                [(p["number"], p["net"]) for p in part["pins"]] ==
                [(str(i), "net:candidate:send:" + net) for i, net in enumerate(expected["pins"], 1)],
                key + " " + expected["id"])
    return dict(key=key, version=1, revision=revision, sha256=sha(data), board="board:candidate",
                instance=None, sheet="outputs", selected="send:ocv-limit", modes=list(MODES))


def assemble(rows, candidates):
    receipt = decode(owned(HERE, "receipt.json").read_text())
    require(digest(rows) == receipt["collection"] and receipt["candidates"].keys() == P001.keys(), "stale inventory")
    require({p.name for p in (HERE / "views").iterdir()} == {k+".json" for k in P001}, "snapshot inventory")
    files = assets()
    options = []
    for row in rows:
        key, fitted = row["key"], row["fitted"]
        item = dict(key=key, study=key[:4], variant=key[5:], source=row["source"], fitted=fitted,
                    modeled=0, omitted=fitted, availability="not-yet-evaluated", reasons=["review-pending"],
                    modes=[], coverage={}, artifact=None)
        options.append(item)
        if key not in candidates:
            continue
        source = candidates[key]
        data = owned(HERE, "views/" + key + ".json").read_bytes()
        config = validate_view(source, receipt["candidates"][key], data)
        count = len(source["parts"])
        page = owned(HERE, "frame.html").read_text().replace("@KEY@", key).replace("@COUNT@", str(count))
        html = page.replace("@PACK@", PACK).replace("@CONFIG@", encode(config).decode()).encode()
        folder = sha(html) + "/"
        files[folder + "index.html"] = html
        files[folder + "view.json"] = data
        url = BASE + folder
        coverage = {mode:dict(modeled=count, omitted=fitted-count, evidence=label)
                    for mode, label in zip(MODES, ("synthetic-unrouted", "output-passives",
                                                    "mapped-instances", "software-only"))}
        item.update(modeled=count, omitted=fitted-count, availability="pcb-partial",
                    reasons=["passives-only", "active-boundary-omitted", "synthetic-placement", "unrouted"],
                    modes=list(MODES), coverage=coverage, excluded=source["excluded"],
                    artifact=dict(**config, frame=url, snapshot=url + "view.json"))
    manifest = dict(version=1, upstream=PIN, pack=PACK, register=LOCK, collection=receipt["collection"],
                    provenance=dict(source="proposal", geometry="synthetic", native="unverified",
                                    validation="readProject/compileProject/toView/readView on admitted snapshots"),
                    options=options)
    files["index.json"] = encode(manifest)
    return files


def validate(files, rows):
    manifest = decode(files["index.json"].decode())
    require(manifest["version"] == 1 and manifest["pack"] == PACK and manifest["upstream"] == PIN, "format")
    options = manifest["options"]
    require([r["key"] for r in options] == [r["key"] for r in rows] and
            [r["key"] for r in options if r["artifact"]] == list(P001), "option inventory")
    for item, row in zip(options, rows):
        key = item["key"]
        require(item["availability"] in STATES and item["source"] == row["source"]
                and item["fitted"] == row["fitted"] == item["modeled"] + item["omitted"], key)
        if key in P001:
            asset = item["artifact"]
            frame = asset["frame"]
            require(re.fullmatch(BASE + "[a-f0-9]{64}/", frame) and asset["snapshot"] == frame + "view.json"
                    and asset["key"] == key and asset["modes"] == item["modes"] == list(MODES)
                    and item["availability"] == "pcb-partial", key + " binding")
            path = frame[len(BASE):]
            require(sha(files[path+"index.html"]) + "/" == path and sha(files[path+"view.json"]) == asset["sha256"],
                    key + " integrity")
        else:
            require(item["availability"] == "not-yet-evaluated" and not item["modes"] and
                    item["artifact"] is None and not item["modeled"], key + " unexpected admission")
    # The browser checks the exact same bytes before trusting any option or URL.
    client = ROOT.parent / "doc/src/components/prototype/pcb.ts"
    require('const manifestHash = "' + sha(files["index.json"]) + '";' in client.read_text(), "client receipt")


def exercise(files, rows):
    import copy
    def reject(edit):
        changed = files.copy()
        value = decode(files["index.json"].decode())
        edit(value, value["options"])
        changed["index.json"] = encode(value)
        try:
            validate(changed, rows)
        except ValueError:
            return
        raise AssertionError("accepted changed manifest")
    reject(lambda v, o: v.update(version=2))
    reject(lambda v, o: o.pop())
    reject(lambda v, o: o.append(o[0]))
    reject(lambda v, o: o[1].update(source=o[0]["source"]))
    reject(lambda v, o: o[1].update(artifact=o[0]["artifact"]))
    reject(lambda v, o: o[0]["artifact"].update(frame=BASE+"../"))
    reject(lambda v, o: o[3].update(modes=["pcb"]))
    reject(lambda v, o: o[0].update(availability="complete"))
    wrong = copy.copy(rows)
    wrong[0] = dict(rows[0], source=rows[1]["source"])
    try:
        validate(files, wrong)
    except ValueError:
        return
    raise AssertionError("accepted stale source")


def publish(target, files):
    root = target / "prototype-pcb"
    require(not root.is_symlink(), "unsafe destination")
    for path, data in files.items():
        file = root / "v1" / path
        require(not any(p.is_symlink() for p in (file, file.parent, root/"v1")), "unsafe file")
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(data)
    require({str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()} == {"v1/"+p for p in files},
            "unexpected PCB files")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--all", action="store_true")
    action.add_argument("--output", type=Path)
    args = parser.parse_args()
    require(sha(RECEIPT.read_bytes()) == "f7ba3729b377753bd527330882680c5336e30e482523106213803fe54a383996"
            and sha(FRONTS.read_bytes()) == "b091248db5ab8f8b342d6deba5560d17faf042526d7e75ade4c4fdfb199a994f",
            "review original download changes")
    rows, candidates = inventory()
    files = assemble(rows, candidates)
    sizes = list(map(len, files.values()))
    print("PCB manifest", sha(files["index.json"]), len(files), "files", max(sizes), "max", sum(sizes), "total")
    require(len(files) == 10 and max(sizes) < 250_000 and sum(sizes) < 500_000, "review W1 budget")
    validate(files, rows)
    if args.all:
        exercise(files, rows)
        with TemporaryDirectory() as folder:
            content, hashes = render(Path(folder))
            require(hashes == (RECEIPT.read_text(), FRONTS.read_text()) and
                    all("prototype/p%03d" % i in content for i in range(1, 141)), "site inventory")
    else:
        publish(args.output, files)
    print("140 studies, 22 families, 420 options, 5086 controls, 840 fronts, 3360 drawings, 140 routes")
    print("P001 Core 9/172, A 9/188, B 12/196. Unrouted. 417 options pending. Hardware NOT RUN.")


if __name__ == "__main__":
    main()
