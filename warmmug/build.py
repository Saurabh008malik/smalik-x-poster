"""Warm Mug Radio - builds the next YouTube mix from tracks waiting in warmmug/inbox.json.

Output (in warmmug/out/): video.mp4, thumbnail.jpg, meta.json (title, description, tags, tracks).
Exit code 0 = built, 3 = not enough new music yet (nothing to post).

Usage: python warmmug/build.py [--target-min 60] [--min-min 12]
"""
import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "promo"))
import yt_promo  # own-product line + weekly product comment (17 Dec 2026)

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
WORK = HERE / "work"
XFADE = 4.0  # seconds of crossfade between tracks

DESCRIPTION = """{hook}

☕ Warm Mug Radio - cozy jazz hop and lofi for slow mornings, focused afternoons and quiet nights.
A new themed mix about every five days, plus a short clip every day. Grab a warm drink, press play, and take your time.

{notes}

🎧 Perfect for: studying • working • reading • relaxing • sleeping

Tracklist
{tracklist}

🔔 Subscribe so your next calm hour is always ready.

Music created with AI tools (vidIQ AI music generator) and sequenced and edited for Warm Mug Radio. All tracks are instrumental.

#lofi #jazzhop #studymusic #chillbeats #lofivibes
"""

# first comment posted by the channel on every mix - one is picked by the day of the year
FIRST_COMMENTS = [
    "☕ {mins} minutes, no ads in the middle - just press play and let it run.\n"
    "Chapters are in the description if you want to jump to a track.\n"
    "What are you working on today? 👇",
    "☕ Pour something warm and let this run while you work.\n"
    'Track one is "{first}" - tell me which one you liked best 👇\n'
    "New mixes and short clips every week.",
    "☕ {mins} minutes of cozy jazz hop to keep you company.\n"
    "Studying, working, or just slowing down? Say hi in the replies 👇\n"
    "Full tracklist with timestamps is in the description.",
    "☕ Save this one for your next late session.\n"
    'Opening track: "{first}". Chapters in the description.\n'
    "Where are you listening from? 👇",
]

BASE_TAGS = ["lofi", "lofi music", "lofi vibes", "jazz hop", "chill beats", "study music",
             "relaxing music", "lofi hip hop", "cozy music", "cafe music", "focus music", "warm mug radio"]


def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-3000:])
        raise SystemExit(f"command failed: {' '.join(cmd[:4])} ...")
    return r.stdout


def duration(path):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)]).strip())


def ts(sec):
    sec = int(sec)
    h, m, s = sec // 3600, (sec % 3600) // 60, sec % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def load(name, default):
    p = HERE / name
    return json.loads(p.read_text()) if p.exists() else default


def next_title(published):
    used = {p["title"] for p in published}
    for line in (HERE / "titles.txt").read_text(encoding="utf-8").splitlines():
        if line.strip() and line.strip() not in used:
            return line.strip()
    return f"Cozy Jazz Hop Lofi Mix No. {len(published) + 1} | Warm Mug Radio ☕"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target-min", type=float, default=45)
    ap.add_argument("--min-min", type=float, default=12)
    ap.add_argument("--next", action="store_true", help="preview: use the next unpublished planned mix instead of today's")
    ap.add_argument("--date", default="", help="catch-up: build the planned mix of this date (YYYY-MM-DD) instead of today's")
    a = ap.parse_args()

    inbox = load("inbox.json", [])
    published = load("published.json", [])
    used = {u for p in published for u in p.get("track_urls", [])}
    waiting = [t for t in inbox if t["url"] not in used]
    print(f"{len(waiting)} new tracks waiting")

    # policy-first: only mixes that are on the 30-day plan get published (one themed mix per planned date)
    plan = load("plan.json", {"mixes": []})["mixes"]
    today = dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).strftime("%Y-%m-%d")
    done_titles = {p["title"] for p in published}
    entry = None
    if a.date:
        entry = next((m for m in plan if m["date"] == a.date and m["title"] not in done_titles), None)
    elif a.next:
        entry = next((m for m in plan if m["title"] not in done_titles), None)
    else:
        entry = next((m for m in plan if m["date"] == today and m["title"] not in done_titles), None)
    if plan and not entry:
        msg = f"No mix is planned for {today} (or it is already posted). Nothing posted."
        print(msg)
        OUT.mkdir(exist_ok=True)
        (OUT / "skip.txt").write_text(msg)
        sys.exit(3)
    if entry:
        waiting = [t for t in waiting if t.get("mix") == entry["mix"]]
        print(f"Planned mix '{entry['mix']}': {len(waiting)} tracks")

    WORK.mkdir(exist_ok=True)
    OUT.mkdir(exist_ok=True)
    chosen, total = [], 0.0
    for i, t in enumerate(waiting):
        src = WORK / f"src_{i}"
        wav = WORK / f"t_{i}.wav"
        if not wav.exists():
            if Path(t["url"]).exists():  # local file (used for tests)
                src = Path(t["url"])
            else:
                r = requests.get(t["url"], timeout=180)
                r.raise_for_status()
                src.write_bytes(r.content)
            # same format for every track so they join cleanly
            sh(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-ar", "44100", "-ac", "2", str(wav)])
        d = duration(wav)
        chosen.append({**t, "file": str(wav), "dur": d})
        total += d - (XFADE if len(chosen) > 1 else 0)
        if not entry and total >= a.target_min * 60:
            break

    if total < a.min_min * 60:
        msg = f"Only {total/60:.1f} min of new music waiting (need {a.min_min:.0f}). Nothing posted."
        print(msg)
        (OUT / "skip.txt").write_text(msg)
        sys.exit(3)

    # 1) audio: crossfade chain + gentle fade in/out + loudness for YouTube (-14 LUFS)
    ins, filt, prev = [], [], "0:a"
    for c in chosen:
        ins += ["-i", c["file"]]
    for i in range(1, len(chosen)):
        lab = f"x{i}"
        filt.append(f"[{prev}][{i}:a]acrossfade=d={XFADE}:c1=tri:c2=tri[{lab}]")
        prev = lab
    end = total - 5
    filt.append(f"[{prev}]afade=t=in:d=2,afade=t=out:st={end:.2f}:d=5,loudnorm=I=-14:TP=-1.5:LRA=11[out]")
    mix = WORK / "mix.m4a"
    # keep the finished video under the 36 MB mark (Apps Script upload limit is 38 MB): 128k for short mixes, down to 96k for ~50 min
    kbps = max(96, min(128, int(36 * 1024 * 1024 * 8 / total / 1000)))
    print(f"audio bitrate {kbps}k for {total/60:.1f} min")
    sh(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", ";".join(filt), "-map", "[out]",
        "-c:a", "aac", "-b:a", f"{kbps}k", "-ar", "44100", str(mix)])

    # 2) art
    title = entry["title"] if entry else next_title(published)
    sys.path.insert(0, str(HERE))
    import art
    theme = art.render(title, OUT, theme=entry["theme"] if entry else None)

    # 3) video: still background, 2 fps keeps the render small and fast
    video = OUT / "video.mp4"
    sh(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "2", "-i", str(OUT / "background.png"),
        "-i", str(mix), "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage", "-r", "2",
        "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", "-movflags", "+faststart", str(video)])

    # 4) chapters + description
    lines, start = [], 0.0
    for i, c in enumerate(chosen):
        lines.append(f"{ts(start)} {c['name']}")
        start += c["dur"] - XFADE
    hook = title.split("|")[0].strip() + "."
    mood_tags = {"rain": ["rainy day lofi", "rain lofi"], "autumn": ["autumn lofi", "fall lofi"],
                 "winter": ["winter lofi", "christmas lofi"], "night": ["sleep music", "late night lofi"],
                 "morning": ["morning coffee music", "chillhop"], "ocean": ["ocean sounds", "sleep music"]}[theme]
    meta = {
        "title": title[:100],
        "description": yt_promo.with_footer("warmmug", DESCRIPTION.format(hook=hook, notes=(entry["notes"] if entry else ""),
                                                                           tracklist="\n".join(lines)), dt.date.today()),
        "tags": BASE_TAGS + mood_tags,
        "theme": theme,
        "minutes": round(total / 60, 1),
        "track_urls": [c["url"] for c in chosen],
        "tracks": [c["name"] for c in chosen],
        "comment": FIRST_COMMENTS[int(dt.date.today().strftime("%j")) % len(FIRST_COMMENTS)].format(
            first=chosen[0]["name"], mins=round(total / 60)),
    }
    if dt.date.today().weekday() < 3:  # mixes come about every 5 days: Mon-Wed builds carry the product mention, about once a week
        meta["comment"] += "\n\n" + yt_promo.comment_line("warmmug", dt.date.today())
    (OUT / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    print(f"Built '{title}' - {meta['minutes']} min, {len(chosen)} tracks, theme {theme}")


if __name__ == "__main__":
    main()
