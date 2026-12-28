"""Laltain Kahaniyan (Hindi family stories) - publishes due items from laltain/queue.json and posts first comments.

  python laltain/yt.py comments  -> posts first comments that are due (item "comment", 60 min after go-live)

  python lamplight/yt.py due       -> prints how many items are due (used by the workflow to skip quickly)
  python lamplight/yt.py whoami    -> prints which YouTube channel the hook is connected to
  python lamplight/yt.py publish   -> uploads every due item: video, thumbnail, playlist, first comment

Needs env LALTAIN_HOOK = Apps Script web app URL with ?k=KEY (it hands out a 1-hour YouTube token for the channel),
and GH_TOKEN so `gh release download` can fetch the finished video from the (draft) release.

queue.json item:
 {"id": "franklin", "kind": "long"|"short", "publish_after": "2026-11-11T23:30:00Z", "release": "<release tag>",
  "video": "video.mp4", "thumbnail": "thumbnail.jpg" (long only), "title": "...", "description": "...", "tags": [...],
  "comment": "first comment text", "playlist": "<playlist title>" (optional), "category": "27", "done": false}
Policy built in: the 'altered or synthetic content' flag is ALWAYS on (AI voice), never made-for-kids, one item per slot.
"""
import datetime as dt
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import repeat_check  # noqa: E402  never the same video twice (28 Dec 2026)

HERE = Path(__file__).resolve().parent
QUEUE = HERE / "queue.json"
API = "https://www.googleapis.com/youtube/v3"
MAX_PER_RUN = 2
COMMENT_DELAY_MIN = 60


def summary(text):
    print(text)
    p = os.environ.get("GITHUB_STEP_SUMMARY")
    if p:
        with open(p, "a") as f:
            f.write(text + "\n")


def now():
    return dt.datetime.now(dt.timezone.utc)


def is_due(it):
    if it.get("done") or it.get("attempts", 0) >= 4:
        return False
    return dt.datetime.fromisoformat(it["publish_after"].replace("Z", "+00:00")) <= now()


def load():
    return json.loads(QUEUE.read_text())


def save(q):
    QUEUE.write_text(json.dumps(q, indent=2, ensure_ascii=False) + "\n")


def hook(action):
    r = requests.post(os.environ["LALTAIN_HOOK"], data=json.dumps({"action": action}),
                      headers={"Content-Type": "application/json"}, timeout=120, allow_redirects=True)
    try:
        j = r.json()
    except ValueError:
        hint = (" The LALTAIN_HOOK address ends in /dev: it must end in /exec." if "/dev?" in os.environ["LALTAIN_HOOK"] else
                " Check that LALTAIN_HOOK uses the Web app URL from Deploy -> Manage deployments (the editor's own address gives 401).")
        raise SystemExit(f"Apps Script did not answer properly ({r.status_code}). Is the web app deployed with "
                         f"access 'Anyone'?{hint} Reply: {r.text[:200]}")
    if not j.get("ok"):
        raise SystemExit(f"Apps Script says: {j.get('error')}")
    return j


def whoami():
    summary(f"Connected to YouTube channel: **{hook('whoami')['channel']}**")


def tokentest():
    j = hook("token")
    h = {"Authorization": f"Bearer {j['token']}"}
    info = requests.get("https://oauth2.googleapis.com/tokeninfo", params={"access_token": j["token"]}, timeout=30).json()
    scopes = [x.rsplit("/", 1)[-1] for x in info.get("scope", "").split()]
    ch = requests.get(f"{API}/channels", params={"part": "snippet,statistics", "mine": "true"}, headers=h, timeout=30)
    ok = ch.status_code == 200 and ch.json().get("items")
    name = ch.json()["items"][0]["snippet"]["title"] if ok else ch.text[:200]
    summary(f"Token test: scopes={scopes}; channels.list -> {ch.status_code}: {name}")
    if not ok or "youtube.upload" not in scopes:
        raise SystemExit("Token cannot upload - check appsscript.json scopes")


def uploadtest():
    """Uploads a 5-second black clip as UNLISTED, checks if YouTube keeps it unlisted (an unverified API project
    gets locked to private), then deletes it. Proves the hook can really publish."""
    j = hook("token")
    h = {"Authorization": f"Bearer {j['token']}"}
    clip = HERE / "work" / "test.mp4"
    clip.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "color=c=black:s=640x360:d=5",
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", "5", "-c:v", "libx264", "-c:a", "aac",
                    "-shortest", str(clip)], check=True)
    body = {"snippet": {"title": "Pipeline test (will be deleted)", "description": "test", "categoryId": "1"},
            "status": {"privacyStatus": "unlisted", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}
    vid = upload_video(h, clip, body, clip.stat().st_size)
    summary(f"Test upload accepted: {vid}")
    time.sleep(90)
    r = requests.get(f"{API}/videos", params={"part": "status", "id": vid}, headers=h, timeout=30).json()
    st = r["items"][0]["status"] if r.get("items") else r
    summary(f"Status after 90 s: {json.dumps(st)}")
    d = requests.delete(f"{API}/videos", params={"id": vid}, headers=h, timeout=30)
    summary(f"Test video deleted: HTTP {d.status_code}")


def upload_video(h, path, body, size):
    r = requests.post("https://www.googleapis.com/upload/youtube/v3/videos",
                      params={"uploadType": "resumable", "part": "snippet,status"},
                      headers={**h, "Content-Type": "application/json; charset=UTF-8",
                               "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)},
                      data=json.dumps(body), timeout=60)
    if r.status_code != 200:
        raise RuntimeError(f"Upload could not start ({r.status_code}): {r.text[:400]}")
    url = r.headers["Location"]
    chunk, pos = 32 * 1024 * 1024, 0
    with open(path, "rb") as f:
        while pos < size:
            f.seek(pos)
            data = f.read(chunk)
            end = pos + len(data) - 1
            rr = None
            for attempt in range(6):
                try:
                    rr = requests.put(url, data=data, timeout=600, headers={
                        "Content-Length": str(len(data)), "Content-Range": f"bytes {pos}-{end}/{size}"})
                except requests.RequestException as e:
                    print("retry after error:", e); time.sleep(5 * (attempt + 1)); continue
                if rr.status_code in (500, 502, 503, 504):
                    time.sleep(5 * (attempt + 1)); continue
                break
            if rr is None:
                raise RuntimeError("network kept dropping during upload")
            if rr.status_code in (200, 201):
                return rr.json()["id"]
            if rr.status_code == 308:
                rng = rr.headers.get("Range")
                pos = int(rng.split("-")[1]) + 1 if rng else pos
                print(f"uploaded {pos / size:.0%}", flush=True)
            else:
                raise RuntimeError(f"Upload failed ({rr.status_code}): {rr.text[:400]}")
    raise RuntimeError("upload ended without a video id")


def add_to_playlist(h, vid, title):
    pl = requests.get(f"{API}/playlists", params={"part": "snippet", "mine": "true", "maxResults": 50}, headers=h, timeout=30).json()
    pid = next((p["id"] for p in pl.get("items", []) if p["snippet"]["title"].strip().lower() == title.strip().lower()), None)
    if not pid:
        return f"playlist '{title}' not found"
    r = requests.post(f"{API}/playlistItems", params={"part": "snippet"}, headers={**h, "Content-Type": "application/json"},
                      data=json.dumps({"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}}), timeout=30)
    return "added" if r.status_code in (200, 201) else f"failed {r.status_code}"


def fetch_parts(it, work):
    """Video was handed over as parts (<95 MB each) on a temporary branch: join them back into one file."""
    repo = os.environ["GITHUB_REPOSITORY"]
    tmp = work / "_parts"
    subprocess.run(["rm", "-rf", str(tmp)], check=True)
    subprocess.run(["git", "clone", "-q", "--depth", "1", "--single-branch", "--branch", it["parts_branch"],
                    f"https://x-access-token:{os.environ['GH_TOKEN']}@github.com/{repo}.git", str(tmp)], check=True)
    parts = sorted(tmp.rglob(it["video"] + ".part*"))
    if not parts:
        raise RuntimeError("no video parts found on branch " + it["parts_branch"])
    with open(work / it["video"], "wb") as out:
        for pt in parts:
            with open(pt, "rb") as f:
                while True:
                    b = f.read(8 * 1024 * 1024)
                    if not b:
                        break
                    out.write(b)
    if it.get("sha256"):
        import hashlib
        h = hashlib.sha256()
        with open(work / it["video"], "rb") as f:
            for b in iter(lambda: f.read(8 * 1024 * 1024), b""):
                h.update(b)
        if h.hexdigest() != it["sha256"]:
            raise RuntimeError("joined video does not match its checksum - parts damaged, not uploading")
    if it.get("thumbnail_main"):  # thumbnail kept on main (repo folder of the video), 30 Nov 2026
        (work / it["thumbnail"]).write_bytes((HERE.parent / it["thumbnail_main"]).read_bytes())
    elif it.get("thumbnail"):
        (work / it["thumbnail"]).write_bytes(next(tmp.rglob(it["thumbnail"])).read_bytes())
    subprocess.run(["rm", "-rf", str(tmp)], check=True)


def delete_branch(name):
    if name:
        subprocess.run(["git", "push", "-q", "origin", "--delete", name], check=False)


def publish_one(it, token, queue=None):
    h = {"Authorization": f"Bearer {token}"}
    work = HERE / "work" / it["id"]
    work.mkdir(parents=True, exist_ok=True)
    files = [it["video"]] + ([it["thumbnail"]] if it.get("thumbnail") else [])
    if it.get("parts_branch"):
        fetch_parts(it, work)
    else:
        for fn in files:
            subprocess.run(["gh", "release", "download", it["release"], "--repo", os.environ["GITHUB_REPOSITORY"],
                            "-p", fn, "-D", str(work), "--clobber"], check=True)
    video = work / it["video"]
    size = video.stat().st_size
    title = it["title"]
    if it["kind"] == "short" and "#shorts" not in title.lower():
        title = (title[:88] + " #Shorts").strip()
    body = {
        "snippet": {"title": title, "description": it["description"], "tags": it.get("tags", []),
                    "categoryId": it.get("category", "1"), "defaultLanguage": "hi", "defaultAudioLanguage": "hi"},
        "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False,
                   "containsSyntheticMedia": True, "embeddable": True},
    }
    if it.get("schedule_at"):   # upload now as private, YouTube makes it public by itself at that time
        body["status"]["privacyStatus"] = "private"
        body["status"]["publishAt"] = it["schedule_at"]
    repeat_check.guard(h, title, video, it, queue)   # 28 Dec 2026: never the same video twice
    vid = upload_video(h, video, body, size)
    notes = []
    if it.get("thumbnail"):
        with open(work / it["thumbnail"], "rb") as f:
            t = requests.post("https://www.googleapis.com/upload/youtube/v3/thumbnails/set", params={"videoId": vid},
                              headers={**h, "Content-Type": "image/jpeg"}, data=f.read(), timeout=60)
        notes.append("thumbnail " + ("set" if t.status_code == 200 else f"NOT set ({t.status_code}), kept on main and retried every 6 h"))
        if t.status_code == 200:
            it["thumb_set"] = now().isoformat(timespec="seconds")
        else:  # 28 Dec 2026: never lose a thumbnail when YouTube refuses it at upload; thumbs() retries from main
            keep = it.get("thumbnail_main") or f"laltain/thumbs/{it['id']}.jpg"
            if not it.get("thumbnail_main"):
                (HERE.parent / keep).write_bytes((work / it["thumbnail"]).read_bytes())
            it["thumb_main"] = keep
    if it.get("playlist"):
        notes.append("playlist " + add_to_playlist(h, vid, it["playlist"]))
    if it.get("comment") and not it.get("schedule_at"):
        c = requests.post(f"{API}/commentThreads", params={"part": "snippet"}, headers={**h, "Content-Type": "application/json"},
                          data=json.dumps({"snippet": {"videoId": vid, "topLevelComment": {"snippet": {"textOriginal": it["comment"]}}}}), timeout=60)
        notes.append("first comment " + ("posted" if c.status_code in (200, 201) else f"FAILED {c.status_code}"))
    for fn in files:
        (work / fn).unlink(missing_ok=True)
    if it.get("parts_branch"):
        delete_branch(it["parts_branch"])
        notes.append("parts branch deleted")
    if it.get("schedule_at"):
        notes.append("goes public at " + it["schedule_at"])
    return vid, notes


def unschedule_due(it):
    return it.get("done") and it.get("unschedule") and it.get("video_id") and not it.get("unscheduled")


def unschedule(q):
    """Keeps a replaced video private: drops its scheduled go-live time. Reversible in Studio; never deletes."""
    items = [it for it in q if unschedule_due(it)]
    if not items:
        return
    h = {"Authorization": f"Bearer {hook('token')['token']}", "Content-Type": "application/json"}
    for it in items:
        body = {"id": it["video_id"], "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False,
                                                 "containsSyntheticMedia": True, "embeddable": True}}
        r = requests.put(f"{API}/videos", params={"part": "status"}, headers=h, data=json.dumps(body), timeout=60)
        if r.status_code == 200:
            it["unscheduled"] = now().isoformat(timespec="seconds")
            summary(f"🔒 {it['id']}: {it['video_id']} kept private, scheduled go-live removed")
        else:
            summary(f"❌ unschedule {it['id']}: {r.status_code} {r.text[:200]}")
    save(q)


def thumb_due(it):
    if not (it.get("done") and it.get("video_id") and it.get("thumb_main") and not it.get("thumb_set")):
        return False
    # 23 Dec 2026: once every 6 hours and never give up. It used to try every half hour (a quarter of the channel's daily
    # YouTube limit) and would have stopped for good after 300 tries, before the channel's phone check is done.
    try:
        last = dt.datetime.fromisoformat((it.get("thumb_last") or "").split(" ")[0])
    except ValueError:
        return True
    return now() - last >= dt.timedelta(hours=6)


def thumbs(q):
    """Sets a custom thumbnail kept on main (thumb_main) once the channel allows it; retried each run until set."""
    items = [it for it in q if thumb_due(it)]
    if not items:
        return
    h = {"Authorization": f"Bearer {hook('token')['token']}", "Content-Type": "image/jpeg"}
    for it in items:
        data = (HERE.parent / it["thumb_main"]).read_bytes()
        r = requests.post("https://www.googleapis.com/upload/youtube/v3/thumbnails/set", params={"videoId": it["video_id"]},
                          headers=h, data=data, timeout=60)
        it["thumb_tries"] = it.get("thumb_tries", 0) + 1
        it["thumb_last"] = f"{now().isoformat(timespec='seconds')} {r.status_code}"
        if r.status_code == 200:
            it["thumb_set"] = now().isoformat(timespec="seconds")
            summary(f"🖼️ {it['id']}: thumbnail set on {it['video_id']}")
        else:
            summary(f"⏳ {it['id']}: thumbnail not set yet ({r.status_code}); channel phone check may still be needed")
    save(q)


def publish():
    q = load()
    unschedule(q)
    try:
        thumbs(q)
    except Exception as e:  # never block uploads or comments
        summary(f"⚠️ thumbnail step skipped: {e}")
    due = [it for it in q if is_due(it)][:MAX_PER_RUN]
    if not due:
        summary("Nothing due right now.")
        return
    token = None
    for it in due:
        try:
            if token is None:
                j = hook("token")
                token = j["token"]
                summary(f"Posting to **{j['channel']}**")
            vid, notes = publish_one(it, token, q)
            it["done"], it["video_id"], it["url"] = True, vid, f"https://youtu.be/{vid}"
            it["posted_at"] = now().isoformat(timespec="seconds")
            summary(f"✅ **{it['title']}** → https://youtu.be/{vid} ({', '.join(notes)})")
        except repeat_check.RepeatUpload as e:
            summary(repeat_check.settle(it, e, {o.get("video_id") for o in q}))
        except (RuntimeError, subprocess.CalledProcessError, SystemExit, requests.RequestException) as e:
            it["attempts"] = it.get("attempts", 0) + (0 if isinstance(e, repeat_check.CheckDown) else 1)
            it["last_error"] = str(e)[:300]
            summary(f"❌ **{it['title']}** failed (attempt {it['attempts']}): {e}")
        save(q)
    save(q)


def go_live(it):
    return dt.datetime.fromisoformat((it.get("schedule_at") or it.get("posted_at") or it["publish_after"]).replace("Z", "+00:00"))


def comment_due(it):
    return (it.get("done") and it.get("comment") and it.get("schedule_at") and not it.get("comment_done") and not it.get("unschedule")
            and it.get("comment_attempts", 0) < 8 and go_live(it) + dt.timedelta(minutes=COMMENT_DELAY_MIN) <= now())


def comments():
    q = load()
    due_c = [it for it in q if comment_due(it)]
    if not due_c:
        summary("No first comments due.")
        return
    h = {"Authorization": f"Bearer {hook('token')['token']}"}
    me = requests.get(f"{API}/channels", params={"part": "id", "mine": "true"}, headers=h, timeout=30).json()["items"][0]["id"]
    for it in due_c:
        vid = it["video_id"]
        try:
            v = requests.get(f"{API}/videos", params={"part": "status", "id": vid}, headers=h, timeout=30).json().get("items", [])
            if not v or v[0]["status"]["privacyStatus"] != "public":
                summary(f"⏳ {it['id']}: video {vid} not public yet")
                continue
            th = requests.get(f"{API}/commentThreads", params={"part": "snippet", "videoId": vid, "maxResults": 50},
                              headers=h, timeout=30).json().get("items", [])
            if any(t["snippet"]["topLevelComment"]["snippet"].get("authorChannelId", {}).get("value") == me for t in th):
                it["comment_done"] = True
                summary(f"💬 {it['id']}: channel already commented, nothing posted")
                continue
            c = requests.post(f"{API}/commentThreads", params={"part": "snippet"}, headers={**h, "Content-Type": "application/json"},
                              data=json.dumps({"snippet": {"videoId": vid, "topLevelComment": {"snippet": {"textOriginal": it["comment"]}}}}), timeout=60)
            if c.status_code in (200, 201):
                it["comment_done"] = True
                it["comment_posted_at"] = now().isoformat(timespec="seconds")
                summary(f"💬 {it['id']}: first comment posted on {vid} (pin it in Studio: the API cannot pin)")
            else:
                raise RuntimeError(f"{c.status_code}: {c.text[:200]}")
        except (RuntimeError, requests.RequestException, KeyError) as e:
            it["comment_attempts"] = it.get("comment_attempts", 0) + 1
            summary(f"❌ comment {it['id']}: {e}")
    save(q)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "due":
        print(sum(1 for it in load() if is_due(it) or comment_due(it) or unschedule_due(it) or thumb_due(it)))
    else:
        {"whoami": whoami, "publish": publish, "comments": comments, "tokentest": tokentest, "uploadtest": uploadtest}[cmd]()
