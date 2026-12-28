# Voiceover for ElevenLabs

Checked 28 December 2026 from search summaries of ElevenLabs' docs and blog, not the full pages. Items marked [Ours] are untested choices. Recheck when a read sounds wrong.

## Which model

Default to **Eleven v4**, their most expressive model. Its Speed and Style sliders are not available, so pace has to come from the voice, the writing and the tags. If the read is still too slow, two options:
- raise the tempo of the finished audio slightly in the edit, up to about 1.1x [Ours]
- use Multilingual v2, which has a speed setting from 0.7 to 1.2. Remove every bracketed tag first; older models are not written for them.

## The paste-ready block

The block holds only what the voice should perform. No title, scene numbers, timings or notes, since they would be read aloud.

- **Tags** are short cues in square brackets before the words they affect: `[excited]`, `[rushed]`, `[whispering]`. Use one per clause at most. For a 15–30 s ad, use about 2–4: one at the start for energy and pace, one where the mood turns, one for the CTA [Ours].
- **Pace:** start with a cue such as `[fast, excited]`. Then short sentences, contractions, few commas. A tag cannot rescue a slow voice, so pick a voice that already talks quickly.
- **Pauses:** avoid them in a fast ad. `[short pause]` once before the reveal, if it earns it. Ellipses add hesitation. SSML `<break>` tags do not work in v4.
- **Emphasis:** one or two words in CAPITALS in the whole script.
- **Numbers, prices and symbols** spelled as spoken: "seven ninety-nine", "a hundred patterns".
- **Brand names:** write them normally first and listen. If misread, respell in this block only, and correct the captions in the edit with `fixes`. Collarly may need "Collar-lee".
- **One paragraph, one continuous read.** Separate takes change tone between scenes.

## Outside the block

- **Voice to pick:** gender if it matters, age range, accent, energy, and "conversational, not announcer". Match the original's type of voice, not its actual speaker.
- **Stability:** lower gives livelier, more varied reads; higher is steadier. Start around the middle, lower it if stiff, raise it if it drifts or overacts.
- **Takes:** generate 2–3 and keep the best. Same words can come out quite differently.
- **Word count and target seconds.** Do not count tags as words.

## Example

```text
[fast, excited] Okay, this is what happens when you guess the buckle end. [laughs] Yeah. Crooked. So now I just print the pattern, follow the steps, and it comes out like THIS.
```

## Check when the audio returns

Every word present, no tag spoken aloud, 3–3.5 words per second or the pace chosen for this ad, brand name right, last word complete, no long gaps.
