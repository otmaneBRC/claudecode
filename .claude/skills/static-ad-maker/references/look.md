# The look

The user rejected the first batch of 15 statics made with this skill. Three reasons, and each one is now a rule: **no consistent branding, text too big and unclear for fast scrolling, pictures that look AI-made.** Nothing leaves without passing all three.

## 1. One brand, every time

Someone who sees three of these ads in a week should feel it is the same company. Messages, pictures and layouts change. The brand never does.

**Fixed in every static of a brand:** two main colors, one accent, one background, one headline type style, one text type style, the real logo in the same place at the same size, the same bottom strip, the same kind of photo.

**Changes from ad to ad:** the message, the picture, which layout.

How to lock it:
1. Read the **Look** section in `references/brands/<brand>.md`. If it is missing, take the colors, fonts, logo and photo style from the product page and the product's own covers, write them there, and tell the user in one line what you locked.
2. Make a **brand sheet** once with `scripts/brand_sheet.py`: logo, colors, type and three layouts on one image. The user attaches it to every ChatGPT prompt. If code cannot run, attach the logo and one product cover instead.
3. Write one **BRAND block** (see `chatgpt-prompt.md`) and paste it word for word into every prompt of the batch.
4. When the first static comes out right, tell the user to attach that finished static to the next prompts as the look to match. This holds a style better than any description.

A template never overrides the brand. Take its layout. Its colors, fonts and mood stay behind.

Never pick a color because it "pops". Yellow, pink, purple, red and green backgrounds across one batch is what went wrong.

## 2. Clear while scrolling

The person sees it small, moving, for about a second. Big text is not the same as clear text. Too much big text is a wall.

- **Main headline: 3 to 8 words, two lines at most.** Aim for 5 or 6.
- **Whole image: 20 words or fewer,** logo aside. A review may reach 30. A comparison table: 3 rows, 4 words a row.
- **Text takes about a third of the image, the picture at least half.** Text never fills the frame.
- **Three sizes only:** headline, one supporting line, small label. The headline is about twice the supporting line.
- **Sentence case.** Capitals from edge to edge are slower to read and look like shouting.
- **One accent:** one or two words underlined or highlighted. Not a different color per line.
- **Empty space** around the headline and near all edges.
- **One picture, one idea.** Not a headline, a dog, five products, four labels and a button.
- **The avatar callout is not a fixed opening.** Fifteen ads starting "DOG MOMS WHO SEW:" waste the four best words and look the same. Put the person in the picture, in the problem ("Homemade collar went wrong again?"), or in the strip.
- The strip says what the product is, in 4 to 8 words, the same words on every static of the batch.

**Thumbnail test.** Imagine it 130 pixels wide. If the headline or the subject is lost, cut words or remove objects. Do not enlarge the text to save a long line. Shorten it.

## 3. Looks real

In order of preference:
1. **The user's own photos.** Real phone photos of the product, a finished result, hands, their desk, a customer's dog. ChatGPT then only does the layout: "use this photo as it is". This beats every prompt trick, so ask for them once, clearly: five to ten daylight phone photos are enough for months.
2. **Photos from the product page.**
3. **A generated photo,** kept simple enough to believe.

For a generated photo, describe **how it was taken**, not how good it should look:
- Ordinary place, ordinary light: a kitchen table by a window, not a studio.
- One subject, a little off center, partly cropped, doing something.
- Named real materials: worn wood, creased cotton, a loose thread, brushed metal, fur lying over the collar.
- One camera: "a phone photo from standing height". Do not mix phone, film and studio.
- Small flaws: a wrinkle, uneven stitches, a crumb, soft shadow.
- Say "real photograph, unposed, no retouching". Leave out 8K, ultra-realistic, hyperrealistic, cinematic, stunning, masterpiece: they push towards the plastic look.

**These give it away. Do not ask for them:**
- An animal or person cut out on a flat bright color, staring into the lens with perfect fur or skin
- The same animal repeated in a grid with different outfits
- Pets peeking over edges, holding things, or posing as humans
- Letters or numbers built from products, text embroidered, engraved or stitched into objects
- Comic strips, retro posters, cartoon women, fake magazine covers
- Rows of identical products with different prints
- Fake market stalls, fake screens with fake videos
- A hand doing something fine: threading, sewing through a machine foot, buckling
- Glow, haze, floating icons, sparkles

A clever visual idea is worth nothing if the first thought is "AI". The plain photo of the finished thing usually wins.

**Product anatomy.** Say how it is built so it is not mangled. A dog collar: one continuous band, one side-release buckle, one D-ring, one slider, flat stitching.

## The look gate

Answer yes to all, or redo the design:
1. Would it sit next to the brand's page and the other statics as one family?
2. Real logo, right place, right size?
3. Headline 8 words or fewer, two lines or fewer?
4. Picture at least half, text about a third?
5. Readable and understood at 130 pixels wide?
6. Could someone believe a person took this photo?
7. Is there anything to remove? Remove it, then ask again.
