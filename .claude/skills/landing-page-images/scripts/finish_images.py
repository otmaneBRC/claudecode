#!/usr/bin/env python3
"""Get approved images ready for the website and make two sheets for judging them.

Usage: python3 finish_images.py INPUT_FOLDER OUTPUT_FOLDER [--quality 84]
Writes NAME.webp for every png, jpg or webp: trims empty transparent edges, limits the width (1400, or 1800 for wide banners),
keeps transparency. Also writes _side-by-side.jpg (do they look like one page?) and _phone.jpg (350 pixels wide: still clear?).
Reports small sources, heavy files, and solid backgrounds with their color, so they can be matched to the page.
"""
import argparse, os, sys
from PIL import Image, ImageDraw

def border_color(im):
    """Color of the outer edge if it is one flat color, else None."""
    s = im.convert("RGB"); s.thumbnail((200, 200)); w, h = s.size
    px = [s.getpixel((x, y)) for x in range(w) for y in (0, h - 1)] + [s.getpixel((x, y)) for y in range(h) for x in (0, w - 1)]
    lo, hi = [min(c) for c in zip(*px)], [max(c) for c in zip(*px)]
    if max(b - a for a, b in zip(lo, hi)) > 14: return None
    return "#%02x%02x%02x" % tuple(sorted(c)[len(px) // 2] for c in zip(*px))

def on_white(im):
    if im.mode != "RGBA": return im.convert("RGB")
    bg = Image.new("RGB", im.size, "white"); bg.paste(im, (0, 0), im); return bg

def sheet(items, path, width, cols):
    cells = []
    for name, im in items:
        c = on_white(im); c = c.resize((width, max(1, round(c.height * width / c.width)))); cells.append((name, c))
    rows = [cells[i:i + cols] for i in range(0, len(cells), cols)]
    hs = [max(c.height for _, c in r) + 34 for r in rows]
    out = Image.new("RGB", (cols * (width + 16) + 16, sum(hs) + 16), (236, 236, 236)); d = ImageDraw.Draw(out); y = 16
    for r, h in zip(rows, hs):
        for i, (name, c) in enumerate(r):
            x = 16 + i * (width + 16); d.text((x, y), name, fill="black"); out.paste(c, (x, y + 14))
        y += h
    out.save(path, quality=88)

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("src"); a.add_argument("dst"); a.add_argument("--quality", type=int, default=84); a = a.parse_args()
    files = sorted(f for f in os.listdir(a.src) if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp")) and not f.startswith("_"))
    if not files: sys.exit("No images found in " + a.src)
    if os.path.realpath(a.src) == os.path.realpath(a.dst): sys.exit("Use a different output folder, so the originals stay untouched.")
    stems = [os.path.splitext(f)[0] for f in files]
    if len(set(stems)) < len(stems): sys.exit("Two files share a name. Rename one: " + ", ".join(sorted({s for s in stems if stems.count(s) > 1})))
    os.makedirs(a.dst, exist_ok=True); done = []
    for f, stem in zip(files, stems):
        im = Image.open(os.path.join(a.src, f)); size = im.size; notes = []
        im = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")
        clear = im.mode == "RGBA" and im.getchannel("A").getextrema()[0] < 250
        if clear:
            box = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
            if not box: print(f"{f}: LOOK completely empty, skipped"); continue
            if box[0] == 0 or box[1] == 0 or box[2] == im.width or box[3] == im.height: notes.append("LOOK something touches the edge, it may be cut off")
            m = round(max(im.size) * .02)
            im = im.crop((max(0, box[0] - m), max(0, box[1] - m), min(im.width, box[2] + m), min(im.height, box[3] + m))); notes.append("transparent")
        else:
            im = im.convert("RGB"); c = border_color(im)
            if c: notes.append(f"LOOK solid background {c}: match the section color, or ask for a transparent one")
        limit = 1800 if im.width / im.height >= 1.9 else 1400
        if im.width < 1000: notes.append(f"LOOK only {im.width} wide, may look soft: enlarge it or make it again larger")
        if im.width > limit: im = im.resize((limit, round(im.height * limit / im.width)), Image.LANCZOS)
        out = os.path.join(a.dst, stem + ".webp"); im.save(out, "WEBP", quality=a.quality, method=4)
        kb = os.path.getsize(out) // 1024
        if kb > 350: notes.append("LOOK heavy, try --quality 76")
        print(f"{f}: {size[0]}x{size[1]} -> {stem}.webp {im.width}x{im.height}, {kb} KB" + "".join("; " + n for n in notes)); done.append((stem, im))
    if done:
        sheet(done, os.path.join(a.dst, "_side-by-side.jpg"), 420, min(4, len(done))); sheet(done, os.path.join(a.dst, "_phone.jpg"), 350, min(4, len(done)))
        print("Look at _side-by-side.jpg and _phone.jpg before publishing.")

if __name__ == "__main__": main()
