# Workflow: voice first, scenes second, edit last

Proposed by the user on 28 December 2026. Replaces the one-shot video as the default. Not yet run end to end.

1. **Script.** Write the full voiceover, 3–3.5 words per second. The user approves it before anything is generated.
2. **Voice.** Make it in ElevenLabs as one continuous read, not line by line. Pick the best take and remove dead air. The user approves the voice.
3. **Timing.** Transcribe the final audio with word timings. Real timings set each scene's length.
4. **Scene list.** One row per scene: exact words, start and end, what changes on screen, transition in and out, references. Every scene must pass the scene test in muse-video-2.md. The user approves the list.
5. **References.** One set for the whole ad: person, product, dog, main places. Attach the relevant ones to every scene prompt.
6. **Scenes.** One Muse prompt per scene, ready to paste. Generate the hook and the main reveal first. Continue only if the look is right.
7. **Real assets.** Use real screenshots or recordings for product pages, listings and sale notifications. Label any illustrative example. Do not present a mock-up as a real sale.
8. **Edit.** Lay scenes on the voice, trim to the action, add transitions, captions, sound effects, music and CTA. Export 9:16.
9. **Check.** Watch once muted, then listen once without the picture.

## Clip length

- Muse's minimum is **4 s**. Generate 4 s and keep the best 1.5–3 s.
- Ask for the main action in the middle, around 1–3 s, so there is spare footage at both ends for the cut.
- One action per clip, already moving in the first frame.
- Quick inserts can share one clip: a 6 s prompt with two 3 s shots in the same place. This saves credits and helps them match.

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

Quoted on Higgsfield on 28 December 2026: 1 credit per second, so 4 credits per 4 s clip. Twelve scenes cost 48 credits before retries. Recheck before generating.
