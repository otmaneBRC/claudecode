# Edit style

These are working defaults, not measured rules. If results or a reference ad say otherwise, follow those.

## Captions

| Style | Feel | Good for |
|---|---|---|
| `pop` (default) | Bold white, spoken word turns colour | UGC, stories, most ads |
| `box` | Spoken word sits in a coloured block | High energy, lists, busy pictures |
| `big` | One large word at a time | Very fast hooks, short punchy scripts |
| `clean` | Small phrase, light outline | Calm, premium, tutorials |

- One style per ad. One highlight colour: from the brand if it reads well on the footage, else yellow.
- `keywords`: three to five moments that sell (result, number, product, objection). They stay coloured. Too many and none stand out.
- Height: `y` 0.58–0.62. App buttons and text cover roughly the bottom third and the top seventh of a vertical ad. Move captions if they cover the product or a mouth.
- Always pass `script`. The voice tool may need odd spellings; captions must not have them.
- Do not repeat the caption in a title at the same moment. The hook title should add the reason to stay.

## Transitions

Pick by meaning:

| Moment | Use |
|---|---|
| New place, time jump, "but then" | `whip-left`, `whip-right`, `whip-up`, `whip-down` |
| Going into detail or into the product | `zoom` |
| Result, reveal, photo moment | `flash`, or `fx: "punch"` on the new shot |
| Something goes wrong, surprise | `fx: "glitch"` or `"shake"` |
| Gentle change, premium feel | `dissolve`, `blur` |
| Everything else | hard cut |

- Whip in the direction the motion already goes. Keep one direction unless the story turns.
- 0.15–0.25 s. Longer looks like a slideshow. Shots need that much spare footage at the end.
- If a clip already has a transition filmed inside it, cut hard on both sides.
- Avoid `circle` and `wipe` unless the style is playful on purpose.
- Never use the same special transition three times in a row.

## Zoom and movement

- Slow push `[1, 1.08]` to `[1, 1.12]` on still or static shots. Alternate in and out.
- `punch_at` on a key word in a longer shot: makes one clip feel like two.
- Set `focus` on the product or face before zooming.
- Muse clips are 720p. Stay under about 1.25 total zoom in a 1080 export.

## Looks

Use one `look` for all generated clips to help them match. Fix one odd clip separately. Leave real screenshots alone.

## Sound effects

- Built-ins are simple, made by code, and free. Replace with better ones if the user has them.
- Whoosh on whips, pop on a punch or a title, impact on a problem, ding or click for a sale or tap, riser about 1 s before the reveal.
- Quieter than the voice. If someone notices the effect before the words, lower it.
- Real sounds from the clip, such as a buckle click, beat any added effect. Keep them with `sound_db` around -12 to -18.

## Fixing weak footage

| Problem | Fix before asking for a new clip |
|---|---|
| Action starts late | Trim in, or speed 1.2–1.5 |
| Warped hands or face | Cut before it, or crop closer |
| Dull shot | Shorten to under 1.2 s, or punch zoom on the key word |
| Two similar shots in a row | Crop one tighter, or put a different shot between |
| Not enough footage | Reuse a clip with a new crop, or a real screenshot |
| Clips do not match | Same `look`, whip between them |
