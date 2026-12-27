"""Build a full, disposable Graphite site with just the two reviewed pilot groups."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from prototype.site.compiler import compile_site
from prototype.site.check import check_outputs
from prototype.site.register import register, register_assets


def copy_site(destination):
    if destination.resolve().is_relative_to(ROOT):
        raise ValueError("choose a fresh directory outside the checkout")
    files = subprocess.check_output(["git", "ls-files", "-z", "--cached", "--", "."], cwd=ROOT)
    destination.mkdir()
    files += subprocess.check_output(["git", "ls-files", "-z", "--others", "--exclude-standard",
                                      "--", "prototype/site", "doc/src/components/prototype",
                                      "doc/src/styles/prototype.css", "scripts/prototype-ui.mjs"], cwd=ROOT)
    for name in files.decode().split("\0"):
        if not name:
            continue
        source = ROOT / name
        if source.is_symlink():
            raise ValueError(f"unexpected symlink: {name}")
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    subprocess.run(["pnpm", "install", "--offline", "--frozen-lockfile"], cwd=destination, check=True)
    register(destination / "doc")


def preview(destination):
    copy_site(destination)
    keys = compile_site(destination / "doc", pilots=True)
    register_assets(destination / "doc", keys)
    for task in ("check", "build", "check:site"):
        subprocess.run(["pnpm", task], cwd=destination, check=True)
    check_outputs(destination / "doc/dist", keys)
    subprocess.run(["node", "scripts/prototype-ui.mjs", "--pilots", "--dist",
                    str(destination / "doc/dist")], cwd=ROOT, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pilots", required=True, action="store_true")
    parser.add_argument("--out", type=Path, help="keep the copy in a new external directory for inspection")
    args = parser.parse_args()
    if args.out:
        preview(args.out.resolve())
    else:
        with tempfile.TemporaryDirectory() as temp:
            preview(Path(temp) / "review")
