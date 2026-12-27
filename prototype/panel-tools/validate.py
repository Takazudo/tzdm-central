"""Offline entry point for prototype.shared.groups.plugin."""
from importlib import import_module
from pathlib import Path

from prototype.shared.contract import require
from prototype.shared.schema import Circuit, Design

verify = import_module("prototype.panel-tools.evidence").verify


def validate_group(directory: Path, circuits: list[Circuit], designs: list[Design]) -> None:
    require(circuits and len(circuits) == len(designs), "missing panel pair")
    for circuit, design in zip(circuits, designs):
        try:
            verify(directory, circuit, design)
        except (ValueError, KeyError, OSError) as exc:
            raise ValueError(f"{circuit['key']}: {exc}") from exc
