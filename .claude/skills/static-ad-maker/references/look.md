# The look

The user rejected the first batch of 15 statics made with this skill. Three reasons, and each one is now a rule: **no consistent branding, text too big and unclear for fast scrolling, pictures that look AI-made.** Nothing leaves without passing all three. The user then sent nine winners (`winners.md`), and the limits below were adjusted to fit them.

## 1. One brand, every time

Someone who sees three of these ads in a week should feel it is the same company. Messages, pictures and layouts change. The brand never does.

**Fixed in every static of a brand:** the real logo, one headline type style, one text type style, the same wording for what the product is, the same kind of product photo.

**Fixed inside one batch:** one color set from the brand file: background, text color, one accent, strip.

**Changes from ad to ad:** the message, the picture, which layout.

**Native posts** (a phone photo with caption boxes) are the one exception: no logo, strip or brand type, because looking like a friend's post is the point. The product in the photo still matches the brand's. One per batch of three at most.

How to lock it:
1. Read the **Look** section in `references/brands/<brand>.md`. If it is missing, take the colors, fonts, logo and photo style from the product page and the product's own covers, write them there, and tell the user in one line what you locked.
2. Make a **brand sheet** once with `scripts/brand_sheet.py`: logo, colors, type and three layouts on one image. It is your own reference for exact values. The user does not upload it, so every value goes into the prompt in words.
3. Write one **BRAND block** (see `chatgpt-prompt.md`) and paste it word for word into every prompt of the batch.
4. Tell the user to make the designed statics of a batch in one ChatGPT chat, so the first good one sets the look for the next.

**When the user gives a static to follow,** its layout, type style and mood lead for that static. The brand name and colors stay ours unless the user says otherwise. Sections 2 and 3 below still apply: fix a crowded or fake-looking spot instead of copying it.

Never pick a color because it "pops". Winners do use sage, pink or lilac, but the color is taken from the product in the photo and everything else repeats it. Ten unrelated bright backgrounds in one batch is what went wrong. When the user wants a new color, take it from the product, keep the logo and type, and use it for the whole batch.

## 2. Clear while scrolling

The person sees it small, moving, for about a second. Big text is not the same as clear text. Too much big text is a wall.

- **Main headline: 4 to 9 words, in 2 or 3 lines,** about a fifth of the height. Two short beats may reach 12 words when the second beat is highlighted: "You've thought about it. Make your first one."
- **Whole image: 25 words or fewer,** logo aside. A review may reach 30. A comparison table: 3 or 4 rows, about 45 words. Headline plus 3 or 4 matching labels: 35. A whole-offer layout: 45. Go over 25 only when the extra pieces are alike and skippable, and the headline still wins at a glance. A native story post may reach 55 in small boxes, if the first box works alone.
- **Text takes about a third of the image, the picture at least half.** Text never fills the frame.
- **Three sizes only:** headline, one supporting line, small label. The headline is about twice the supporting line.
- **Sentence case by default.** Capitals only for a headline of 9 words or fewer with room around it. Longer capitals are slow to read and look like shouting. Small labels may be capitals.
- **One accent:** one or two words underlined or highlighted. Not a different color per line.
- **Empty space** around the headline and near all edges.
- **One picture, one idea.** A stack of five collars is one idea. A headline, a dog, five products, four labels and a button are not.
- **The finished result fills a third to half of the image.**
- **The avatar callout is not a fixed opening.** Fifteen ads starting "DOG MOMS WHO SEW:" waste the four best words and look the same. Put the person in the picture, in the problem ("Homemade collar went wrong again?"), or in the strip.
- The strip says what the product is, in 4 to 8 words, the same words on every static of the batch.

**Thumbnail test.** Imagine it 130 pixels wide. If the headline or the subject is lost, cut words or remove objects. Do not enlarge the text to save a long line. Shorten it.

## 3. Looks real

The user uploads nothing except a static they want followed, so describe the photo so well that it looks real. Offer real photos only if they bring them up. If they do, in order of preference:
1. **The user's own photos.** Real phone photos of the product, a finished result, hands, their desk, a customer's dog. ChatGPT then only does the layout: "use this photo as it is". This beats every prompt trick, so ask for them once, clearly: five to ten daylight phone photos are enough for months.
2. **Photos from the product page.**
3. **A generated photo,** kept simple enough to believe.

For a generated photo, describe **how it was taken**, not how good it should look:
- Ordinary place, ordinary light: a kitchen table by a window. A plain colored surface also works if the product really sits on it, in sunlight, with a clear shadow.
- One subject, a little off center, partly cropped. An open hand holding the finished thing is the most reliable. A pet wears the product and looks to the side, or leans into the frame half cropped.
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
- Rows of identical products with different prints. A loose stack of clearly different ones is fine
- Engraved tags and small printed pages: they come out as nonsense letters. Ask for plain metal, and pages turned away or blurred. The brand name alone on a sewn label or buckle usually works; check its spelling
- Fake market stalls, fake screens with fake videos
- A hand doing something fine: threading, sewing through a machine foot, buckling
- Glow, haze, floating icons, sparkles

A clever visual idea is worth nothing if the first thought is "AI". The plain photo of the finished thing usually wins.

**Product anatomy.** Say how it is built so it is not mangled. A dog collar: one continuous band, one side-release buckle, one D-ring, one slider, flat stitching.

## The look gate

Answer yes to all, or redo the design:
1. Would it sit next to the brand's page and the other statics as one family?
2. Real logo, unchanged? (Native posts: none.)
3. Headline within the limits, and clearly the first thing read?
4. Picture at least half, finished result a third or more, text about a third?
5. Readable and understood at 130 pixels wide?
6. Could someone believe a person took this photo?
7. Is there anything to remove? Remove it, then ask again.
