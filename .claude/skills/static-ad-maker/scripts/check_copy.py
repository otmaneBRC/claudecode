#!/usr/bin/env python3
"""Check static ad copy against the limits in references/meta-copy.md.

Usage: python3 check_copy.py ad.json   (one ad object, or a list of them)
{"name": "...", "image": ["main", "second"], "primary": ["", "", ""],
 "headlines": ["", "", ""], "description": "", "prompt": "optional", "style": "optional"}
The first item of "image" is the headline on the image. Each item is one piece of text; leave out the logo.
Limits: 3 pieces and 18 words. "style": "review" or "native" 20 words, "compare" 4 pieces and 20 words,
"full" 5 pieces and 30 words (only when the user asked for a list, table or whole offer).
"reference": true when the user gave a static to follow and uploads it with the prompt.
FIX = change it. LOOK = judge it. Exit code 1 if anything needs fixing.
"""
import json, re, sys

VAGUE = ("better", "easier", "smarter", "elevate", "unlock", "transform", "journey",
         "solution", "seamless", "premium", "game-changer", "game changer", "ultimate",
         "say hello to", "the secret to", "you deserve", "effortless", "revolutionary",
         "next level", "like never before", "learn more", "with confidence", "easier than you think",
         "step-by-step system", "simple system", "bonus resources", "perfect for", "great for", "are you tired of", "imagine if", "look no further")

FAKE = ("8k", "4k", "ultra-realistic", "ultra realistic", "hyperrealistic", "hyper-realistic",
        "cinematic", "masterpiece", "stunning", "award-winning", "octane")

def brand_block(prompt):
    m = re.search(r"^BRAND\n(.+?)(?:\n\s*\n|\Z)", prompt, re.S | re.M)
    return m.group(1).strip() if m else ""

def check(ad):
    out = []
    fix = lambda m: out.append("FIX   " + m)
    look = lambda m: out.append("LOOK  " + m)
    prim, heads = ad.get("primary", []), ad.get("headlines", [])
    desc, image = ad.get("description", ""), ad.get("image", [])
    if len(prim) != 3: fix(f"needs 3 primary texts, has {len(prim)}")
    if len(heads) != 3: fix(f"needs 3 headlines, has {len(heads)}")
    if not desc.strip(): fix("description is missing")

    ranges = [(1, 125), (450, 900), (300, 500)]
    firsts = []
    for i, t in enumerate(prim):
        t = t.strip()
        lines = [l for l in t.split("\n") if l.strip()]
        if not lines:
            fix(f"primary {i+1} is empty"); continue
        first, n = lines[0].strip(), len(t)
        firsts.append(first.lower())
        print(f"  primary {i+1}: {n} characters, {len(lines)} lines, first line {len(first)}")
        if i < 3 and not ranges[i][0] <= n <= ranges[i][1]:
            (fix if i == 0 else look)(f"primary {i+1} is {n} characters, aim for {ranges[i][0]}-{ranges[i][1]}")
        if len(first) > 125: fix(f"primary {i+1}: first line is cut by 'See more' ({len(first)})")
        if i > 0 and len(lines) < 5: fix(f"primary {i+1}: break it into 5 or more lines")
        if first.endswith("?"): look(f"primary {i+1} opens with a question")
    if len(set(firsts)) < len(firsts): fix("two primary texts open the same way")
    for f in firsts:
        if f in [x.lower().strip() for x in image]: look("a primary text opens with the image line")

    for i, h in enumerate(heads):
        h = h.strip(); w = len(h.split())
        print(f"  headline {i+1}: {len(h)} characters, {w} words, Facebook Feed shows about: {h[:27]!r}")
        if len(h) > 40: fix(f"headline {i+1} is {len(h)} characters, max 40")
        if w > 7: look(f"headline {i+1} has {w} words, aim for 4-6")
        if re.search(r"\b(I|my|guarantee\w*)\b", h, re.I): look(f"headline {i+1}: first person or guarantee is a weak type")
    if len({h.lower().strip() for h in heads}) < len(heads): fix("two headlines are the same")

    print(f"  description: {len(desc)} characters")
    if len(desc) > 30: fix(f"description is {len(desc)} characters, aim for about 25")
    words = sum(len(x.split()) for x in image)
    print(f"  words on image: {words}")
    style = ad.get("style")
    limit, pieces = {"review": (20, 3), "native": (20, 2), "compare": (20, 4), "full": (30, 5)}.get(style, (18, 3))
    if words > limit: fix(f"{words} words on the image, max {limit}: move the rest to the primary text")
    if len(image) > pieces: fix(f"{len(image)} pieces of text on the image, max {pieces}")
    elif len(image) == 3 and style is None: look("three pieces of text; does the ad fail without the third?")
    for x in image:
        if re.search(r"guarantee|money.back|refund|instant (access|download)|bonus", x, re.I): fix(f"belongs in the primary text, not on the image: {x!r}")
    if image:
        w = len(image[0].split())
        two_beats = len(re.findall(r"[.?!](?:\s|$)", image[0])) > 1
        most = 16 if style == "native" else 12 if two_beats else 9
        if w > most: fix(f"image headline has {w} words, max {most}")
        if image[0].isupper(): (fix if w > 9 else look)("image headline is all capitals; only for 9 words or fewer with room around it")
    prompt = ad.get("prompt", "")
    if prompt:
        for v in FAKE:
            if re.search(r"\b" + re.escape(v) + r"\b", prompt, re.I): fix(f"prompt says '{v}', which pushes towards the AI look")
        ref = ad.get("reference")
        if ref and not re.search(r"uploaded image", prompt, re.I): fix("prompt does not say to follow the uploaded image")
        if not ref and style != "native" and not brand_block(prompt): fix("prompt has no BRAND block")
        if not ref and re.search(r"\bImage \d|brand sheet|\btemplate\b|\breference\b|\battach|\bupload", prompt, re.I):
            fix("prompt points to an uploaded image; describe it in words")
        if re.search(r"\[[^\]]+\]", prompt): fix("unfilled bracket in the prompt")
        for x in image:
            if x not in prompt: fix(f"prompt does not contain the exact text: {x!r}")

    for where, t in [("image", " ".join(image)), ("primary", " ".join(prim)), ("headlines", " ".join(heads))]:
        for v in VAGUE:
            if re.search(r"\b" + re.escape(v) + r"\b", t, re.I): look(f"vague word in {where}: '{v}'")
        if "\u2014" in t: fix(f"em dash in {where}")
        if re.search(r"\[[^\]]+\]", t): fix(f"unfilled bracket in {where}")
    return out

def main():
    if len(sys.argv) != 2: sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f: data = json.load(f)
    bad = False
    for n, ad in enumerate(data if isinstance(data, list) else [data], 1):
        print(f"\n{ad.get('name', f'Static {n}')}")
        res = check(ad)
        print("\n".join("  " + r for r in res) or "  All good")
        bad |= any(r.startswith("FIX") for r in res)
    ads = data if isinstance(data, list) else [data]
    blocks = {brand_block(a["prompt"]) for a in ads if a.get("prompt") and a.get("style") != "native" and not a.get("reference")}
    if len(blocks) > 1:
        print("\nFIX   the BRAND block is not the same in every prompt"); bad = True
    heads = [a["image"][0].lower().split()[:3] for a in ads if a.get("image")]
    if len(heads) > 1 and any(heads.count(h) > 1 for h in heads):
        print("\nFIX   several image headlines start with the same words"); bad = True
    sys.exit(1 if bad else 0)

if __name__ == "__main__": main()
