"""Swap a scheduled long video for its corrected version (28 Dec 2026, Saurabh: claimed pictures are changed before the video goes public).

How: 1. make the corrected file, push it as parts_branch, and in sleepy|lamplight/queue.json set on the SAME item: "done": false,
        "replaces": "<old id>", "slot": "<real go-live>", "schedule_at": "<a hold date weeks later>", new parts_branch/parts_dir/sha256
     2. the normal publish job uploads it as private  3. look in Studio for claims on the new one
     4. python tools/replace_video.py sleepy|lamplight <queue id>   (workflow repeat-check.yml, what = swap)
The swap first takes the old video off its schedule and renames it (kept private, never deleted), and only then gives the new one the
slot. So the two can never both go public. Then the Shorts' descriptions, playlist and our lists get the new address.
"""
import json
import sys
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from repeat_check import API, ROOT, _get, _headers, seconds  # noqa: E402

SNIP = ("title", "description", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage")
FLAGS = {"selfDeclaredMadeForKids": False, "containsSyntheticMedia": True, "embeddable": True}


def put(h, part, body):
    r = requests.put(f"{API}/videos", params={"part": part}, headers=h, json=body, timeout=60)
    if r.status_code >= 300:
        raise SystemExit(f"YouTube refused ({r.status_code}): {r.text[:300]}")


def video(h, vid):
    return _get("videos", h, {"part": "snippet,status,contentDetails", "id": vid})["items"][0]


def swap(chan, iid):
    qp = ROOT / chan / "queue.json"
    q = json.loads(qp.read_text(encoding="utf-8"))
    it = next(x for x in q if x["id"] == iid)
    new, old, slot = it["video_id"], it["replaces"], it["slot"]
    h = _headers(chan)
    n, o = video(h, new), video(h, old)
    if n["status"]["uploadStatus"] != "processed" or n["status"]["privacyStatus"] != "private":
        raise SystemExit(f"new video not ready: {n['status']}")
    if o["status"]["privacyStatus"] != "private":
        raise SystemExit("the old video is already public, nothing changed")
    if abs(seconds(n["contentDetails"]["duration"]) - seconds(o["contentDetails"]["duration"])) > 1:
        raise SystemExit("the two versions do not have the same length, nothing changed")
    snip = {k: o["snippet"][k] for k in SNIP if k in o["snippet"]}
    text = snip["description"]
    for a, b in it.get("desc_fix", []):      # a credit that no longer fits, like the painter of the replaced picture
        text = text.replace(a, b)
    # 1. old one off the schedule, with another name
    put(h, "status", {"id": old, "status": {"privacyStatus": "private", **FLAGS}})
    if not snip["title"].startswith("OLD VERSION"):
        put(h, "snippet", {"id": old, "snippet": {**snip, "title": ("OLD VERSION, keep private: " + snip["title"])[:100]}})
        it["old_title"] = snip["title"]
    else:
        snip["title"] = it["title"]
    o = video(h, old)
    if o["status"]["privacyStatus"] != "private" or o["status"].get("publishAt"):
        raise SystemExit(f"old video still scheduled, new one left on hold: {o['status']}")
    print("old:", old, o["snippet"]["title"], o["status"]["privacyStatus"], "no schedule")
    # 2. new one takes text and slot
    put(h, "snippet", {"id": new, "snippet": {**snip, "description": text}})
    put(h, "status", {"id": new, "status": {"privacyStatus": "private", "publishAt": slot, **FLAGS}})
    n = video(h, new)
    print("new:", new, n["snippet"]["title"], n["status"]["privacyStatus"], n["status"].get("publishAt"))
    it["schedule_at"] = slot
    # 3. playlists: the old one out
    for p in _get("playlists", h, {"part": "snippet", "mine": "true", "maxResults": 50}).get("items", []):
        for x in _get("playlistItems", h, {"part": "id", "playlistId": p["id"], "videoId": old, "maxResults": 5}).get("items", []):
            r = requests.delete(f"{API}/playlistItems", params={"id": x["id"]}, headers=h, timeout=30)
            print("old one out of playlist", p["snippet"]["title"], r.status_code)
        if it.get("playlist", "").strip().lower() == p["snippet"]["title"].strip().lower():
            print("new one in playlist:", bool(_get("playlistItems", h, {"part": "id", "playlistId": p["id"], "videoId": new}).get("items")))
    qp.write_text(json.dumps(q, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    # 4. Shorts that already carry the old address
    sp = ROOT / "ytq" / "shorts.json"
    shorts = json.loads(sp.read_text(encoding="utf-8"))
    for s in shorts:
        if s.get("video_id") and old in (s.get("long_url") or ""):
            sn = video(h, s["video_id"])["snippet"]
            if old in sn["description"]:
                put(h, "snippet", {"id": s["video_id"], "snippet": {**{k: sn[k] for k in SNIP if k in sn}, "description": sn["description"].replace(old, new)}})
                print("description changed on Short", s["id"], s["video_id"])
    # 5. our lists
    for f in ("ytq/shorts.json", "story/queue.json", "status/yt-buffer.json", f"{chan}/README.md"):
        p = ROOT / f
        t = p.read_text(encoding="utf-8") if p.exists() else ""
        if old in t:
            p.write_text(t.replace(old, new), encoding="utf-8")
            print(f, t.count(old), "changed")


if __name__ == "__main__":
    swap(sys.argv[1], sys.argv[2])
