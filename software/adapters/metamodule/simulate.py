"""Optional native headless comparison. All generated patches and audio stay temporary."""
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
sim = Path(sys.argv[1]).resolve(strict=True)
brand = "tzdm:tzdm-fold"
subprocess.run([sim, "--check-element-layout", "--plugin-json", here.parent/"rack/plugin.json",
                "--plugin-mm-json", here/"plugin-mm.json"], check=True)
subprocess.run([sim, "--dump-elements", brand], check=True)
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
        actual = struct.unpack(f"<{2*frames}f", result[46:])[::2]
        expected = subprocess.check_output([path/"trace", str(cv)], input=raw)
        values = struct.unpack(f"<{frames}f", expected)
        assert any(values)
        assert actual == values, (cv, max(abs(a-b) for a, b in zip(actual, values)))
        print(f"CV jack {cv or 'none'}: {frames} exact float samples")
