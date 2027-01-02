"""Check proposal evidence offline and optionally export or aggregate explicit choices."""
import argparse
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from prototype.parts.register import HERE, build, compact, summary
from prototype.shared.contract import require


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--refresh", action="store_true", help="regenerate the five reviewed tables")
    parser.add_argument("--export", type=Path, help="new directory for 780 BOM pairs and full index")
    parser.add_argument("--select", action="extend", nargs="+", default=[], metavar="P001[-A][:Play]",
                        help="one choice per study, defaults to Core and Compact")
    return parser.parse_args(argv)


def main():
    args = parse_args()
    target = args.export
    if target:
        target.mkdir()
    index = build(target, args.select)
    for name, text in summary(index).items():
        path = HERE / name
        if args.refresh:
            path.write_bytes(text.encode())
        require(path.read_bytes() == text.encode(), name + " drift, inspect source evidence")
    if target:
        (target / "index.json").write_text(compact(index) + "\n", encoding="utf-8")
    if args.select:
        print(compact(index["selection"]))
    print(f"PASS {len(index['options'])} options, {len(index['by_mpn'])} MPNs, "
          f"{len(index['candidates'])} research routes. Physical hold. Hardware tests NOT RUN.",
          file=sys.stderr)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit(f"FAIL {exc}")
