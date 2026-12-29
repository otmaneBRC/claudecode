# The ChatGPT image prompt

Built on OpenAI's image prompting guide (https://developers.openai.com/api/docs/guides/image-prompting, read December 2026): state use and layout, quote exact text once, describe the photo through framing, light and texture, separate what changes from what stays, and fix one thing at a time. Read `look.md` first: it sets the limits this prompt must respect.

## Two cases

The user's rule, 29 December 2026:

| | The user gave a static to follow | No static given |
|---|---|---|
| In ChatGPT | They upload that static with the prompt | They upload nothing |
| The prompt | "With a reference" below. It points to the uploaded image for the design | "Without a reference" below. It never mentions an image, sheet, template or past ad |
| Your main work | **The text.** The design is solved, so the words decide if it sells | The text and the whole design direction |

Only the static the user gave gets uploaded. Never ask for a brand sheet, logo or photos on top. A winner from `winners.md` that you chose yourself counts as no reference: describe it in words.

## With a reference

First read the reference slot by slot: what each text does (callout, promise, proof, label, button), its word count, which one is biggest. Then write a new line for each slot that does the same job for this product and avatar, about the same length or shorter, using the drill in `image-copy.md`. **Your headline must beat the reference's in the duel.** Do not translate the old line word by word and do not describe the design at length: the picture already shows it. **Then cut to two or three text pieces and one hero,** even when the reference has more. Name the spots that stay empty.

Follow its layout, type style, kind of photo and mood. Use the brand's own name and colors by default. If the user wants the reference's colors, keep them.

```text
Use the uploaded image as the design reference. Create a new, finished static ad for my brand [Name] in the same style, [4:5 vertical, or the reference's shape].

KEEP FROM THE REFERENCE
The layout, where each text sits and how big it is, the type style, the kind of photo, the spacing and the overall feel.

REPLACE
- Every word, with the text below.
- The product and scene, with: [the new product or scene in one or two sentences, with real materials and light].
- The brand name or logo, with "[Name]" in [plain description of the logo].
- The colors, with: [background hex, text hex, accent hex].
Nothing of the other brand may remain: no name, logo, product, wording or small print.

TEXT ON THE IMAGE, exactly as written, each once:
[Slot, by its place in the reference]: "..."
[Slot, by its place in the reference]: "..."

RULES
- Use only the text above and the brand name. Spell every word exactly as written.
- If the reference has a text spot, label, badge, icon or button not listed here, leave it out and let the picture or empty space fill the gap.
- The photo looks real: natural light, true texture, a real shadow, no glow.
- [One thing likely to go wrong in this design.]
```

If the reference has a weak spot (too much text, tiny lines, a shouting headline), fix it here and say so in the prompt: "Leave out the row of icons at the bottom."

Several references: one prompt each, one ChatGPT chat each, so they do not mix.

## Without a reference

Everything is in words: exact hex colors, type style, how the brand name looks, layout in percent, and the photo in detail.

To keep a batch looking the same, tell the user to make the designed statics in one ChatGPT chat, and start the second prompt with "Same brand look as the image you just made." Native posts go in a new chat. If ChatGPT draws the logo wrong twice, ask for empty space there and add the real one in Canva.

Fill every part, leave no brackets. The BRAND block is identical, word for word, in every prompt of the batch. The layout below is the default. Change the zones to match the pattern you chose. For a native post, use the short prompt further down.

```text
Create a finished static ad image for Facebook and Instagram, 4:5 vertical.

BRAND
Background: [name and hex]. Headline and bottom strip: [name and hex]. Accent: [name and hex], used once.
Headline type: [style], sentence case. All other text: [style].
Brand name: "[Name]" once, small, centered at the top, about [x]% of the width, in [plain description of the logo's letters, color and one detail].
Bottom strip: full width, [color], one line of [color] text.
Calm, uncluttered, plenty of empty space.

THE AD
It is for [avatar in their situation]. In one second they must understand: [the one message].

LAYOUT
- Top 29% of the frame: brand name, then the headline in two or three lines, centered, with clear space around it.
- Middle 62%: the picture, edge to edge. The product fills most of it.
- Bottom 9%: the strip.
The headline is easy to read at thumbnail size but does not fill the space. The picture is the largest thing.

PICTURE
[A real photograph, unposed, no retouching. [One hero: the finished result, filling most of the picture], [one helper: a hand, a pet or a second object], [plain surface or soft room behind]. Nothing else in the frame. [Light from where]. Taken on a phone from [height and distance], subject slightly off center. Visible [real textures and one small flaw].]

TEXT ON THE IMAGE, exactly as written, each once:
Headline: "..."
Strip: "..."

RULES
- Use only the text above and the brand name. No other words, labels, buttons or small print.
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
A real photograph, unposed, no retouching. [Hand holding the finished product], [real place in use], [one helper: a pet partly cropped, or one tool of the craft]. [Everyday light]. Taken on a phone from [the maker's own eye level]. Visible [skin lines, fabric weave, worn surface, one loose thread]. Nothing is arranged.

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

- **Off brand:** "Change only the brand look: background [hex], headline and strip [hex], accent [hex] used once, headline in [type style], brand name small at the top center."
- **Text too big or crowded:** "Make the headline smaller so it takes two lines and about a fifth of the image height, with clear space around it. Make the picture larger. Remove [items]."
- **Too much on it:** "Remove everything except the headline, the bottom strip, the brand name and [the hero]. Make [the hero] larger so it fills the picture. Leave the freed space empty."
- **Hard to read small:** cut words first, then: "Replace the headline with exactly: "..."."
- **Looks AI-made:** "Replace only the picture with a real, unposed phone photograph: [subject, place, window light, textures, one flaw]. No retouching, no studio backdrop."
- **Wrong spelling:** "The headline must read exactly: "..." Replace only that text."
- **Product changed:** "Replace only the product with [its exact description]. Keep everything else."
- **Extra text or objects:** "Remove [item]. Only these lines may appear: ..."
- **Still wrong after three edits:** start a new chat and paste the full prompt with that fault added under RULES.
