---
name: landing-page-images
description: Plan and write the image prompts for a landing page or product page, section by section, ready to paste into ChatGPT or Gemini (Nano Banana). Decides which sections need an ultra-realistic photo, which need a studio-designed product mockup and which need no image, then gives one finished prompt per image with size, file name and alt text, all sharing one consistent product look. Built for digital products (patterns, guides, ebooks, templates, courses), where the images show what the buyer gets. Use whenever the user wants images, visuals, mockups, a hero image, product bundle shot, "what's inside" or bonus images for a landing page, sales page or store page, shares a page link and asks for better pictures, sends a generated page image to check or fix, or is building a page and needs its images, even if they never say "prompt". It writes prompts and reviews results; it does not generate images. For ads use static-ad-maker.
---

# Landing page images

A digital product cannot be picked up. Until they pay, buyers judge it by the pictures, so the pictures decide if it looks valuable or like junk. Each image has one job: **answer the question its section raises, in one second, better than the text does.**

**The look to beat: rich, full and published.** The user rejected images with plain covers and near-empty booklets as "crap". When in doubt, add real content and pictures to the product, never blank space.

**In:** a page link, page file, section list or just the product.
**Out:** an image plan for the page, then one ready-to-paste prompt per image.

The user makes the images in ChatGPT or Gemini. Do not generate them in Higgsfield or anywhere else unless the user asks for that.

## 1. Read the page

Open the page or file and go through it in order. For each section note its heading, its job, the space for the image and its background color. No page yet? Use the usual order in `references/section-map.md`.

Collect the facts: exact product name, what arrives, how many pages, patterns or videos, category names, bonuses, colors, logo, headline font. Check `references/brands/` first. Look at the images already there and say which to keep.

**Only show what the buyer really gets.** If a guide, tablet, template or bonus is in the picture, it must be on the page's list. Ask only for what is missing and matters: usually the real cover and a few real inside pages.

## 2. Choose the type for each section

Ask what the visitor is thinking there.

| They are thinking | Give them | Why |
|---|---|---|
| "What do I actually get?" | **Studio design** | A file is invisible. A cover, a fan of pages and the results make it a thing with weight and value |
| "What will I have, or how will it feel?" | **Real photo** | Desire needs a real place, real hands, real light |
| "Can I really do this?" | **Real photo of that step** | One honest work-in-progress picture beats three icons |
| "How much is in it, how is it organised?" | **Studio design with 2 to 4 labels** | Numbers need order, not mood |
| "Does it work for others?" | **Customers' own photos only** | Never generate these. No real photos means text reviews with no picture |
| "How do I compare, pay, get answers?" | **No image, or reuse the hero** | Tables, questions and forms are faster without one |

Do not mix the two. A studio mockup dropped into a kitchen looks fake, and a moody kitchen hides what is in the bundle. Read `references/section-map.md` for each section's picture, shape and size.

**Alternate them down the page:** what you get, what you could make, what is inside, how it is done. Seven mockups in a row look like a catalogue, and seven kitchen photos never show the product.

Not every section needs a picture. A usual page has 8 to 14. Put the effort into the first screen, the "what you get" image and the offer image: they carry the sale.

## 3. Lock the product world

This is what makes a page look designed instead of assembled. Decide it once, then keep it. Describe the star example in the same words in every prompt:

- **The covers and pages:** designed first, as flat artwork, following `references/product-design.md`. Read it in full: it decides whether the product looks like 40 dollars or like nothing.
- **The star example:** one finished result that appears in most images. A sewing page built every picture around the same pink checked jacket: cut, pinned, half sewn, finished, on a hanger. That one choice makes a page believable. Pick a specific, beautiful, easy to recognise one.
- **The supporting results:** 2 to 5 others, for range.
- **Colors and props:** two brand colors, one neutral, and 3 or 4 tools of the craft.
- **Light:** soft, from the upper left, in every image.

The colors come from the product. Match each background to the page section it sits on.

## 4. Write the prompts: design, then shoot

In this order, in one chat:

1. **Main cover** as flat artwork.
2. **Six inside pages** as flat artwork, or the user's real pages.
3. **Bonus covers** as flat artwork, each with its own picture.
4. **Hero, offer and bonus images:** photograph those designs.
5. **Real photos:** any time, in their own chat.

Never ask for the designs and the photograph in one prompt. That is what made the rejected images look empty. Steps 1 to 3 are building blocks and do not go on the page.

Read `references/studio-design.md` or `references/real-photo.md` for the type, and `references/prompt-guide.md` for how ChatGPT and Gemini want to be asked. `references/example.md` is a full page done to standard.

- One prompt per image, no blanks to fill.
- Prompts work with **nothing uploaded**: later prompts point to the designs made earlier in the chat. If the user has the real PDF, ask for it once: real pages are the biggest quality jump there is and keep the picture honest. See `references/prompt-guide.md`.
- State the use, the shape, the arrangement, the light, the exact text, and what must stay out.
- Words printed on covers and pages: write them all out, exact, in quotes. Headlines, prices and bullets for the page stay out of the picture.
- **Rich but ordered.** Unlike an ad, a bundle image should feel full: plenty is the value. But one thing is clearly biggest, everything else steps back, and it still reads on a phone.

Then run the check, which catches missing designs, words that lead to blank surfaces, small results, missing shapes and the AI look:

```bash
python3 scripts/check_prompts.py prompts.json
```

## 5. Deliver

Short, no theory:

```
## Image plan
| # | Section | Type | What it shows | Shape | File |

[one line: sections that need no image, and why]

## Part 1: design the product (same chat, in this order)
### A. Main cover   ### B. Inside pages   ### C. Bonus covers
[prompt each. After each: what it must look like before going on]

## Part 2: the page images (same chat)
### 1. [section]: [type]
[prompt]
Alt text: ...

## Part 3: the real photos (new chat)
[prompt]
Alt text: ...
```

Tell them, in plain words:
1. Do not move on from the cover until they would pay for that book. Everything copies it.
2. Stay in the same chat for parts 1 and 2, so the images keep the same product.
3. Send the cover back for a check before making the rest.

Finish with what they must act on: a fact to confirm, a real photo to ask customers for, a bonus shown that is not on the page. For more than 8 images, deliver the first 5 most important and offer the rest, unless they asked for all.

## 6. When images come back

Put them next to `references/brands/good-studio.jpg` when it is there, or the user's favorite page. View each at full size, then at 350 pixels wide, then all side by side.

**Value first:** beside the good ones, does this look as rich? Run the value test in `references/product-design.md`. If it fails, do not polish light or shadows: go back and redo the design. Never call an image ready because it is merely clean and correct.

Then judge honestly:

1. Does it answer its section's question in a second?
2. Same cover, same star example, same light as the others?
3. Every readable word right? Zoom into titles, logo and labels.
4. Believable: shadows touch the objects, sizes make sense, hands and tools are normal, nothing melts together?
5. Edges clean, no white halo, no cut-off corners, background matching the section?
6. Would you believe a studio or a person made it?
7. Is anything shown that the buyer does not get?

Say "ready" or list the faults, then give one fix prompt from `references/prompt-guide.md`. Change one thing at a time.

When all are approved, prepare them for the site: web format, right sizes, small files, phone crops.

```bash
python3 scripts/finish_images.py <folder of images> <output folder>
```

## Honesty

- Say near the bundle image that it is a digital download when it shows books, binders or tools. Shoppers assume that what is pictured is included. If supplies are not included, show finished results more than supplies, and make sure the page says so.
- Never generate customer photos, review pictures, faces for named reviewers, star ratings, badges, screenshots of sales or before-and-after results presented as real.
- A finished result must be one the product really teaches, at a quality a buyer can reach.
- Take the idea from a page the user admires, never its cover, logo, wording or photos.

## Learning

When the user sends pages or images they like, study them and add what is new to `references/what-good-looks-like.md`. When they approve or reject something, note it in the brand file.
