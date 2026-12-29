# The ChatGPT image prompt

Based on OpenAI's image prompting guide (https://developers.openai.com/api/docs/guides/image-prompting), read December 2026: give each uploaded image a numbered role, state the use and layout, quote exact text and say it appears once, separate what changes from what stays, and fix one thing at a time.

## What the user attaches

With a template:

1. **Image 1: the template.** Layout and style only.
2. **Image 2: the real product.** A clean photo. For a digital product, a real screenshot or page. Without it, ChatGPT invents the product.
3. Optional: the logo, a real customer photo they may use.

Number them in the order they are uploaded. **From scratch, the product is Image 1** and there is no template.

## The prompt, with a template

Fill every part. No brackets, options or notes left for the user. Describe the template's layout in words as well: if the reference is read loosely, the words hold it together.

```text
Create a finished static ad image for Facebook and Instagram, [1:1 square / 4:5 vertical].

REFERENCES
Image 1 is my template. Take its layout, composition, visual hierarchy, spacing and overall style from it. Do not copy its brand name, logo, product, people, photos or wording.
Image 2 is my real product. Show this exact product. Keep its shape, colors, label and proportions unchanged.

THE AD
It is for [avatar in their situation]. At first glance they must understand: [the one message].

LAYOUT, following Image 1
- Top: [what sits here, how much of the frame]
- Middle: [...]
- Bottom: [...]
The main headline is the largest thing in the image and easy to read on a small phone screen.

PICTURE
[Subject, action, setting, light, camera distance. Real materials and colors. For people: age range, clothes, what the hands do, where they look, natural skin, everyday look, a candid photo and not a model shoot.]

TEXT ON THE IMAGE, exactly as written, each once:
Main headline: "..."
Second line: "..."
Label 1: "..."
Button: "..."

TYPE AND COLOR
[Type style like Image 1: heavy sans serif, handwritten and so on. Text and background colors with strong contrast. Which one or two words are highlighted.]

RULES
- Use only the text above. No extra words, no made-up labels, no small filler text.
- Spell every word exactly as written. [Spell unusual brand names letter by letter: C-O-L-L-A-R-L-Y.]
- Nothing from the brand in Image 1 may remain.
- Keep all text away from the edges and off faces and the product.
- No watermark. [No stars, badges, seals or ratings except those listed.]
- [One thing likely to go wrong in this design.]
```

## The prompt, from scratch

Never mention a template or reference layout that does not exist. The design must come entirely from your words.

```text
Create a finished static ad image for Facebook and Instagram, 4:5 vertical.

REFERENCE
Image 1 is my real product. Show this exact product. Keep its shape, colors, label and proportions unchanged.

THE AD
It is for [avatar in their situation]. At first glance they must understand: [the one message].
The idea: [the single picture that makes it obvious, in one sentence].

LAYOUT
- Top [x]% of the frame: [...]
- Middle [x]%: [what, where exactly, how large, what it touches or faces]
- Bottom [x]%: [...]
- Empty space: [where, so the message stands out]
The main headline is the largest thing in the image and easy to read on a small phone screen. The eye goes: headline, picture, second line, [button or price].

PICTURE
[Subject and action. Setting with two or three real objects from this person's life. Surface and materials. Light and its direction. Camera distance and angle. Looks like: a real phone photo at home / a clean product photo / a simple line drawing.]

TEXT ON THE IMAGE, exactly as written, each once:
Main headline: "..."
Second line: "..."
[...]

TYPE AND COLOR
Background: [one named color]. Headline: [color, heavy simple sans serif / black marker handwriting], [words] highlighted in [color]. One accent color: [...]. No more than three colors plus the product's own.

RULES
- Use only the text above. No extra words, no made-up labels, no small filler text.
- Spell every word exactly as written.
- It should look made by a person at a small brand: no glow, no gradient haze, no floating icons, no plastic skin, no stock-photo smile.
- Keep all text away from the edges and off faces and the product.
- No watermark, logos, stars, badges, seals or ratings except those listed.
- [One thing likely to go wrong in this design.]
```

## Choices

- **Shape:** follow the template. From scratch or if free, 4:5 fills more of the phone and 1:1 is safe everywhere. Shape does not decide results.
- **Words on the image:** aim for under 25 outside tables and message threads. Small text is where image tools fail. Cut before shrinking.
- **Tables, chats, notes:** write out every row or bubble in order, with left/right side and tick or cross. Never "add some reviews".
- **Digital products:** say the pages in Image 2 must be used as they are, larger if needed, with no invented page text. If they come out garbled, ask for a blank area there and place the real screenshot on top in Canva. Show the finished thing the buyer wants beside the pages.
- **People:** describe someone the avatar would know. Never put a real customer's name beside an invented face. For reviews, use no face.
- **Before / after:** ask for a simple illustration. A generated "result photo" is fake evidence.
- **Logo:** small. If it is redrawn wrong, leave the space empty and add it in Canva.

## Fix prompts

The first try is rarely final. Fix the biggest fault first and name what stays.

```text
Edit the last image. Change only this: [exact change].
Keep everything else the same: layout, all other text, product, person, colors, lighting and crop.
```

- **Wrong spelling:** "The main headline must read exactly: "..." Replace only that text."
- **Fake-looking person:** "Replace only the person with a more natural one: [description], uneven skin, relaxed face, ordinary clothes, phone-photo look. Same pose, position and size."
- **Product changed:** "Replace only the product with the exact one from Image 2. Match its shape, label and color."
- **Message too small:** "Make the main headline about twice as large. Shrink the picture to make room. Do not change the words."
- **Too close to the template:** "Remove everything that belongs to the brand in Image 1: [list]."
- **Extra text:** "Remove [text]. Only these lines may appear: ..."
- **Still wrong after three edits:** start a new chat and paste the full prompt again with that fault added under RULES.
