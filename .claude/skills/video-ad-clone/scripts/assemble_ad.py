#!/usr/bin/env python3
"""Build the finished ad from a plan file.   python3 assemble_ad.py plan.json

Paths are relative to the plan. Only "output" and "shots" are required.
{
 "output": "ad.mp4", "width": 1080, "height": 1920, "fps": 24,
 "voice": "voice.mp3", "music": {"file": "bed.mp3", "gain_db": -20},
 "captions": {"words": "voice/words.json", "max_words": 3, "y": 0.66, "highlight": "#FFE14D", "fixes": {"Colorly": "Collarly"}},
 "shots": [{"src": "c1.mp4", "in": 0.8, "dur": 2.1, "speed": 1, "zoom": [1, 1.1], "focus": [0.5, 0.5],
            "fit": "cover", "sound_db": -18, "transition": "whip-left", "transition_dur": 0.2}],
 "sfx": [{"file": "whoosh.wav", "at": 2.0, "gain_db": -12}],
 "text": [{"text": "Dramatization", "from": 0, "to": 3, "y": 0.9, "size": 30}]
}
"transition" is how a shot leaves; default is a hard cut. src may be an image. sound_db keeps a clip's own sound.
"""
import json, subprocess, sys
from pathlib import Path
T = {"whip-left": "slideleft", "whip-right": "slideright", "whip-up": "slideup", "whip-down": "slidedown", "blur": "hblur",
     "zoom": "zoomin", "flash": "fadewhite", "dip-black": "fadeblack", "dissolve": "fade", "wipe-left": "wipeleft", "wipe-right": "wiperight", "circle": "circleopen"}
IMG = {".png", ".jpg", ".jpeg", ".webp"}
def die(m): sys.exit("Plan problem: " + m)
def probe(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(f)], capture_output=True, text=True)
    if r.returncode: die(f"cannot read {f}")
    return json.loads(r.stdout)
def ass_color(h): h = h.lstrip("#"); return f"&H00{h[4:6]}{h[2:4]}{h[0:2]}".upper()
def tc(t): c = max(0, round(t * 100)); return f"{c // 360000}:{c // 6000 % 60:02d}:{c // 100 % 60:02d}.{c % 100:02d}"
def esc(s): return s.replace("\\", "\\\\").replace("{", "(").replace("}", ")").replace("\n", "\\N")

def main():
    if len(sys.argv) != 2: sys.exit(__doc__)
    pf = Path(sys.argv[1]).resolve(); P = json.loads(pf.read_text()); root = pf.parent
    def path(x):
        f = (root / x).resolve()
        if not f.exists(): die(f"missing file {x}")
        return f
    W, H, F = P.get("width", 1080), P.get("height", 1920), P.get("fps", 24)
    shots = P.get("shots") or die("no shots"); out = (root / P["output"]).resolve()
    if any(out == path(s["src"]) for s in shots): die("output would overwrite a source clip")
    cmd, fc, starts, durs, trs, sound = ["ffmpeg", "-v", "error", "-y"], [], [], [], [], []; t = 0
    for i, s in enumerate(shots):
        n = round(s["dur"] * F)
        if n < 2: die(f"shot {i+1} is too short")
        tr = s.get("transition", "cut"); trs.append(tr if i < len(shots) - 1 else "cut")
        if trs[-1] != "cut" and trs[-1] not in T: die(f'shot {i+1}: unknown transition "{tr}". Use cut, ' + ", ".join(T))
        tail = max(1, round(s.get("transition_dur", .2) * F)) if trs[-1] != "cut" else 0
        starts.append(t); durs.append((n, tail)); t += n / F
        f, sp, inn = path(s["src"]), s.get("speed", 1), s.get("in", 0); need = (n + tail) / F
        if f.suffix.lower() in IMG: cmd += ["-loop", "1", "-framerate", str(F), "-t", f"{need + .5:.3f}", "-i", str(f)]; sp = 1
        else:
            pr = probe(f); v = next(x for x in pr["streams"] if x["codec_type"] == "video"); have = float(v.get("duration") or pr["format"]["duration"])
            if inn + need * sp > have + 1.5 / F: die(f'shot {i+1} ({s["src"]}) needs {inn + need * sp:.2f}s of footage including its transition, has {have:.2f}s')
            cmd += ["-ss", f"{inn:.3f}", "-t", f"{need * sp + .2:.3f}", "-i", str(f)]
            if s.get("sound_db") is not None and any(x["codec_type"] == "audio" for x in pr["streams"]): sound.append((i, s["sound_db"], n / F, sp))
        z0, z1 = s.get("zoom", [1, 1]); fx, fy = s.get("focus", [.5, .5]); N = n + tail
        if min(z0, z1) < 1: die(f"shot {i+1}: zoom must be 1 or more")
        pre = f"[{i}:v]setpts=(PTS-STARTPTS)/{sp},fps={F},"
        if s.get("fit", "cover") == "contain":
            fc.append(f"{pre}split[a{i}][b{i}];[a{i}]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=40[bg{i}];[b{i}]scale={W}:{H}:force_original_aspect_ratio=decrease[fg{i}];[bg{i}][fg{i}]overlay=(W-w)/2:(H-h)/2[p{i}]")
        else: fc.append(f"{pre}scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}:(iw-{W})*{fx}:(ih-{H})*{fy}[p{i}]")
        zp = f"scale={2*W}:{2*H},zoompan=z='{z0}+({z1}-{z0})*min(on/{max(1, N-1)}\\,1)':x='(iw-iw/zoom)*{fx}':y='(ih-ih/zoom)*{fy}':d=1:s={W}x{H}:fps={F}," if (z0, z1) != (1, 1) else ""
        fc.append(f"[p{i}]{zp}tpad=stop_mode=clone:stop=3,trim=end_frame={N},setpts=PTS-STARTPTS,setsar=1,format=yuv420p,settb=1/{F}[s{i}]")
    total, cur = t, "s0"
    for i in range(1, len(shots)):
        if trs[i-1] == "cut": fc.append(f"[{cur}][s{i}]concat=n=2:v=1:a=0,fps={F},settb=1/{F}[j{i}]")
        else:
            whip = trs[i-1].startswith("whip"); side = trs[i-1] in ("whip-left", "whip-right"); e = starts[i] + durs[i-1][1] / F
            blur = f"avgblur=sizeX={W//9 if side else 1}:sizeY={1 if side else H//14}:enable='between(t,{starts[i]-.5/F:.4f},{e-.5/F:.4f})'," if whip else ""
            fc.append(f"[{cur}][s{i}]xfade=transition={T[trs[i-1]]}:duration={durs[i-1][1]/F:.5f}:offset={starts[i]:.5f},{blur}fps={F},settb=1/{F}[j{i}]")
        cur = f"j{i}"
    cap, texts = P.get("captions"), P.get("text", [])
    if cap or texts:
        c = cap or {}; size = c.get("size", round(H * .043)); hi = ass_color(c.get("highlight", "#FFE14D")); ev = []
        def line(a, b, st, y, txt, extra=""): ev.append(f"Dialogue: 0,{tc(a)},{tc(b)},{st},,0,0,0,,{{\\an5\\pos({W//2},{round(H*y)}){extra}}}{txt}")
        if cap:
            ws = [dict(w, word=cap.get("fixes", {}).get(w["word"].strip(".,!?"), w["word"].strip(".,!?")) + w["word"][len(w["word"].rstrip(".,!?")):]) for w in json.loads(path(cap["words"]).read_text())]
            groups, g = [], []
            for k, w in enumerate(ws):
                g.append(w); nxt = ws[k+1] if k + 1 < len(ws) else None
                if not nxt or len(g) >= cap.get("max_words", 3) or w["word"][-1:] in ".!?," or nxt["start"] - w["end"] > .35 or len(" ".join(x["word"] for x in g + [nxt])) > 20: groups.append(g); g = []
            for gi, g in enumerate(groups):
                lim = groups[gi+1][0]["start"] if gi + 1 < len(groups) else total
                for k, w in enumerate(g):
                    e = g[k+1]["start"] if k + 1 < len(g) else min(lim, w["end"] + .25)
                    line(w["start"], max(e, w["start"] + .04), "Cap", cap.get("y", .66), " ".join((f"{{\\c{hi}&}}{esc(x['word'])}{{\\c&H00FFFFFF&}}" if j == k else esc(x["word"])) for j, x in enumerate(g)))
        for x in texts: line(x["from"], x["to"], "Txt", x.get("y", .2), esc(x["text"]), f"\\fs{x.get('size', round(H*.036))}")
        st = "Style: {},Inter,{},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,{},1,5,60,60,60,1"
        af = out.with_suffix(".ass")
        af.write_text(f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 0\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\n"
            + st.format("Cap", size, round(size * .09)) + "\n" + st.format("Txt", size, round(size * .06)) + "\n\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n" + "\n".join(ev) + "\n")
        q = str(af).replace("\\", "/").replace(":", "\\:").replace("'", "\\'"); fc.append(f"[{cur}]ass=filename='{q}'[vo]"); cur = "vo"
    k, mix = len(shots), []
    A = "aresample=48000,aformat=channel_layouts=stereo"
    if P.get("voice"):
        vf = path(P["voice"]); vd = float(probe(vf)["format"]["duration"])
        if vd > total + .05: print(f"WARNING: voice is {vd:.2f}s but the shots total {total:.2f}s. Its end will be cut.", file=sys.stderr)
        cmd += ["-i", str(vf)]; fc.append(f"[{k}:a]{A},apad,atrim=0:{total:.4f}" + (",asplit[voice][key]" if P.get("music") else "[voice]")); mix.append("[voice]"); k += 1
    if P.get("music"):
        m = P["music"]; cmd += ["-stream_loop", "-1", "-i", str(path(m["file"]))]
        fc.append(f"[{k}:a]{A},volume={m.get('gain_db', -20)}dB,atrim=0:{total:.4f},afade=t=out:st={max(0, total-.6):.3f}:d=0.6[mu]"); k += 1
        if P.get("voice"): fc.append("[mu][key]sidechaincompress=threshold=0.03:ratio=4:attack=15:release=250[mud]"); mix.append("[mud]")
        else: mix.append("[mu]")
    for i, g, d, sp in sound: fc.append(f"[{i}:a]{A},atempo={sp},volume={g}dB,atrim=0:{d:.4f},afade=t=in:d=0.02,afade=t=out:st={max(0, d-.03):.3f}:d=0.03,adelay={round(starts[i]*1000)}:all=1[n{i}]"); mix.append(f"[n{i}]")
    for j, x in enumerate(P.get("sfx", [])): cmd += ["-i", str(path(x["file"]))]; fc.append(f"[{k}:a]{A},volume={x.get('gain_db', -12)}dB,adelay={round(x['at']*1000)}:all=1[x{j}]"); mix.append(f"[x{j}]"); k += 1
    maps = ["-map", f"[{cur}]"]
    if mix:
        fc.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,apad,atrim=0:{total:.4f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]"); maps += ["-map", "[ao]", "-c:a", "aac", "-b:a", "192k"]
    r = subprocess.run(cmd + ["-filter_complex", ";".join(fc)] + maps + ["-t", f"{total:.4f}", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], capture_output=True, text=True)
    if r.returncode: sys.exit("ffmpeg failed:\n" + r.stderr[-3000:])
    print(f"{out}  {float(probe(out)['format']['duration']):.2f}s (planned {total:.2f}s)")
    for i, s in enumerate(shots): print(f"  {i+1:>2} {starts[i]:6.2f}-{starts[i]+durs[i][0]/F:6.2f}  {s['src']}  -> {trs[i]}")
main()
