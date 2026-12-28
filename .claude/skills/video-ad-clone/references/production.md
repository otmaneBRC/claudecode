# Workflow: voice first, scenes second, edit last

The voice and the scenes are made separately, then edited together. Not yet run end to end with a real ad.

1. **Script.** Write the full voiceover, 3–3.5 words per second. The user sees it before anything is generated.
2. **Voice.** Make it in ElevenLabs as one continuous read, not line by line. Pick the best take and remove dead air.
3. **Timing.** Plan scenes from the word count first, so prompts can be delivered with the script. When the audio arrives, transcribe it with word timings and use those for the edit.
4. **Scene list.** One row per scene: exact words, start and end, what changes on screen, transition in and out, references. Every scene must pass the scene test in muse-video-2.md.
5. **References.** One set for the whole ad: person, product, dog, main places. Attach the relevant ones to every scene prompt.
6. **Scenes.** One Muse prompt per scene, ready to paste. Generate the hook and the main reveal first. Continue only if the look is right.
7. **Real assets.** Use real screenshots or recordings for product pages, listings and sale notifications. Label any illustrative example. Do not present a mock-up as a real sale.
8. **Edit.** Lay scenes on the voice, trim to the action, add transitions, captions, sound effects, music and CTA. Export 9:16.
9. **Check.** Watch once muted, then listen once without the picture.

## Clip length

- Muse's minimum is **4 s**. Generate 4 s and keep the best 1.5–3 s.
- Ask for the main action in the middle, around 1–3 s, so there is spare footage at both ends for the cut.
- One action per clip, already moving in the first frame.

## Spend credits where they show

Decide each scene's type before writing prompts. Aim to generate about half as many clips as there are scenes.

| Type | Credits | Use for |
|---|---|---|
| **Free** | 0 | Product pages, listings, text cards (real screens), and reused spare footage: new crop, punch-in, speed change |
| **Pair:** two shots and a transition in 4 s | 4 for two scenes | Two simple actions, same person and light, joined by a movement |
| **Single:** one 4 s shot | 4 | The hook, the main payoff, faces and reactions, running dogs, detailed hand work, anything with several things happening |

**Pair rules**
- Each half has one simple action, readable in under 2 s, already moving when it starts.
- Write the transition as one movement across the cut (see muse-video-2.md). Put the cut at 2 s.
- A pair leaves almost no spare footage. If either half needs room, give each its own 4 s clip.
- Never pair the hook or the payoff. If one half fails, both are paid for again.
- Two-second shots are fast for Muse, so test one pair before making the rest.

**Saving on retries**
- Settle the script and scene list before generating. Changes there cost nothing.
- Generate in order: hook, one pair, then stop and review. Then the rest.
- Check whether trimming, cropping or reusing footage can save a take before regenerating.
- Change one instruction per retry. After two failed retries, simplify the scene instead of paying again.
- Show the credit total, with retries, before generating.

## Sound per scene

- **No speaking on camera:** write "No speech. No music." Keep useful natural sound, such as a buckle click. The voiceover goes on top.
- **Speaking on camera:** cut that line from the final ElevenLabs audio, attach it, and end the prompt with `Copy the audio from @Audio1 exactly without any changes.` Then lay the original audio back in the edit. The attached audio must fit the clip length. [Meta method, not yet tested by us]
- In hands-only shots keep faces out of frame, so no lips move against the voice.

## Consistency block

Separate clips do not remember each other. Paste the same block, word for word, into every scene prompt: person, clothes, nails and jewellery, dog, product, light, phone-camera look. Change only the place, action and framing. Use a reference image for anything that must match.

## Transitions

- Hard cuts, whips, zooms and speed changes: add in editing.
- Lens cover, object wipe and match cut: film both halves. Put the exit move at the end of clip A's prompt and the matching entry at the start of clip B's.

## Cost

Quoted on Higgsfield on 28 December 2026: 1 credit per second, so 4 credits per 4 s clip. Twelve separate scenes cost 48 credits before retries; the same twelve as free, pair and single clips cost about 24. Recheck before generating.
