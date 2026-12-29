"""Voiced story reels for the Facebook Pages (28 Dec 2026). Drawn scenes, Microsoft neural voice, captions timed to the voice, music under it.

Why: the Facebook study of 28 Dec 2026. Reels under 15 seconds do worse than a Page's average, 16-60 seconds do better, and the
Pages that win tell one human story with a voice or a face. Ours were 8-9 seconds of silent text. How to write one: design/voicereel/GUIDE.md

Used through money/reel.py and usfin/reel.py: a card that has a "voice" object becomes a voiced reel; if anything fails, the old
text reel is made from the same card, so no post is ever missed.
Test a script without posting: python3 design/voicereel/voicereel.py script.json out.mp4 [ckb|paycheck|credit]
"""
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import asyncio

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "adda"))
FPS = 30
LEAD, GAP, END = 0.12, 0.16, 1.9
BRANDS = {
    "ckb": dict(name="Cricket Ki Baat", voice="hi-IN-MadhurNeural", rate="+9%", acc="#FF9933", ink="#101010", hi="#FFD23F",
                font="Anton", upper=True, cta="Aur kahaniyon ke liye Follow"),
    "paycheck": dict(name="Paycheck Truths", voice="en-US-AndrewNeural", rate="+6%", acc="#23B26D", ink="#06150D", hi="#9BF0B8",
                     font="Brico", upper=False, cta="Follow for real pay stories"),
    "credit": dict(name="Credit Score Truths", voice="en-US-AvaNeural", rate="+6%", acc="#4C7DFF", ink="#FFFFFF", hi="#8FD0FF",
                   font="Outfit", upper=False, cta="Follow for credit, explained"),
}
VOICES = {"ckb": ["hi-IN-MadhurNeural", "hi-IN-SwaraNeural"], "paycheck": ["en-US-AndrewNeural", "en-US-EmmaNeural"],
          "credit": ["en-US-AvaNeural", "en-US-BrianNeural"]}
MIN_S, MAX_S = 15, 75


def _tts_child(text, voice, rate, mp3, js):
    import edge_tts

    async def go():
        words = []
        with open(mp3, "wb") as f:
            async for c in edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary").stream():
                if c["type"] == "audio":
                    f.write(c["data"])
                elif c["type"] == "WordBoundary":
                    words.append([c["text"], c["offset"] / 1e7, (c["offset"] + c["duration"]) / 1e7])
        pathlib.Path(js).write_text(json.dumps(words, ensure_ascii=False))
    asyncio.run(go())


def speak(text, voice, rate, mp3, js):
    """own process, because Playwright may already own this thread's event loop"""
    from reel2 import _dur
    err = ""
    for n in range(3):
        r = subprocess.run([sys.executable, str(HERE / "voicereel.py"), "--tts", text, voice, rate, str(mp3), str(js)], capture_output=True, text=True)
        if r.returncode == 0 and _dur(mp3) > 0.3:
            return _dur(mp3), json.loads(pathlib.Path(js).read_text())
        err = r.stderr[-400:]
        print("voice retry", n + 1, err)
    raise RuntimeError("voice-over failed: " + err)


def loudness(path):
    """integrated loudness in LUFS"""
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])


def level(src, out, target):
    """one fixed gain for the whole file, peaks held under -1.5 dB (a moving loudness filter made some lines louder than others)"""
    gain = max(-20.0, min(25.0, target - loudness(src)))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-af", f"volume={gain:.2f}dB,alimiter=limit=0.84:level=disabled", "-ar", "44100", str(out)], check=True)


def put(src, out):
    """check that the finished video plays to its end, then put it in place in one step (29 Dec 2026: two builds
    that ran at the same time wrote into the same file, and three reels in the queue could not be played)"""
    e = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-f", "null", "-"], capture_output=True, text=True).stderr
    if e.strip():
        raise RuntimeError("the finished video does not play: " + e[:300])
    part = pathlib.Path(out).with_name(f".{pathlib.Path(out).name}.{os.getpid()}")
    shutil.copyfile(src, part)
    os.replace(part, out)


def _say_tokens(say):
    return [w for w in say.split() if re.search(r"[^\W_]", w)]


def _timed_words(show, say, bounds, dur):
    """time for every caption word. Same number of words as spoken: follow the voice exactly; else share the time by length."""
    words = show.split()
    toks = _say_tokens(say)
    n = len(words)
    marks = None
    if bounds:
        # map spoken tokens to the voice's own word marks (the voice may split "$1,412" in several marks): walk both by characters
        clean = lambda s: re.sub(r"[\W_]+", "", s).lower()
        starts, k = [], 0
        for w in toks:
            c = clean(w)
            if k >= len(bounds):
                break
            starts.append(bounds[k][1])
            got = ""
            while k < len(bounds) and len(got) < len(c):
                got += clean(bounds[k][0]) or "x" * len(c)
                k += 1
        if len(starts) == n:
            marks = starts
    if marks is None:
        w = [len(x) + 2 for x in words]
        tot, acc, marks = sum(w), 0, []
        a, b = (bounds[0][1], bounds[-1][2]) if bounds else (0.05, dur)
        for x in w:
            marks.append(a + (b - a) * acc / tot)
            acc += x
    end = bounds[-1][2] if bounds else dur
    return [dict(w=words[i], t0=marks[i], t1=(marks[i + 1] if i + 1 < n else end)) for i in range(n)]


def _caps(words, t):
    """short caption phrases: up to 4 words, a new one after punctuation"""
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1]["w"] if i + 1 < len(words) else ""
        size = len(" ".join(c["w"] for c in cur))
        last = bool(re.search(r"[.!?,:;]$", nxt)) or i + 2 == len(words)      # never leave one word alone
        if not nxt or (len(cur) >= 4 and not last) or size + len(nxt) > (30 if last else 22) or re.search(r"[.!?,:;]$", w["w"]):
            out.append(cur)
            cur = []
    caps = [dict(t0=t + c[0]["t0"] - .03, t1=t + c[-1]["t1"], words=[dict(w=x["w"], t0=t + x["t0"], t1=t + x["t1"]) for x in c]) for c in out]
    for a, b in zip(caps, caps[1:]):
        a["t1"] = b["t0"]
    if caps:
        caps[-1]["t1"] += .3
    return caps


def problems(v):
    """what would make this script a weak or broken reel"""
    p = []
    arts = set(re.findall(r"^S\.(\w+) =", (HERE / "scenes.js").read_text(), re.M))
    sc = v.get("scenes") or []
    if not 4 <= len(sc) <= 9:
        p.append(f"{len(sc)} scenes, needs 4 to 9")
    for i, s in enumerate(sc, 1):
        if s.get("art") not in arts:
            p.append(f"scene {i}: unknown art {s.get('art')!r} (choose from {', '.join(sorted(arts))})")
        if not (s.get("say") or "").strip():
            p.append(f"scene {i}: nothing is said")
    if sc and not sc[0].get("title"):
        p.append("scene 1 needs a title (the hook on the screen)")
    text = " ".join(f"{s.get('say', '')} {s.get('show', '')} {s.get('title', '')}" for s in sc)
    if re.search(r"comment\s+(karo|kar|mein|below|yes)|tag (a|your|karo)|share karo|like karo|type (1|yes)|कमेंट|pradeep raj", text, re.I):
        p.append("asks for comments, tags, likes or shares, or uses a name that must never appear")
    return p


def render(brand, card, out):
    from reel2 import mix_audio
    v = card["voice"]
    bad = problems(v)
    if bad:
        raise ValueError("; ".join(bad))
    b = dict(BRANDS[brand])
    voice = v.get("voice") if v.get("voice") in VOICES[brand] else b["voice"]
    with tempfile.TemporaryDirectory() as td:
        tmp = pathlib.Path(td)
        t, scenes, caps, voices = 0.0, [], [], []
        for i, s in enumerate(v["scenes"]):
            say = re.sub(r"\*", "", s["say"]).strip()
            mp3 = tmp / f"v{i}.mp3"
            dur, bounds = speak(say, voice, b["rate"], mp3, tmp / f"v{i}.json")
            spoken = min(dur, (bounds[-1][2] + .18) if bounds else dur)     # the voice file has silence at its end
            level(mp3, tmp / f"n{i}.wav", -17)     # every line equally loud
            voices.append((tmp / f"n{i}.wav", t + LEAD))
            show = re.sub(r"\*", "", s.get("show") or say)
            caps += _caps(_timed_words(show, say, bounds, spoken), t + LEAD)
            d = LEAD + spoken + GAP
            scenes.append({**{k: s[k] for k in ("art", "title", "big", "label", "rows", "mood", "tone", "from", "flag") if s.get(k)},
                           "t0": round(t, 3), "t1": round(t + d, 3), "hook": i == 0, "kind": "scene"})
            t += d
        end_t = t
        t += END
        if not MIN_S <= t <= MAX_S:
            raise ValueError(f"the reel is {t:.0f} seconds, needs {MIN_S} to {MAX_S}")
        scenes[-1]["t1"] = round(t, 3)
        plan = dict(scenes=scenes, caps=caps, total=round(t, 3), fps=FPS, name=b["name"], acc=b["acc"], ink=b["ink"], hi=b["hi"],
                    font=b["font"], upper=b["upper"], end=dict(t0=round(end_t, 3), cta=v.get("cta") or b["cta"]))
        (tmp / "plan.json").write_text(json.dumps(plan, ensure_ascii=False))
        sheet = pathlib.Path("/tmp") / (pathlib.Path(out).stem + "-sheet.jpg")
        r = subprocess.run(["node", str(HERE / "render.js"), str(tmp / "plan.json"), str(tmp / "v.mp4"), "--sheet", str(sheet)], capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError("drawing failed: " + r.stderr[-500:])
        cuts = [dict(kind="cut", t0=s["t0"]) for s in scenes] + [dict(kind="cut", t0=end_t)]
        mix_audio(cuts, voices, t, v.get("music") or card.get("music") or "calm", tmp, tmp / "mix.wav")
        level(tmp / "mix.wav", tmp / "final.wav", -15)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(tmp / "v.mp4"), "-i", str(tmp / "final.wav"), "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                        "-ar", "44100", "-shortest", "-movflags", "+faststart", str(tmp / "o.mp4")], check=True)
        put(tmp / "o.mp4", out)
    print(f"voice reel ok: {out} ({t:.1f}s, voice {voice}). Look at every scene in {sheet}")
    return t


if __name__ == "__main__":
    if sys.argv[1] == "--tts":
        _tts_child(*sys.argv[2:7])
    else:
        d = json.loads(pathlib.Path(sys.argv[1]).read_text())
        render(sys.argv[3] if len(sys.argv) > 3 else "ckb", d if "voice" in d else {"voice": d}, sys.argv[2])
