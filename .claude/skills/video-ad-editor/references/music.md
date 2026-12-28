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
2. A track the user makes in ElevenLabs Music, from the prompt you write. This is the default, since they already use ElevenLabs. They should check that their plan allows use in paid ads.
3. Meta's own Sound Collection, for ads on Facebook and Instagram.

Popular songs are a problem even when the app offers them: ads need commercial rights. Do not take music from another ad or video. Do not use Higgsfield for music until the user says to.

## Music prompt

Give one prompt in a code block. Ask for the ad's length plus about 10 seconds, so there is room to choose the start.

```text
Instrumental background music for a short social video ad, no vocals. [Mood in 2–3 words]. [Genre], [BPM] BPM, [2–4 instruments]. Starts straight away with a light groove, no long intro. Builds after about [seconds] seconds into a fuller, brighter section with a clear lift, then stays steady. Leaves space in the middle for a voiceover: no lead melody, no solos. Clean ending. [Length] seconds.
```

## Place it

```bash
python3 scripts/music_fit.py music.mp3 --duration 18.4 --cuts 2.0,4.2,6.1,9.5 --reveal 9.5
```

- Use the best start in the plan. It puts the reveal on the lift and as many cuts as possible on beats.
- Then move cuts by up to 0.1 s to their nearest beat. Words come first: leave a cut that would drift off its word.
- Tempo can be read at half or double speed. That does not affect the fit.
- `under_voice_db` 12 is the start; the music also dips a little further under speech. Use 14–16 for busy tracks, 9–11 for soft ones.
- No clear lift in the track is fine. The fit then only uses beats.
