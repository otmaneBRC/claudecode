---
name: ugc-character
description: Create the person for a UGC talking-to-camera video as a realistic phone-style photo with Higgsfield Soul 2, ready to attach to a Muse Video 2 prompt as the reference image. Picks a person who fits the product's buyer, writes the Soul 2 prompt, generates it on Higgsfield, checks it looks real, and gives the image plus the matching person description for the Muse prompt. Use whenever the user mentions the Higgsfield skill, Soul 2, a UGC character, creator, presenter, avatar, model or face for a video, or asks for a UGC Muse prompt together with an image. Works together with video-ad-maker, which writes the script and the Muse prompt. Not for product photos, B-roll scenes or generating the video itself.
---

# UGC character (Higgsfield Soul 2)

Goal: one believable person who looks like someone the buyer would listen to, in a photo Muse can copy. The photo decides the face. The Muse prompt decides what they do and say.

## When asked for a UGC video together with this skill

1. **Script and Muse prompt:** follow `video-ad-maker`, type UGC. If it is not installed, ask the user to add it, or make only the image.
2. **Person card:** choose the person (below).
3. **Image:** write the Soul 2 prompt and generate it.
4. **Check** the image.
5. **Join them:** put the person card, word for word, into the Muse prompt.
6. **Deliver** the image and the prompt together.

If only a character is asked for, do steps 2–4 and give the person card with the image.

## Permission and credits

Asking for a Muse UGC prompt with this skill, or directly for a character image, is the user's go-ahead for Higgsfield Soul 2 images: **up to 2 images per request**, 0.12 credits each when checked on 28 December 2026. Run `estimate_image_cost` first. If two images cost more than 0.5 credits, or more are needed, say the price and wait for a yes.

It covers nothing else. Do not generate the video, voice or music on Higgsfield, train a character, or publish anything unless the user asks for it. The user makes the video in Muse themselves.

If the Higgsfield tools are missing, give the Soul 2 prompt and settings to paste at higgsfield.ai, and say the connector is not connected.

## 1. The person card

Choose for **trust, not beauty**. Ask: who would this buyer take advice from about this product? Usually someone like them, a few steps ahead.

- **Age and life** close to the main buyer in the brand file. Craft and home buyers often need someone of 35–60, not a 22-year-old model. Always a clear adult, 25 or older.
- **Face:** pleasant and ordinary. Two or three specific details: laugh lines, freckles, a slightly crooked smile, grey at the temples. Details make a face real and help Muse keep it.
- **Hair:** colour, length and how it is worn today, a little undone.
- **Clothes:** one plain outfit that fits the life, one colour from the room, high neckline, no logos or text, no busy pattern. Muse has to redraw it in every shot.
- **Place:** where they would really use the product, with three real objects behind them.
- **Light:** soft daylight from a named side.

If the user describes the person, their words win. Otherwise choose, and vary age, hair, face and room between ads so they do not all look like one person. To test hooks fairly, keep the same person and change only the words.

The person is invented. Never copy a celebrity or a real person, and never present the face as a named customer. For a real person's face, use only the user's own photo or one whose owner agreed, and do not use Soul 2 for it: attach that photo directly to Muse.

Write the card as one sentence of 25–40 words. It is reused exactly in Muse.

## 2. The Soul 2 prompt

Plain sentences, about 120–170 words, in this order:

```text
A spontaneous iPhone photo of [a woman/man in her/his age], [face details], [hair]. [She/He] is caught in the middle of saying something to the phone, [expression], eyes toward the lens. Natural symmetrical features, ordinary build, realistic skin with visible pores and slight unevenness.
[She/He] wears [outfit, colour, fabric], neckline at the collarbone.
[Sitting/standing] in [specific place]. Behind: [three real objects, materials]. The room is lived-in and slightly messy. Colours are [two or three].
Soft neutral daylight comes from the [left/right] window across the face.
The phone is propped at [table/chest] height: head to waist in frame, slightly off-center, a little tilted, both arms relaxed and hands empty, face fully visible. Phone front camera look, everything in clear focus as in a normal phone photo, light sensor grain, no retouching, no filter. A real creator's video frame, not a studio portrait. Exactly one person, no text, no logos.
```

**Rules**
- **No product in the image, and nothing in the hands.** Soul 2 would invent a wrong product and Muse would copy it. The real product goes to Muse as its own image.
- **Face turned to the phone, uncovered.** No sunglasses, hand on face, hair across the eyes or heavy shadow.
- **Propped phone by default,** because the hands are needed for the product. For a walking or car selfie, change the camera line to "held at arm's length, head and shoulders in frame".
- **Mid-sentence, not posing.** Good: "eyebrows lifted, half-smile", "just about to laugh", "a look that says wait, no". Match the first line of the script.
- **Avoid words that give an advert look:** editorial, portrait, fashion, glowing or flawless skin, studio, cinematic, bokeh, golden hour, posing, perfect.
- **Say what is there.** Negatives can bring the thing in; keep only the few in the template.

## 3. Generate

`generate_image` with `model: "soul_2"`, `aspect_ratio: "3:4"`, `quality: "2k"`, `count: 2`, `use_case: "ugc"`. Then wait with `jobs_wait`.

- 3:4 gives the face more detail than 9:16. The Muse video is still 9:16.
- Start with no style. Soul 2's own samples lean towards fashion models, which is why the prompt insists on an ordinary person and phone. If the result still looks like a fashion shoot, use the style "Old smartphone", whose sample looks most like a real phone picture: find it with `get_presets(source: "soul")` and pass its id as `style_id`.
- Attach no reference image: it takes over from the prompt.
- If the tool asks to choose between free generations and credits, pass that question to the user.
- If a request times out, look for the job before sending it again. If it is refused by moderation, stop and tell the user.

## 4. Check before giving it

Open the images at full size. Choose the better one:

- [ ] Looks like a phone picture of a real person, not a model or an advert
- [ ] Skin has texture; eyes, teeth, ears and hands are right
- [ ] Face fully visible, about a fifth of the picture or more
- [ ] Hands empty, no product, no invented text or logo
- [ ] Matches the card. If the picture is good but differs, **change the card to match the picture**, since Muse follows the picture
- [ ] The buyer would believe this person uses this product

If both fail, name the one worst problem, change only that part, and offer another try with its price. If the images cannot be opened here, say so plainly, show them, and ask the user to choose with this list. Never say an image was checked when it was not.

## 5. Join it to the Muse prompt

In the Muse prompt from `video-ad-maker`:

```text
[Name] from @Image1: keep the face, hair, skin texture, build and clothes exactly. Use @Image1 for the person only, not as the first frame.
The [product] from @Image2: keep its exact shape, colour, material and size.
[Person card, word for word], in [the same place and light as the image].
```

- @Image1 is always the person and @Image2 the product. If there is no product image, delete that line.
- Tags are written differently in some apps (`@image1`, or a picker). Match the app.
- The card, clothes, room and light must agree with the image. When words and image disagree, the image usually wins and the shot can drift.
- Muse has the voice too: give the person an age-matched voice, accent and energy in the same prompt.
- The presenter speaks for the brand or tells a real buyer's story. They never say "I bought this" or "I made money with this".

## 6. Deliver

1. **The image**, the chosen one first, with its link. Save the file and send it when it can be downloaded.
2. **The Muse prompt** in one code block, with length, shape and what to attach: "1. this person, 2. your product photo".
3. One line: why this person fits the buyer, and credits used.
4. The person card and image job id, "keep this to use the same person again".

Keep it short. No Soul 2 prompt in the reply unless asked.

## Using the same person again

Use the **same image file** with a new Muse prompt. Do not write the prompt again in Soul 2: it gives a different face. Lost files can be found with `show_generations`. If one person becomes the brand's regular face and drifts between videos, suggest training a Soul character (5–20 images) and quote the price first.

## Example: Collarly

**Card:** Dana, a woman of about 45 with laugh lines, light freckles and shoulder-length brown hair with some grey, loosely clipped back, wearing a plain sage-green crew-neck sweater with pushed-up sleeves.

**Soul 2 prompt:**

> A spontaneous iPhone photo of a woman of about 45 with laugh lines, light freckles and shoulder-length brown hair with some grey, loosely clipped back. She is caught in the middle of saying something to the phone, eyebrows lifted with a half-smile, eyes toward the lens. Natural symmetrical features, ordinary build, realistic skin with visible pores and slight unevenness. She wears a plain sage-green crew-neck sweater with pushed-up sleeves, neckline at the collarbone. Sitting at a wooden craft table in a spare room at home. Behind her: a shelf of folded fabric, a jar of scissors and pens, a white sewing machine. The room is lived-in and slightly messy. Colours are sage, cream and light wood. Soft neutral daylight comes from the left window across her face. The phone is propped at table height: head to waist in frame, slightly off-center, a little tilted, both arms relaxed and hands empty, face fully visible. Phone front camera look, everything in clear focus as in a normal phone photo, light sensor grain, no retouching, no filter. A real creator's video frame, not a studio portrait. Exactly one person, no text, no logos.

## What this is based on

Read 28 December 2026: Higgsfield's Soul 2 settings and its own UGC character guide, and Meta's Muse guide through `muse-video-2.md`. **Changed on purpose:** Higgsfield asks for model-like people in their 20s and early 30s, a selfie at arm's length. We match the buyer's age, keep ordinary faces, and prop the phone so both hands are free. **Not tested yet:** this prompt, the style, and how well Muse keeps the face. After the first real results, write here what worked.
