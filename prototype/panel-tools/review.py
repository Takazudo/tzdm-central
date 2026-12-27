"""Make a local comparison with the unchanged 3U viewer references."""
import argparse
import importlib
import json
import re
import sys
from functools import partial
from html import escape
from xml.etree import ElementTree
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / "doc/dist"
sys.path.insert(0, str(ROOT))
example = importlib.import_module("prototype.panel-tools.examples").example
rendering = importlib.import_module("prototype.panel-tools.render")
from prototype.shared.groups import owned
from prototype.shared.contract import decode

PILOTS = ("P001", "P061", "P106", "P130")
VIEWS = ("visual_evidence", "cut", "plugged", "print")


def collect(output, design_dir=None):
    output.mkdir(mode=0o700)
    manifest = {}
    warnings = {}
    if design_dir:
        designs = decode(owned(design_dir, "records.json").read_text())
        if not 1 <= len(designs) <= 15:
            raise ValueError("use one validated group")
        for design in designs:
            key = design["key"]
            if not re.fullmatch(r"P\d{3}-(Core|A|B)", key):
                raise ValueError("bad design key")
            for layout in design["layouts"]:
                if layout["id"] not in ("Compact", "Play"):
                    raise ValueError("bad layout")
                files = {v: owned(design_dir, layout[v]).read_text() for v in VIEWS}
                warnings[key+"-"+layout["id"]] = save(output, manifest, key, layout["id"], files)
    else:
        for study in PILOTS:
            for version in ("Core", "A", "B"):
                key = study+"-"+version
                for layout in ("Compact", "Play"):
                    c, _, hp, points, intent = example(key, layout == "Play")
                    _, files = rendering.render(c, hp, points, intent)
                    warnings[key+"-"+layout] = save(output, manifest, key, layout, files)
    (output/"hashes.json").write_text(json.dumps(manifest, indent=2)+"\n")
    (output/"index.html").write_text(page(warnings, not design_dir), encoding="utf-8")


def save(output, manifest, key, layout, files):
    name = key+"-"+layout
    manifest[name] = rendering.hashes(files)
    for view, text in files.items():
        (output/f"{name}-{view}.svg").write_bytes(text.encode())
    desc = ElementTree.fromstring(files["plugged"]).find(".//*[@id='cable-warning']")
    if desc is None:
        raise ValueError(f"{name}: regenerate plugged view with label visibility diagnostics")
    warning = desc.text or ""
    print(name, manifest[name]["visual_evidence"], warning, flush=True)
    return warning


def page(warnings, synthetic):
    built = (DIST/"docs/panels/index.html").read_text()
    styles = re.findall(r'<link href=[^>]+ rel=stylesheet>', built)
    tokens = [s for s in re.findall(r"<style>.*?</style>", built, re.S) if "--zd-fg" in s]
    if not styles or not tokens:
        raise ValueError("build the Graphite reference first")
    refs = json.loads((ROOT/"doc/src/components/panels.json").read_text())
    options = "".join(
        f'<option data-compact="{escape(warnings[key+"-Compact"])}" '
        f'data-play="{escape(warnings[key+"-Play"])}">{key}</option>'
        for key in (name.removesuffix("-Compact") for name in warnings if name.endswith("-Compact")))
    reference = "".join(f'<figure><figcaption>{r["module"][5:].upper()}</figcaption>'
                        f'<img src="/panels/{r["id"]}.svg" alt="{r["id"]}"></figure>'
                        for r in refs if r["units"] == 3)
    return (Path(__file__).with_name("review.html").read_text()
            .replace("<!--styles-->", "".join(tokens+styles)).replace("<!--options-->", options)
            .replace("<!--references-->", reference)
            .replace("<!--scope-->", "Synthetic fixtures" if synthetic else "Proposals"))


def serve(output, port):
    class Handler(SimpleHTTPRequestHandler):
        def translate_path(self, path):
            url = urlsplit(path).path
            if url.startswith("/compare/"):
                file = url.removeprefix("/compare/") or "index.html"
                if re.fullmatch(r"[A-Za-z0-9_.-]+\.(html|svg|json)", file):
                    return str(output/file)
            return super().translate_path(path)

        def list_directory(self, path):
            self.send_error(404)

    server = ThreadingHTTPServer(("127.0.0.1", port), partial(Handler, directory=str(DIST)))
    print(f"http://127.0.0.1:{port}/compare/", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="fresh scratch directory")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--design-dir", type=Path, help="one previously validated D group")
    mode.add_argument("--serve", type=int, help="serve existing comparison on this loopback port")
    args = parser.parse_args()
    if args.serve:
        serve(args.output, args.serve)
    else:
        collect(args.output, args.design_dir)
