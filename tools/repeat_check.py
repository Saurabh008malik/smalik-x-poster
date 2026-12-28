"""Never upload the same video twice (28 Dec 2026, Saurabh: "do not repeat this mistake in future in any of the channel").

Every YouTube uploader in this repo calls guard() right before the upload starts. It asks the CHANNEL ITSELF, not only our lists:
  - same title already there (public, scheduled, unlisted or private; hashtags, emoji, capitals and punctuation do not count)
  - same file already there (YouTube tells the owner the exact size and length of every file)
  - same source file already posted from the queue
A match raises RepeatUpload: nothing is uploaded, a warning is shown in the run and the item is parked, so the next item goes out.
Only when a video is replaced on purpose: put "replaces": "<old video id>" in the queue item.

  python tools/repeat_check.py scan  sleepy|lamplight|laltain   -> lists every repeat on the channel, changes nothing
  python tools/repeat_check.py test  sleepy|lamplight|laltain|warmmug   -> tries the check with a video that is already there, uploads nothing
"""
import datetime as dt
import json
import os
import re
import sys
import time
import unicodedata
from pathlib import Path

import requests

API = "https://www.googleapis.com/youtube/v3"
WARMMUG_ID = "UCAP0vA6rgHDQ8Bcz_cJryHw"   # public channel id
ROOT = Path(__file__).resolve().parent.parent


class RepeatUpload(RuntimeError):
    def __init__(self, video_id, why, posted_at=""):
        super().__init__(f"REPEAT, not uploaded: {why} ({video_id})")
        self.video_id, self.why, self.posted_at = video_id, why, posted_at


class CheckDown(RuntimeError):
    """The channel could not be read: nothing is uploaded now, the next run tries again and no try is used up."""


def norm(title):
    t = re.sub(r"#\w+", " ", unicodedata.normalize("NFKC", title or "").casefold())
    # letters, vowel signs (Hindi) and numbers only
    return " ".join("".join(c if unicodedata.category(c)[0] in "LMN" and c != "\ufe0f" else " " for c in t).split())


def seconds(iso):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    d, h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)
    return d * 86400 + h * 3600 + mi * 60 + s


def _get(path, h, params):
    for k in range(4):
        try:
            r = requests.get(f"{API}/{path}", params=params, headers=h, timeout=30)
        except requests.RequestException as e:
            err = str(e)[:150]
        else:
            if r.status_code == 200:
                return r.json()
            err = f"{r.status_code} {r.text[:150]}"
            if r.status_code < 500 and r.status_code != 429:
                break
        time.sleep(4 * (k + 1))
    raise CheckDown("repeat check could not read the channel: " + err)


def channel_videos(h):
    """Every upload of the signed-in channel, private and scheduled ones included."""
    pl = _get("channels", h, {"part": "contentDetails", "mine": "true"})["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, tok = [], None
    for _ in range(40):
        j = _get("playlistItems", h, {"part": "contentDetails", "playlistId": pl, "maxResults": 50, **({"pageToken": tok} if tok else {})})
        ids += [x["contentDetails"]["videoId"] for x in j.get("items", [])]
        tok = j.get("nextPageToken")
        if not tok:
            break
    ids, out = list(dict.fromkeys(ids)), []
    for i in range(0, len(ids), 50):
        for v in _get("videos", h, {"part": "snippet,status,contentDetails,fileDetails", "id": ",".join(ids[i:i + 50])}).get("items", []):
            out.append({"id": v["id"], "title": v["snippet"]["title"], "at": v["snippet"].get("publishedAt", ""),
                        "privacy": v["status"]["privacyStatus"], "publish_at": v["status"].get("publishAt", ""),
                        "sec": seconds(v.get("contentDetails", {}).get("duration")),
                        "size": int(v.get("fileDetails", {}).get("fileSize") or 0)})
    return out


def is_short(title, sec=None):
    return "#short" in title.lower() or (sec is not None and 0 < sec <= 60)


def find(videos, title, size=0, replaces=()):
    """The video on the channel that this upload would repeat -> (video, why) or None."""
    want = norm(title)
    for v in videos:
        if v["id"] in replaces:
            continue
        if size and v.get("size") == size:
            return v, "the same file is already on the channel"
        # a Short may carry the name of its long video
        if want and norm(v["title"]) == want and is_short(title) == is_short(v["title"], v.get("sec")):
            return v, "a video with the same title is already on the channel"
    return None


def source(it):
    """What the item is made from (checksum, or the place its file came from)."""
    if it.get("sha256"):
        return "sha", it["sha256"]
    if it.get("file_main"):
        return "main", it["file_main"]
    where = it.get("branch") or it.get("parts_branch") or it.get("release")
    name = it.get("file") or it.get("video")
    return ("file", where, it.get("parts_dir", ""), name) if where and name else None


def guard(h, title, path, it=None, queue=None):
    """Call right before an upload. Raises RepeatUpload on a match, returns quietly when the video is new."""
    it = it or {}
    allowed = it.get("replaces") or ()
    allowed = [allowed] if isinstance(allowed, str) else list(allowed)
    src = source(it)
    for o in queue or []:
        if o is not it and src and o.get("video_id") and o["video_id"] not in allowed and source(o) == src:
            raise RepeatUpload(o["video_id"], f"the same file already went out as {o.get('id')}", o.get("posted_at", ""))
    hit = find(channel_videos(h), title, Path(path).stat().st_size, allowed)
    if hit:
        raise RepeatUpload(hit[0]["id"], hit[1], hit[0]["at"])


def guard_warmmug(title, meta, folder=ROOT / "warmmug"):
    """Warm Mug Radio: its Apps Script cannot list the channel, so compare with everything we logged and the public feed."""
    def j(f):
        try:
            return json.loads((folder / f).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return []
    logged = [{"id": x.get("url", "").rsplit("/", 1)[-1], "title": x["title"], "clip": (x.get("track_url"), x.get("start")),
               "mix": tuple(x.get("track_urls") or ())} for x in j("shorts.json") + j("published.json")]
    logged += [{"id": x["video_id"], "title": x["title"]} for x in (j("creative.json") or {"shorts": []})["shorts"] if x.get("video_id")]
    clip, mix = (meta.get("track_url"), meta.get("start")), tuple(meta.get("track_urls") or ())
    for x in logged:
        if clip[0] and x.get("clip") == clip or mix and x.get("mix") == mix:
            raise RepeatUpload(x["id"], "the same music cut already went out")
    try:
        r = requests.get("https://www.youtube.com/feeds/videos.xml", params={"channel_id": WARMMUG_ID}, timeout=30)
        import html
        logged += [{"id": i, "title": html.unescape(t)} for i, t in
                   re.findall(r"<yt:videoId>([^<]+)</yt:videoId>.*?<title>([^<]*)</title>", r.text, re.S)]
    except requests.RequestException as e:
        print("public feed not readable, our own logs used:", str(e)[:120])
    hit = find(logged, title)
    if hit:
        raise RepeatUpload(hit[0]["id"], hit[1])


def settle(it, e, known_ids):
    """Queue item after a RepeatUpload: never tried again. Returns the line for the run summary."""
    try:
        fresh = dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(e.posted_at.replace("Z", "+00:00")) < dt.timedelta(days=3)
    except ValueError:
        fresh = False
    if fresh and e.video_id not in known_ids:
        # uploaded by an earlier run that broke off before it could write it down: take it over, comments follow as usual
        it["done"], it["video_id"], it["posted_at"] = True, e.video_id, e.posted_at.replace("Z", "+00:00")
        it["note"] = "found on the channel, uploaded by a run that broke off; nothing uploaded again"
        msg = f"{it.get('id')}: already on the channel ({e.video_id}), written down, nothing uploaded again"
    else:
        it["attempts"], it["repeat_of"], it["last_error"] = max(4, it.get("attempts", 0)), e.video_id, str(e)[:300]
        msg = f"{it.get('id')}: {e}"
    print(f"::warning title=Repeat stopped::{msg}", flush=True)
    return "\U0001F6D1 " + msg


# ---------- by hand ----------
def _headers(chan):
    r = requests.post(os.environ[chan.upper() + "_HOOK"], data=json.dumps({"action": "token"}),
                      headers={"Content-Type": "application/json"}, timeout=120)
    j = r.json()
    if not j.get("ok"):
        raise SystemExit(f"{chan}: {j.get('error')}")
    return {"Authorization": f"Bearer {j['token']}"}


def scan(chan):
    vs = channel_videos(_headers(chan))
    print(f"{chan}: {len(vs)} videos, file size known for {sum(1 for v in vs if v['size'])}")
    seen, n = {}, 0
    for v in sorted(vs, key=lambda v: v["at"]):
        keys = [("title", norm(v["title"]), is_short(v["title"], v["sec"]))] + ([("file", v["size"])] if v["size"] else [])
        hit = next(((k[0], seen[k]) for k in keys if k in seen), None)
        for k in keys:
            seen.setdefault(k, v)
        if hit:
            n += 1
            a = hit[1]
            print(f"REPEAT ({hit[0]}) {v['title'][:70]} | {a['id']} {a['privacy']} {a['at'][:16]} {a['size']} | "
                  f"{v['id']} {v['privacy']} {v['at'][:16]} {v['size']} {v['publish_at']}")
    print(f"{chan}: {n} repeats")


def test(chan):
    vs = channel_videos(_headers(chan))
    v = next(x for x in vs if x["privacy"] == "public")
    a = find(vs, v["title"].upper() + " \U0001F319 #Shorts" if is_short(v["title"], v["sec"]) else v["title"].upper())
    sized = next((x for x in vs if x["size"]), None)
    b = find(vs, "A title nobody has used", sized["size"]) if sized else "no sizes"
    c = find(vs, "A title nobody has used", 12345)
    print(f"{chan}: same title stopped: {bool(a)}; same file under a new title stopped: {bool(b) and b != 'no sizes'}; new video let through: {c is None}")
    if not (a and b and c is None):
        raise SystemExit(1)


def warmmug_test():
    log = json.loads((ROOT / "warmmug" / "shorts.json").read_text(encoding="utf-8"))
    mix = json.loads((ROOT / "warmmug" / "published.json").read_text(encoding="utf-8"))[-1]
    ok = 0
    for name, title, meta, want in (("same Short title", log[-1]["title"], {}, True), ("same mix title", mix["title"].upper(), {}, True),
                                    ("same music cut, new title", "Nobody used this", {k: log[0][k] for k in ("track_url", "start")}, True),
                                    ("new Short", "Nobody used this either #shorts", {"track_url": "x", "start": 1}, False)):
        try:
            guard_warmmug(title, meta)
            got = False
        except RepeatUpload as e:
            got = True
            print("  ", e)
        ok += got is want
        print(f"warmmug: {name}: {'stopped' if got else 'let through'}")
    if ok != 4:
        raise SystemExit(1)


if __name__ == "__main__":
    if sys.argv[1] == "test" and "warmmug" in sys.argv:
        warmmug_test()
    for ch in [x for x in sys.argv[2:] if x != "warmmug"]:
        {"scan": scan, "test": test}[sys.argv[1]](ch)
