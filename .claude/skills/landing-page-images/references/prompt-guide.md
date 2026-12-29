# Asking ChatGPT and Gemini

Read 29 December 2026. Models change every few months: check the two guides again if this is over three months old.
- OpenAI, GPT-Image-2.6 prompting guide: https://developers.openai.com/api/docs/guides/image-prompting
- Google, Nano Banana 3 prompting guide: https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana

## What both makers say

| Rule | Detail |
|---|---|
| Say what it is for | "product image for a sales page". Name the subject, composition and shape |
| Order it | Scene, subject, details, limits, with plain labels for long prompts |
| Write sentences, not keyword lists | Describe a scene someone could photograph |
| Ask for realism in words | Say "photorealistic" or "real photograph", then framing, light, texture. Lens names steer the look, they are not exact |
| Name materials and light | "matte ceramic with a thin gold rim", "morning window light". Changing only the light and surface changes the whole picture |
| Exact text in quotes | Say where it goes and the type style. Spell odd brand names letter by letter. Ask for no extra text |
| Colors as hex | More reliable than "navy" |
| Describe what you want | "empty table", not "no clutter". Keep the leave-out list short |
| One change at a time | "Change only X. Keep everything else the same", and name what stays |
| Give each upload a job | "Image 1 is the cover. Image 2 is an inside page. Copy the design only, not its background" |
| Go back to the master | Make new versions from the best image, one or two steps away. Long chains get softer and drift |

## Which tool

Both do realistic photos, text, transparent backgrounds and many shapes. Neither is proven better for this job, so try the hero prompt in both, keep the better one, then stay with that tool for the whole page so the look matches.

- **Gemini:** choose the best or "thinking" option for images with many pages and titles. It can enlarge a finished image afterwards; do that last.
- **ChatGPT:** choose the highest quality on offer for images with small titles.
- If a setting for shape or transparent background exists, use it as well as saying it.

The prompts here are written to work in both.

## Keeping one look across the page

1. Make the hero first and get the cover right.
2. In the same chat, begin each next prompt with: **"Use exactly the same [book cover, pages and star example] as in the first image. New arrangement:"** and then paste the prompt. The PRODUCT block still goes in.
3. If it drifts, upload the hero itself: "Image 1 is the product. Keep its cover, colors and title identical."
4. A new chat for photos with no product pages in them. Keep the star example's description word for word.

## Using real pages (optional, best quality)

Offer it once. If they have the PDF here, turn 4 to 8 pages into pictures for them. Then add to the prompt:

```text
UPLOADED PAGES
Image 1 is the real front cover. Images 2 to [n] are real inside pages. Print them on the cover and sheets in this picture exactly as they are: same layout, words, photos and colors. Only bend and light them to fit the scene. Do not redraw, reword or add anything to them.
```

and remove the lines that describe the cover and pages. Small print can still smudge. For a page that must be perfectly readable, ask for the scene with a blank white sheet and place the real page on it in Canva.

## Fix prompts

Always: one fault, then what must stay.

- **Wrong word:** "Change only the title on [object] to exactly "[text]". Keep its font, size, color and everything else identical."
- **Garbled small print:** "Replace all small text on the pages behind with thin even gray lines. Keep titles, photos and layout identical."
- **Different cover:** "Replace the book with the exact one from the first image: same cover, colors, title and spine. Keep the arrangement."
- **Floating objects:** "Rest every object on the same ground. Add a thin dark shadow where each touches it, softer to the lower right. Change nothing else."
- **Too crowded:** "Remove [items]. Make [star] about 20% larger. Keep the rest where it is."
- **Looks AI-made:** "Make this look like an ordinary photograph: natural colors, less contrast, visible [material] texture, softer light from the left window, one loose thread. Keep the objects and angle."
- **Halo or box around it:** "Remove the background completely. Clean edges, true transparency, keep the soft ground shadow."
- **Wrong craft detail:** "[Object] is built like this: [one or two sentences]. Correct only that."
- **Hands:** "Redo only the left hand: five fingers, relaxed, holding [object] between thumb and first finger."
- **Phone version:** "Make a [3:4 vertical] version of this image. Rearrange the same objects to fill it. Do not crop or stretch."

After two failed fixes, start again from the prompt. A fresh try is usually faster than a third repair.
