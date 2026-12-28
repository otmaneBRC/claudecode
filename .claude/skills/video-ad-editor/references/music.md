# Background music

Music sets the mood and drives the pace. In a voiceover ad it stays underneath: if words are hard to catch, it is too loud or too busy.

## Match it to the script

Read the script and name the feeling at three points: hook, turn, ending. Then choose:

| Script and style | Music | Tempo |
|---|---|---|
| Excited friend, UGC, "you have to see this" | Bright pop or light funk, claps, plucky bass | 110–125 |
| Maker story, handmade, cosy | Warm acoustic guitar, soft beat, hand claps | 95–115 |
| Problem then relief | Sparse and slightly tense, then opens up at the fix | 90–110 |
| Bold list, fast facts | Punchy drums, short bass hits | 120–140 |
| Beauty, premium, calm | Smooth electronic or lo-fi, few elements | 80–100 |

If the ad is a clone, match the kind and energy of the original's music, never the track itself. You cannot hear it, so ask the user to describe it in a few words when it matters.

## Where to get it

1. A track the user sends.
2. A track the user makes in ElevenLabs Music, from the prompt you write. This is the default, since they already use ElevenLabs. ElevenLabs says its music is cleared for nearly all commercial uses, including advertisements, with details depending on the plan: https://elevenlabs.io/music-terms. Pick Music v2.5.
3. Meta's own Sound Collection, for ads on Facebook and Instagram.

Popular songs are a problem even when the app offers them: ads need commercial rights. Do not take music from another ad or video. Do not use Higgsfield for music until the user says to.

## Music prompt

Checked 28 December 2026: https://elevenlabs.io/docs/overview/capabilities/music/best-practices

Give one prompt in a code block. Set the length to the ad plus about 10 seconds, so there is room to choose the start. Decide all five things or the model picks the most average answer: genre, mood, instruments, tempo, production era or sound. Then tell the arrangement in order, as you would to a band. Say "instrumental only", because it adds singing by default, and "no voiceover", because ad prompts can produce one.

```text
[Genre], [BPM] BPM, instrumental only, no vocals, no voiceover. [2–4 instruments with detail], [mood], [production sound, such as warm and close or crisp and modern]. Start immediately with just [light groove], no intro. At [seconds] seconds bring in [fuller drums and bass] for a clear lift, then keep it steady. Simple and repetitive, no lead melody, leaving space for a spoken voice on top. Clean ending. [Length] seconds.
```

Audio Reference can guide a track toward a sound, but it is meant for music the user made or owns. Do not suggest uploading the competitor's track.

## Place it

```bash
python3 scripts/music_fit.py music.mp3 --duration 18.4 --cuts 2.0,4.2,6.1,9.5 --reveal 9.5
```

- Use the best start in the plan. It puts the reveal on the lift and as many cuts as possible on beats.
- Then move cuts by up to 0.1 s to their nearest beat. Words come first: leave a cut that would drift off its word.
- Tempo can be read at half or double speed. That does not affect the fit.
- `under_voice_db` 12 is the start; the music also dips a little further under speech. Use 14–16 for busy tracks, 9–11 for soft ones.
- No clear lift in the track is fine. The fit then only uses beats.
