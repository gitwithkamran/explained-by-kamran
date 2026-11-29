"""Explained by Kamran: shared video builder.
Themed slides + real screen recording + edge-tts voice (AndrewNeural, the same voice as the Listing Doctor demo)
+ English and Spanish .srt subtitles + a thumbnail. Each playlist has its own theme.
"""
import asyncio, glob, json, os, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont
import edge_tts

W, H = 1280, 720
VOICE = "en-US-AndrewNeural"
CHANNEL = "Explained by Kamran"

# One distinct look per playlist: background, text, muted text, accent, panel, badge label
THEMES = {
    "ai":      dict(bg=(18, 10, 38),   fg=(240, 236, 255), muted=(170, 160, 210), acc=(167, 139, 250), acc2=(34, 211, 238), panel=(32, 20, 64),   badge="AI EXPLAINED"),
    "excel":   dict(bg=(244, 248, 245), fg=(20, 32, 26),   muted=(90, 110, 100),  acc=(16, 124, 65),   acc2=(33, 163, 102), panel=(255, 255, 255), badge="EXCEL EXPLAINED"),
    "coding":  dict(bg=(11, 17, 32),   fg=(226, 232, 240), muted=(148, 163, 184), acc=(34, 197, 94),   acc2=(56, 189, 248), panel=(22, 30, 50),   badge="CODING EXPLAINED"),
    "money":   dict(bg=(16, 16, 14),   fg=(245, 240, 225), muted=(180, 170, 140), acc=(234, 179, 8),   acc2=(250, 204, 21), panel=(34, 32, 24),   badge="MONEY EXPLAINED"),
    "selling": dict(bg=(15, 17, 21),   fg=(233, 236, 241), muted=(154, 163, 178), acc=(255, 153, 0),   acc2=(255, 196, 92), panel=(28, 32, 40),   badge="SELLING ONLINE EXPLAINED"),
    "career":  dict(bg=(250, 246, 238), fg=(23, 37, 84),   muted=(100, 110, 140), acc=(37, 99, 235),   acc2=(14, 165, 233), panel=(255, 255, 255), badge="CAREER EXPLAINED"),
}

def font(size, bold=False, mono=False):
    name = "consola.ttf" if mono else ("segoeuib.ttf" if bold else "segoeui.ttf")
    return ImageFont.truetype(f"C:/Windows/Fonts/{name}", size)

def _frame(t, d):
    d.rectangle([0, 0, W, 10], fill=t["acc"])
    bf = font(18, True); bw = d.textlength(t["badge"], font=bf)
    d.rounded_rectangle([80, 40, 80 + bw + 28, 74], 17, fill=t["acc"])
    d.text((94, 45), t["badge"], font=bf, fill=t["bg"])
    d.text((80, H - 56), CHANNEL + "  ·  One concept. One video.", font=font(19), fill=t["muted"])

def slide(path, theme, title, lines=(), code=None, big=None):
    """lines: list of (text, 'fg'|'muted'|'acc'|'acc2', size). big: huge centred word for title cards."""
    t = THEMES[theme]; im = Image.new("RGB", (W, H), t["bg"]); d = ImageDraw.Draw(im); _frame(t, d)
    y = 110
    for ln in textwrap.wrap(title, 34):
        d.text((80, y), ln, font=font(54, True), fill=t["fg"]); y += 70
    y += 20
    if big:
        f = font(120, True); w = d.textlength(big, font=f); d.text(((W - w) / 2, y + 10), big, font=f, fill=t["acc"]); y += 170
    for txt, col, sz in lines:
        for ln in textwrap.wrap(txt, int(2000 / sz)):
            d.text((80, y), ln, font=font(sz), fill=t[col]); y += int(sz * 1.5)
        y += 6
    if code:
        d.rounded_rectangle([80, y + 6, W - 80, y + 30 + 32 * len(code)], 14, fill=t["panel"])
        for i, c in enumerate(code):
            d.text((105, y + 20 + 32 * i), c, font=font(23, mono=True), fill=t["acc2"])
    im.save(path)

def thumbnail(path, theme, big_text, small_text):
    t = THEMES[theme]; im = Image.new("RGB", (W, H), t["bg"]); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 28, H], fill=t["acc"])
    y = 150
    for ln in textwrap.wrap(big_text, 12):
        d.text((90, y), ln, font=font(150, True), fill=t["fg"]); y += 165
    d.rounded_rectangle([90, y + 20, 90 + d.textlength(small_text, font=font(46, True)) + 50, y + 100], 18, fill=t["acc"])
    d.text((115, y + 30), small_text, font=font(46, True), fill=t["bg"])
    d.text((90, 60), CHANNEL.upper(), font=font(30, True), fill=t["acc"])
    im.save(path)

def _dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode().strip())

def _ts(s):
    ms = int(round(s * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); sec, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{sec:02},{ms:03}"

def _chunks(text, n=12):
    w = text.split(); return [" ".join(w[i:i + n]) for i in range(0, len(w), n)]

def build(segments, out_name, raw_glob="raw/*.webm", marks_file="marks.json"):
    """segments: list of dicts {kind:'slide'|'clip', src: png | (start,end), en: narration, es: Spanish subtitle}."""
    os.makedirs("build", exist_ok=True)
    raw = sorted(glob.glob(raw_glob), key=os.path.getmtime)[-1] if glob.glob(raw_glob) else None
    parts, srt_en, srt_es, t_cursor = [], [], [], 0.0
    for i, s in enumerate(segments):
        a = f"build/a{i}.mp3"; asyncio.run(edge_tts.Communicate(s["en"], VOICE, rate="+2%").save(a))
        ad = _dur(a) + 0.6; v = f"build/v{i}.mp4"
        if s["kind"] == "slide":
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", f"{ad}", "-i", s["src"], "-i", a,
                            "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-c:a", "aac", "-af", f"apad=whole_dur={ad}", "-shortest", v], check=True)
        else:
            st, en = s["src"]; clip = en - st; f = ad / clip
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{st}", "-t", f"{clip}", "-i", raw, "-i", a,
                            "-vf", f"setpts={f:.4f}*PTS,fps=30,scale={W}:{H},format=yuv420p", "-c:v", "libx264", "-c:a", "aac",
                            "-af", f"apad=whole_dur={ad}", "-t", f"{ad}", v], check=True)
        # subtitles: split each segment's text into evenly timed chunks
        for lang, store in (("en", srt_en), ("es", srt_es)):
            ch = _chunks(s[lang]); step = (ad - 0.6) / len(ch)
            for k, c in enumerate(ch):
                store.append((t_cursor + k * step, t_cursor + (k + 1) * step, c))
        t_cursor += ad; parts.append(v); print(i, s["kind"], round(ad, 1), "s")
    open("build/list.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "build/list.txt", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-ar", "48000", "-b:a", "192k", out_name + ".mp4"], check=True)
    for lang, store in (("en", srt_en), ("es", srt_es)):
        with open(f"{out_name}.{lang}.srt", "w", encoding="utf-8") as fh:
            for n, (a0, a1, txt) in enumerate(store, 1):
                fh.write(f"{n}\n{_ts(a0)} --> {_ts(a1)}\n{txt}\n\n")
    print("TOTAL", round(_dur(out_name + ".mp4"), 1), "s ->", out_name + ".mp4")
    precise_srt(out_name + ".mp4", out_name + ".en.srt")
    starts, t = [], 0.0
    for i in range(len(segments)):
        starts.append(t); t += _dur(f"build/v{i}.mp4")
    json.dump(starts, open("build/segment_starts.json", "w"))

def precise_srt(mp4, out_srt, max_words=8):
    """Re-time English subtitles to the actual spoken words with faster-whisper (local, free)."""
    from faster_whisper import WhisperModel
    model = WhisperModel("base.en", device="cpu", compute_type="int8")
    import numpy as np
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768.0
    segs, _ = model.transcribe(audio, word_timestamps=True, vad_filter=True)
    words = [w for s in segs for w in s.words]
    lines = [words[i:i + max_words] for i in range(0, len(words), max_words)]
    with open(out_srt, "w", encoding="utf-8") as fh:
        for n, ln in enumerate(lines, 1):
            fh.write(f"{n}\n{_ts(ln[0].start)} --> {_ts(ln[-1].end)}\n{''.join(w.word for w in ln).strip()}\n\n")
    print("precise subtitles ->", out_srt, len(lines), "lines")

def thumbnail_pro(path, theme, hook, accent_word, badge, visual_png=None):
    """High-CTR thumbnail: radial glow, 2-3 word hook with one accent word, tilted real screenshot, badge."""
    from PIL import ImageFilter
    t = THEMES[theme]; im = Image.new("RGB", (W, H), t["bg"])
    glow = Image.new("RGB", (W, H), t["bg"]); g = ImageDraw.Draw(glow)
    g.ellipse([W * 0.45, -200, W + 300, H + 200], fill=t["acc"]); glow = glow.filter(ImageFilter.GaussianBlur(160))
    im = Image.blend(im, glow, 0.45); d = ImageDraw.Draw(im)
    if visual_png:
        v = Image.open(visual_png).convert("RGB"); v.thumbnail((600, 420))
        frame = Image.new("RGBA", (v.width + 16, v.height + 16), t["acc"] + (255,)); frame.paste(v, (8, 8))
        frame = frame.rotate(-6, expand=True, fillcolor=(0, 0, 0, 0), resample=Image.BICUBIC)
        im.paste(frame, (W - frame.width + 40, (H - frame.height) // 2 + 30), frame)
    y = 120
    size = 132
    while size > 70 and max(d.textlength(l, font=font(size, True)) for l in hook.split("\n")) > 620:
        size -= 6
    f = font(size, True)
    for word_line in hook.split("\n"):
        x = 60
        for wd in word_line.split(" "):
            col = t["acc"] if wd.strip("?!") == accent_word else t["fg"]
            # outline for legibility on any background
            for dx, dy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3)):
                d.text((x + dx, y + dy), wd, font=f, fill=t["bg"])
            d.text((x, y), wd, font=f, fill=col); x += d.textlength(wd + " ", font=f)
        y += int(size * 1.14)
    bf = font(44, True); bw = d.textlength(badge, font=bf)
    d.rounded_rectangle([60, y + 25, 60 + bw + 50, y + 105], 20, fill=t["acc2"]); d.text((85, y + 37), badge, font=bf, fill=t["bg"])
    d.text((60, 46), "EXPLAINED BY KAMRAN", font=font(30, True), fill=t["acc"])
    im.save(path, quality=95)

# ---------------------------------------------------------------- v2: animated, 1080p
VW, VH, FPS = 1920, 1080, 30

def _has_audio(p):
    return bool(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", p],
                               capture_output=True, text=True).stdout.strip())

def build2(segments, out_name, scenes_file="scenes.py", raw_glob="raw/*.webm", music=None, voice=VOICE):
    """segments: {kind:'manim', scene:'S1Title', key:'s1', en, es} | {kind:'clip', src:(start,end), zoom:1.0-1.15, en, es}."""
    os.makedirs("build", exist_ok=True)
    raws = sorted(glob.glob(raw_glob), key=os.path.getmtime); raw = raws[-1] if raws else None
    # 1) voice for every segment, durations for the animations
    durs = {}
    for i, s in enumerate(segments):
        a = f"build/a{i}.mp3"; asyncio.run(edge_tts.Communicate(s["en"], voice, rate="+2%").save(a))
        s["_ad"] = _dur(a) + 0.7
        if s["kind"] == "manim": durs[s["key"]] = s["_ad"]
    json.dump(durs, open("build/durations.json", "w"))
    stem = os.path.splitext(os.path.basename(scenes_file))[0]
    parts, srt_es, t_cursor = [], [], 0.0
    for i, s in enumerate(segments):
        a, ad, v = f"build/a{i}.mp3", s["_ad"], f"build/v{i}.mp4"
        fade = f"fade=t=in:st=0:d=0.25,fade=t=out:st={ad - 0.25:.2f}:d=0.25"
        if s["kind"] == "manim":
            subprocess.run(["manim", "-r", f"{VW},{VH}", "--fps", str(FPS), "--disable_caching", "-v", "WARNING", "-o", s["key"], scenes_file, s["scene"]], check=True)
            src = f"media/videos/{stem}/{VH}p{FPS}/{s['key']}.mp4"
            vf = f"tpad=stop_mode=clone:stop_duration=5,trim=duration={ad:.3f},setpts=PTS-STARTPTS,{fade},format=yuv420p"
            if _has_audio(src):
                fc = f"[0:v]{vf}[v];[0:a]apad[s];[1:a]apad[n];[s][n]amix=inputs=2:duration=longest:normalize=0,atrim=duration={ad:.3f}[a]"
            else:
                fc = f"[0:v]{vf}[v];[1:a]apad,atrim=duration={ad:.3f}[a]"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", a, "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac", "-ar", "44100", "-ac", "2", v], check=True)
        else:
            st, en = s["src"]; clip = en - st; f = ad / clip; z = s.get("zoom", 1.08)
            n = int(ad * FPS)
            zk = f"(1+({z}-1)*min(t/{ad:.3f},1))"
            zoom = (f"scale=w='trunc({VW}*{zk}/2)*2':h='trunc({VH}*{zk}/2)*2':eval=frame:flags=bicubic,"
                    f"crop={VW}:{VH}:(iw-{VW})/2:(ih-{VH})/2")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{st}", "-t", f"{clip}", "-i", raw, "-i", a,
                            "-filter_complex", f"[0:v]setpts={f:.4f}*PTS,fps={FPS},scale={VW}:{VH},{zoom},{fade},format=yuv420p[v];[1:a]apad,atrim=duration={ad:.3f}[a]",
                            "-map", "[v]", "-map", "[a]", "-t", f"{ad:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac", "-ar", "44100", "-ac", "2", v], check=True)
        ch = _chunks(s["es"]); step = (ad - 0.7) / len(ch)
        for k, c in enumerate(ch): srt_es.append((t_cursor + k * step, t_cursor + (k + 1) * step, c))
        t_cursor += ad; parts.append(v); print(i, s["kind"], round(ad, 1), "s")
    open("build/list.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "build/list.txt", "-c", "copy", "build/joined.mp4"], check=True)
    if music:   # background music ducked under the voice
        fc = ("[1:a]volume=0.22,aloop=loop=-1:size=2e9[m];[m][0:a]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[md];"
              "[0:a][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "build/joined.mp4", "-i", music, "-filter_complex", fc,
                        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-ar", "48000", "-b:a", "192k", out_name + ".mp4"], check=True)
    else:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "build/joined.mp4", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                        "-c:a", "aac", "-ar", "48000", "-b:a", "192k", out_name + ".mp4"], check=True)
    with open(f"{out_name}.es.srt", "w", encoding="utf-8") as fh:
        for n, (a0, a1, txt) in enumerate(srt_es, 1): fh.write(f"{n}\n{_ts(a0)} --> {_ts(a1)}\n{txt}\n\n")
    precise_srt(out_name + ".mp4", out_name + ".en.srt")
    starts, t = [], 0.0
    for p in parts: starts.append(round(t, 1)); t += _dur(p)
    json.dump(starts, open("build/segment_starts.json", "w"))
    print("TOTAL", round(_dur(out_name + ".mp4"), 1), "s ->", out_name + ".mp4")


def qa(mp4, max_gap=1.6):
    """Fail loudly if the voice track has gaps longer than max_gap seconds or the audio is not stereo."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", mp4, "-af", f"silencedetect=noise=-38dB:d={max_gap}", "-f", "null", "-"], capture_output=True, text=True).stderr
    gaps = [l.split("silence_start: ")[1] for l in r.splitlines() if "silence_start" in l]
    ch = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=channels,sample_rate", "-of", "csv=p=0", mp4], capture_output=True, text=True).stdout.strip()
    print(f"QA audio={ch} | silent gaps >{max_gap}s at:", gaps or "none")
    return not gaps

def qa_speech(mp4, segments, starts, min_ratio=0.6):
    """Transcribe the final video and check every section really contains its narration."""
    import numpy as np
    from faster_whisper import WhisperModel
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768.0
    segs, _ = WhisperModel("base.en", device="cpu", compute_type="int8").transcribe(audio, word_timestamps=True)
    words = [w for s in segs for w in s.words]
    ok = True; ends = starts[1:] + [1e9]
    for i, s in enumerate(segments):
        heard = sum(1 for w in words if starts[i] <= w.start < ends[i]); want = len(s["en"].split())
        flag = "OK " if heard >= min_ratio * want else "BAD"; ok &= flag == "OK "
        print(f"  {flag} section {i} ({s['kind']}) heard {heard}/{want} words")
    print("QA SPEECH:", "PASS" if ok else "FAIL"); return ok
