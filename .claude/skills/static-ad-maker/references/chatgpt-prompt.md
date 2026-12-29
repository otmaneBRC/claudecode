# The ChatGPT image prompt

Built on OpenAI's image prompting guide (https://developers.openai.com/api/docs/guides/image-prompting, read December 2026): give each uploaded image a numbered role, state use and layout, quote exact text once, describe the photo through framing, light and texture, separate what changes from what stays, and fix one thing at a time. Read `look.md` first: it sets the limits this prompt must respect.

## What the user attaches

Number them in upload order and drop what does not apply.

1. **Brand sheet.** Always. Once one static is approved, attach that static too.
2. **Photo.** The real product, result or person. For a digital product, a real page or screenshot.
3. **Template:** the user's, or one of their own past winners (`winners.md`). Layout only.

## The prompt

Fill every part, leave no brackets. The BRAND block is identical, word for word, in every prompt of the batch. The layout below is the default. Change the zones to match the pattern or template you chose. For a native post, use the short prompt further down.

```text
Create a finished static ad image for Facebook and Instagram, 4:5 vertical.

REFERENCES
Image 1 is my brand sheet. Take the logo, colors and type styles from it. Do not show the sheet itself, its swatches or its labels.
Image 2 is my real photo. Use it as the picture in the ad. Do not redraw, restyle or retouch what is in it. You may only crop it.
[Image 3 is my template. Take only its layout from it: where the text, picture and labels sit. Its colors, fonts, brand name, logo, product, photos and wording must not appear.]

BRAND
Background: [name and hex]. Headline and bottom strip: [name and hex]. Accent: [name and hex], used once.
Headline type: [style], sentence case. All other text: [style].
Logo from Image 1, unchanged, small, centered at the top, about [x]% of the width.
Bottom strip: full width, [color], one line of [color] text.
Calm, uncluttered, plenty of empty space.

THE AD
It is for [avatar in their situation]. In one second they must understand: [the one message].

LAYOUT
- Top 29% of the frame: logo, then the headline in two or three lines, centered, with clear space around it.
- Middle 62%: the picture, edge to edge. The product fills most of it. [Labels: where.]
- Bottom 9%: the strip.
The headline is easy to read at thumbnail size but does not fill the space. The picture is the largest thing.

PICTURE
[With a real photo: how to crop it and what must stay visible.
Without one: A real photograph, unposed, no retouching. [Subject doing something], [place], [two objects from their real life]. [Light from where]. Taken on a phone from [height and distance], subject slightly off center. Visible [real textures and one small flaw].]

TEXT ON THE IMAGE, exactly as written, each once:
Headline: "..."
Strip: "..."
[Label left: "..."  Label right: "..."]

RULES
- Use only the text above and the logo. No other words, labels, buttons or small print.
- Spell every word exactly as written.
- No extra objects, no extra animals or people, no borders, icons, stickers, stars, badges or watermark.
- No glow or gradient haze. The product rests on a real surface with a real shadow.
- No letters or engraving on the product, tags or props.
- Keep text away from the edges and off the subject.
- [One thing likely to go wrong in this design.]
```

## The native post prompt

For a joke or story that should look like someone's own phone photo.

```text
Create a vertical 4:5 image that looks like an ordinary phone photo someone posted, with caption text added in the app.

PHOTO
A real photograph, unposed, no retouching. [Hand holding the finished product], [real place in use], [two objects from the craft], [pet or person partly cropped, looking at the product]. [Everyday light]. Taken on a phone from [the maker's own eye level]. Visible [skin lines, fabric weave, worn surface, one loose thread]. Nothing is arranged.

CAPTION, exactly as written, once:
"[line 1] / [line 2] / [line 3]"
Bold white rounded sans serif, each line in its own black rounded box, tilted very slightly, about a fifth of the height, over a quiet part of the photo. It does not cover the product or a face.

RULES
- No logo, brand name, button, price or other words anywhere.
- No app screen, icons, profile name, like buttons or phone frame.
- No letters or engraving on the product.
```

## Choices

- **Shape:** 4:5 by default, 1:1 if the user or template asks.
- **No real photo:** say so to the user, name the exact photo to take ("a finished collar on your table by a window, from above"), and still give a version that works without it.
- **Digital products:** show the finished result the buyer wants first. A real page can lie beside it, large enough to recognise. If ChatGPT garbles the page, leave it out.
- **Tables and lists:** three rows at most, every cell written out.
- **People:** hands, back or side view, or someone looking at their work. Never put a real customer's name beside an invented face, or say a pictured product is hers if it is not.
- **Before / after:** two photos of the same kind of object, same light, one clear difference. For bodies or health results use a drawing: a generated result is fake evidence.
- **Logo:** if ChatGPT redraws it wrong twice, ask for empty space there and add the real file in Canva.

## Fix prompts

Fix the biggest fault first and name what stays.

```text
Edit the last image. Change only this: [exact change].
Keep everything else the same: layout, all other text, logo, colors, photo and crop.
```

- **Off brand:** "Match Image 1 exactly: background [hex], headline and strip [hex], accent [hex] used once, headline in [type style], logo unchanged at the top center."
- **Text too big or crowded:** "Make the headline smaller so it takes two lines and about a fifth of the image height, with clear space around it. Make the picture larger. Remove [items]."
- **Hard to read small:** cut words first, then: "Replace the headline with exactly: "..."."
- **Looks AI-made:** "Replace only the picture with a real, unposed phone photograph: [subject, place, window light, textures, one flaw]. No retouching, no studio backdrop." Better: attach a real photo and say "Use this photo as it is."
- **Wrong spelling:** "The headline must read exactly: "..." Replace only that text."
- **Product changed:** "Replace only the product with the exact one from Image 2."
- **Extra text or objects:** "Remove [item]. Only these lines may appear: ..."
- **Still wrong after three edits:** start a new chat and paste the full prompt with that fault added under RULES.
