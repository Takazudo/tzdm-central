"""Inspect an SDK bundle and project its actual PNGs. No host or device emulation."""
from hashlib import sha256
from io import BytesIO
import json
from math import floor
from pathlib import Path
import subprocess
import sys
import tarfile

import cairosvg
from PIL import Image, ImageDraw

here = Path(__file__).resolve().parent
build = Path(sys.argv[1])
bundle = build / "out/tzdm.mmplugin"
print(bundle.name, sha256(bundle.read_bytes()).hexdigest())
sizes = dict(fold=(57, 240), track=(15, 65), cap=(14, 9), bias=(19, 19),
             depth=(15, 15), out=(17, 17), **{"in": (17, 17)})
expected = {"tzdm.so": build / "tzdm.so", "plugin.json": here.parent / "rack/plugin.json",
            "plugin-mm.json": here / "plugin-mm.json"}
expected.update({k+".png": build / "assets" / (k+".png") for k in sizes})
images = {}
with tarfile.open(bundle) as tar:
    names = [m.name for m in tar]
    assert len(names) == len(set(names))
    assert set(names) == {"tzdm", "tzdm/presets", "tzdm/SDK-2.4"} | {"tzdm/"+k for k in expected}
    assert tar.getmember("tzdm").isdir() and tar.getmember("tzdm/presets").isdir()
    for name in [*expected, "SDK-2.4"]:
        item = tar.getmember("tzdm/"+name)
        assert item.isfile()
        data = tar.extractfile(item).read()
        assert data == (expected[name].read_bytes() if name in expected else b"")
        print(name, len(data), sha256(data).hexdigest())
        if name.endswith(".png"):
            key = name[:-4]
            image = Image.open(BytesIO(data))
            image.load()
            assert image.size == sizes[key] and image.format == "PNG"
            assert image.mode == ("RGB" if key == "fold" else "RGBA")
            images[key] = image

def arm(tool, *flags):
    return subprocess.check_output(["arm-none-eabi-"+tool, *flags, build / "tzdm.so"], text=True)

elf = arm("readelf", "-hA")
for tag in ("ELF32", "little endian", "DYN", "ARM", "hard-float ABI", "Tag_CPU_arch: v7"):
    assert tag in elf
exports = arm("nm", "-D", "--defined-only").split()
assert "init" in exports and "_ZN10MetaModule11sdk_versionEv" in exports
ref = json.loads((build / "reference.json").read_text())
elements = ref["elements"]
assert len(elements) == 8
assert elements == json.loads(subprocess.check_output(["node", here/"art.mjs", "--layout"]))

def rgb565(img):
    return img.convert("RGB").point([round((n >> shift)*255/(255 >> shift))
                                    for shift in (3, 2, 3) for n in range(256)])

def render(height):
    zoom = height / 240
    width = round(57*zoom)
    size = width, height
    def scaled(img):
        return img.resize(tuple(round(n*zoom) for n in img.size), Image.Resampling.LANCZOS)

    def reference(key, w):
        png = cairosvg.svg2png(bytestring=ref[key].encode(), output_width=w, output_height=height)
        img = Image.open(BytesIO(png)).convert("RGBA")
        bg = Image.new("RGB", size, "#090a0d")
        bg.paste(img, ((width-w)//2, 0), img)
        return bg

    face = scaled(images["fold"])
    panels = [reference("source", round(30*height/128.5)), reference("rack", width), face]
    boxes = {}
    for key, el in elements.items():
        asset = {"slider": "track", "in": "in", "out": "out"}.get(el["kind"], key)
        # units.hh, module_widget_adaptor.hh and draw_img.hh. Round LVGL top left
        # before projecting visible pixels about the virtual image centre.
        coords = []
        for mm, n, limit in zip((el["x"], el["y"]), sizes[asset], size):
            target = mm * height / 128.5
            origin = (mm - n * 5.059 * 25.4 / 480) * height / 128.5
            centre = floor(origin - n*(1-zoom)/2 + .5) + n/2
            length = round(n*zoom)
            start = round(centre - length/2)
            assert 0 <= start < start+length <= limit
            assert abs(start+length/2-target) <= 1
            coords.append((start, start+length, round(start+length/2-target, 3)))
        (x, r, dx), (y, b, dy) = coords
        print(size, key, (x, y, r, b), "delta px", dx, dy)
        for _, left, top, right, bottom in boxes.values():
            assert r <= left or right <= x or b <= top or bottom <= y
        boxes[key] = asset, x, y, r, b

    errors = []

    def check(key, pose, cx, cy, target_y):
        dx = cx - elements[key]["x"] * height / 128.5
        dy = cy - target_y * height / 128.5
        errors.append(max(abs(dx), abs(dy)))
        assert errors[-1] <= 1, (size, key, pose, dx, dy)

    for patched in (False, True):
        for pose in ("default", "min", "max"):
            img = face.copy()
            for key, (asset, x, y, r, b) in boxes.items():
                part = scaled(images[asset])
                el = elements[key]
                target_y = el["y"]
                if el["group"] == "params":
                    v = {"min": 0, "default": el["initial"], "max": 1}[pose]
                    if asset == "track":
                        img.paste(part, (x, y), part)
                        part = scaled(images["cap"])
                        x += (r-x-part.width)//2
                        travel = images["track"].height - images["cap"].height
                        assert travel == 56
                        y += round(int((1-v)*travel)*zoom)
                        assert y+part.height <= b+1
                        low, high = el["travel"]
                        target_y = low + v*(high-low)
                    else:
                        part = part.rotate(135-270*v, resample=Image.Resampling.BICUBIC)
                img.paste(part, (x, y), part)
                check(key, pose, x+part.width/2, y+part.height/2, target_y)
                if patched and el["group"] != "params":
                    draw = ImageDraw.Draw(img)
                    cx, cy = (x+r)//2, (y+b)//2
                    color = "#57dcec" if key != "out" else "#ff8350"
                    draw.line([(cx, cy), (0 if key != "out" else width-1, cy+5)], color, 3)
                    draw.ellipse((cx-3, cy-3, cx+3, cy+3), color, "#101010")
                    # Pillow includes both endpoints. Pixel i is centred at i+0.5.
                    check(key, pose, cx+.5, cy+.5, target_y)
            panels.append(img)
    assert len(errors) == 60
    print(size, "60 control, jack and plug checks, max axis error (px)", max(errors))
    sheet = Image.new("RGB", ((width+4)*len(panels)-4, height), "#666666")
    for i, panel in enumerate(panels):
        sheet.paste(panel, (i*(width+4), 0))
    sheet.save(build / f"pair-{height}.png")
    proof = rgb565(sheet)
    proof.save(build / f"rgb565-{height}.png")
    proof.resize((proof.width*4, height*4), Image.Resampling.NEAREST).save(build / f"zoom-{height}.png")

for height in (240, 180):
    render(height)

# Check the actual solid inks after RGB565 quantization, independent of edge blending.
def luminance(rgb):
    channels = [c/255 for c in rgb]
    linear = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in channels]
    return sum(c*k for c, k in zip(linear, (.2126, .7152, .0722)))

face = rgb565(images["fold"])
paper = face.getpixel((5, 96))
ink = face.getpixel((5, 97))
contrast = (luminance(ink)+.05)/(luminance(paper)+.05)
print("FOLD ink/background RGB565", ink, paper, "contrast", round(contrast, 2))
assert contrast >= 10

subprocess.run(["node", here/"project.mjs", build/"assets"], check=True,
               input=json.dumps({"elements": elements, "sizes": sizes}), text=True)
