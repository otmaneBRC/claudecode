---
name: video-ad-maker
description: Create an original video ad from just a video type and a product, with no reference video. Writes a script that sells and gives ready-to-paste Muse Video 2 prompts - one single 15-20 second prompt for talking-to-camera UGC, or a voiceover script for ElevenLabs plus one prompt per scene for Mini-VSL, B-roll with AI voiceover and other types. Also trains itself - when the user sends winning ads and says learn this, train the skill, study this type or add this example, it updates the playbook for that video type. Use whenever the user asks for a UGC video, Mini-VSL, VSL, B-roll ad, product demo or any other ad type for a brand or product, or sends example ads to learn from. To copy one specific ad's structure, use video-ad-clone.
---

# Video ad maker

Two jobs:
- **Make:** the user names a video type and a product. Deliver the script and prompts, ready to paste, in one run.
- **Train:** the user sends winning ads of a type. Study them and improve that type's playbook. Follow `references/training.md`.

If one ad arrives and it is unclear whether to learn from it or copy it, the words decide: "train", "learn", "this type" means Train; "make one like this", "clone" means `video-ad-clone`.

## Types

| Type | Playbook | What the user gets |
|---|---|---|
| UGC: a person talks to camera | `references/types/ugc.md` | **One** Muse prompt, 15–20 s, speech included |
| Mini-VSL | `references/types/mini-vsl.md` | ElevenLabs script + one prompt per scene |
| B-roll + AI voiceover | `references/types/broll-voiceover.md` | ElevenLabs script + one prompt per scene |
| Any other | make a new file from `references/types/_template.md` | By default, script + one prompt per scene |

Shared guides: `references/script.md` (selling script), `references/muse-video-2.md` (prompting), `references/production.md` (scenes and credits), `references/elevenlabs.md` (voice), `references/music.md`, `references/brands/<brand>.md` (facts).

## Make

### 1. Brief
Take the type, brand and product from the request. Find the rest yourself: brand file, product page, brand copy skills such as `vantix-copy`. For a new brand, save the facts with their source. Collect its proof too: units sold, rating, best reviews, guarantee. If none can be found, ask the user for them in one short question. Ask only when the product is unknown or a missing fact would change the whole ad. If the type is not named, pick the one that best answers the buyer's main doubt and say why in one line.

### 2. Read the playbook
Read the type's playbook and the one or two studies it lists as closest to this product. Its **Training level** says how far to trust it. If no ads have been studied for this type, say so in one line and continue with the starter version.

### 3. Script
Follow `references/script.md` in full: start with the person (situation, problem, desire), then proof bank, the five sale lines, three drafts from different leads, then the score. The script is the most important part of the job, and the user has rejected proofless ones and doubted robotic ones. They want a smooth story about what the buyer wants, so the buyer feels understood and never pitched. Do not deliver a script that fails the friend test, fails the proof gate or scores under 17. Deliver the best draft with the two next-best hooks.

The playbook gives the shape; `script.md` gives the sale. Studies teach how an ad works. Do not reuse their sentences.

### 4. Build the prompts

The user's fixed rule:
- **UGC = one prompt for the whole ad, with the voice inside it.** Never split it into scenes, and never send the voice to ElevenLabs.
- **Every other type = separate 4 s clips, one prompt each.** A 4 s clip holds two quick scenes or one scene that deserves it. The voice comes from ElevenLabs.

**UGC: one prompt.** Default 15 s; up to 20 s if the script earns it. The person speaks inside Muse, so there is no ElevenLabs script. Put every spoken line in quotes, once, against its time range. Change the angle, framing or action every 2–3 s so it does not feel like one long talking head. Captions and music come later in the edit.

**UGC with a character image:** when the user mentions the Higgsfield skill, Soul 2, or wants an image of the person, also follow `ugc-character`. It makes the image and gives the person description used in the Muse prompt. Deliver both together. Without that request, write the prompt so it works with no image, and offer the image in one line.

**Everything else: one prompt per scene.** Most scenes last about 2 s on screen; give 3–4 s to those that deserve it (hook, demonstration, payoff, reaction). Muse makes at least 4 s, so pair two simple 2 s scenes in one 4 s prompt with a transition between them, and give busy scenes their own 4 s. Title pairs "Scenes 4 + 5". Real screenshots need no prompt. Follow `production.md`.

Every prompt works alone when pasted: no "same as above", no empty brackets, the same person and look described word for word each time.

### 5. Deliver
Reply in this order, short:
1. One line: type, buyer, lead, and the proof it stands on. If a fact needs the user's check, say which.
2. The script. For voiceover types, the ElevenLabs block with voice and settings.
3. Two alternative hooks, each with its first picture. For UGC, say which line and time range to swap.
4. Scene table for voiceover types: time, words, picture, how it is made. Credit estimate with retries.
5. Muse prompt or prompts, each in its own code block. Above each: length, shape, files to attach.
6. Music prompt for voiceover types.
7. What to make first and what to send back. For voiceover types, add a short edit plan the user can follow in any editor: clip order, in and out times, captions, transitions, where the music dips. If a video editing skill is available, offer it instead.

Do not stop for approval before delivering text. Do not use Higgsfield until the user says to; asking for `ugc-character` is a yes for its character images only. Never spend credits without a yes to the quoted cost.

## After results
When the user says how an ad performed, record it in that type's playbook under Results with the numbers and dates given. Real results outrank patterns from other people's ads.
