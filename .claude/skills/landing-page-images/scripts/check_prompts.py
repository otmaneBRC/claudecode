#!/usr/bin/env python3
"""Check a page's image prompts before handing them over.

Usage: python3 check_prompts.py prompts.json
{"star": "the sentence that describes the star example, word for word",
 "prompts": [{"name": "hero", "type": "design", "studio" or "photo", "alt": "...", "prompt": "...",
              "uploads": false, "no_star": false, "brand_words": ["..."]}]}
design = flat artwork of a cover or pages, studio = product photograph of those designs, photo = real scene.
Set "real_pages": true at the top level when the user's own cover and pages are used instead of design prompts.
FIX = change it. LOOK = judge it. Exit code 1 if anything needs fixing.
"""
import json, re, sys

FAKE = ["8k", "16k", "hyperrealistic", "hyper-realistic", "ultra-realistic", "ultra realistic", "ultra-detailed", "cinematic",
        "stunning", "masterpiece", "award-winning", "breathtaking", "flawless", "octane", "unreal engine", "trending on"]
CHEAP = ["podium", "satin", "silk drape", "swirl", "glitter", "bokeh", "floating", "ribbon saying"]
EMPTY = ["minimal", "minimalist", "minimalistic", "simple cover", "plain cover", "clean cover", "gray lines", "grey lines", "gray filler", "too small to read",
         "placeholder", "blank page", "blank pages", "blank cover", "blank covers", "leaflet", "leaflets", "empty boxes", "lots of white space"]
PROOF = ["five stars", "5 stars", "star rating", "testimonial", "customer review", "verified buyer", "as seen on"]

def has(words, text):
    return [w for w in words if re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", text, re.I)]

def check(p, star):
    out, t = [], p.get("prompt", "")
    fix, look = (lambda m: out.append("FIX   " + m)), (lambda m: out.append("LOOK  " + m))
    keep_out = re.search(r"^KEEP OUT\n(.*?)(?:\n\n|\Z)", t, re.S | re.M)
    body = t.replace(keep_out.group(0), "") if keep_out else t
    kind = p.get("type")
    if kind not in ("design", "studio", "photo"): fix('type must be "design", "studio" or "photo"')
    if not re.search(r"\b\d+(\.\d+)?:\d+\b", t): fix("no shape, such as 4:5 vertical")
    if re.search(r"\[[^\]]+\]", t): fix("unfilled bracket: " + re.search(r"\[[^\]]+\]", t).group(0)[:40])
    if not keep_out: fix("no KEEP OUT list")
    if kind != "design" and not re.search(r"\blight\b|daylight|sun\b", body, re.I): fix("no light described")
    if kind in ("design", "studio"):
        for w in has(EMPTY, body): fix(f"'{w}' leads to a cheap, empty-looking product")
    if star and not p.get("no_star") and star not in t: fix("the star example is not described with the locked words")
    for w in has(FAKE, t): fix(f"'{w}' pushes towards the AI look")
    for w in has(PROOF, body): fix(f"'{w}': never generate proof")
    if not p.get("uploads") and re.search(r"\bupload|\battached (?:image|photo|picture|file)|\bImage [1-9]\b", t): fix("mentions an upload, but none is planned")
    if kind == "design":
        if not re.search(r"flat", body, re.I): fix("ask for flat artwork, so the design gets the whole image")
        if not re.search(r"photograph|photo\b|illustration|painted", body, re.I): fix("no picture in the design: a cover or page with only words looks worthless")
        if not re.search(r"\btag\b", body, re.I): look("no tag or other published detail")
        if "front cover" in body.lower() and "#" not in body: look("no hex colors")
    if kind == "studio":
        if not re.search(r"background", body, re.I): fix("studio image without a background line")
        if not re.search(r"^TEXT", t, re.M): fix("studio image without a TEXT list")
        if not re.search(r"designs? made above|cover made above|UPLOADED PAGES", t): fix("does not use the designs made first")
        if not re.search(r"overlap", body, re.I): fix("nothing overlaps: it will look like a list of objects")
        if len(re.findall(r"\d+% of the image", body)) < 2: fix("give the size of the book and of the main result, in % of the image")
        if not re.search(r"^- Front", t, re.M): fix("no large result in front of the book")
        for w in has(CHEAP, body): look(f"'{w}' often looks cheap")
    if kind == "photo":
        if not re.search(r"real, unposed photograph|real photograph", t, re.I): fix("photo prompt does not ask for a real photograph")
        if re.search(r"transparent background|fully transparent", body, re.I): fix("a real photo needs a real place, not a transparent background")
        if not re.search(r"loose|scratch|crease|uneven|worn|crumb|scrap|curl", body, re.I): look("no small flaw: it may look too perfect")
    alt = p.get("alt", "")
    if kind == "design": pass
    elif not alt: fix("no alt text")
    elif len(alt) > 125: fix(f"alt text is {len(alt)} characters, max 125")
    if len(t.split()) > 560: look(f"{len(t.split())} words: long prompts lose details, cut what the picture does not need")
    return out

def main():
    if len(sys.argv) != 2: sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f: d = json.load(f)
    bad = False; ps = d["prompts"]
    if not d.get("star"): print("LOOK  no star example given: is there one finished result that ties the page together?")
    for p in ps:
        r = check(p, d.get("star")); bad |= any(x.startswith("FIX") for x in r)
        print(f"\n{p.get('name', '?')} ({p.get('type')}, {len(p.get('prompt', '').split())} words)")
        print("\n".join("  " + x for x in r) or "  All good")
    kinds = [p.get("type") for p in ps]
    if "studio" in kinds and "design" not in kinds and not d.get("real_pages"): bad = True; print("\nFIX   no design prompts: design the cover and pages first, then photograph them")
    kinds = [k for k in kinds if k != "design"]
    for i in range(len(kinds) - 3):
        if len(set(kinds[i:i + 4])) == 1: print(f"\nLOOK  four {kinds[i]} images in a row from '{ps[i].get('name')}': alternate them"); break
    if len(kinds) > 3 and len(set(kinds)) == 1: print("LOOK  only one type of image on the page")
    sys.exit(1 if bad else 0)

if __name__ == "__main__": main()
