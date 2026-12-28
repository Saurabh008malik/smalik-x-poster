"""Warm Mug Radio - creative Shorts (28 Dec 2026, Saurabh: 2 new ones a day).

  python warmmug/creative.py cover 2026-12-29   -> "<target Shorts that day> <creative Shorts really on YouTube's schedule>"
  python warmmug/creative.py upload "id id"     -> uploads the files (branch wm-creative) as UNLISTED with their first comment

warmmug/creative.json: week_from / week_to / per_day, and one entry per Short (id, file, title, slot in IST, mix it leads to).
"scheduled": true is set only after the date, time and Related video were seen in YouTube Studio. Until then the automatic
Short (shorts.py) fills the slot, so no day is empty.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = HERE / "creative.json"


def cover(day):
    d = json.loads(P.read_text())
    target = d["per_day"] if d["week_from"] <= day <= d["week_to"] else 1
    n = sum(1 for s in d["shorts"] if s.get("scheduled") and s["slot_ist"][:10] == day)
    print(target, n)


def upload(ids):
    sys.path.insert(0, str(HERE))
    import yt
    d = json.loads(P.read_text())
    todo = [s for s in d["shorts"] if not s.get("video_id") and s.get("ready") and (not ids or s["id"] in ids)]
    if not todo:
        print("nothing to upload")
        return
    feed = HERE / "work" / "feed"
    feed.parent.mkdir(exist_ok=True)
    subprocess.run(["git", "clone", "-q", "--depth", "1", "--single-branch", "--branch", "wm-creative",
                    f"https://x-access-token:{os.environ['GH_TOKEN']}@github.com/{os.environ['GITHUB_REPOSITORY']}.git", str(feed)], check=True)
    os.environ["WM_PRIVACY"] = "unlisted"
    yt.whoami()
    bad = 0
    for s in todo:
        out = HERE / "out_creative"
        out.mkdir(exist_ok=True)
        (out / "video.mp4").write_bytes((feed / s["file"]).read_bytes())
        (out / "meta.json").write_text(json.dumps({"title": s["title"], "description": s["description"], "tags": s["tags"],
                                                   "comment": s["comment"], "minutes": 0.3}))
        try:
            yt.upload("out_creative")
        except SystemExit as e:
            print(f"::error::{s['id']}: {e}")
            bad += 1
            continue
        r = json.loads((out / "result.json").read_text())
        s["video_id"], s["first_comment"] = r["video_id"], r.get("first_comment")
        P.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
    if bad:
        raise SystemExit(f"{bad} not uploaded")


if __name__ == "__main__":
    cover(sys.argv[2]) if sys.argv[1] == "cover" else upload(sys.argv[2].split())
