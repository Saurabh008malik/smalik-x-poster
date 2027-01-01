"""Warm Mug Radio - creative Shorts (28 Dec 2026, Saurabh: 2 new ones a day).

  python warmmug/creative.py cover 2026-12-29   -> "<target Shorts that day> <creative Shorts really on YouTube's schedule>"
  python warmmug/creative.py due                -> 1 Jan 2027: posts the Short whose slot is now, PUBLIC, if nobody scheduled it in Studio before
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


def due():
    """Safety net: a ready Short that is not on YouTube yet goes out at its slot, so a closed laptop never costs a post."""
    from datetime import datetime, timedelta, timezone
    import time
    ist = timezone(timedelta(hours=5, minutes=30))
    now = datetime.now(ist)
    for s in json.loads(P.read_text())["shorts"]:
        at = datetime.strptime(s["slot_ist"], "%Y-%m-%d %H:%M").replace(tzinfo=ist)
        if s.get("ready") and not s.get("video_id") and not s.get("scheduled") and timedelta(minutes=-45) <= now - at <= timedelta(hours=4):
            wait = (at - now).total_seconds()
            print(f"{s['id']}: slot {s['slot_ist']} IST, waiting {max(0, wait):.0f} s", flush=True)
            if os.environ.get("DRY"):
                return
            time.sleep(max(0, wait))
            return upload([s["id"]], "public")
    print("nothing due")


def upload(ids, privacy="unlisted"):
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
    os.environ["WM_PRIVACY"] = privacy
    yt.whoami()
    bad = 0
    for s in todo:
        out = HERE / "out_creative"
        out.mkdir(exist_ok=True)
        (out / "video.mp4").write_bytes((feed / s["file"]).read_bytes())
        (out / "meta.json").write_text(json.dumps({"title": s["title"], "description": s["description"], "tags": s["tags"],
                                                   "comment": s["comment"] if privacy == "unlisted" else s["comment"].split("\n\n")[0]
                                                   + f"\n\n☕ The full mix: https://youtu.be/{s['related_video_id']}", "minutes": 0.3}))
        try:
            yt.upload("out_creative")
        except SystemExit as e:
            print(f"::error::{s['id']}: {e}")
            bad += 1
            continue
        r = json.loads((out / "result.json").read_text())
        s["video_id"], s["first_comment"] = r["video_id"], r.get("first_comment")
        if privacy == "public":
            s["posted_at_slot"] = True      # Related video still to be set in Studio
        P.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
    if bad:
        raise SystemExit(f"{bad} not uploaded")


if __name__ == "__main__":
    if sys.argv[1] == "cover":
        cover(sys.argv[2])
    elif sys.argv[1] == "due":
        due()
    else:
        upload(sys.argv[2].split())
