---
name: video-ad-editor
description: Edit a set of AI or phone clips, a voiceover and optional music into a finished, ready-to-post video ad with animated word-by-word captions, engaging transitions, zooms, sound effects and background music matched to the script and style. Use whenever the user sends clips and a voice file and says edit this, put it together, merge, finish the ad, add captions, subtitles, transitions, effects or music, or make the edit better or faster, including after the video-ad-clone skill when the Muse clips and ElevenLabs voice are ready. Also use to restyle, tighten or fix an existing video ad edit.
---

# Video ad editor

Turn the voice and clips into an ad people keep watching. The voice is the spine: every cut, caption and sound is placed against its words. Effects exist to make a word, a change or a reveal land. An effect that does neither is noise.

## Files

- `scripts/setup.sh`: installs free transcription, prints the Python to use.
- `scripts/analyze_ad.py`: word timings for a voice; cuts and frame sheets for a clip or finished ad.
- `scripts/music_fit.py`: tempo, beats and biggest lift of a track, and where to start it.
- `scripts/edit_ad.py`: makes the video from `plan.json`. Its header lists every option.
- `references/edit-style.md`: choosing captions, transitions, zooms and sounds. Read before planning.
- `references/music.md`: choosing, prompting and placing music. Read before planning.

Script paths are relative to this skill's folder. Work in the ad's project folder, normally `video-ads/<brand>-<short-name>/`.

## Rules from the user

- Fast speech, fast scenes, nice captions, engaging transitions, music that matches the script and the style.
- **Do not use Higgsfield until the user says to**, for music, sounds or anything else.
- Never spend credits on any service without their yes to the quoted cost.

## Steps

### 1. Gather

Needed: clips and voice. Useful: the script, scene plan and reference ad from `video-ad-clone`, music, logo, real screenshots. Look in the project folder first. If a clip is missing, edit around it or say exactly which one is needed.

### 2. Check what came in

```bash
PY=$(bash scripts/setup.sh)
$PY scripts/analyze_ad.py voice.mp3 project/voice
$PY scripts/analyze_ad.py clip1.mp4 project/clips/1     # every clip
```

Run the clips at the same time. View every sheet. For each clip note the best seconds, and anything to avoid: warped hands, changing product, wrong text, late action. Compare the voice with the script word for word. Clips can arrive with random names, so match them to scenes by what they show.

### 3. Plan the edit

Read both references, then decide in this order:

1. **Voice:** trim silence at both ends. If it runs under 3 words per second and the ad should be fast, raise the tempo to about 1.1.
2. **Cuts:** place each picture change on the word it belongs to, using `words.json`. New picture every 1.5–2.5 s. A shot that must run longer gets a `punch_at` zoom.
3. **Hook:** first frame already moving, with a short title that is readable on mute.
4. **Captions:** one style that fits the ad. Pass the approved script so spelling is exact.
5. **Transitions:** two or three special ones per 15 s, on the turns of the story. The rest are hard cuts.
6. **Music:** start point from `music_fit.py`, so the biggest lift meets the reveal. Then nudge cuts up to 0.1 s onto the beat, as long as they still fit the words.
7. **Sound:** `auto_sfx` covers transitions. Add natural sounds from the clips where they help.
8. **End:** the call to action stays readable for at least 1.5 s. No dead air.

If this ad is a clone, match the original's caption feel, cut speed and kind of transitions. The 80/20 rule covers the edit too.

### 4. Build, look, fix

Render with `--preview` first. It is fast, so use it to iterate. Then check it properly:
- Run `analyze_ad.py` on it and view the sheets, plus several frames in a row across each special transition.
- **First three seconds on mute:** is it clear what this is and why to stay?
- **Captions:** spelling, timing, and nothing important behind them.
- **Zooms and crops:** product and faces stay in frame.
- **Every shot:** new picture, new information. Replace or shorten the dullest one.
- **Sound:** you cannot hear, so rely on measurements and say so. Read the script's warnings. Ask the user to listen for music volume and mood.

Fix what you find and preview again. Render the full version when it holds up.

### 5. Deliver

Send the finished video with a few plain lines: what the edit does, what you had to work around, anything they should listen for. Offer one worthwhile change, not a menu. If there is no music yet, deliver without it and give the ready-to-paste music prompt from `references/music.md`.

Before calling it ready to post, check that claims, prices and any customer story are true, and that acted customer scenes are labelled "Dramatization".
