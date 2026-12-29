#!/usr/bin/env python3
"""Check static ad copy against the limits in references/meta-copy.md.

Usage: python3 check_copy.py ad.json   (one ad object, or a list of them)
{"name": "...", "image": ["main", "second"], "primary": ["", "", ""],
 "headlines": ["", "", ""], "description": ""}
FIX = change it. LOOK = judge it. Exit code 1 if anything needs fixing.
"""
import json, re, sys

VAGUE = ("better", "easier", "smarter", "elevate", "unlock", "transform", "journey",
         "solution", "seamless", "premium", "game-changer", "game changer", "ultimate",
         "say hello to", "the secret to", "you deserve", "effortless", "revolutionary",
         "next level", "are you tired of", "imagine if", "look no further")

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
    if words > 25: look(f"{words} words on the image; fine only for tables, chats and lists")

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
    sys.exit(1 if bad else 0)

if __name__ == "__main__": main()
