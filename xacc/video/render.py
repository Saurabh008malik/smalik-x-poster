"""python3 xacc/video/render.py ACCT data.json out.mp4   (ACCT: wsp | inf | x)

Short vertical video for X (26 Dec 2026): 1080x1350, 30 fps, about 11 to 16 s, own royalty-free music, readable without sound.
Layouts: line, bars, list, score, number (design/xvideo.html). Looks A, B, C rotate by themselves so two videos in a row differ.
Prints WARNING when a text is too long. Exit code 1 = no video (the slot then posts its card).
"""
import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "design"))
import engine  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

FPS = 30
THEMES = {"wsp": ["green", "amber", "blue"], "inf": ["blue", "violet", "amber"], "x": ["saffron", "green", "blue"]}


def main():
    acct, data, out = sys.argv[1], json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")), pathlib.Path(sys.argv[3])
    turn = int(hashlib.md5((str(data.get("date")) + data["headline"]).encode()).hexdigest(), 16)
    data.setdefault("look", "ABC"[turn % 3])
    data.setdefault("theme", "red" if data.get("direction") == "down" else THEMES[acct][turn // 3 % 3])
    music = ROOT / "money/music" / {"wsp": "focus.mp3", "inf": "uplift.mp3", "x": "uplift.mp3"}[acct]
    start = turn // 9 % 4 * 3   # a different part of the track each time
    if data["layout"] == "line" and any("fred" in s for s in data["series"]):
        import series
        series.fill(data)
    with tempfile.TemporaryDirectory() as tmp:
        with sync_playwright() as p:
            b = p.chromium.launch()
            page = b.new_page(viewport={"width": 1080, "height": 1350})
            page.set_content(engine._page("xvideo.html", acct, data), wait_until="load")
            page.wait_for_function("window.__ready === true", timeout=20000)
            dur, warn = float(page.evaluate("window.__duration")), page.evaluate("window.__warn")
            hits = sorted(h for h in page.evaluate("window.__hits") if h < dur - .3)
            for f in range(int(dur * FPS)):
                page.evaluate(f"window.setT({f / FPS})")
                page.screenshot(path=f"{tmp}/f{f:04d}.jpg", type="jpeg", quality=93)
            b.close()
        # soft pops on the cuts, made here from sine waves (no outside sound), under our own music
        pops = "+".join(f"gte(t,{h:.2f})*lt(t,{h + .35:.2f})*exp(-16*(t-{h:.2f}))*sin(2*PI*(230+190*exp(-30*(t-{h:.2f})))*(t-{h:.2f}))" for h in hits) or "0"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{tmp}/f%04d.jpg",
                        "-stream_loop", "-1", "-ss", str(start), "-i", str(music),
                        "-f", "lavfi", "-i", f"aevalsrc='0.5*({pops})':s=44100:d={dur:.2f}", "-t", f"{dur:.2f}",
                        "-filter_complex", "[0:v]scale=out_range=tv:out_color_matrix=bt709,format=yuv420p[v];"
                        "[1:a]loudnorm=I=-18:TP=-2,aresample=44100[m];[2:a]aformat=channel_layouts=stereo[p];"
                        f"[m][p]amix=inputs=2:normalize=0,alimiter=limit=0.8,afade=t=in:d=0.2,afade=t=out:st={dur - 1.2:.2f}:d=1.2[a]",
                        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-profile:v", "high", "-crf", "17", "-r", str(FPS),
                        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
                        "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart", str(out)], check=True)
    if out.stat().st_size < 50_000:
        raise SystemExit("video file is too small")
    print(f"video ok: {out} {dur:.1f}s look {data['look']} {data['theme']}" + "".join(f"\nWARNING: {w}" for w in warn))


if __name__ == "__main__":
    main()
