# Training a type from winning ads

The goal is to learn why ads of this type work, so new ones can be written without copying any of them.

## For each video
1. Run `scripts/setup.sh`, then `scripts/analyze_ad.py` with the Python it prints. For several videos, analyze them at the same time. Keep videos and full transcripts in `training-videos/`, which git ignores.
2. Look at the hook sheet and every shot sheet. Correct misheard words and missed cuts.
3. Confirm the type. If it does not match what the user said, tell them and use what the video shows.
4. Write `references/studies/<type>-<number>.md` from the template below.
5. Update the playbook.

The user calls these winners. Record any results they give; otherwise write "winner according to the user". Do not invent reasons it won: say what it does and what that probably achieves. You cannot hear tone or music, so ask when they matter.

## Study template

```markdown
# <type>-<nn>: <product kind>
Seconds · words · words per second · shots · average shot · product first seen at · result evidence

**Buyer and desire:** …
**Hook:** seen / said (its first few words only) / written. Kind. Question raised. Answered at.
**Script line by line:** | Time | Job of the line | How it does it, in our words | Picture |
**What carries belief:** …
**Turn to the product:** when and how
**Ask:** …
**Style:** speaker, framing, places, light, captions, transitions, sound known from the user
**Worth reusing:** 2–4 mechanics that would work for another product
**Leave behind:** weak moments, unproven claims, anything only that brand can say
```

Keep quotes to a few words. The repository may be public, and the exact script belongs to someone else.

## Updating the playbook
- **Seen once** is an idea. **Seen in two or more ads from different brands** is a pattern. Move entries up only when that is true, and list the study numbers beside each.
- Replace starter advice when studied ads consistently do something else. When ads disagree, write when each choice fits, instead of averaging them.
- Record measured ranges: length, pace, shot length, product appearance, ask.
- Leave out anything that only worked because of that product.
- Update the Training level and the "closest study for" list.
- Keep it under about 150 lines by merging, so it stays usable. Detail belongs in the studies.

If something applies to every type, add it to `script.md` with its study numbers.

## Test what was learned
After a batch, write one short script for a different product from the updated playbook. Compare it with the studies: same kind of strength, no shared sentences. If it sounds generic, the playbook is too vague. Fix it.

Then tell the user in a few lines: what was learned, what changed in the skill, how trained the type now is, and which kind of example would help most next. Commit and push, and send an updated skill file at the end of a batch, not after each video.
