# How to prompt Muse Video 2

Researched 28 December 2026. The model launched on 16 December 2026, so recheck Meta's guide when results stop matching these notes.

Evidence labels:
- **[Meta]** Meta's official prompting guide or API docs.
- **[Tested]** A published test that shows its prompt and result. Usually one take per prompt, by a company selling access to the model.
- **[Creator]** A pattern used by practitioners, with no controlled comparison.
- **[Ours]** Our inference. Confirm it with our own test videos.

## Hard facts

| Setting | Value |
|---|---|
| Length | 4–30 s, whole seconds [Meta] |
| Output | 720p, 24 fps, sound generated with the picture [Meta] |
| Shapes | 9:16, 3:4, 1:1, 4:3, 16:9, 21:9 [Meta] |
| References | 20 images, 5 videos (30 s in total), 5 audio clips [Meta] |
| Prompt limit | 10,000 characters on fal and Atlas Cloud. Check other apps. |
| Negative prompt box or seed | None on Atlas Cloud. Write exclusions in the prompt. |

Length and shape are set in the app. Write the same values in the prompt. The app settings decide the output.

## The 12 rules

1. **Choose the length by the number of beats.** About 10 s follows the prompt best. It holds up well to about 20 s. Longer takes can drop shots, add cuts or reorder events [Meta]. A five-shot 30 s prompt did keep all its shots in order in one test [Tested], so 30 s is possible but riskier.
2. **Write a scene, not an ad brief.** Say who, where, what happens, camera, sound and look, in plain sentences [Meta, Tested]. "Make a viral cinematic ad" directs nothing.
3. **Only write what should be seen or heard.** Notes such as "add caption later" can be rendered into the video [Meta]. Strategy, hook labels and reasons stay outside the pasted prompt.
4. **Script speech exactly.** Name the speaker, give a short delivery cue, then the line in quotes. Write each line once [Meta]. Also state the language and accent [Creator].
5. **Speak fast by default (user's rule).** Aim for 3–3.5 words per second: 30–35 words for 10 s, 45–52 for 15 s [Ours, not yet tested in Muse]. Ask for it in the voice block too: fast, energetic, no pauses between sentences. Published examples run at about 2 because most are dialogue scenes with pauses; no source we read tested the upper limit. If words slur or get dropped, cut words first. If delivery still drags, tighten the pauses in editing.
6. **Use time ranges for more than one beat.** One action and at most one line per range. Eight of nine timed cuts landed within a second of the request [Tested]. Times are guidance, not exact [Meta].
7. **Cut fast by default (user's rule).** Aim for a new shot every 1.5–2.5 s, 3 s at most: about 5 shots in 10 s, 7 in 15 s. At about 1.5 s per shot, Meta suggests no more than about 16 shots per request [Meta]. Meta also reports that very quick cuts, especially early ones, can be skipped when following a rough 3D video, so do not go below 1.5 s in one generation [Ours]. Check that every shot appears. For faster cutting, trim in editing.
8. **Give the speaker a task.** Hands doing something real beats posing with a product [Creator]. Describe contact, direction and end state: "she threads the strap through the ring and pulls it flat" [Tested].
9. **Give every reference one job.** "Maya from @Image1", "the collar from @Image2, same colour, buckle and stitching" [Meta].
10. **Quote on-screen text exactly and name its surface.** Vague signs get invented words and even invented prices [Meta, Tested]. Add prices, offers, captions and the CTA in editing when they must be right.
11. **Prefer positive wording.** Naming an unwanted thing can make it appear [Meta]. Keep a few useful exclusions at the end: no music, no captions.
12. **Change one thing per retry.** Find the first moment that went wrong, rewrite only that instruction and keep the rest [Tested].

## Prompt order

1. **Format line:** length, 9:16, type of footage, one take or number of shots.
2. **References:** each tag, who or what it is, what must stay the same.
3. **Person and place:** age, hair, clothes, setting, time of day, what they are doing.
4. **Look and camera:** light, 2–3 specific colours or materials, skin and fabric texture, framing, one camera behaviour.
5. **Voice and sound:** language, accent, delivery, 2–3 real location sounds.
6. **Timed beats:** action first, then the quoted line.
7. **Ending:** a final action or a second of quiet, then the short exclusion list.

Length guide: about 100 words for one shot, plus about 40 for each extra shot [Tested]. Talking UGC with detailed realism direction runs longer.

## Default template: fast UGC ad, 15 s

Seven shots, about 45–52 spoken words. One short phrase per shot, so the voice runs across the cuts without a gap. Change the angle, framing or action at every cut.

```text
A 15-second vertical 9:16 UGC phone video, seven quick shots, hard jump cuts, fast pace from the first frame. Real phone footage, candid and unpolished.

[Name] from @Image1: keep [their] face, hair and build. The [product] from @Image2: keep its exact [shape, colour, material, hardware]. Same person, clothes, product and place in every shot.

[Name], [age], [hair, clothes], in [specific place], [time of day]. [Light source]. [Two or three specific colours or materials]. Real skin texture, flyaway hair, clothes with wear, slight hand shake.

[Name] speaks [language, accent], fast and energetic, like telling a friend something exciting, running straight from one sentence into the next with no pauses. One voice throughout, clear words, accurate lip sync. Live phone-mic sound: [sound 1], [sound 2]. Each quoted line is spoken once, in order.

0-2s: Selfie close-up, already moving. [Visible hook action]. [Name] says, "[hook, 6-7 words]"
2-4s: Cut to a close-up of [hands doing the task]. [Name] continues, "[6-7 words]"
4-6s: Cut to a selfie from a new angle. [Name] says, "[6-7 words]"
6-9s: Cut to an overhead of [the key action, start to finish]. [Name] continues, "[9-10 words]"
9-11s: Cut to a tight detail of [product detail]. [Name] continues, "[6-7 words]"
11-13s: Cut to [the result in use]. [Name] continues, "[6-7 words]"
13-15s: Cut to a selfie holding [result]. [Name] says, "[CTA, 6-7 words]"

No music, no captions, no logos.
```

Adjusting it:
- **10 s:** five shots of about 2 s, 30–35 words.
- **20–30 s:** keep the same rhythm in 10–15 s clips and join them. This keeps each prompt inside the length Muse follows best.
- **Voice over hands-only shots:** "continues" means the same voice is heard while the face is out of frame. This is [Ours] and needs testing. If the voice changes or drops, record the voiceover separately and lay it over the shots.
- **One continuous take:** use only when the chosen style needs it. Say "one continuous shot, no cuts" and keep the speech fast.

## References

- **Product:** one sheet with front, side, back and top views, plus close-ups of details that matter. Beats one photo [Meta].
- **Person:** front, side and back views, plus a face close-up. The same words without a reference give a different person each time [Tested].
- **Place:** say "the whole scene takes place in @Image3". Otherwise it can appear as a poster [Meta].
- **Voice:** a clean 10–12 s sample. Write "speaks with the voice of @Audio1" and leave out voice adjectives [Meta]. Use only voices we may use.
- Images outweigh conflicting text, so fix the image first [Meta].
- **Tag format changes by app.** Meta uses `@Image1` and is case-sensitive. OpenArt uses `@image1`. Higgsfield attaches references through its own picker. Match the app.

## Known failures

| Problem | Fix |
|---|---|
| Lines repeat | Each line once in the prompt; end on a wordless action |
| Slurred or dropped words | Fewer words in that range |
| Slow delivery | Strengthen the pace cue, add words, or tighten pauses in editing |
| A quick shot is skipped | Merge it with its neighbour or give it 2–3 s |
| Wrong person speaks | Name the speaker before every quote |
| Music plays anyway | "No music" held in 13 of 14 clips [Tested]. Listen, then replace the audio if needed |
| Label turns mirrored when the product is turned | Keep the label facing camera and avoid turning it; check every frame |
| Invented signs or prices | Quote exact text, or add it in editing |
| Plastic skin or posing | Real texture, a task, one small camera imperfection |
| Unwanted cut | "One continuous shot, no cuts", or shorten the clip |
| Product changes | Product sheet, plus named details to keep |
| Extra beard, glasses or watch | Specify the person or use a character sheet |
| A quiet one-off sound is missing | Add it in editing |

## Rules for ads

- Meta blocks realistic deceptive content such as fake endorsements, plus celebrities and well-known characters. Use a presenter or demonstrator, never an invented customer with a purchase story or earnings claim.
- For digital products, Muse may invent pages, diagrams and instructions. Do not present generated pages as the real product. Overlay real screenshots or screen recordings in editing [Ours].
- Turn off any "enhance", "auto polish" or prompt-rewrite option so the prompt runs as written.
- The same prompt gives a different video each time [Meta]. No prompt guarantees one take. The aim is a high first-take hit rate.

## Check before handing over a prompt

- [ ] Spoken words fit a fast read: 3–3.5 per second
- [ ] A new shot every 1.5–2.5 s, none over 3 s unless the style needs it
- [ ] First range opens on a visible action, not a greeting
- [ ] One action and at most one line per range
- [ ] Every line has a named speaker and appears once
- [ ] Every tag matches an attached file, in the right order
- [ ] No strategy notes, brackets or alternatives left in the prompt
- [ ] Claims are true and approved for the brand
- [ ] Settings listed separately: length, shape, attachments in order, prompt rewrite off

## Conflicts between sources

- Meta advises about 10 s; fal and Higgsfield creators show off single 30 s prompts. Those are selected examples. Default to 10–15 s until our tests show otherwise.
- Meta says avoid needless exclusions; creators use long ban lists. Use a short list.
- Meta says over-rewriting a user's prompt hurts; creators use long structured prompts. Be specific, but cut any sentence that does not change the picture or sound.

## Sources

- Meta prompting guide: https://dev.meta.ai/docs/skills/muse-video-2-guide.md
- Meta API docs: https://dev.meta.ai/docs/muse-video.md
- fal, UGC and realism: https://fal.ai/learn/tools/meta-muse-video-2-ugc-realism-prompting-guide
- OpenArt, 15 clips: https://openart.ai/blog/muse-video-2-prompt-guide/
- Atlas Cloud, 7 prompts: https://www.atlascloud.ai/blog/tips/muse-video-2-prompt-guide
- Higgsfield creator, 30 s ads: https://higgsfield.ai/@brunobenetti/blogs/your-first-ai-video-opus-5-6-muse-video-2-prompts
