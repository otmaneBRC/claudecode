#!/usr/bin/env python3
"""Measure a video ad (or a voiceover file).

  <python from setup.sh> analyze_ad.py INPUT OUTDIR [--lang en] [--threshold 0.2]

Writes report.md, report.json, words.json, hook.png (first 3 s) and shots_N.png
(start / middle / end of every shot). Audio-only input gives timings alone.
"""
import argparse, json, os, re, subprocess, sys, wave
from pathlib import Path

def run(cmd, **k):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **k)
    if r.returncode: sys.exit(f"Failed: {' '.join(map(str, cmd))[:300]}\n{r.stderr[-1500:]}")
    return r

def transcribe(wav, lang):
    model = Path(os.environ.get("VIDEO_AD_HOME", Path.home() / ".cache/video-ad-clone")) / "model"
    try:
        import numpy as np
        from faster_whisper import WhisperModel
    except ImportError:
        return None, "Transcription is not installed. Run setup.sh and use the Python it prints."
    if not (model / "model.bin").exists(): return None, "Speech model missing. Run setup.sh."
    with wave.open(str(wav)) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    segs, _ = WhisperModel(str(model), device="cpu", compute_type="int8").transcribe(
        a, language=lang, word_timestamps=True, beam_size=5)
    words = [dict(word=w.word.strip(), start=round(float(w.start), 2), end=round(float(w.end), 2),
                  p=round(float(w.probability), 2)) for s in segs for w in s.words]
    def db(x): return round(float(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)), 1) if len(x) else None
    if words:
        mask = np.zeros(len(a), bool)
        for w in words: mask[int((w["start"] - .05) * 16000) if w["start"] > .05 else 0:int((w["end"] + .1) * 16000)] = True
        return words, dict(speech_db=db(a[mask]), between_words_db=db(a[~mask]))
    return words, {}

def main():
    p = argparse.ArgumentParser(); p.add_argument("input"); p.add_argument("out")
    p.add_argument("--lang", default=None); p.add_argument("--threshold", type=float, default=.2)
    a = p.parse_args(); src = Path(a.input).resolve(); out = Path(a.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    info = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", src]).stdout)
    dur = float(info["format"]["duration"])
    vid = next((s for s in info["streams"] if s["codec_type"] == "video" and not s.get("disposition", {}).get("attached_pic")), None)
    has_audio = any(s["codec_type"] == "audio" for s in info["streams"])
    rep = dict(file=src.name, duration=round(dur, 2)); shots = []
    if vid:
        n, d = map(int, vid["avg_frame_rate"].split("/")); fps = n / d if d else 0
        rep.update(size=f'{vid["width"]}x{vid["height"]}', fps=round(fps, 2))
        meta = run(["ffmpeg", "-hide_banner", "-i", src, "-an", "-vf",
                    f"select='gt(scene,{a.threshold})',metadata=print:file=-", "-f", "null", "-"]).stdout
        cuts = []
        for t in map(float, re.findall(r"pts_time:([\d.]+)", meta)):
            if t > .2 and dur - t > .2 and (not cuts or t - cuts[-1] > .2): cuts.append(t)
        edges = [0.0] + cuts + [dur]
        shots = [dict(shot=i + 1, start=round(s, 2), end=round(e, 2), length=round(e - s, 2)) for i, (s, e) in enumerate(zip(edges, edges[1:]))]
        for old in [*out.glob("shots_*.png"), out / "hook.png"]: old.unlink(missing_ok=True)
        lab = "drawtext=text='{}':fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.8:x=6:y=6"
        def grab(times, dest, cols):
            tmp = out / "_f"; tmp.mkdir(exist_ok=True)
            for i, (t, l) in enumerate(times):
                run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, min(t, dur - .08)):.3f}", "-i", src, "-frames:v", 1, "-update", 1,
                     "-vf", "scale=300:534:force_original_aspect_ratio=decrease,pad=300:534:(ow-iw)/2:(oh-ih)/2," + lab.format(l), tmp / f"{i:03d}.png"])
            run(["ffmpeg", "-v", "error", "-y", "-i", tmp / "%03d.png", "-frames:v", 1, "-update", 1, "-vf", f"tile={cols}x{-(-len(times) // cols)}:padding=4", dest])
            for f in tmp.iterdir(): f.unlink()
            tmp.rmdir()
        grab([(i * .25, f"{i * .25:.2f}s") for i in range(int(min(3, dur) / .25))], out / "hook.png", 6)
        fr = [(s["start"] + s["length"] * k, f'S{s["shot"]} {s["start"] + s["length"] * k:.1f}s') for s in shots for k in (.12, .5, .88)]
        for i in range(0, len(fr), 18): grab(fr[i:i + 18], out / f"shots_{i // 18 + 1}.png", 6)
    words, note = [], "No audio track."
    if has_audio:
        wav = out / "audio16k.wav"
        run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-ac", 1, "-ar", 16000, wav])
        words, note = transcribe(wav, a.lang)
        if words is None: print("NOTE:", note, file=sys.stderr); words = []
    if words:
        span = words[-1]["end"] - words[0]["start"]
        rep.update(words=len(words), words_per_second=round(len(words) / span, 2) if span else None,
                   first_word=words[0]["start"], last_word=words[-1]["end"], audio=note,
                   pauses=[dict(at=float(x), length=round(float(y), 2)) for x, y in re.findall(r"silence_start: (-?[\d.]+).*?silence_duration: ([\d.]+)",
                       run(["ffmpeg", "-hide_banner", "-i", wav, "-af", f"silencedetect=n={(note.get('speech_db') or -20) - 14}dB:d=0.2", "-f", "null", "-"]).stderr, re.S)])
        json.dump(words, open(out / "words.json", "w"), indent=1, ensure_ascii=False)
    elif has_audio: rep["audio"] = note if isinstance(note, str) else "No speech found."
    for s in shots: s["speech"] = " ".join(w["word"] for w in words if s["start"] <= (w["start"] + w["end"]) / 2 < s["end"])
    if shots: rep.update(shot_count=len(shots), average_shot=round(dur / len(shots), 2), longest_shot=max(s["length"] for s in shots),
                         shots_in_first_3s=sum(s["start"] < 3 for s in shots))
    rep["transcript"] = " ".join(w["word"] for w in words); rep["shots"] = shots
    json.dump(rep, open(out / "report.json", "w"), indent=1, ensure_ascii=False)
    L = [f"# {src.name}", ""] + [f"- {k.replace('_', ' ')}: {v}" for k, v in rep.items() if k not in ("shots", "transcript", "file", "pauses")]
    L += ["- pauses: " + (", ".join(f'{x["length"]}s at {x["at"]:.2f}' for x in rep.get("pauses", [])) or "none over 0.2s (music under the voice hides pauses)"), "", "## Transcript", "", rep["transcript"] or "(none)", ""]
    unsure = [w["word"] for w in words if w["p"] < .5]
    if unsure: L += ["Check these uncertain words: " + ", ".join(unsure), ""]
    if shots:
        L += ["## Shots", "", "| Shot | In-out | Length | Speech |", "|---|---|---:|---|"] + [f'| {s["shot"]} | {s["start"]}-{s["end"]} | {s["length"]} | {s["speech"]} |' for s in shots]
        L += ["", "Cuts are detected by picture change. Whips, dissolves and match cuts can be missed; confirm on the sheets."]
    (out / "report.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
main()
