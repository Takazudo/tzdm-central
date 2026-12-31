"""Offline gate for the reviewed PCB views. No checkout or non-stdlib dependencies."""
import argparse
import json
import re
from collections import Counter
from importlib import import_module
from pathlib import Path
from tempfile import TemporaryDirectory

from prototype.index.build import RECEIPT, FRONTS, render
from prototype.shared.contract import decode, digest, require
from prototype.shared.groups import owned
from .source import ROOT, P001, TILED, inventory, sha, REGISTER

boards = import_module("prototype.board-tools.check")

HERE = Path(__file__).resolve().parent
PACK = "9263dd0e6eb6f611cb715e826babf851a2cbdcc8acb4ffef477005791bc1dffb"
PACKAGE = "5818bf5c7017eed7729250990e7b7dd8b38a323f3063406bb76af95ac192ce68"
PIN = "50c0b4ade712a6cbda04be6f52edb3fbbc8f4893"
BASE = "/prototype-pcb/v1/"
PUBLIC = ("mount.js", "viewer.css", "LICENSE.zfb.txt")
EVIDENCE = {"pcb": "synthetic-unrouted", "schematic": "output-passives",
            "parts": "mapped-instances", "checks": "software-only"}
TILE_EVIDENCE = {"pcb": "synthetic-routed", "schematic": "tile-passives",
                 "parts": "mapped-instances", "checks": "software-only"}
MODES = tuple(EVIDENCE)
GROUPS = ("B29", "B30", "B31", "B32", "B33", "B34")
# The six reviewed tile receipts. They hold the digest of every source and view.
TILE_LOCK = "f4167cbe2d3ae6fa23e7d393da47f324a0737a392337dba04a8b6c5dd92a25c7"
# Independent anchors from the reviewed readView replay. A replacement snapshot
# must be reviewed even if all of its generated receipts were updated together.
REPLAY = {
    "P001-Core": dict(
        manifest="e30138fadb965822b7d4ba81f88dd2a3fa15cf76657b79adcf8d5679ad2c9c45",
        view="1285e1dfa53a4a4fa4420574fa6ceeafe4f586683c15f423fa51acf8737c2bc5"),
    "P001-A": dict(
        manifest="e281693bc910d6360c66a094d89f5543b7b75abfb9f851a51d2347459dfc6d79",
        view="9690c5c78387589743c45a01d4c7013cbe61940329f62869f91a8cc810c45fa6"),
    "P001-B": dict(
        manifest="63f55973ffcbc8f10184dc5b14b22e62889be82fbd814e19024745f8751d3a72",
        view="aa1b4c26e7e0cc0b4a1f000793545829eff7f799abf57ab2f580b89135e388ff"),
}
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
                             manifest=REPLAY[key]["manifest"]), key + " wrong revision")
    board, = view["boards"]
    sheet, = view["sheets"]
    require(board["id"] == "candidate" and sheet["id"] == "outputs" and view["assembly"] is None
            and all(m["state"] == "missing" for m in board["models"]) and all(c["kind"] == "pad" for c in board["copper"]), key + " geometry")
    parts = {p["id"]: p for p in view["parts"]}
    require(len(parts) == len(view["parts"]) == len(source["parts"]) and set(sheet["parts"]) == parts.keys()
            and len(board["copper"]) == 2*len(parts), key + " modeled count")
    pads = {pad["id"]: pad for pad in board["copper"]}
    reverse = {r["part"]: r for r in view["reverse"]}
    require(len(pads) == len(board["copper"]) and len(reverse) == len(view["reverse"]) == len(parts)
            and reverse.keys() == parts.keys(), key + " reverse inventory")
    groups = {}
    for expected in source["parts"]:
        name = "send:" + expected["id"]
        part = parts[name]
        kind, land, member = (("capacitor", "c-chip", "C_Narrow") if expected["instance"].endswith(".fast")
                              else ("resistor", "r-chip", "R_Narrow"))
        require(part["value"] == expected["value"] and part["footprint"] == "ZudoSynthetic:" + member
                and part["board"] == board["id"] and part["circuit"] == revision["project"]
                and part["kind"] == part["symbol"] == kind and part["land"] == land, key + " " + name)
        pins, links = [], []
        for i, net in enumerate(expected["pins"]):
            number = str(i + 1)
            pin = f"pin:{name}:{kind}:{'ab'[i]}"
            pad = f"pad:candidate:{name}:{land}:{number}"
            signal = "send:" + net
            network = "net:candidate:" + signal
            pins.append(dict(id=pin, number=number, net=network, source=signal, signal="signal:" + signal))
            links.append(dict(pin=pin, pads=[pad]))
            require(pad in pads and pads[pad]["pin"] == pin and pads[pad]["net"] == network, key + " pad " + pad)
            groups.setdefault(network, []).append([pad])
        require(part["pins"] == pins and reverse[name] == dict(part=name, sheets=["outputs"], pins=links),
                key + " pins " + name)
    require(board["nets"] == [dict(id=net, groups=sorted(groups[net])) for net in sorted(groups)], key + " nets")
    require(sha(data) == REPLAY[key]["view"], key + " unreviewed snapshot")
    return dict(key=key, version=1, revision=revision, sha256=sha(data), board="board:candidate",
                instance=None, sheet="outputs", selected="send:ocv-limit", modes=list(MODES))


def tile_view(source, data):
    """The board tools verify the copper. Here the published bytes must be the same view."""
    key = source["key"]
    require(sha(data) == source["view"], key + " unreviewed tile view")
    view = decode(data.decode())
    revision = view["revision"]
    names = [name for name, _, _ in source["tiles"]]
    require(view["version"] == 1 and view["assembly"] is None and revision ==
            dict(project=key.lower(), sequence=0, epoch=0, manifest=source["revision"]), key + " tile revision")
    # The generator sorts boards by ID and keeps the sheets in the order of the map.
    require([b["id"] for b in view["boards"]] == sorted(names) and [s["id"] for s in view["sheets"]] == names,
            key + " tile names")
    kinds = Counter((p["board"], p["kind"] == "testpoint") for p in view["parts"])
    for name, parts, points in source["tiles"]:
        require((kinds[name, False], kinds[name, True]) == (parts, points), f"{key} {name} tile count")
    require(sum(kinds.values()) == sum(a + b for _, a, b in source["tiles"]) and
            any(p["id"] == source["selected"] for p in view["parts"]), key + " tile parts")
    return dict(key=key, version=1, revision=revision, sha256=sha(data), board="board:" + names[0],
                instance=None, sheet=names[0], selected=source["selected"], modes=list(MODES))


def tile_item(source):
    count = sum(parts for _, parts, _ in source["tiles"])
    omitted = source["fitted"] - count
    require(omitted == sum(source["excluded"].values()), source["key"] + " tile coverage")
    return dict(modeled=count, omitted=omitted, availability="pcb-partial",
                reasons=["passives-only", "other-parts-omitted", "synthetic-lands", "routed-tiles"],
                modes=list(MODES), coverage={mode: dict(modeled=count, omitted=omitted, evidence=label)
                                             for mode, label in TILE_EVIDENCE.items()},
                excluded=source["excluded"], tiles=source["tiles"])


def tile_text(source):
    count, points = (sum(t[i] for t in source["tiles"]) for i in (1, 2))
    return (f"{count} of {source['fitted']} parts on {len(source['tiles'])} routed tiles",
            f"Synthetic pads, placed and routed by hand. The {points} test points stand for pins of parts that are "
            "not drawn. Chips, jacks and controls omitted. No physical checks.")


def frame_bytes(config, title, summary, note, files):
    page = owned(HERE, "frame.html").read_text().replace("@KEY@", config["key"])
    page = page.replace("@TITLE@", title).replace("@SUMMARY@", summary).replace("@NOTE@", note)
    page = page.replace("@CSS@", sha(files[PACK + "/viewer.css"])).replace("@JS@", sha(files[PACK + "/mount.js"]))
    return page.replace("@PACK@", PACK).replace("@CONFIG@", encode(config).decode()).encode()


def candidate_frame(config, count, files):
    return frame_bytes(config, "Unverified output passives", f"{count} output passives",
                       "Unrouted candidate. Synthetic pads and placement. Active drivers, jacks and controls omitted. "
                       "No physical checks.", files)


def tile_frame(config, source, files):
    return frame_bytes(config, "Unverified PCB tiles", *tile_text(source), files)


def tile_folder(key):
    return ROOT / ("B" + f"{1 + (int(key[1:4]) - 1) // 5:02}")


def assemble(rows, candidates, tiled):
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
        if key in tiled:
            source = tiled[key]
            data = owned(tile_folder(key), key + "/view.json").read_bytes()
            config = tile_view(source, data)
            html = tile_frame(config, source, files)
            folder = sha(html) + "/"
            files[folder + "index.html"] = html
            files[folder + "view.json"] = data
            url = BASE + folder
            item.update(**tile_item(source), artifact=dict(**config, frame=url, snapshot=url + "view.json"))
        if key not in candidates:
            continue
        source = candidates[key]
        data = owned(HERE, "views/" + key + ".json").read_bytes()
        config = validate_view(source, receipt["candidates"][key], data)
        count = len(source["parts"])
        html = candidate_frame(config, count, files)
        folder = sha(html) + "/"
        files[folder + "index.html"] = html
        files[folder + "view.json"] = data
        url = BASE + folder
        coverage = {mode:dict(modeled=count, omitted=fitted-count, evidence=label)
                    for mode, label in EVIDENCE.items()}
        item.update(modeled=count, omitted=fitted-count, availability="pcb-partial",
                    reasons=["passives-only", "active-boundary-omitted", "synthetic-placement", "unrouted"],
                    modes=list(MODES), coverage=coverage, excluded=source["excluded"],
                    artifact=dict(**config, frame=url, snapshot=url + "view.json"))
    manifest = dict(version=1, upstream=PIN, pack=PACK, register=REGISTER, collection=receipt["collection"],
                    provenance=dict(source="proposal", geometry="synthetic", native="unverified",
                                    validation="readProject/compileProject/toView/readView on admitted snapshots"),
                    options=options)
    files["index.json"] = encode(manifest)
    return files


def bindings(files, rows, tiled):
    manifest = decode(files["index.json"].decode())
    require(manifest["version"] == 1 and manifest["pack"] == PACK and manifest["upstream"] == PIN
            and manifest["register"] == REGISTER and manifest["collection"] == digest(rows), "format or collection")
    options = manifest["options"]
    require([r["key"] for r in options] == [r["key"] for r in rows] and
            [r["key"] for r in options if r["artifact"]] == [*P001, *TILED], "option inventory")
    pack = assets()
    require(all(files.get(path) == data for path, data in pack.items()), "mixed viewer assets")
    reviewed = decode(owned(HERE, "receipt.json").read_text())["candidates"]
    for item, row in zip(options, rows):
        key = item["key"]
        require(item["availability"] in STATES and item["source"] == row["source"]
                and (item["study"], item["variant"]) == tuple(key.split("-"))
                and item["fitted"] == row["fitted"] == item["modeled"] + item["omitted"], key + " identity")
        if key in P001:
            candidate = reviewed[key]
            count = len(candidate["parts"])
            omitted = P001[key] - count
            require(item["modeled"] == count and item["omitted"] == omitted == sum(candidate["excluded"].values())
                    and item["excluded"] == candidate["excluded"] and item["availability"] == "pcb-partial"
                    and item["modes"] == list(MODES) and item["coverage"].keys() == EVIDENCE.keys()
                    and all(value == dict(modeled=count, omitted=omitted, evidence=EVIDENCE[mode])
                            for mode, value in item["coverage"].items()), key + " coverage")
            asset = item["artifact"]
            frame = asset["frame"]
            require(re.fullmatch(BASE + "[a-f0-9]{64}/", frame), key + " path")
            path = frame[len(BASE):]
            data = files[path + "view.json"]
            source = {k:v for k,v in candidate.items() if k not in ("view", "revision")}
            config = validate_view(source, candidate, data)
            html = candidate_frame(config, count, pack)
            require(asset == dict(**config, frame=frame, snapshot=frame + "view.json")
                    and path == sha(html) + "/" and files[path + "index.html"] == html, key + " binding")
        elif key in TILED:
            source, asset = tiled[key], item["artifact"]
            require(all(item[k] == v for k, v in tile_item(source).items()), key + " coverage")
            frame = asset["frame"]
            require(re.fullmatch(BASE + "[a-f0-9]{64}/", frame), key + " path")
            path = frame[len(BASE):]
            config = tile_view(source, files[path + "view.json"])
            html = tile_frame(config, source, pack)
            require(asset == dict(**config, frame=frame, snapshot=frame + "view.json")
                    and path == sha(html) + "/" and files[path + "index.html"] == html, key + " binding")
        else:
            require(item["availability"] == "not-yet-evaluated" and item["modes"] == [] and item["coverage"] == {}
                    and item["artifact"] is None and not item["modeled"], key + " unexpected admission")


def validate(files, rows, tiled):
    bindings(files, rows, tiled)
    # The browser checks the exact same bytes before trusting any option or URL.
    client = ROOT.parent / "doc/src/components/prototype/pcb.ts"
    require('const manifestHash = "' + sha(files["index.json"]) + '";' in client.read_text(), "client receipt")


def publish(target, files):
    root = target / "prototype-pcb"
    require(not target.is_symlink() and not root.is_symlink() and
            (not root.exists() or root.is_dir()), "unsafe destination")
    require(all(path == "index.json" or re.fullmatch(
        r"[a-f0-9]{64}/(index\.html|view\.json|mount\.js|viewer\.css|LICENSE\.zfb\.txt)", path)
        for path in files), "unsafe output path")
    expected = {root / "v1" / path: data for path, data in files.items()}
    directories = {file.parent for file in expected}
    # Finish the entire preflight before filling even one hole in a partial tree.
    for path in root.rglob("*"):
        require(not path.is_symlink(), "unsafe file")
        if path in directories:
            require(path.is_dir(), "invalid PCB directory")
        else:
            require(path in expected and path.is_file(), "unexpected PCB file")
            require(path.read_bytes() == expected[path], "conflicting PCB bytes " + path.name)
    for path, data in expected.items():
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as out:
                out.write(data)


def must_reject(check, message=""):
    try:
        check()
    except ValueError as error:
        if message in str(error):
            return
        raise
    raise AssertionError("accepted inconsistent PCB input: " + message)


def exercise(files, rows, tiled):
    # Exercise semantics independently of the final client hash. Re-encode each mutation.
    def reject(edit, message=""):
        value = decode(files["index.json"].decode())
        edit(value, value["options"])
        changed = {**files, "index.json": encode(value)}
        must_reject(lambda: bindings(changed, rows, tiled), message)

    reject(lambda v, o: v.update(version=2))
    reject(lambda v, o: o.pop())
    reject(lambda v, o: o.append(o[0]))
    reject(lambda v, o: o[1].update(source=o[0]["source"]))
    reject(lambda v, o: o[1].update(artifact=o[0]["artifact"]))
    reject(lambda v, o: o[0]["artifact"].update(frame=BASE+"../"))
    reject(lambda v, o: o[3].update(modes=["pcb"]))
    reject(lambda v, o: o[0].update(availability="complete"))
    reject(lambda v, o: o[2].update(variant="A"), "identity")
    reject(lambda v, o: o[2].update(modeled=11, omitted=185), "coverage")
    reject(lambda v, o: o[2]["coverage"]["pcb"].update(modeled=11, omitted=185), "coverage")
    for field, value in (("selected", "send:owrap-fast"), ("board", "board:other"),
                         ("sheet", "other"), ("instance", "instance:other"), ("modes", ["pcb", "parts"])):
        reject(lambda v, o: o[2]["artifact"].update({field: value}), "binding")
    wrong = [dict(rows[0], source=rows[1]["source"]), *rows[1:]]
    must_reject(lambda: bindings(files, wrong, tiled), "collection")

    key = "P001-B"
    receipt = decode(owned(HERE, "receipt.json").read_text())["candidates"][key]
    source = {k:v for k,v in receipt.items() if k not in ("view", "revision")}

    def rehash(edit, message):
        view = decode(owned(HERE, "views/" + key + ".json").read_text())
        edit(view)
        data = encode(view) + b"\n"
        updated = dict(receipt, view=sha(data), revision=view["revision"])
        must_reject(lambda: validate_view(source, updated, data), message)

    rehash(lambda v: v["boards"][0]["copper"][0].update(net="net:candidate:send:oenter-driver"), "pad ")
    rehash(lambda v: v["revision"].update(manifest="0"*64), "wrong revision")
    # Even a frame and manifest changed together at a fresh, matching address
    # must still describe the selected part from the approved configuration.
    changed = files.copy()
    manifest = decode(files["index.json"].decode())
    asset = manifest["options"][2]["artifact"]
    old = asset["frame"][len(BASE):]
    html = changed.pop(old + "index.html").replace(b"send:ocv-limit", b"send:owrap-fast")
    path = sha(html) + "/"
    changed[path + "index.html"] = html
    changed[path + "view.json"] = changed.pop(old + "view.json")
    asset.update(selected="send:owrap-fast", frame=BASE + path, snapshot=BASE + path + "view.json")
    changed["index.json"] = encode(manifest)
    must_reject(lambda: bindings(changed, rows, tiled), "binding")

    first = next(i for i, r in enumerate(rows) if r["key"] == TILED[0])
    require(rows[first + 1]["key"] == TILED[1], "tile order")
    reject(lambda v, o: o[first].update(modeled=o[first]["modeled"] + 1, omitted=o[first]["omitted"] - 1), "coverage")
    reject(lambda v, o: o[first]["tiles"][0].reverse(), "coverage")
    reject(lambda v, o: o[first]["excluded"].update(ic=0), "coverage")
    reject(lambda v, o: o[first].update(artifact=None), "inventory")
    reject(lambda v, o: o[first].update(artifact=o[first + 1]["artifact"]), "unreviewed tile view")
    for field, value in (("selected", tiled[TILED[1]]["selected"] + "x"), ("board", "board:out"), ("sheet", "out")):
        reject(lambda v, o: o[first]["artifact"].update({field: value}), "binding")
    source = tiled[TILED[0]]
    data = owned(tile_folder(TILED[0]), TILED[0] + "/view.json").read_bytes()

    def tile(edit, message):
        view = decode(data.decode())
        edit(view)
        changed = encode(view) + b"\n"
        must_reject(lambda: tile_view(dict(source, view=sha(changed)), changed), message)

    must_reject(lambda: tile_view(source, data + b" "), "unreviewed")
    tile(lambda v: v["revision"].update(manifest="0" * 64), "revision")
    tile(lambda v: v["boards"].reverse(), "names")
    tile(lambda v: v["parts"].pop(), "count")

    with TemporaryDirectory() as folder:
        target = Path(folder)
        publish(target, files)
        publish(target, files)
        base = target / "prototype-pcb/v1"
        missing = base / PACK / "mount.js"
        missing.unlink()
        snapshot = sorted(base.glob("*/view.json"))[-1]
        snapshot.write_bytes(b"conflict")
        must_reject(lambda: publish(target, files), "conflicting")
        require(snapshot.read_bytes() == b"conflict" and not missing.exists(), "partial overwrite")
        snapshot.unlink()
        snapshot.symlink_to(base / "index.json")
        must_reject(lambda: publish(target, files), "unsafe file")
        snapshot.unlink()
        (base / "unexpected").mkdir()
        must_reject(lambda: publish(target, files), "unexpected")
        require(not missing.exists(), "partial publication")
    print("Rejected rehashed pad/revision, stale bindings, conflicting bytes, symlink and unexpected directory")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--all", action="store_true")
    action.add_argument("--output", type=Path)
    args = parser.parse_args()
    # Every original option asset remains byte-identical to the 170-study catalog.
    original = [line for line in RECEIPT.read_bytes().splitlines(keepends=True)
                if b"P001" <= line[66:70] <= b"P170"]
    require(len(original) == 5100 and sha(b"".join(original)) ==
            "9e0cd1faac892446f5ee77d564dc72a10cb5bca03459ad39e5836368b9f60560", "historical option downloads")
    require(sha(RECEIPT.read_bytes()) == "1f4db5df42cce9f6c293d1a756dbd7f517d60bb7d0d2cb68c0cfd54bed8ab97f"
            and sha(FRONTS.read_bytes()) == "97fbae31ff89f6e19e2f6e6bd09ce974b6aea727a2b952c1b60351aa32816974",
            "review original download changes")
    rows, candidates, tiled = inventory()
    require(digest({g: sha(owned(ROOT / g, "receipt.json").read_bytes()) for g in GROUPS}) == TILE_LOCK,
            "review the tile receipts")
    for group in GROUPS:
        boards.check_group(group)
    files = assemble(rows, candidates, tiled)
    sizes = list(map(len, files.values()))
    print("PCB manifest", sha(files["index.json"]), len(files), "files", max(sizes), "max", sum(sizes), "total")
    # A page loads the manifest. A frame and its view load only after a click on that version.
    require(len(files) == 10 + 2*len(TILED) and max(sizes) < 250_000 and sum(sizes) < 14_000_000, "review PCB budget")
    validate(files, rows, tiled)
    if args.all:
        exercise(files, rows, tiled)
        with TemporaryDirectory() as folder:
            content, hashes = render(Path(folder))
            require(hashes == (RECEIPT.read_text(), FRONTS.read_text()) and
                    all("prototype/p%03d" % i in content for i in range(1, 261)), "site inventory")
    else:
        publish(args.output, files)
    drawn = sum(parts for s in tiled.values() for _, parts, _ in s["tiles"])
    print("PCB evidence boundary · 170 studies, 27 families, 510 options, 5917 controls, 1020 fronts, 4080 drawings, 170 routes")
    print("P001 Core 9/172, A 9/188, B 12/196. Unrouted. 417 options pending. Hardware NOT RUN.")
    print(f"P141 to P170: {sum(len(s['tiles']) for s in tiled.values())} routed tiles, "
          f"{drawn}/{sum(s['fitted'] for s in tiled.values())} parts. Hardware NOT RUN.")


if __name__ == "__main__":
    main()
