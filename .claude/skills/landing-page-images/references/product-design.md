# Design the product first

The user rejected the first images this skill made, 29 December 2026: "the bonuses look not valuable at all, look crap", "the books look very very simple, like the product is really not valuable".

They were right, and the cause was the method. One prompt asked for a cover, five bonuses, pages and a photograph all at once. The tool spent its effort on placing objects and left every surface nearly blank: a logo and a title on cream, seven times.

**So work like a studio. First design the cover, the pages and the bonus covers as flat artwork. Then photograph them.** Each design gets a whole image of attention, so it comes out rich, and every later image reuses it.

Value on a screen is **visible work**: pictures, structure, useful content, finish. Empty space says "nothing in here".

## What the good ones have and ours did not

| | Beauty Crafts, Freestone | Our rejected Loomly images |
|---|---|---|
| **Main cover** | Artwork or a photo over at least half of it. "250+" or the title fills a third to a half | Logo and small text on blank cream |
| **Published details** | Format tag, edition, one-line promise, row of three facts, seal | None |
| **Contrast** | One dark or rich cover that stands out from everything | Cream book, cream guides, cream background |
| **Inside pages** | Code, category, title, photo of the result, table, colored bar, numbered steps | One chart on white |
| **Bonuses** | Each has its own photo cover, its own pages and its own objects | Five identical thin leaflets in a row |
| **Results** | Big, glossy, in front of the book, touching it | Small, thin, off to the side, alone |
| **Depth** | Four or five layers, tightly overlapped | Everything flat, with gaps |

## The main cover

Pick one style that suits the product:

1. **Photo cover.** A rich close photograph of the finished results in their world fills the lower 55 to 65% and runs off the edges. It fades into a deep solid color where the title sits. Strongest for craft, outdoor, food, home.
2. **Illustrated cover.** Hand-painted ornament from the craft itself grows in from all four edges and frames the title. Soft, feminine, giftable.
3. **Split cover.** Light top with a large title, a real photo of the result filling the whole lower half. Good for guides and workbooks.

On all of them:
- **One huge thing to read:** the number if there is a good one ("50", "250+"), or the two most wanted words. It takes a third of the cover.
- **Shorten the name.** "The Loomly Boutique Bead Loom Pattern & Calm-Selling Kit" cannot be read at phone size. Cover: "50 Bead Loom Patterns". The full name can be one small line, or stay on the page.
- **Logo small,** at the bottom or top. It is not the picture.
- **Two or three published details,** all true: a format tag ("Printable pattern book"), one line on what is inside, three facts in a row ("50 patterns, 5 collections, large print").
- **Rich color** from the product, with strong contrast to the section background and to the pages behind.

## The inside pages

Make 6 to 8, on one layout, each with its own result and color. A page looks worth paying for when it carries:
1. a small colored tag with category or code, and a clear title
2. **a real photo of the finished result,** large
3. the useful part: chart, table, diagram, checklist
4. a key or list with real labels
5. a colored bar or numbered steps with small drawings
6. a page number and footer

Give the exact words for titles, labels and the short lines. Today's tools can set this much text when it is written out for them. Never ask for gray lines, blank boxes or "text too small to read" on pages the visitor will look at.

**The pages must match the product.** Best source: the user's real pages (see `prompt-guide.md`). If the real pages are plain, say so kindly: a richer picture than the real file leads to refunds, and improving the PDF raises the value of everything. Do not show photos, tables or lessons that the file does not have.

## The bonuses

A bonus must look like something you would pay for alone.
- **Its own photo cover** showing its own subject: jars of beads for a supplier list, a market table for a selling guide, a price tag on a bracelet for a price sheet.
- **One family:** same layout and type as each other, a different color each. The main book stays the largest and darkest.
- **Its own useful pages** when it has its own image.
- **A "Bonus" tag** set small inside the cover design. No starburst.
- **Real thickness.** Books and workbooks, never stapled leaflets.

More than six: show the best four as books and the rest as pages on a clipboard or in a folder.

## Prompt: cover artwork

```text
Design the front cover of a premium printed [pattern book], as finished flat artwork seen straight on, 3:4 vertical, filling the whole image edge to edge. It should look like a bestseller from a specialist publisher, the kind sold for 40 dollars in a craft bookshop. Not a mockup: no book, no table, no shadow.

PICTURE
[Lower 60%: what the photo shows, how close, materials, light, how it runs off the edges and fades into the color above. Or the illustration and how it frames the title.]

COLOR
[Main color hex, title color hex, accent hex.]

TYPE, from top to bottom
- [Tag: "...", small capitals in a thin rounded frame]
- [Huge: "...", type style, how much of the cover it takes]
- [Title: "..."]
- [One line: "..."]
- [Bottom row: three facts, each a bold number over a small word]
- [Logo: "...", small, where, how it looks]

FINISH
Generous but full: every part of the cover is designed. Strong contrast, confident sizes, neat margins, one clear order for the eye.

TEXT, exactly as written, each once:
[...]

KEEP OUT
Other words, barcodes, author names, prices, watermarks, clip art.
```

## Prompt: page designs

Ask for six on one image: "a sheet of six finished printed pages in two rows of three, flat, straight on, equal gaps, on a mid-gray background". Describe the shared layout once, then list the six with color, result, title and words. For a page shown large later, make it alone.

## Prompt: bonus covers

Ask for all of them on one image, equal size, flat, straight on. Describe the family layout once, then give each its color, its photo and its words. If titles come out wrong with six, ask for three and three.

## The value test

Look at each design alone before going on. All must be yes:
1. Would someone pick this up in a shop and guess 30 dollars or more?
2. Can you tell what it is about **with all words covered**?
3. Is at least half of the cover a picture or artwork?
4. Is there one huge thing to read at 100 pixels wide?
5. Would each bonus sell on its own? Are no two of them the same picture?
6. Does a page teach something just by looking at it?

One "no": redo the design now. A weak cover cannot be saved by nice light later.
