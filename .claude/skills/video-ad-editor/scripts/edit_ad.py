#!/usr/bin/env python3
"""Edit clips, voice, music, captions and effects into a finished ad.

  python3 edit_ad.py plan.json [--preview]      --preview: half size, fast, saved as *_preview.mp4

Paths are relative to the plan. Only "output" and "shots" are required. Times are seconds in the finished ad.
{
 "output": "ad.mp4", "width": 1080, "height": 1920, "fps": 24,
 "voice": {"file": "voice.mp3", "at": 0, "trim": [0, 18.2], "tempo": 1.0},
 "music": {"file": "bed.mp3", "start": 4.2, "under_voice_db": 12, "fade_out": 0.8},
 "captions": {"words": "voice/words.json", "script": "script.txt", "style": "pop", "y": 0.6,
              "max_words": 3, "highlight": "#FFE14D", "keywords": ["sold", "three days"], "upper": false},
 "shots": [{"src": "c1.mp4", "in": 0.8, "dur": 2.1, "speed": 1, "zoom": [1, 1.1], "focus": [0.5, 0.5], "fit": "cover",
            "punch_at": [1.2], "fx": "punch", "look": "warm", "sound_db": -18,
            "transition": "whip-left", "transition_dur": 0.2}],
 "auto_sfx": true,
 "sfx": [{"file": "ding", "at": 9.1, "gain_db": -14}],
 "text": [{"text": "Dramatization", "from": 0, "to": 3, "y": 0.2, "size": 34, "style": "plain"}]
}
shots.src     video or image. "transition" is how a shot leaves; default is a hard cut.
shots.fx      how it arrives: punch, shake, glitch, flash. shots.punch_at: snap zoom in, then out, at these seconds of the shot.
shots.look    none, warm, cool, vivid, soft. shots.sound_db keeps the clip's own sound.
captions      styles: pop, box, big, clean. "script" keeps the script's exact spelling with the voice's timing.
sfx.file      a file, or a built-in: whoosh swish pop click impact riser ding shutter. "at" is when it starts.
text.style    plain, title (large), label (dark box).
"""
import difflib, json, re, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; FONTS = HERE.parent / "assets/fonts"
T = {"whip-left": "slideleft", "whip-right": "slideright", "whip-up": "slideup", "whip-down": "slidedown", "zoom": "zoomin", "blur": "hblur",
     "flash": "fadewhite", "dip-black": "fadeblack", "dissolve": "fade", "wipe-left": "wipeleft", "wipe-right": "wiperight", "circle": "circleopen"}
LOOK = {"none": "", "warm": "colorbalance=rm=.04:bm=-.05:rh=.02:bh=-.03,eq=saturation=1.06:contrast=1.03,", "cool": "colorbalance=rm=-.03:bm=.05,eq=contrast=1.04,",
        "vivid": "eq=saturation=1.18:contrast=1.06,", "soft": "eq=contrast=.95:brightness=.015:saturation=.95,"}
FX = {"punch", "shake", "glitch", "flash", None}
CAP = {"pop": ("Ad Montserrat", .054, "AdMontserrat"), "box": ("Ad Montserrat", .050, "AdMontserrat"), "big": ("Ad Anton", .092, "AdAnton"), "clean": ("Ad Poppins", .040, "AdPoppins")}
AUTO = {"whip-left": ("whoosh", -15), "whip-right": ("whoosh", -15), "whip-up": ("whoosh", -15), "whip-down": ("whoosh", -15), "zoom": ("swish", -16), "blur": ("swish", -18),
        "flash": ("shutter", -17), "circle": ("swish", -18), "wipe-left": ("swish", -18), "wipe-right": ("swish", -18)}
AUTOFX = {"punch": ("pop", -19), "shake": ("impact", -13), "glitch": ("click", -14), "flash": ("shutter", -17)}
IMG = {".png", ".jpg", ".jpeg", ".webp"}
def die(m): sys.exit("Plan problem: " + m)
def probe(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(f)], capture_output=True, text=True)
    if r.returncode: die(f"cannot read {f}")
    return json.loads(r.stdout)
def lufs(f, ss=0, d=None):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-ss", str(ss)] + (["-t", str(d)] if d else []) + ["-i", str(f), "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r); return float(m[-1]) if m else -23.0
def col(h):
    h = h.lstrip("#")
    if not re.fullmatch(r"[0-9A-Fa-f]{6}", h): die(f"colour #{h} should look like #FFE14D")
    return f"&H{h[4:6]}{h[2:4]}{h[0:2]}&".upper()
def tc(t): c = max(0, round(t * 100)); return f"{c // 360000}:{c // 6000 % 60:02d}:{c // 100 % 60:02d}.{c % 100:02d}"
def esc(s): return s.replace("\\", "/").replace("{", "(").replace("}", ")").replace("\n", "\\N")
def norm(w): return re.sub(r"[^\w]", "", w.lower())

def align(words, script):
    """Give the script's own words the timing of the spoken ones."""
    text = [w for w in re.sub(r"\[[^\]]*\]", " ", script).split() if norm(w)]; words = [w for w in words if norm(w["word"])]; out = []
    for op, a, b, c, d in difflib.SequenceMatcher(None, [norm(w["word"]) for w in words], [norm(w) for w in text], autojunk=False).get_opcodes():
        if op == "equal": out += [dict(words[a+i], word=text[c+i]) for i in range(b - a)]
        elif op == "replace":
            s, e, sizes = words[a]["start"], words[b-1]["end"], [len(x) + 1 for x in text[c:d]]; acc = 0
            for x, z in zip(text[c:d], sizes): out.append(dict(word=x, start=s + (e - s) * acc / sum(sizes), end=s + (e - s) * (acc + z) / sum(sizes))); acc += z
            print(f'Check: heard "{" ".join(w["word"] for w in words[a:b])}", captions say "{" ".join(text[c:d])}"', file=sys.stderr)
        elif op == "delete": print(f'WARNING: voice says extra words not in the script: "{" ".join(w["word"] for w in words[a:b])}"', file=sys.stderr)
        else: print(f'WARNING: script words missing from the voice: "{" ".join(text[c:d])}"', file=sys.stderr)
    return out

def captions(P, root, path, W, H, total, voice):
    c, ev = P.get("captions"), []; styles = []
    def width(txt, font, size):
        try:
            from PIL import ImageFont
            return ImageFont.truetype(str(FONTS / f"{font}.ttf"), 100).getlength(txt) * size / 100 * .83
        except Exception: return len(txt) * size * .52
    def style(n, font, size, out, sh, back="&H64000000", bs=1): styles.append(f"Style: {n},{font},{size},&H00FFFFFF,&H00FFFFFF,&H00101010,{back},0,0,0,0,100,100,0,0,{bs},{out},{sh},5,40,40,40,1")
    def ev_(layer, a, b, st, y, txt, x=W // 2): ev.append(f"Dialogue: {layer},{tc(a)},{tc(b)},{st},,0,0,0,,{{\\an5\\pos({x},{round(H * y)})}}{txt}")
    if c:
        st = c.get("style", "pop")
        if st not in CAP: die("caption style must be " + ", ".join(CAP))
        fam, rel, ff = CAP[st]; size = c.get("size", round(H * rel)); hi = col(c.get("highlight", "#FFE14D")); y = c.get("y", .6); up = c.get("upper", st == "big")
        off, trim, tempo = voice.get("at", 0), voice.get("trim", [0, 1e9]), voice.get("tempo", 1)
        ws = json.loads(path(c["words"]).read_text()); ws = [w for w in ws if trim[0] <= (w["start"] + w["end"]) / 2 <= trim[1]]
        if c.get("script"): ws = align(ws, path(c["script"]).read_text())
        fixes = c.get("fixes", {})
        ws = [dict(word=re.sub(r"^\W*|\W*$", "", w["word"]) and re.sub(re.escape(w["word"].strip(".,!?;:")), fixes.get(w["word"].strip(".,!?;:"), w["word"].strip(".,!?;:")).replace("\\", ""), w["word"], count=1),
                   start=off + max(0, w["start"] - trim[0]) / tempo, end=off + (w["end"] - trim[0]) / tempo) for w in ws]
        ws = [w for w in ws if w["word"]]
        keys = set()
        for k in c.get("keywords", []):
            kk = [norm(x) for x in k.split()]; hit = False
            for i in range(len(ws) - len(kk) + 1):
                if [norm(w["word"]) for w in ws[i:i+len(kk)]] == kk: keys |= set(range(i, i + len(kk))); hit = True
            if not hit: print(f'WARNING: keyword "{k}" is not in the captions', file=sys.stderr)
        n = c.get("max_words", {"big": 1, "clean": 5}.get(st, 3)); mx = W * .86
        style("Cap", fam, size, round(size * (.055 if st == "clean" else .11)), round(size * .05)); style("Box", fam, size, round(size * .17), 0, bs=3)
        groups, g = [], []
        for i, w in enumerate(ws):
            g.append(i); nx = ws[i+1] if i + 1 < len(ws) else None; txt = " ".join(ws[k]["word"] for k in g + ([i+1] if nx else []))
            if not nx or len(g) >= n or w["word"][-1] in ".!?," or nx["start"] - w["end"] > .35 or width(txt.upper() if up else txt, ff, size) > mx: groups.append(g); g = []
        for a, b in zip(groups, groups[1:]):  # no lonely last word when one can move over
            if len(b) == 1 and len(a) > 2 and ws[a[-1]]["word"][-1] not in ".!?," and ws[b[0]]["start"] - ws[a[-1]]["end"] <= .35: b.insert(0, a.pop())
        for gi, g in enumerate(groups):
            t0 = ws[g[0]]["start"]; lim = ws[groups[gi+1][0]]["start"] if gi + 1 < len(groups) else total; stop = min(lim, ws[g[-1]]["end"] + .3) if lim - ws[g[-1]]["end"] > .3 else lim
            tx = [esc(ws[k]["word"].upper() if up else ws[k]["word"]).rstrip(",.") if st != "clean" else esc(ws[k]["word"]) for k in g]
            wd = width(" ".join(tx), ff, size); fit = f"\\fs{int(size * mx / wd)}" if wd > mx else ""
            if st == "clean":
                ev_(1, t0, stop, "Cap", y, f"{{{fit}\\fad(60,0)}}" + " ".join(f"{{\\1c{hi}}}{x}{{\\1c&HFFFFFF&}}" if k in keys else x for k, x in zip(g, tx))); continue
            for j, k in enumerate(g):
                a = ws[k]["start"] if j else t0; b = ws[g[j+1]]["start"] if j + 1 < len(g) else stop
                if b - a < .02: continue
                enter = "\\fscx86\\fscy86\\t(0,90,\\fscx100\\fscy100)" if not j else ""
                if st == "box":
                    ev_(0, a, b, "Box", y, f"{{{fit}\\1a&HFF&\\3a&HFF&}}" + "\\h\\h".join(f"{{\\3a&H00&\\3c{hi}}}{x}{{\\3a&HFF&}}" if i == j else x for i, x in enumerate(tx)))
                    ev_(1, a, b, "Cap", y, f"{{{fit}}}" + "\\h\\h".join(f"{{\\1c&H101010&\\3a&HFF&\\4a&HFF&}}{x}{{\\1c&HFFFFFF&\\3a&H00&\\4a&H64&}}" if i == j else x for i, x in enumerate(tx))); continue
                if st == "big": ev_(1, a, b, "Cap", y, f"{{{fit}\\fscx70\\fscy70\\t(0,70,\\fscx108\\fscy108)\\t(70,130,\\fscx100\\fscy100)" + (f"\\1c{hi}" if set(g) & keys else "") + "}" + " ".join(tx)); continue
                ev_(1, a, b, "Cap", y, f"{{{fit}{enter}}}" + " ".join(f"{{\\1c{hi}}}{x}{{\\1c&HFFFFFF&}}" if i == j or g[i] in keys else x for i, x in enumerate(tx)))
    style("plain", "Ad Poppins", round(H * .030), 2, 1); style("title", "Ad Montserrat", round(H * .058), round(H * .005), 2); style("label", "Ad Poppins", round(H * .034), round(H * .008), 0, bs=3)
    for x in P.get("text", []):
        s = x.get("style", "plain"); s in ("plain", "title", "label") or die("text style must be plain, title or label"); sz = x.get("size", round(H * {"plain": .030, "title": .058, "label": .034}[s])); lines = []
        for para in x["text"].split("\n"):
            cur = ""
            for w in para.split():
                if cur and width(cur + " " + w, "AdMontserrat", sz) > W * .84: lines.append(cur); cur = w
                else: cur = (cur + " " + w).strip()
            lines.append(cur)
        ev_(3, x["from"], x["to"], s, x.get("y", .2), f"{{\\fs{sz}\\fad({80 if x['from'] > 0 else 0},80)" + ("\\fscx90\\fscy90\\t(0,110,\\fscx100\\fscy100)" if s == "title" and x["from"] > 0 else "") + "}" + "\\N".join(map(esc, lines)))
    if not ev: return None
    return (f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\n"
            + "\n".join(styles) + "\n\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n" + "\n".join(ev) + "\n")

def main():
    args = [a for a in sys.argv[1:] if a != "--preview"]; pv = "--preview" in sys.argv
    if len(args) != 1: sys.exit(__doc__)
    pf = Path(args[0]).resolve(); P = json.loads(pf.read_text()); root = pf.parent; tmp = Path(tempfile.mkdtemp())
    def path(x):
        f = (root / x).resolve()
        if not f.exists(): die(f"missing file {x}")
        return f
    W, H, F = P.get("width", 1080), P.get("height", 1920), P.get("fps", 24); shots = P.get("shots") or die("no shots"); out = (root / P["output"]).resolve()
    if pv: out = out.with_name(out.stem + "_preview.mp4")
    RW, RH = (W // 4 * 2, H // 4 * 2) if pv else (W, H)
    if any(out == path(s["src"]) for s in shots): die("output would overwrite a source clip")
    sfxdir = None
    def snd(n):
        nonlocal sfxdir
        if (root / n).exists(): return (root / n).resolve()
        sys.path.insert(0, str(HERE)); import make_sfx
        if n not in make_sfx.ALL: die(f'sound "{n}" is not a file or a built-in')
        sfxdir = sfxdir or make_sfx.build(tmp / "sfx"); return sfxdir / f"{n}.wav"
    cmd, fc, starts, durs, trs, own, sfx = ["ffmpeg", "-v", "error", "-y"], [], [], [], [], [], list(P.get("sfx", [])); t = 0; auto = P.get("auto_sfx", True)
    for i, s in enumerate(shots):
        n = round((t + s["dur"]) * F) - round(t * F)
        if n < 3: die(f"shot {i+1} is too short")
        tr = s.get("transition", "cut") if i < len(shots) - 1 else "cut"; fx = s.get("fx"); trs.append(tr)
        if tr != "cut" and tr not in T: die(f'shot {i+1}: unknown transition "{tr}". Use cut, ' + ", ".join(T))
        if fx not in FX: die(f'shot {i+1}: unknown fx "{fx}"')
        if s.get("look", "none") not in LOOK: die(f"shot {i+1}: look must be " + ", ".join(LOOK))
        tail = max(2, round(s.get("transition_dur", .2) * F)) if tr != "cut" else 0; b0 = round(t * F) / F; starts.append(b0); durs.append((n, tail)); t += s["dur"]
        if auto and tr in AUTO: nm, g = AUTO[tr]; sfx.append(dict(file=nm, at=max(0, b0 + n / F + tail / F / 2 - (.21 if nm == "whoosh" else .12 if nm == "swish" else 0)), gain_db=g))
        if auto and fx in AUTOFX: sfx.append(dict(file=AUTOFX[fx][0], at=b0, gain_db=AUTOFX[fx][1]))
        f, sp, inn, need = path(s["src"]), s.get("speed", 1), s.get("in", 0), (n + tail) / F
        if f.suffix.lower() in IMG: cmd += ["-loop", "1", "-framerate", str(F), "-t", f"{need + .5:.3f}", "-i", str(f)]; sp = 1
        else:
            pr = probe(f); v = next(x for x in pr["streams"] if x["codec_type"] == "video"); have = float(v.get("duration") or pr["format"]["duration"])
            if inn + need * sp > have + 1.5 / F: die(f'shot {i+1} ({s["src"]}) needs {inn + need * sp:.2f}s of footage including its transition, has {have:.2f}s')
            cmd += ["-ss", f"{inn:.3f}", "-t", f"{need * sp + .2:.3f}", "-i", str(f)]
            if s.get("sound_db") is not None:
                if any(x["codec_type"] == "audio" for x in pr["streams"]): own.append((i, s["sound_db"], n / F, sp))
                else: print(f"WARNING: shot {i+1} has no sound of its own", file=sys.stderr)
        z0, z1 = s.get("zoom", [1, 1]); cx, cy = s.get("focus", [.5, .5]); N = n + tail; pre = f"[{i}:v]setpts=(PTS-STARTPTS)/{sp},fps={F},"
        if min(z0, z1) < 1: die(f"shot {i+1}: zoom must be 1 or more")
        if s.get("fit", "cover") == "contain":
            fc.append(f"{pre}split[a{i}][b{i}];[a{i}]scale={RW}:{RH}:force_original_aspect_ratio=increase,crop={RW}:{RH},gblur={RW//27},eq=brightness=-.12[g{i}];[b{i}]scale={round(RW*.92)}:{round(RH*.92)}:force_original_aspect_ratio=decrease[f{i}];[g{i}][f{i}]overlay=(W-w)/2:(H-h)/2[p{i}]")
        else: fc.append(f"{pre}scale={RW}:{RH}:force_original_aspect_ratio=increase:flags=lanczos,crop={RW}:{RH}:(iw-{RW})*{cx}:(ih-{RH})*{cy}[p{i}]")
        pa = [round(x * F) for x in s.get("punch_at", [])]; dec = f"pow(max(0\\,1-on/{round(F*.33)})\\,3)"; z = f"{z0}+({z1}-{z0})*min(on/{max(1, N-1)}\\,1)"; dx = ""
        if pa: z += "+0.14*mod(" + "+".join(f"gte(on\\,{x})" for x in pa) + "\\,2)"
        if fx == "punch": z += f"+0.16*{dec}"
        if fx == "shake": z += f"+0.09*{dec}"; dx = f"+iw*0.022*sin(on*2.6)*{dec}"
        zp = f"scale={2*RW}:{2*RH},zoompan=z='{z}':x='(iw-iw/zoom)*{cx}{dx}':y='(ih-ih/zoom)*{cy}{dx.replace('sin(on*2.6)', 'cos(on*3.1)').replace('iw', 'ih')}':d=1:s={RW}x{RH}:fps={F}," if (z0, z1) != (1, 1) or pa or fx in ("punch", "shake") else ""
        gl = f"format=gbrp,rgbashift=rh={-RW//45}:bh={RW//45}:gv={RH//160}:enable='between(n,0,4)'," if fx == "glitch" else "fade=t=in:s=0:n=5:c=white," if fx == "flash" else ""
        fc.append(f"[p{i}]{zp}tpad=stop_mode=clone:stop=3,trim=end_frame={N},setpts=PTS-STARTPTS,{LOOK[s.get('look', 'none')]}{gl}setsar=1,format=yuv420p,settb=1/{F}[s{i}]")
    total = starts[-1] + durs[-1][0] / F; cur = "s0"
    for i in range(1, len(shots)):
        k = trs[i-1]; d = durs[i-1][1] / F
        if k == "cut": fc.append(f"[{cur}][s{i}]concat=n=2:v=1:a=0,fps={F},settb=1/{F}[j{i}]")
        else:
            side = k in ("whip-left", "whip-right"); en = f"enable='between(t,{starts[i]-.5/F:.4f},{starts[i]+d-.5/F:.4f})'"
            bl = f"avgblur=sizeX={RW//9 if side else 1}:sizeY={1 if side else RH//14}:{en}," if k.startswith("whip") else f"gblur=sigma={RW//70}:{en}," if k == "zoom" else ""
            fc.append(f"[{cur}][s{i}]xfade=transition={T[k]}:duration={d:.5f}:offset={starts[i]:.5f},{bl}fps={F},settb=1/{F}[j{i}]")
        cur = f"j{i}"
    V = P.get("voice"); V = {"file": V} if isinstance(V, str) else V or {}
    sub = captions(P, root, path, W, H, total, V)
    if sub:
        af = tmp / "c.ass"; af.write_text(sub); q = lambda p: str(p).replace("\\", "/").replace(":", "\\:").replace("'", "\\'"); fc.append(f"[{cur}]ass=filename='{q(af)}':fontsdir='{q(FONTS)}'[vo]"); cur = "vo"
    k, mix, A = len(shots), [], "aresample=48000,aformat=channel_layouts=stereo"; M = P.get("music"); vl = -16.0
    if V:
        f = path(V["file"]); a, b = V.get("trim", [0, float(probe(f)["format"]["duration"])]); tp = V.get("tempo", 1); end = V.get("at", 0) + (b - a) / tp; vl = lufs(f, a, b - a)
        if not .85 <= tp <= 1.25: die("voice tempo should stay between 0.85 and 1.25")
        if end > total + .05: print(f"WARNING: voice ends at {end:.2f}s but the picture ends at {total:.2f}s. Its end will be cut.", file=sys.stderr)
        if total - end > 1.5: print(f"WARNING: {total - end:.1f}s of picture after the voice ends.", file=sys.stderr)
        cmd += ["-i", str(f)]; fc.append(f"[{k}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,{A},highpass=f=75,atempo={tp},volume={-16-vl:.2f}dB,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.3,adelay={round(V.get('at', 0)*1000)}:all=1,apad,atrim=0:{total:.4f}" + (",asplit[voice][key]" if M else "[voice]")); mix.append("[voice]"); k += 1
    if M:
        f = path(M["file"]); ln = float(probe(f)["format"]["duration"]); st = M.get("start", 0); fo = M.get("fade_out", .8); g = -16 - (M.get("under_voice_db", 12) if V else 0) - lufs(f, st, min(total, ln - st))
        if ln - st < total - .05: print(f"WARNING: music has {ln - st:.1f}s left from its start point, the ad needs {total:.1f}s. It will loop.", file=sys.stderr)
        cmd += ["-stream_loop", "-1", "-ss", str(st), "-i", str(f)]; fc.append(f"[{k}:a]{A},volume={g:.2f}dB,atrim=0:{total:.4f},afade=t=in:d=0.05,afade=t=out:st={max(0, total-fo):.3f}:d={fo}[mu]"); k += 1
        if V: fc.append("[mu][key]sidechaincompress=threshold=0.05:ratio=2:attack=20:release=300[mud]"); mix.append("[mud]")
        else: mix.append("[mu]")
    for i, g, d, sp in own: fc.append(f"[{i}:a]{A},atempo={sp},volume={g}dB,atrim=0:{d:.4f},afade=t=in:d=0.02,afade=t=out:st={max(0, d-.04):.3f}:d=0.04,adelay={round(starts[i]*1000)}:all=1[n{i}]"); mix.append(f"[n{i}]")
    for j, x in enumerate(sfx): cmd += ["-i", str(snd(x["file"]))]; fc.append(f"[{k}:a]{A},volume={x.get('gain_db', -14)}dB,adelay={round(x['at']*1000)}:all=1[x{j}]"); mix.append(f"[x{j}]"); k += 1
    maps = ["-map", f"[{cur}]"]
    if mix: fc.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,apad,atrim=0:{total:.4f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]"); maps += ["-map", "[ao]", "-c:a", "aac", "-b:a", "192k"]
    enc = ["-preset", "ultrafast", "-crf", "26"] if pv else ["-preset", "medium", "-crf", "17"]
    r = subprocess.run(cmd + ["-filter_complex", ";".join(fc)] + maps + ["-t", f"{total:.4f}", "-c:v", "libx264", *enc, "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], capture_output=True, text=True)
    if r.returncode: sys.exit("ffmpeg failed:\n" + r.stderr[-3000:])
    print(f"{out}  {float(probe(out)['format']['duration']):.2f}s (planned {total:.2f}s)")
    for i, s in enumerate(shots): print(f"  {i+1:>2} {starts[i]:6.2f}-{starts[i]+durs[i][0]/F:6.2f}  {s['src']}  {s.get('fx') or ''} -> {trs[i]}")
main()
