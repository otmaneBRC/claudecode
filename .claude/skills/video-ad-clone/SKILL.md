---
name: video-ad-clone
description: Turn a winning video ad from a competitor or similar niche into an original ad for the user's own brand, keeping about 80% of its structure, hook style, script style and pacing and improving 20%. Analyzes the video and voiceover shot by shot, then delivers in one run a voiceover script ready to paste into ElevenLabs and one ready-to-paste Muse Video 2 prompt per scene. Use whenever the user shares a video ad and says clone, copy, recreate, remake, "make one like this", "same style for my brand", "this is a winner", or asks to break down a competitor's video ad so they can make their own. Also use for the later steps of such a project, such as sending back the voiceover and clips to be checked and edited into the finished ad. For an original ad with no video to copy (UGC, Mini-VSL, B-roll), use video-ad-maker.
---

# Video ad clone

The user gives a winning ad. You find out why it works, rebuild that for their brand, and make it better. A winning ad is already proven, but nobody knows exactly which part made it win. That is why most of it stays and only a few chosen things change.

## The 80/20 rule

| 80%: keep the mechanics | 20%: make it ours and better |
|---|---|
| Hook type, its first picture, when it pays off | Brand, product, buyer, offer |
| Order of beats and the share of time each gets | Every spoken and written word, in fresh wording |
| Voiceover style: who speaks, tone, sentence length, words per second | Proof and claims, only true ones for this brand |
| Shot rhythm, mix of shot types, camera feel | People, places, props, music |
| Transition and caption style, kind of proof, CTA type | **Two or three upgrades** that fix the weakest moments of the original |

Keep the upgrades to two or three. More than that and it is a new, unproven ad.

Copy how the ad works, never the material itself: no footage, exact lines, distinctive characters, a real person's face or voice, logo, music, reviews or numbers. Those belong to someone else and get ads taken down. If their proof has no true equivalent for this brand, use a different true proof and say so. Never invent a customer, sale or result.

## Files

- `scripts/setup.sh`: installs free transcription and prints the Python to use.
- `scripts/analyze_ad.py`: cuts, frames, transcript, pace. Also times the finished voiceover.
- `scripts/assemble_ad.py`: builds the finished ad from a plan file. Its header documents every option.
- `references/clone-documents.md`: templates for the breakdown, script, scene plan and prompts. Read before step 2.
- `references/selling-script.md`: understanding the buyer, direct response method, proof gate and score. Read before step 3.
- `references/elevenlabs.md`: how to format the voiceover. Read before step 4.
- `references/music.md`: the music prompt and how to fit the track. Read before writing the music prompt.
- `references/production.md`: clip types, credits, consistency, sound. Read before step 5.
- `references/muse-video-2.md`: how to prompt Muse, scene test, transitions, failures. Read before step 5.
- `references/brands/<brand>.md`: brand facts. Create one for a new brand. Collarly exists.

Script paths below are relative to this skill's folder; use full paths when running from elsewhere. Keep each project in `video-ads/<brand>-<short-name>/` in the working folder.

## What one run delivers

When the user runs this skill on an ad, do steps 1–6 in one go and give them everything needed to start making it:

1. **The ElevenLabs script**, in one code block, ready to paste.
2. **The Muse prompts**, one per scene, each in its own code block, ready to paste.
3. **A music prompt**, short, for ElevenLabs Music, matched to the script and the original's energy, so all the files are ready for the edit.

Do not stop for approval in between. Text costs nothing to change, and the user wants to leave with the whole pack. Anything that spends credits still waits for their yes: if you are asked to generate the voice or clips yourself, they must have seen the script first, and you quote the total. Do not use Higgsfield at all until the user says to.

Reply in this order, using the template in `references/clone-documents.md`: short breakdown, what we improved, ElevenLabs script, scene table, prompts, music prompt, what to send back. Put the full documents in the project folder.

## Steps

### 1. Get the ad and the brand

Needed: the video file, and which brand it is for. If the user sends a link that cannot be opened, ask for the file. Take the brand from the conversation or its brand file. For a new brand, read its product page and save the facts with their source. Do not ask for things you can find.

### 2. Analyze the ad

```bash
PY=$(bash scripts/setup.sh)
$PY scripts/analyze_ad.py ad.mp4 project/analysis
```

Look at `hook.png` and every `shots_N.png` sheet. The script measures; you have to see. Correct missed cuts and misheard words. You cannot hear music or emotion, so describe only what the data and picture support, and ask the user when the sound matters.

Work out, with the evidence for each:
- **Hook:** what is seen, said and written in the first 3 seconds, what question it raises, when it is answered.
- **Beats:** the job of each part, its time and its share of the ad.
- **Script style:** point of view, tone, sentence length, words per second, how it moves from story to product, how it asks for the sale.
- **Pictures:** shot length, shot types, places, transitions, captions, when the product first appears.
- **Why it likely works**, and its **weakest two or three moments**.

"Winner" is the user's word unless there are results to show. Explain likely reasons without claiming proof.

### 3. Write our script

Fill in the breakdown and the keep/change table, then the full voiceover. Match the original beat by beat: same job, same share of time, similar sentence rhythm, new words.

Pace: at least as fast as the original, and by default 3–3.5 words per second, because the user wants fast speech and fast scenes. If the original wins with slow, quiet delivery, point out the conflict and recommend one.

Then make it sell by making the buyer feel understood. Read `references/selling-script.md`, start with its "Start with the person" section, and apply its friend test, proof gate, logic and motive tests, and score. The clone keeps the original's shape, but the argument must be ours and must hold together:
- **Put our strongest true proof in the original's proof slot.** If the original has none, adding it is upgrade number one.
- **If the original's story is not true for us, do not bend it until it nearly fits.** Keep its job and timing, and tell a real buyer's story, the brand's real reason, or a demonstration there.
- **If the original is choppy or pushy, keep its beats but not its voice.** Ours is a smooth story about what our buyer wants. When a long original is squeezed into a short ad, drop beats instead of chopping sentences.
- **Name our product by about 40% of the script,** even if the original waits longer. Count that as one of the upgrades, and keep the story going with the product in it.
- A script that fails the friend test or scores under 17 is not delivered, however close it is to the original.

Read it aloud in your head as one person talking to another. If a line could sell any product, make it specific. If `vantix-copy` or another brand copy skill is available, use it for brand facts and claims.


### 4. Make the script ready for ElevenLabs

Read `references/elevenlabs.md`. Turn the wording into the version the voice tool should read: numbers and symbols spelled out, a few delivery tags, nothing that would be spoken by mistake. Add the voice type to look for and the settings outside the block. Describe a type of voice; do not clone the original speaker.

### 5. Plan the scenes

Read both production references. Map each original shot to ours: same job, our content. Every scene has to pass the scene test. Set scene times from the word count and mark them as estimates; the real voice will move them slightly, and each clip has spare footage to absorb that.

Choose free, pair or single for each scene to save credits, and total the cost with an allowance for retries. Use real screenshots or recordings for product pages, listings and sales, and list the ones you need by name.

### 6. Write the Muse prompts

Every scene gets an entry, numbered in the order it appears in the ad, so nothing is left for the user to work out:
- **Single:** its own prompt.
- **Pair:** one prompt that makes two scenes, titled with both numbers ("Scenes 4 + 5"), because Muse charges for at least 4 seconds. If the user asks for strictly one prompt per scene, split the pairs and state the new cost.
- **Free:** no prompt; say exactly which screenshot or clip to use.

Each prompt must work alone: the user pastes it into a tool that knows nothing about the other scenes. So no "same as above" and no unfilled brackets, and the consistency block repeated word for word in each. List length, shape, files to attach and the words spoken over it outside the code block. Tell them to make the hook and one pair first and check those before paying for the rest.

If no reference image exists for the person or product, include a prompt to make one, or describe them fully in every prompt and warn that details may drift.

### 7. When the voice and clips come back

This is a second visit: the user sends the ElevenLabs audio and the Muse clips. No other skill is needed.

- **Voice:** run `analyze_ad.py` on it. Check every word against the script, the pace and the pauses. Its `words.json` sets the real scene times and drives the captions.
- **Clips:** look at frames from every clip. For each: keep, trim, reuse elsewhere, or redo. Name the exact problem and change one instruction in the prompt. Try to save a clip by trimming or cropping before paying for another.

### 8. Edit

Write `plan.json` and run `python3 scripts/assemble_ad.py project/plan.json`. Take cut points from `words.json` so the picture changes on the word it belongs to. Match the original's caption and cut style, with one or two engaging transitions at the turns. Use only music the user may use in ads; without it, deliver with voice and natural sound and say so.

### 9. Check and deliver

Run `analyze_ad.py` on the finished ad and view the sheets. Compare with the original: hook timing, beat shares, words per second, average shot length. Check:
- first 3 seconds make sense on mute
- product and payoff are clearly visible
- captions are spelled right and cover nothing important
- the last word is complete and the ending is not dead air
- every claim is true for this brand
- nothing is copied directly from the original

Send the video with a short note: what we kept, what we improved, what is still weak, and one thing to test next.
