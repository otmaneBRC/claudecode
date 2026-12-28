---
name: video-ad-clone
description: Turn a winning video ad from a competitor or similar niche into an original ad for the user's own brand, keeping about 80% of its structure, hook style, script style and pacing and improving 20%. Analyzes the video and voiceover shot by shot, writes the new script, plans credit-saving Muse Video 2 scenes with ready-to-paste prompts, uses a separate ElevenLabs voiceover, then edits everything into a finished 9:16 ad. Use whenever the user shares a video ad and says clone, copy, recreate, remake, "make one like this", "same style for my brand", "this is a winner", or asks to break down a competitor's video ad so they can make their own. Also use for later steps of such a project, such as sending back the voiceover or clips to edit.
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
- `scripts/assemble_ad.py`: builds the final ad from a plan file. Its header documents every option.
- `references/clone-documents.md`: templates for the breakdown, script, scene plan and prompts. Read before step 2.
- `references/production.md`: clip types, credits, consistency, sound. Read before step 5.
- `references/muse-video-2.md`: how to prompt Muse, scene test, transitions, failures. Read before step 5.
- `references/brands/<brand>.md`: brand facts. Create one for a new brand. Collarly exists.

Script paths below are relative to this skill's folder; use full paths when running from elsewhere. Keep each project in `video-ads/<brand>-<short-name>/` in the working folder.

## Steps

Stop for approval where marked. Script and plan changes are free; footage is not.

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

### 3. Write our script — approval

Fill in the breakdown and the keep/change table, then the full voiceover. Match the original beat by beat: same job, same share of time, similar sentence rhythm, new words.

Pace: at least as fast as the original, and by default 3–3.5 words per second, because the user wants fast speech and fast scenes. If the original wins with slow, quiet delivery, point out the conflict and recommend one.

Read it aloud in your head as one person talking to another. If a line could sell any product, make it specific. If `vantix-copy` or another brand copy skill is available, use it for brand facts and claims.

Show: a short breakdown, what we keep, our two or three upgrades and why, the script with word count and time. Then ask for approval.

### 4. Voice

Give the user the clean script to paste into ElevenLabs, with a one-line voice description (age range, accent, energy, pace). Ask for one continuous read. Describe a type of voice; do not clone the original speaker. If they ask you to make it and an ElevenLabs tool is connected, quote the cost first.

When the audio arrives, run `analyze_ad.py` on it. Check every word against the script, the pace and the pauses. Its `words.json` sets the real scene times and drives the captions.

If the user wants the scenes before the voice exists, estimate times from the word count and mark them as estimates.

### 5. Scene plan — approval

Read both production references. Map each original shot to ours: same job, our content. Every scene has to pass the scene test. Then choose free, pair or single for each to save credits, and total the cost with an allowance for retries.

Use real screenshots or recordings for product pages, listings and sales. Ask for the ones you need by name.

### 6. Muse prompts

Give one complete, ready-to-paste prompt per clip, each in its own code block, with length, shape and files to attach listed outside it. Repeat the same consistency block word for word in every prompt. Order: hook, one pair, stop and review, then the rest.

The user pastes them into Muse by default. Generate them yourself only when asked, after quoting the total.

### 7. Review the clips

Look at frames from every clip before editing. For each: keep, trim, reuse elsewhere, or redo. Name the exact problem and change one instruction in the prompt. Try to save a clip by trimming or cropping before paying for another.

### 8. Edit

Write `plan.json` and run `python3 scripts/assemble_ad.py project/plan.json`. Take cut points from `words.json` so the picture changes on the word it belongs to. Match the original's caption and cut style. Put sounds on transitions. Use only music the user may use in ads; without it, deliver with voice and natural sound and say so.

### 9. Check and deliver

Run `analyze_ad.py` on the finished ad and view the sheets. Compare with the original: hook timing, beat shares, words per second, average shot length. Check:
- first 3 seconds make sense on mute
- product and payoff are clearly visible
- captions are spelled right and cover nothing important
- the last word is complete and the ending is not dead air
- every claim is true for this brand
- nothing is copied directly from the original

Send the video with a short note: what we kept, what we improved, what is still weak, and one thing to test next.
