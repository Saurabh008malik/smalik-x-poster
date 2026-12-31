"""Correct a scheduled creative Short before it goes public (31 Dec 2026, Saurabh: "Yes please correct all", fact check of Lamplight).

  python tools/replace_short.py <id> [<id> ...]     (workflow repeat-check.yml, what = short, channels = the ids)

In ytq/shorts.json the item carries "fix":
  "new"   the corrected file is on it["branch"]/it["file"]. The old video leaves its schedule first (private, renamed "OLD VERSION, keep
          private: ...", never deleted, read back), and only then the corrected file is uploaded into the same slot (publish_after).
          So the two can never both go public. A run that broke off can simply be started again.
  python tools/replace_short.py show <channel> <video id> ...   reads title, schedule and first lines back, changes nothing
  "text"  same video, only title and description are changed to what the item says.
"""
import datetime as dt
import json
import os
import sys
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sleepy"))
import repeat_check as rc  # noqa: E402
from replace_video import FLAGS, SNIP, put, video  # noqa: E402

LIST = rc.ROOT / "ytq" / "shorts.json"
OLD = "OLD VERSION, keep private: "


def save(q):
    LIST.write_text(json.dumps(q, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def full_title(it):
    return it["title"] if "#shorts" in it["title"].lower() else (it["title"][:88] + " #Shorts").strip()


def long_video(h, it):
    for v in rc.channel_videos(h):
        t = v["title"]
        if not t.startswith("OLD VERSION") and "#shorts" not in t.lower() and it["link_title_contains"].lower() in t.lower():
            return v
    raise SystemExit("long video not found: " + it["link_title_contains"])


def fix(iid):
    q = json.loads(LIST.read_text(encoding="utf-8"))
    it = next(x for x in q if x["id"] == iid)
    slot = dt.datetime.fromisoformat(it["publish_after"].replace("Z", "+00:00"))
    assert it.get("early") and not it.get("done") and slot > dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=1), "too late or already public"
    h = rc._headers(it["channel"])
    lv = long_video(h, it)
    it["long_title"], it["long_url"] = lv["title"], f"https://youtu.be/{lv['id']}"
    text = it["description"].replace("{LONG_URL}", it["long_url"])
    if it.get("fix") == "text":
        sn = video(h, it["video_id"])["snippet"]
        put(h, "snippet", {"id": it["video_id"], "snippet": {**{k: sn[k] for k in SNIP if k in sn}, "title": full_title(it), "description": text}})
    elif it.get("fix") == "new":
        old = it.setdefault("replaces", it.get("video_id"))
        o = video(h, old)
        if o["status"]["privacyStatus"] != "private":
            raise SystemExit("the old Short is already public, nothing changed")
        put(h, "status", {"id": old, "status": {"privacyStatus": "private", **FLAGS}})
        sn = {k: o["snippet"][k] for k in SNIP if k in o["snippet"]}
        if not sn["title"].startswith("OLD VERSION"):
            put(h, "snippet", {"id": old, "snippet": {**sn, "title": (OLD + sn["title"])[:100]}})
        o = video(h, old)
        if o["status"]["privacyStatus"] != "private" or o["status"].get("publishAt"):
            raise SystemExit(f"old Short still scheduled, nothing uploaded: {o['status']}")
        print("old:", old, "|", o["snippet"]["title"], "|", o["status"]["privacyStatus"], "no schedule")
        if it.get("video_id") == old:
            it["video_id"] = None
        save(q)
        if not it["video_id"]:
            from yt import upload_video  # noqa: PLC0415
            path = rc.ROOT / Path(it["file"]).name
            url = f"https://raw.githubusercontent.com/{os.environ['GITHUB_REPOSITORY']}/{it['branch']}/{it['file']}"
            with requests.get(url, stream=True, timeout=120) as r:
                r.raise_for_status()
                with open(path, "wb") as f:
                    for c in r.iter_content(1 << 20):
                        f.write(c)
            title = full_title(it)
            rc.guard(h, title, path, it, q)
            it["video_id"] = upload_video(h, path, {
                "snippet": {"title": title, "description": text, "tags": it.get("tags", []), "categoryId": it.get("category", "27"),
                            "defaultLanguage": "en", "defaultAudioLanguage": "en"},
                "status": {"privacyStatus": "private", "publishAt": it["publish_after"], **FLAGS}}, path.stat().st_size)
            path.unlink(missing_ok=True)
            it["uploaded_at"], it["scheduled_for"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), it["publish_after"]
            save(q)
    else:
        raise SystemExit(f"{iid}: no \"fix\" on the item, nothing changed")
    n = video(h, it["video_id"])
    print("now:", n["id"], "|", n["snippet"]["title"], "|", n["status"]["privacyStatus"], n["status"].get("publishAt"), "|", n["contentDetails"]["duration"])
    print(n["snippet"]["description"].split("\n\nSubscribe")[0])
    assert n["status"]["privacyStatus"] == "private" and n["status"].get("publishAt") == it["publish_after"], "the slot is not set"
    it["fixed"] = it.pop("fix")
    save(q)


def show(chan, ids):
    h = rc._headers(chan)
    for i in ids:
        v = video(h, i)
        st = v["status"]
        print("processing:", rc._get("videos", h, {"part": "processingDetails,suggestions", "id": i})["items"][0])
        print(i, "|", v["snippet"]["title"], "|", st["privacyStatus"], st.get("publishAt", "no schedule"), st["uploadStatus"],
              v["contentDetails"]["duration"], "| thumb", "maxres" in v["snippet"]["thumbnails"], "|", v["snippet"]["description"].split("\n\nSubscribe")[0][:420].replace("\n", " / "))


if __name__ == "__main__":
    if sys.argv[1:2] == ["show"]:
        show(sys.argv[2], sys.argv[3:])
        sys.exit()
    for i in sys.argv[1:]:
        fix(i)
