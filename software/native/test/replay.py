"""Optional Wasmtime replay of JS plan images against actual native blocks."""
from importlib.metadata import version
import json
from pathlib import Path
import sys

from wasmtime import Engine, Instance, Module, Store


def check(status):
    if status:
        raise RuntimeError(f"engine status {status}")


def replay(case):
    rate = case["rate"]
    handle = api["tzdm_create"](store, float(rate))
    if not handle:
        raise RuntimeError("handle creation failed")

    ptr = api["tzdm_plan_buffer"](store, handle)
    memory.write(store, bytes.fromhex(case["image"]), ptr)
    if case["legacy"]:
        check(api["tzdm_stage_reset"](store, handle, ptr))
    else:
        check(api["tzdm_stage_physical_reset"](store, handle, ptr, 3088))
    scenario = case["scenario"]
    if scenario:
        on, off = (rate * 120 // 1000, rate // 4) if scenario == 1 else (0, 6901)
        check(api["tzdm_note_on"](store, handle, 1.0, float(on), 0.0, 60.0, 100.0))
        check(api["tzdm_note_off"](store, handle, 1.0, float(off), 0.0, 60.0))

    frames = case["frames"]
    events = iter(case["events"])
    event = next(events, None)
    volts, monitor = bytearray(), bytearray()
    v = api["tzdm_volts"](store, handle)
    m = api["tzdm_monitor"](store, handle)
    at = 0
    while at < frames:
        # Up to eight controls per frame plus two notes fit the 128-entry queue.
        n = min(12 if event else 2048, frames - at)
        while event and event[0] < at + n:
            frame, node, param, value = event
            check(api["tzdm_set"](store, handle, 1, frame - at, node, param, float(value)))
            event = next(events, None)
        check(api["tzdm_render"](store, handle, n))
        volts.extend(memory.read(store, v, v + 8 * n))
        monitor.extend(memory.read(store, m, m + 4 * n))
        at += n
    api["tzdm_destroy"](store, handle)

    blocks = case["blocks"]
    trace = bytearray()
    at = i = 0
    while at < frames:
        end = min(at + blocks[i % len(blocks)], frames)
        trace.extend(volts[8 * at:8 * end])
        trace.extend(monitor[4 * at:4 * end])
        at = end
        i += 1
    if event or trace != Path(case["file"]).read_bytes():
        raise AssertionError(f"native replay differs in {case['file']} at {rate} Hz")
    return frames


engine = Engine()
store = Store(engine)
api = Instance(store, Module.from_file(engine, "engine.wasm"), []).exports(store)
memory = api["memory"]
count = sum(replay(case) for case in json.load(sys.stdin))
print("PASS Wasmtime", version("wasmtime"), count, "native raw and monitor pairs byte-exact")
