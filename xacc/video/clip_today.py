#!/usr/bin/env python3
"""9 PM slot of @Smalik_wc: his own wheelchair cricket clip, if one is ready for today. 26 Dec 2026, his yes, a test of a few weeks.
Clips wait on the branch x-clips as DATE.mp4, DATE.jpg (goes out if X refuses the video) and DATE.json {"text"}; made with clip.py.
No clip for the date, or any problem: prints "no" and the slot runs as before (animated video by Claude).
Usage: clip_today.py DATE KEY OUTDIR"""
import datetime, json, pathlib, subprocess, sys
date, key, out = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3])
BASE, name = "https://raw.githubusercontent.com/Saurabh008malik/smalik-x-poster/x-clips", f"{date}-flash-{key}"
files = {"mp4": out / f"{name}-x.mp4", "jpg": out / f"{name}.jpg", "json": out / f"{name}.json"}
try:
    if key != "2100" or not json.loads((pathlib.Path(__file__).resolve().parents[1] / "video.json").read_text()).get("smalik"):
        raise SystemExit(print("no"))
    for ext, f in files.items():
        subprocess.run(["curl", "-sSfL", "--retry", "3", "-m", "120", "-o", str(f), f"{BASE}/{date}.{ext}"], check=True, stderr=subprocess.DEVNULL)
    d = json.loads(files["json"].read_text(encoding="utf-8"))
    assert d["text"].strip() and files["mp4"].stat().st_size > 500_000
    files["json"].write_text(json.dumps({"text": d["text"], "image": files["jpg"].name, "video": files["mp4"].name, "platforms": ["x"], "kind": "flash",
        "max_age_minutes": 90, "created_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "own_clip": d.get("reel")}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("yes")
except Exception as e:
    for f in files.values(): f.unlink(missing_ok=True)
    print(f"no own clip ({e.__class__.__name__})", file=sys.stderr); print("no")
