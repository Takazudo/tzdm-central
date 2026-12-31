"""Run the Prototype contract with Python 3.10+ and no network."""
import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    sys.path.insert(0, str(ROOT.parent))

from prototype.shared.contract import GROUPS, catalog, require
from prototype.shared.groups import load_all, load_group, owned


def require_manifests(root):
    """Report absent inputs before replaying any panel geometry."""
    for group in GROUPS:
        for kind in ("C", "D"):
            owned(root, f"{kind}{group}/records.json")


def export(destination, rows):
    path = destination.resolve()
    require(not destination.is_symlink() and ROOT.parent not in path.parents and
            not any((p / ".git").is_file() or (p / ".git/HEAD").is_file()
                    for p in path.parents), "export outside Git only")
    data = json.dumps(rows, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600),
                   "w", encoding="utf-8") as f:
        f.write(data + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--self-test", action="store_true", help="synthetic fixtures only")
    modes.add_argument("--circuit", metavar="C01")
    modes.add_argument("--design", metavar="D01")
    modes.add_argument("--all", action="store_true", help=f"require all {len(GROUPS)} real pairs")
    parser.add_argument("--export", type=Path, help="new private JSON outside Git, implies --all")
    args = parser.parse_args()
    if not any(vars(args).values()):
        parser.error("choose a mode")
    data = catalog()
    if args.circuit is not None or args.design is not None:
        if args.export:
            parser.error("partial groups cannot be exported")
        group = args.circuit if args.circuit is not None else args.design
        require(group.startswith("C" if args.circuit is not None else "D"), "wrong group type")
        load_group(ROOT, data, group)
        print(f"PARTIAL {group} / 15 versions / physical hold")
        return
    if args.self_test:
        from prototype.shared.fixtures import self_test
        rows = self_test(data)
        label = "SYNTHETIC ONLY"
        print(f"{len(data[0])} studies / {len(GROUPS)} groups / "
              f"{sum(len(r['controls']) for r in rows)} stable controls / "
              f"{sum(r['fitted'] for r in rows)} synthetic fitted instances")
    else:
        require_manifests(ROOT)
        _, rows = load_all(ROOT, data)
        label = "FULL STRUCTURAL CHECK"
    if args.export:
        export(args.export, rows)
    print(f"{label} / {len(rows)} versions / {sum(len(r['layouts']) for r in rows)} layouts"
          " / physical hold / hardware tests NOT RUN")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, OverflowError, RuntimeError) as exc:
        sys.exit(f"FAIL {exc}")
