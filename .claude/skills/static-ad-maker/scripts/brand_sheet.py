#!/usr/bin/env python3
"""Make a brand sheet (PNG) to attach in ChatGPT with every static of one brand.

Usage: python3 brand_sheet.py brand.json out.png
{"logo": "logo.png", "background": "#fbeedd",
 "colors": [["Navy", "#09264c", "headlines, bottom strip"], ["Gold", "#e6a31c", "one accent"]],
 "headline_font": "Serif.ttf", "text_font": "Sans.ttf",
 "headline_name": "bold high-contrast serif", "text_name": "clean medium sans serif"}
Paths may be relative to the json. Fonts are optional.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

def main():
    if len(sys.argv) != 3: sys.exit(__doc__)
    here = os.path.dirname(os.path.abspath(sys.argv[1]))
    b = json.load(open(sys.argv[1], encoding="utf-8"))
    path = lambda k: os.path.join(here, b[k]) if b.get(k) else None
    def font(k, size):
        return ImageFont.truetype(path(k), size) if path(k) else ImageFont.load_default(size)
    colors = b["colors"]; ink = colors[0][1]; accent = colors[1][1] if len(colors) > 1 else ink
    W, H, M = 1200, 1200, 70
    im = Image.new("RGB", (W, H), b.get("background", "#ffffff")); d = ImageDraw.Draw(im)
    small, body = font("text_font", 24), font("text_font", 34)
    y = 60
    if path("logo"):
        logo = Image.open(path("logo")).convert("RGBA")
        logo = ImageOps.contain(logo.crop(logo.getchannel("A").getbbox()), (430, 150))
        im.paste(logo, (M, y), logo)
    d.text((W - M, y + 20), "BRAND SHEET", font=small, fill=ink, anchor="ra")
    y = 270
    n = len(colors); sw = (W - 2 * M - 20 * (n - 1)) // n
    for i, (name, hx, use) in enumerate(colors):
        x = M + i * (sw + 20)
        d.rounded_rectangle([x, y, x + sw, y + 130], 14, fill=hx, outline="#cccccc")
        d.text((x, y + 142), f"{name} {hx}", font=small, fill=ink)
        d.text((x, y + 172), use, font=font("text_font", 20), fill=ink)
    y = 515
    d.text((M, y), "Headline style", font=font("headline_font", 92), fill=ink)
    d.text((M, y + 118), "Second line and labels", font=body, fill=ink)
    d.text((W - M, y + 30), b.get("headline_name", ""), font=small, fill=ink, anchor="ra")
    d.text((W - M, y + 124), b.get("text_name", ""), font=small, fill=ink, anchor="ra")
    y = 740; bw, bh = 300, 375; gap = (W - 2 * M - 3 * bw) // 2
    photo = "#d9d2c7"
    for i, name in enumerate(("One picture", "Compare", "Review")):
        x = M + i * (bw + gap)
        d.rectangle([x, y, x + bw, y + bh], fill="#ffffff", outline=ink, width=2)
        d.rounded_rectangle([x + 105, y + 14, x + 195, y + 28], 5, fill=accent)
        for k, w in enumerate((220, 160)):
            d.rounded_rectangle([x + (bw - w) // 2, y + 44 + k * 28, x + (bw + w) // 2, y + 64 + k * 28], 5, fill=ink)
        if i == 1:
            d.rectangle([x + 2, y + 112, x + 147, y + bh - 42], fill=photo)
            d.rectangle([x + 153, y + 112, x + bw - 2, y + bh - 42], fill=photo)
        else:
            d.rectangle([x + 2, y + 112, x + bw - 2, y + bh - 42], fill=photo)
            if i == 2: d.rounded_rectangle([x + 24, y + 230, x + bw - 24, y + 316], 10, fill="#ffffff")
        d.rectangle([x + 2, y + bh - 42, x + bw - 2, y + bh - 2], fill=ink)
        d.text((x + bw // 2, y + bh + 12), name, font=small, fill=ink, anchor="ma")
    im.save(sys.argv[2]); print(sys.argv[2], im.size)

if __name__ == "__main__": main()
