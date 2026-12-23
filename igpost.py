"""Instagram publishing helpers (Instagram API with Facebook Login), shared by both robots.

Uses the Facebook Page token. The Instagram account is found through the Page it is linked to.
Images are first uploaded (unpublished) to the Page to get a public URL; reels use resumable upload.
"""
import time

import requests

GRAPH = "https://graph.facebook.com/v26.0"


def _check(r, what):
    if not r.ok:
        raise RuntimeError(f"{what} failed {r.status_code}: {r.text[:400]}")
    return r.json()


FB_REEL_ID = None  # set by the page posters after a Facebook reel is up; its video link is the plan B for Instagram


def add_comment(object_id, text, token, tries=3, wait=0):
    """First comment on a Facebook post/reel or an Instagram post, with retries (23 Dec 2026).
    Never raises: the post itself is already out. Returns "" when done, else a short note."""
    note = ""
    time.sleep(wait)
    for i in range(tries):
        try:
            c = requests.post(f"{GRAPH}/{object_id}/comments", timeout=30, data={"message": text, "access_token": token})
        except requests.Timeout:   # it may have gone through: a second try could comment twice
            return " (first comment: no answer from Meta, not checked)"
        except requests.RequestException as e:
            note = f" (first comment skipped: {type(e).__name__})"
        else:
            if c.ok:
                return ""
            note = f" (first comment skipped: {c.status_code} {c.text[:200]})"
        if i < tries - 1:
            time.sleep(20 * (i + 1))
    print("::warning::First comment failed on", object_id, note)
    return note


def ig_account(page_id, token):
    d = _check(requests.get(f"{GRAPH}/{page_id}", timeout=30,
                            params={"fields": "instagram_business_account", "access_token": token}), "Find Instagram account")
    acc = (d.get("instagram_business_account") or {}).get("id")
    if not acc:
        raise RuntimeError("No Instagram account linked to this Page")
    return acc


def public_image_url(page_id, token, image_path):
    with open(image_path, "rb") as f:
        up = _check(requests.post(f"{GRAPH}/{page_id}/photos", timeout=90,
                                  data={"published": "false", "access_token": token},
                                  files={"source": (image_path.name, f, "image/jpeg")}), "Image hosting upload")
    info = _check(requests.get(f"{GRAPH}/{up['id']}", timeout=30,
                               params={"fields": "images", "access_token": token}), "Image URL lookup")
    return info["images"][0]["source"]


def _wait_ready(container, token, tries=40):
    for _ in range(tries):
        d = _check(requests.get(f"{GRAPH}/{container}", timeout=30,
                                params={"fields": "status_code,status", "access_token": token}), "Container status")
        if d.get("status_code") == "FINISHED":
            return
        if d.get("status_code") in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"Instagram processing failed: {d}")
        time.sleep(6)
    raise RuntimeError("Instagram processing timed out")


def _publish(ig_id, container, token, first_comment):
    for i in range(5):
        r = requests.post(f"{GRAPH}/{ig_id}/media_publish", timeout=60, data={"creation_id": container, "access_token": token})
        if r.ok or "2207027" not in r.text or i == 4:   # 2207027 = "not ready to be published, please wait a moment"
            break
        print("Instagram: post not ready yet, waiting", 20 * (i + 1), "s")
        time.sleep(20 * (i + 1))
    media_id = _check(r, "Instagram publish")["id"]
    try:  # the post is out: a slow answer here must not lose its first comment
        link = _check(requests.get(f"{GRAPH}/{media_id}", timeout=30,
                                   params={"fields": "permalink", "access_token": token}), "Permalink").get("permalink", media_id)
    except (requests.RequestException, RuntimeError):
        link = media_id
    note = add_comment(media_id, first_comment, token, wait=5) if first_comment else ""
    return f"{link}{note}"


def post_ig_image(page_id, token, image_path, caption, first_comment=None):
    ig_id = ig_account(page_id, token)
    url = public_image_url(page_id, token, image_path)
    cont = _check(requests.post(f"{GRAPH}/{ig_id}/media", timeout=60,
                                data={"image_url": url, "caption": caption, "access_token": token}), "Instagram image container")["id"]
    _wait_ready(cont, token)
    return _publish(ig_id, cont, token, first_comment)


def post_ig_reel(page_id, token, video_path, caption, first_comment=None):
    """Instagram sometimes rejects a reel upload with a one-off processing error: try up to 3 times, then hand Instagram
    the link of the same reel on our own Facebook Page instead of the file (23 Dec 2026)."""
    last = None
    path = video_path
    for attempt in range(3):
        try:
            return _post_ig_reel_once(page_id, token, path, caption, first_comment)
        except RuntimeError as e:
            last = e
            if "upload failed" not in str(e) and "processing failed" not in str(e).lower():
                raise
            print(f"Instagram reel try {attempt + 1} failed: {str(e)[:200]}")
            if attempt == 0:   # the same file is refused again and again (17, 18 and 23 Dec 2026): send a freshly made copy
                path = clean_reel(video_path) or video_path
            time.sleep(20 * (attempt + 1))
    url = _fb_reel_url(token)
    if not url:
        raise last
    print("Instagram reel: trying with the Facebook reel's video link")
    ig_id = ig_account(page_id, token)
    c = _check(requests.post(f"{GRAPH}/{ig_id}/media", timeout=60,
                             data={"media_type": "REELS", "video_url": url, "caption": caption,
                                   "share_to_feed": "true", "access_token": token}), "Instagram reel container (link)")
    _wait_ready(c["id"], token, tries=60)
    return _publish(ig_id, c["id"], token, first_comment)


def clean_reel(video_path):
    """A fresh copy of the reel in the exact form Meta asks for: normal colour range, 30 fps, 48 kHz sound, no edit list,
    index at the front. Returns None when ffmpeg can't be had (then the original file is tried again)."""
    import os as _os
    import pathlib as _pl
    import shutil
    import subprocess
    import tempfile
    try:
        if not shutil.which("ffmpeg"):
            subprocess.run(["bash", str(_pl.Path(__file__).parent / "tools" / "get_ffmpeg.sh")], timeout=420)
        exe = shutil.which("ffmpeg")
        if not exe:
            return None
        out = _pl.Path(tempfile.mkdtemp()) / _pl.Path(video_path).name
        subprocess.run([exe, "-y", "-loglevel", "error", "-i", str(video_path),
                        "-vf", "scale=1080:1920:in_range=auto:out_range=tv,format=yuv420p,fps=30",
                        "-c:v", "libx264", "-profile:v", "high", "-crf", "19", "-bf", "0", "-g", "60",
                        "-flags", "+cgop", "-color_range", "tv", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
                        "-map_metadata", "-1", "-use_editlist", "0", "-movflags", "+faststart", str(out)],
                       check=True, timeout=300)
        return out if _os.path.getsize(out) > 50000 else None
    except (subprocess.SubprocessError, OSError) as e:
        print("Clean copy of the reel not made:", type(e).__name__)
        return None


def _fb_reel_url(token):
    if not FB_REEL_ID:
        return None
    try:
        r = requests.get(f"{GRAPH}/{FB_REEL_ID}", timeout=30, params={"fields": "source", "access_token": token})
        return r.json().get("source") if r.ok else None
    except (requests.RequestException, ValueError):
        return None


def _post_ig_reel_once(page_id, token, video_path, caption, first_comment=None):
    ig_id = ig_account(page_id, token)
    c = _check(requests.post(f"{GRAPH}/{ig_id}/media", timeout=60,
                             data={"media_type": "REELS", "upload_type": "resumable", "caption": caption,
                                   "share_to_feed": "true", "access_token": token}), "Instagram reel container")
    blob = open(video_path, "rb").read()
    u = requests.post(c["uri"], data=blob, timeout=300,
                      headers={"Authorization": f"OAuth {token}", "offset": "0", "file_size": str(len(blob))})
    if not u.ok:
        raise RuntimeError(f"Instagram reel upload failed {u.status_code}: {u.text[:300]}")
    _wait_ready(c["id"], token, tries=60)
    return _publish(ig_id, c["id"], token, first_comment)


IG_IMAGES_PER_DAY = 2  # 27 Nov 2026: Instagram flagged image posting as spam (2207051) on 3 accounts; reels are not capped


def image_budget_ok(posted_dir, cap=IG_IMAGES_PER_DAY, hours=24):
    """True while fewer than `cap` IMAGE posts reached Instagram from this account in the last `hours`.
    Keeps image volume low so Instagram does not flag the account; Facebook is not affected."""
    import datetime as _dt
    import json as _json
    import pathlib as _pl
    now = _dt.datetime.now(_dt.timezone.utc)
    n = 0
    for f in _pl.Path(posted_dir).glob("*.json"):
        try:
            d = _json.loads(f.read_text())
        except Exception:  # noqa: BLE001
            continue
        if d.get("video") or (d.get("facebook") or {}).get("video") or not d.get("instagram_url"):
            continue
        ts = d.get("posted_at") or d.get("done_at")
        try:
            t = _dt.datetime.fromisoformat(ts)
            if t.tzinfo is None:
                t = t.replace(tzinfo=_dt.timezone.utc)
        except Exception:  # noqa: BLE001
            continue
        if (now - t).total_seconds() < hours * 3600:
            n += 1
    return n < cap
