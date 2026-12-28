"""Tests with a pretend Meta server: nothing is posted anywhere. Run: python story/test_story.py"""
import contextlib
import datetime as dt
import io
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
TMP = pathlib.Path(tempfile.mkdtemp())
os.environ.update(STORY_META_TOKEN="USERSECRET123", STORY_MEDIA_DIR=str(TMP / "media"), STORY_WAIT="0")
os.environ.pop("GITHUB_ACTIONS", None)
os.environ.pop("GITHUB_STEP_SUMMARY", None)
sys.path[:0] = [str(HERE), str(HERE.parent)]
import common  # noqa: E402
import poster  # noqa: E402

(TMP / "media").mkdir()
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "testsrc=s=1080x1920:r=24:d=5", "-f", "lavfi", "-i", "sine=f=300:d=5",
                "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-c:a", "aac", str(TMP / "media" / "a.mp4")], check=True)
for x in "bc":
    shutil.copy(TMP / "media" / "a.mp4", TMP / "media" / f"{x}.mp4")
common.HERE = poster.HERE = TMP / "story"
common.HERE.mkdir()
(TMP / "status").mkdir()
poster.WORK = TMP / "work"
poster.time.sleep = lambda s: None


class R:
    def __init__(self, d, code=200):
        self.d, self.status_code, self.ok, self.text = d, code, code < 400, json.dumps(d)

    def json(self):
        return self.d


class FakeMeta:
    def __init__(self, ig="thesleepybiographerhq"):
        self.fb, self.igp, self.comments, self.log = [], [], [], []
        self.ig, self.fail, self.upload_fail, self.comment_fail = ig, None, 0, False

    def request(self, method, url, timeout=0, headers=None, params=None, data=None):
        p = url.replace(poster.GRAPH + "/", "")
        self.log.append((method, p, dict(data or {})))
        if p == "me/accounts":
            return R({"data": [{"id": "1", "name": "The Sleepy Biographer", "username": "x", "access_token": "PAGESECRET456", "followers_count": 3,
                                "instagram_business_account": {"id": "9", "username": self.ig, "followers_count": 2}},
                               {"id": "2", "name": "Other Page", "access_token": "PAGESECRET789"}]})
        if p == "debug_token":
            return R({"data": {"expires_at": 1803000000, "data_access_expires_at": 1805000000, "scopes": ["pages_show_list"]}})
        if self.fail and method == "POST" and not p.endswith("/comments"):
            return R({"error": {"code": self.fail, "message": "blocked for token PAGESECRET456"}}, 400)
        if p == "1/video_reels" and method == "GET":
            return R({"data": [{"id": str(i), "description": c} for i, c in self.fb]})
        if p == "9/media" and method == "GET":
            return R({"data": [{"id": str(i), "caption": c, "permalink": f"ig/{i}"} for i, c in self.igp]})
        if p == "1/video_reels":
            if data["upload_phase"] == "start":
                return R({"video_id": "77", "upload_url": "https://up/fb"})
            assert data["is_ai_generated"] == "true" and data["video_state"] == "PUBLISHED"
            self.fb.append((f"77{len(self.fb)}", data["description"]))
            return R({"success": True})
        if p == "9/media":
            assert data["is_ai_generated"] == "true" and data["media_type"] == "REELS"
            self.cap = data["caption"]
            return R({"id": "55", "uri": "https://up/ig"})
        if p == "55":
            return R({"status_code": "FINISHED"})
        if p == "9/media_publish":
            self.igp.append((f"88{len(self.igp)}", self.cap))
            return R({"id": self.igp[-1][0]})
        if p.endswith("/comments") and method == "POST":
            if self.comment_fail:
                return R({"error": {"code": 1, "message": "try later"}}, 500)
            self.comments.append((p.split("/")[0], data["message"]))
            return R({"id": "c"})
        if p.endswith("/comments"):
            return R({"data": [{"message": "Lovely story", "from": {"id": "5"}}]})
        if "insights" in p:
            return R({"data": [{"values": [{"value": 41}]}]})
        return R({"permalink": f"https://www.instagram.com/reel/{p}"})

    def post(self, url, data=None, timeout=0, headers=None):
        if url == "https://up/ig" and self.upload_fail:
            self.upload_fail -= 1
            return R({"error": {"message": "ProcessingFailedError"}}, 400)
        return R({"success": True})


ITEM = lambda n, nb="2026-12-01T00:00:00Z": {
    "id": n, "channel": "sleepy", "branch": "feed-shorts-x", "file": f"shorts/{n}.mp4", "cut": 2.0, "not_before": nb, "key": n,
    "card": {"handle": "@TheSleepyBiographerHQ", "story": "Galileo: The Man Who Looked Up", "outro": "True stories"},
    "facebook": {"caption": f"Hook {n}\n\nbody", "comment": f"fb {n}"}, "instagram": {"caption": f"Hook {n}\n\nbody", "comment": f"ig {n}"}}


def setup(on=True, start="2026-12-27", items=None, **kw):
    cfg = json.loads((HERE / "config.json").read_text())
    cfg["channels"]["sleepy"].update(facebook=on, instagram=on, start=start)
    common.save("config.json", cfg)
    common.save("queue.json", items or [ITEM(x) for x in "abc"])
    common.save("state.json", {})
    m = FakeMeta(**kw)
    poster.requests.request, poster.requests.post = m.request, m.post
    return m


def go(iso, what=poster.run):
    poster.now = lambda: dt.datetime.fromisoformat(iso + "+00:00")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        what()
    out = buf.getvalue()
    everything = out + "".join(f.read_text() for d in ("story", "status") for f in (TMP / d).glob("*.*"))
    assert "SECRET" not in everything, "a key leaked"
    return out


S1, S2 = "2026-12-27T21:05", "2026-12-28T01:40"   # 4:05 PM and 8:40 PM New York
n = 0


def ok(name, cond):
    global n
    assert cond, "FAILED: " + name
    n += 1
    print("ok", n, name)


m = setup(on=False)
go(S1)
ok("switched off: nothing is posted, Meta is not even called", not m.log)
m = setup()
go("2026-12-27T20:30")
ok("before the slot: nothing", not m.fb)
go(S1)
ok("slot: one Facebook reel and one Instagram reel, AI label on", len(m.fb) == len(m.igp) == 1)
ok("each has its own first comment", sorted(c[1] for c in m.comments) == ["fb a", "ig a"])
ok("the end card version was made", 5.0 < float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(poster.WORK / "a.mp4")])) < 5.7)
go("2026-12-27T21:35")
ok("second timer in the same slot: no double", len(m.fb) == len(m.igp) == 1)
go(S2)
ok("next slot: the next video", [c.split("\n")[0] for _, c in m.fb] == ["Hook a", "Hook b"])
go("2026-12-29T00:00")
ok("missed 4 PM slot is cancelled, not made up", len(m.fb) == 2)
go("2026-12-29T01:35")
ok("then only one post at the next slot", len(m.fb) == 3)
common.save("state.json", {})
m.fb, m.igp = m.fb[:1], m.igp[:1]
go(S1)
ok("run died after posting: the post is recognised, no double", len(m.fb) == len(m.igp) == 1)
m = setup(ig="creditscoretruths")
go(S1)
st = common.load("state.json")
ok("wrong Instagram linked: nothing goes there, the video is kept", not m.igp and len(m.fb) == 1 and "a|instagram" not in st["posts"])
m = setup()
m.fail = 368
go(S1)
st = common.load("state.json")
ok("Meta says blocked: the page rests 7 days, video kept", st["paused"]["sleepy|facebook"]["until"][:10] == "2027-01-03" and st["posts"]["a|facebook"]["attempts"] == 0)
m.fail = None
go(S2)
ok("no try during the rest", not m.fb and not m.igp)
go("2027-01-05T21:05")
ok("after the rest it goes on", len(m.fb) == 1)
m = setup()
m.upload_fail = 3
go(S1)
ok("Instagram upload refused 3 times: posted once on the 4th try", len(m.igp) == 1)
m = setup()
m.comment_fail = True
go(S1)
m.comment_fail = False
go("2026-12-27T22:40")
ok("first comment failed: added later without a second post", len(m.fb) == 1 and len(m.comments) == 2)
m = setup(items=[ITEM("a", "2026-12-30T00:00:00Z"), ITEM("b")])
go(S1)
ok("a Short waits until its long video is public on YouTube", m.fb[0][1].startswith("Hook b"))
ok("the video file is kept while a page needs it", common.branch_needed("feed-shorts-x"))
common.save("state.json", {"posts": {f"{i}|{p}": {"url": "x"} for i in "ab" for p in common.PLATFORMS}})
ok("and free to go when both pages are done", not common.branch_needed("feed-shorts-x"))
go(S1, poster.check)
ok("check page: right account seen, missing permission named", "✅ @thesleepybiographerhq" in (TMP / "status/story_check.md").read_text() and "pages_manage_posts" in (TMP / "status/story_check.md").read_text())
m = setup()
go(S1)
go(S2, poster.report)
ok("report: views and other people's comments", "views 41, comments 1" in (TMP / "status/story.md").read_text() and "Lovely story" in (TMP / "status/story.md").read_text())
pin = [{**ITEM("a"), "slot": "2026-12-27|20:30"}, {**ITEM("b"), "slot": "2026-12-27|16:00"}, ITEM("c")]
m = setup(items=pin)
go(S1)
go(S2)
ok("creative Shorts: each at its own slot, not in list order", [c.split("\n")[0] for _, c in m.fb] == ["Hook b", "Hook a"] and len(m.igp) == 2)
m = setup(items=pin)
go(S2)
go("2026-12-28T21:05")
go("2026-12-29T01:40")
ok("a creative one that missed its slot goes next, then the trimmed ones", [c.split("\n")[0] for _, c in m.fb] == ["Hook a", "Hook b", "Hook c"])
m = setup(items=[{**ITEM("a"), "slot": "2026-12-28|16:00"}, ITEM("c")])
go(S1)
ok("a slot without its own video is filled by a trimmed one, nothing early", [c.split("\n")[0] for _, c in m.fb] == ["Hook c"])
m = setup(items=[{**ITEM("a"), "slot": "2026-12-27|16:00", "hq": True}])
go(S1)
ok("sharp version for creative ones is made and posted", len(m.fb) == len(m.igp) == 1)
c = {"start": "2026-12-27", "slots": ["1"], "slots_later": ["1", "2"]}
many = [ITEM(f"i{k}") for k in range(20)]
poster.now = lambda: dt.datetime(2027, 1, 11, tzinfo=dt.timezone.utc)
ok("third post only after 2 weeks, with stock, without complaints",
   poster.day_slots(c, "sleepy", "facebook", dt.date(2027, 1, 9), many, {}) == ["1"]
   and poster.day_slots(c, "sleepy", "facebook", dt.date(2027, 1, 10), many, {}) == ["1", "2"]
   and poster.day_slots(c, "sleepy", "facebook", dt.date(2027, 1, 10), many[:5], {}) == ["1"]
   and poster.day_slots(c, "sleepy", "facebook", dt.date(2027, 1, 10), many, {"complaints": {"sleepy|facebook": 1}}) == ["1"])
shutil.rmtree(TMP)
print(n, "tests passed")
