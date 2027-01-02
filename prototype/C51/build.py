"""Bind this group's independent study definitions to the calibrated C47 platform."""
import argparse
from pathlib import Path
from prototype.C47.build import API, generate as reconcile
from .studies import STUDIES

ROOT = Path(__file__).resolve().parent


def generate(check=False):
    reconcile(check, ROOT, STUDIES, 137)
    from .reference import plot
    path = ROOT / "convergence.svg"
    if check:
        if path.read_bytes() != plot():
            raise ValueError("P254 trace drift")
    else:
        path.write_bytes(plot())


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    generate(parser.parse_args().check)
