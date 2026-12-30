# Voiceover for ElevenLabs

Checked 28 December 2026 against ElevenLabs' own guide: https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices (section "Prompting Eleven v4"). Items marked [Ours] are untested choices.

## Which model

Default to **Eleven v4**, their most expressive model. It has only Stability and Similarity settings, no Speed or Style slider, so pace has to come from the voice, the writing and the tags. If the read is still too slow, two options:
- raise the tempo of the finished audio slightly in the edit, up to about 1.1x [Ours]
- use Multilingual v2, which has a speed setting from 0.7 to 1.2. Remove every bracketed tag first; older models are not written for them.

## The paste-ready block

The block holds only what the voice should perform. No title, scene numbers, timings or notes, since they would be read aloud.

- **Tags** are short cues in square brackets before the words they affect: `[excited]`, `[laughs]`, `[whispers]`. v4 can also make sound effects, so a vague tag may turn into a noise. Describe the voice: `[excited, fast-talking voice]`. Tags must suit the voice; a calm voice will not hype convincingly. For a 15–30 s ad, use about 2–4: one at the start for energy and pace, one where the mood turns, one for the CTA [Ours].
- **Pace:** start with a cue that fits the script. For a story about the buyer: `[warm, quick, talking to a friend]`. For a playful or surprising ad: `[excited, fast-talking voice]`. Use contractions, and keep the joined sentences joined: a full stop after every few words makes the voice sound robotic. The voice's own recordings strongly shape pace, so pick one that already talks quickly.
- **Pauses:** avoid them in a fast ad. Ellipses (...) add a pause and weight, so use one at most, before the reveal. `<break>` tags do not work in v4.
- **Emphasis:** one or two words in CAPITALS in the whole script.
- **Numbers, prices and symbols** spelled as spoken: "seven ninety-nine", "a hundred patterns".
- **Brand names:** write them normally first and listen. If misread, respell in this block only, and captions use the approved script's spelling. Collarly may need "Collar-lee". v4 also reads IPA between slashes, such as /ˈkɒlərli/.
- **One continuous read.** Generate the whole script at once; separate takes change tone between scenes. Line breaks between thoughts are fine.

## Outside the block

- **Voice to pick:** gender if it matters, age range, accent, energy, and "conversational, not announcer". Match the original's type of voice, not its actual speaker.
- **Stability:** lower gives livelier, more varied reads; higher is steadier. Start around the middle, lower it if stiff, raise it if it drifts or overacts.
- **Takes:** generate 2–3 and keep the best. Same words can come out quite differently.
- **Word count and target seconds.** Do not count tags as words.

## Example

```text
[excited, fast-talking voice] Okay, this is what happens when you guess the buckle end. [laughs] Yeah. Crooked. So now I just print the pattern, follow the steps, and it comes out like THIS!
```

## Check when the audio returns

Every word present, no tag spoken aloud, 3–3.5 words per second or the pace chosen for this ad, brand name right, last word complete, no long gaps.
