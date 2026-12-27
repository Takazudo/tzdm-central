"""Optional native headless comparison. All generated patches and audio stay temporary."""
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
sim = Path(sys.argv[1]).resolve(strict=True)
brand = "tzdm:tzdm-fold"
elements = json.loads(subprocess.check_output(["node", here/"art.mjs", "--layout"]))
probe = subprocess.check_output([sim, "--tzdm-reset-test"], text=True)
print(probe, end="", flush=True)
assert "Empty state: 32 silent and 4064 reconnected" in probe and "Hub A-D:" in probe
subprocess.run([sim, "--check-element-layout", "--plugin-json", here.parent/"rack/plugin.json",
                "--plugin-mm-json", here/"plugin-mm.json"], check=True)
dump = subprocess.check_output([sim, "--dump-elements", brand], text=True)
print(dump, end="", flush=True)
assert f"{brand}: 8 elements, faceplate 'tzdm/fold.png'" in dump
# The pinned headless build reports zero PNG dimensions, so its top left
# is the unshifted widget centre. The ARM proof checks real image sizes.
rows = [line for line in dump.splitlines() if line.startswith("[")]
assert len(rows) == len(elements) == 8
types = {"slider": "Slider", "trimmer": "Knob", "knob": "Knob", "in": "JackInput", "out": "JackOutput"}
order = {"params": 0, "inputs": 1, "outputs": 2}
for index, el in enumerate(sorted(elements.values(), key=lambda e: (order[e["group"]], e["slot"]))):
    label = el["name"]
    if label.endswith(" CV"):
        label += " In"
    suffix = f'{el["group"][:-1]}={el["slot"]}'
    if "initial" in el:
        suffix += f' default={el["initial"]:.4f}'
    expected = (f'[ {index}] {types[el["kind"]]} x= {el["x"]:.2f} y= {el["y"]:.2f} '
                f'w= 0.00 h= 0.00 "{label}" {suffix}')
    assert rows[index].split() == expected.split(), (rows[index], expected)

frames = 16384
raw = b"".join(struct.pack("<ff", ((i*17)%257-128)/16, ((i*7)%113-56)/16) for i in range(frames))
wav = struct.pack("<4sI8sIHHIIHH4sI", b"RIFF", len(raw)+36, b"WAVEfmt ", 16,
                  3, 2, 48000, 384000, 8, 32, b"data", len(raw)) + raw
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)
    subprocess.run(["g++", "-std=c++17", "-O2", "-ffp-contract=off", here/"trace.cpp",
                    "-o", path/"trace"], check=True)
    (path/"in.wav").write_bytes(wav)
    for cv in (0, 1, 2):
        patch = f"""PatchData:
  patch_name: Synthetic
  module_slugs:
    0: '4msCompany:HubMedium'
    1: '{brand}'
  int_cables: []
  mapped_ins:
    - panel_jack_id: 0
      ins:
        - module_id: 1
          jack_id: 0
"""
        if cv:
            patch += f"""    - panel_jack_id: 1
      ins:
        - module_id: 1
          jack_id: {cv}
"""
        patch += """  mapped_outs:
    - panel_jack_id: 0
      out:
        module_id: 1
        jack_id: 0
  static_knobs:
"""
        for i, value in enumerate((.75, .25, .625, .875)):
            patch += f"    - module_id: 1\n      param_id: {i}\n      value: {value}\n"
        (path/"test.yml").write_text(patch)
        out = f"out-{cv}.wav"
        subprocess.run([sim, "-p", "test.yml", "-n", str(frames), "-i", "in.wav", "-o", out],
                       cwd=tmp, check=True)
        result = (path/out).read_bytes()
        assert result[:4] == b"RIFF" and result[8:16] == b"WAVEfmt "
        assert struct.unpack_from("<IHHIIHHH4sI", result, 16) == (
            18, 3, 2, 48000, 384000, 8, 32, 0, b"data", len(raw))
        stereo = struct.unpack(f"<{2*frames}f", result[46:])
        actual = stereo[::2]
        assert not any(stereo[1::2]), "unmapped Hub output must stay silent"
        expected = subprocess.check_output([path/"trace", str(cv)], input=raw)
        values = struct.unpack(f"<{frames}f", expected)
        assert any(values)
        assert actual == values, (cv, max(abs(a-b) for a, b in zip(actual, values)))
        print(f"CV jack {cv or 'none'}: {frames} exact float samples")
