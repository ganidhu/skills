#!/usr/bin/env python3
"""Reference-vs-result comparison helper for the look-closer skill.

  compare.py sbs   REF RESULT OUT_DIR [--width 900] [--crop x0,y0,x1,y1] [--zoom 3]
  compare.py probe IMAGE x,y [x,y ...]

sbs    Normalises both images to the same width, then writes into OUT_DIR:
         side_by_side.png  labelled REF | RESULT
         overlay.png       50% blend (misaligned edges show as ghosting)
         diff.png          amplified absolute difference (only meaningful when
                           both shots are the same crop of the same content)
       --crop takes fractions (0-1) of the normalised image, so you can zoom
       the same region of both images, e.g. --crop 0,0,0.5,0.3 --zoom 3.
probe  Prints the hex color at pixel coordinates (use to compare fills,
       text colors, borders, and tint opacity against the reference).

Only needs Pillow.
"""
import argparse, os, sys
from PIL import Image, ImageChops, ImageDraw, ImageStat


def load(path, width):
    im = Image.open(path).convert("RGB")
    if im.width != width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    return im


def crop_zoom(im, crop, zoom):
    if crop:
        x0, y0, x1, y1 = crop
        im = im.crop((round(x0 * im.width), round(y0 * im.height),
                      round(x1 * im.width), round(y1 * im.height)))
    if zoom != 1:
        im = im.resize((round(im.width * zoom), round(im.height * zoom)), Image.LANCZOS)
    return im


def label(im, text):
    bar = Image.new("RGB", (im.width, 22), (30, 30, 30))
    ImageDraw.Draw(bar).text((6, 5), text, fill=(255, 255, 255))
    out = Image.new("RGB", (im.width, im.height + 22))
    out.paste(bar, (0, 0)); out.paste(im, (0, 22))
    return out


def sbs(a):
    os.makedirs(a.out_dir, exist_ok=True)
    ref = load(a.ref, a.width); res = load(a.result, a.width)
    crop = [float(v) for v in a.crop.split(",")] if a.crop else None
    ref = crop_zoom(ref, crop, a.zoom); res = crop_zoom(res, crop, a.zoom)
    h = max(ref.height, res.height)
    def pad(im):
        c = Image.new("RGB", (im.width, h), (0, 0, 0)); c.paste(im, (0, 0)); return c
    ref, res = pad(ref), pad(res)
    L, R = label(ref, "REFERENCE"), label(res, "RESULT")
    gap = 12
    sheet = Image.new("RGB", (L.width + R.width + gap, L.height), (90, 0, 90))
    sheet.paste(L, (0, 0)); sheet.paste(R, (L.width + gap, 0))
    sheet.save(os.path.join(a.out_dir, "side_by_side.png"))
    Image.blend(ref, res, 0.5).save(os.path.join(a.out_dir, "overlay.png"))
    d = ImageChops.difference(ref, res).point(lambda v: min(255, v * 4))
    d.save(os.path.join(a.out_dir, "diff.png"))
    mean = ImageStat.Stat(ImageChops.difference(ref, res).convert("L")).mean[0]
    print(f"mean abs diff: {mean:.2f}/255 (0 = identical)")
    print(f"wrote side_by_side.png, overlay.png, diff.png to {a.out_dir}")


def probe(a):
    im = Image.open(a.image).convert("RGB")
    for p in a.points:
        x, y = (int(v) for v in p.split(","))
        r, g, b = im.getpixel((x, y))
        print(f"({x},{y}) #{r:02x}{g:02x}{b:02x}  rgb({r},{g},{b})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("sbs"); s.add_argument("ref"); s.add_argument("result"); s.add_argument("out_dir")
    s.add_argument("--width", type=int, default=900); s.add_argument("--crop"); s.add_argument("--zoom", type=float, default=1)
    s.set_defaults(fn=sbs)
    p = sub.add_parser("probe"); p.add_argument("image"); p.add_argument("points", nargs="+"); p.set_defaults(fn=probe)
    a = ap.parse_args(); a.fn(a)
