"""Facebook + Instagram robot for Laltain Kahaniyan, The Sleepy Biographer and Lamplight Scripture (25 Dec 2026).

  python story/poster.py due       -> how many posts are due now (0 = nothing to do)
  python story/poster.py run       -> post what is due: one video per page per slot, then its first comment
  python story/poster.py check     -> is the key good for every page? (posts nothing) -> status/story_check.md
  python story/poster.py report    -> posts, views, comments, followers of the last days -> status/story.md
  python story/poster.py plan 7    -> prints the next 7 days, no key needed

One GitHub secret: STORY_META_TOKEN (a long-lived user token). Page keys are looked up from it for each run and never saved.
Built in, so no page gets into trouble:
- one video per slot, never two; a slot that passed is cancelled, never made up later (his rule, 30 Nov 2026)
- before posting, the page's own latest posts are read: if the same video is already there, it is only noted
- the AI label is always set (Meta: realistic AI voices must be labelled)
- when Meta says "too much", "spam" or "blocked", that page stops by itself for 7 days and says so in status/health.md
- Instagram must be the right account (ig_username), or nothing is posted there
"""
import datetime as dt
import os
import pathlib
import re
import subprocess
import sys
import time
from zoneinfo import ZoneInfo

import requests

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from common import UTC, finished, load, save, ts  # noqa: E402

GRAPH = "https://graph.facebook.com/v26.0"
WORK = HERE / "work"
SECRETS = set()
# Meta's own "slow down / blocked / spam" answers -> stop this page for a week
STOP_CODES = {4, 17, 32, 368, 613, 9004, 80001, 80002, 80006}
STOP_SUBCODES = {2207042, 2207050, 2207051, 1390008, 1404078}


def now():
    return dt.datetime.now(UTC)


def clean(text):
    text = str(text)
    for s in SECRETS:
        text = text.replace(s, "***")
    return re.sub(r"(access_token=|OAuth |Bearer )[^&\s'\"]+", r"\1***", text)


def say(text):
    text = clean(text)
    print(text, flush=True)
    p = os.environ.get("GITHUB_STEP_SUMMARY")
    if p:
        with open(p, "a", encoding="utf-8") as f:
            f.write(text + "\n\n")


class Meta(RuntimeError):
    def __init__(self, what, r):
        try:
            e = r.json().get("error", {})
        except ValueError:
            e = {}
        self.code, self.sub = e.get("code"), e.get("error_subcode")
        super().__init__(clean(f"{what}: {r.status_code} code {self.code}/{self.sub} {e.get('error_user_msg') or e.get('message') or r.text[:200]}"))

    @property
    def stop(self):
        return self.code in STOP_CODES or self.sub in STOP_SUBCODES


def call(method, path, token, what, timeout=60, **kw):
    url = path if path.startswith("https://") else f"{GRAPH}/{path}"
    r = requests.request(method, url, timeout=timeout, headers={"Authorization": f"Bearer {token}"}, **kw)
    if not r.ok:
        raise Meta(what, r)
    return r.json()


# ---------- pages and slots ----------
def pages():
    """{channel: {id, token, ig, ig_username, followers}} for the pages the key can reach"""
    tok = os.environ.get("STORY_META_TOKEN", "").strip()
    if not tok:
        raise RuntimeError("the secret STORY_META_TOKEN is not set yet")
    SECRETS.add(tok)
    rows, url, params = [], "me/accounts", {"fields": "id,name,username,access_token,followers_count,instagram_business_account{id,username,followers_count}", "limit": 100}
    while url:
        d = call("GET", url, tok, "Read the Pages", params=params)
        rows += d.get("data", [])
        url, params = (d.get("paging") or {}).get("next"), None
    out = {}
    for name, c in load("config.json")["channels"].items():
        for p in rows:
            if (p.get("username") or "").lower() == c["page_username"].lower() or p.get("name", "").strip().lower() in (c["name"].lower(), c.get("page_name", "").lower()) or p.get("id") == c.get("page_id"):
                SECRETS.add(p["access_token"])
                if os.environ.get("GITHUB_ACTIONS"):
                    print(f"::add-mask::{p['access_token']}", flush=True)
                ig = p.get("instagram_business_account") or {}
                out[name] = {"id": p["id"], "token": p["access_token"], "ig": ig.get("id"), "ig_username": ig.get("username"),
                             "followers": p.get("followers_count"), "ig_followers": ig.get("followers_count"), "name": p.get("name")}
    return out, rows


def ready(chan, plat, queue, state, at, slot=None):
    """Videos that may go out now, best first. A video with its own "slot" (day|time, creative Shorts since 28 Dec 2026) goes out
    at that slot, or at the first one after it if its own was missed. All others only when no such video is there."""
    r = [i for i in queue if i["channel"] == chan and not finished(i, plat, state) and ts(i["not_before"]) <= at
         and (i.get("branch") or i.get("file_main")) and not (slot and i.get("slot", "") > slot)]
    return sorted(r, key=lambda i: (i.get("slot") != slot, "slot" not in i, i.get("slot", ""))) if slot else r


def day_slots(c, chan, plat, day, queue, state):
    """2 a day; 3 a day from day 15 when Meta never complained and a week of videos is ready"""
    if not c.get("slots_later") or (day - dt.date.fromisoformat(c["start"])).days < 14:
        return c["slots"]
    if state.get("complaints", {}).get(f"{chan}|{plat}") or len(ready(chan, plat, queue, state, now())) < 7 * len(c["slots_later"]):
        return c["slots"]
    return c["slots_later"]


def due(at=None):
    """[(channel, platform, slot key, item)] - at most one per page and platform"""
    at = at or now()
    cfg, queue, state = load("config.json"), load("queue.json", []), load("state.json")
    used = {p.get("slot") for p in state.get("posts", {}).values()}
    out = []
    for chan, c in cfg["channels"].items():
        tz = ZoneInfo(c["tz"])
        for plat in ("facebook", "instagram"):
            if not (c.get(plat) and c.get("start")):
                continue
            pause = state.get("paused", {}).get(f"{chan}|{plat}")
            if pause and ts(pause["until"]) > at:
                continue
            local = at.astimezone(tz)
            for day in (local.date(), local.date() - dt.timedelta(days=1)):
                if day < dt.date.fromisoformat(c["start"]):
                    continue
                for hm in day_slots(c, chan, plat, day, queue, state):
                    t = dt.datetime(day.year, day.month, day.day, int(hm[:2]), int(hm[3:]), tzinfo=tz)
                    key = f"{chan}|{plat}|{day}|{hm}"
                    if t <= at < t + dt.timedelta(minutes=cfg["window_minutes"]) and key not in used:
                        r = ready(chan, plat, queue, state, at, f"{day}|{hm}")
                        if r:
                            out.append((chan, plat, key, r[0]))
    return out


# ---------- the video ----------
def measured(item, path):
    info = subprocess.run(["ffmpeg", "-i", str(path)], capture_output=True, text=True).stderr   # the backup ffmpeg has no ffprobe
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", info).groups()
    item["_seconds"], item["_bytes"] = int(h) * 3600 + int(m) * 60 + float(s), path.stat().st_size
    return path


def media(item):
    """Fetches the video from its branch; English Shorts get the page end card instead of the YouTube one."""
    WORK.mkdir(exist_ok=True)
    done = WORK / f"{item['id']}.mp4"
    if done.exists():
        return measured(item, done)
    if os.environ.get("STORY_MEDIA_DIR"):   # tests
        src = next(pathlib.Path(os.environ["STORY_MEDIA_DIR"]).rglob(pathlib.Path(item["file"]).name))
    else:
        subprocess.run(["git", "fetch", "-q", "--depth", "1", "origin", item["branch"]], check=True, timeout=600)
        src = WORK / ("src_" + pathlib.Path(item["file"]).name)
        with open(src, "wb") as f:
            subprocess.run(["git", "show", f"FETCH_HEAD:{item['file']}"], check=True, stdout=f, timeout=300)
    if item.get("cut"):
        import endcard  # noqa: PLC0415
        endcard.make(src, item["cut"], done, item["card"]["handle"], item["card"]["story"], item["card"]["outro"],
                     line=item["card"].get("line", "is on YouTube"), hq=bool(item.get("hq")))
        if src.parent == WORK:
            src.unlink()
    elif src.parent == WORK:
        src.rename(done)
    else:
        done.write_bytes(src.read_bytes())
    return measured(item, done)


# ---------- posting ----------
def first_line(t):
    return (t or "").strip().split("\n")[0].strip()


def already_there(plat, page, item):
    """The link of this very video if the page already shows it (a run that died after posting must not post twice)."""
    want = first_line(item[plat]["caption"])
    if plat == "facebook":
        for v in call("GET", f"{page['id']}/video_reels", page["token"], "Read latest reels", params={"fields": "id,description", "limit": 25}).get("data", []):
            if first_line(v.get("description")) == want:
                return v["id"], f"https://www.facebook.com/reel/{v['id']}"
    else:
        for m in call("GET", f"{page['ig']}/media", page["token"], "Read latest Instagram posts", params={"fields": "id,caption,permalink", "limit": 25}).get("data", []):
            if first_line(m.get("caption")) == want:
                return m["id"], m.get("permalink")
    return None


def upload(url, token, path, what):
    data = path.read_bytes()
    r = requests.post(url, data=data, timeout=600, headers={"Authorization": f"OAuth {token}", "offset": "0", "file_size": str(len(data))})
    if not r.ok:
        raise Meta(what, r)


def post_facebook(page, item, path):
    if not 3 <= item["_seconds"] <= 90:
        raise RuntimeError(f"Facebook reels by API are 3 to 90 seconds, this one has {item['_seconds']:.0f}")
    s = call("POST", f"{page['id']}/video_reels", page["token"], "Reel start", data={"upload_phase": "start"})
    upload(s["upload_url"], page["token"], path, "Reel upload")
    call("POST", f"{page['id']}/video_reels", page["token"], "Reel publish", data={
        "upload_phase": "finish", "video_id": s["video_id"], "video_state": "PUBLISHED",
        "description": item["facebook"]["caption"], "is_ai_generated": "true"})
    return s["video_id"], f"https://www.facebook.com/reel/{s['video_id']}"


def post_instagram(page, item, path):
    if item["_seconds"] > 900 or item["_bytes"] > 300_000_000:
        raise RuntimeError("Instagram reels are at most 15 minutes and 300 MB")
    last = None
    for i in range(8):   # Instagram's upload server refuses good files at random (seen 23 Dec 2026); nothing is out on a refusal
        try:
            c = call("POST", f"{page['ig']}/media", page["token"], "Instagram container", data={
                "media_type": "REELS", "upload_type": "resumable", "caption": item["instagram"]["caption"],
                "share_to_feed": "true", "is_ai_generated": "true"})
            upload(c["uri"], page["token"], path, "Instagram upload")
            for _ in range(80):
                st = call("GET", c["id"], page["token"], "Instagram status", params={"fields": "status_code,status"})
                if st.get("status_code") == "FINISHED":
                    break
                if st.get("status_code") in ("ERROR", "EXPIRED"):
                    raise RuntimeError(f"Instagram processing failed: {st.get('status')}")
                time.sleep(6)
            else:
                raise RuntimeError("Instagram processing took too long")
            break
        except Meta as e:
            if e.stop or "upload" not in str(e).lower():
                raise
            last = e
        except RuntimeError as e:
            last = e
        say(f"Instagram try {i + 1}: {last}")
        time.sleep(min(60, 20 * (i + 1)))
    else:
        raise last
    for i in range(5):
        try:
            mid = call("POST", f"{page['ig']}/media_publish", page["token"], "Instagram publish", data={"creation_id": c["id"]})["id"]
            break
        except Meta as e:
            if e.sub != 2207027 or i == 4:   # 2207027 = not ready yet, wait
                raise
            time.sleep(20 * (i + 1))
    try:
        return mid, call("GET", mid, page["token"], "Permalink", params={"fields": "permalink"})["permalink"]
    except (RuntimeError, requests.RequestException, KeyError):
        return mid, mid   # the post is out; only its link is missing


def comment(page, oid, text):
    """"" when done. Never raises. No second try after a time-out: it could comment twice."""
    note = ""
    for i in range(4):
        time.sleep(20 * i)
        try:
            call("POST", f"{oid}/comments", page["token"], "First comment", data={"message": text}, timeout=30)
            return ""
        except requests.Timeout:
            return "no answer, not checked"
        except (Meta, requests.RequestException) as e:
            note = clean(e)[:200]
    return note


def pause(state, chan, plat, why):
    key = f"{chan}|{plat}"
    state.setdefault("complaints", {})[key] = {"at": now().isoformat(timespec="seconds"), "why": clean(why)[:240]}
    state.setdefault("paused", {})[key] = {"until": (now() + dt.timedelta(days=7)).isoformat(timespec="seconds"), "why": clean(why)[:240]}
    say(f"⛔ {key}: Meta asked to slow down, so this page rests for 7 days: {why}")


def run():
    todo = due()
    state = load("state.json")
    retry = [k for k, p in state.get("posts", {}).items() if p.get("url") and p.get("comment_error") and p.get("comment_tries", 0) < 4]
    if not todo and not retry:
        say("Nothing is due.")
        return
    have, _ = pages()
    queue = {i["id"]: i for i in load("queue.json", [])}
    cfg = load("config.json")["channels"]
    for k in retry:
        iid, plat = k.split("|")
        p, it = state["posts"][k], queue.get(iid)
        if it and it["channel"] in have:
            p["comment_tries"] = p.get("comment_tries", 0) + 1
            p["comment_error"] = comment(have[it["channel"]], p["object_id"], it[plat]["comment"])
            save("state.json", state)
    for chan, plat, slot, item in todo:
        rec = state.setdefault("posts", {}).setdefault(f"{item['id']}|{plat}", {})
        try:
            page = have.get(chan)
            if not page:
                raise RuntimeError(f"the key cannot reach the Page {cfg[chan]['name']}")
            if plat == "instagram" and (page["ig_username"] or "").lower() != cfg[chan]["ig_username"].lower():
                raise RuntimeError(f"Instagram @{cfg[chan]['ig_username']} is not linked to this Page (found: {page['ig_username']})")
        except RuntimeError as e:   # a set-up problem is not the video's fault: keep the video, tell him
            state.setdefault("setup", {})[f"{chan}|{plat}"] = {"at": now().isoformat(timespec="seconds"), "why": clean(e)}
            if not rec:
                state["posts"].pop(f"{item['id']}|{plat}")
            save("state.json", state)
            say(f"❌ {chan} {plat}: {e}")
            continue
        state.get("setup", {}).pop(f"{chan}|{plat}", None)
        try:
            found = already_there(plat, page, item)
            if found:
                oid, url = found
                say(f"{item['id']} is already on {plat}, only noted.")
                rec.update(comment_error="")
            else:
                path = media(item)
                rec["attempts"] = rec.get("attempts", 0) + 1
                oid, url = (post_facebook if plat == "facebook" else post_instagram)(page, item, path)
            rec.update(url=url, object_id=oid, slot=slot, posted_at=now().isoformat(timespec="seconds"))
            rec.pop("error", None)
            save("state.json", state)
            if not found:
                time.sleep(float(os.environ.get("STORY_WAIT", "20")))
                rec["comment_error"] = comment(page, oid, item[plat]["comment"])
            say(f"✅ {chan} {plat}: {url}" + (f" (first comment: {rec['comment_error']})" if rec.get("comment_error") else ""))
        except Exception as e:  # noqa: BLE001
            rec["error"] = clean(e)[:300]
            say(f"❌ {chan} {plat} {item['id']}: {rec['error']}")
            if isinstance(e, Meta) and e.stop:
                pause(state, chan, plat, e)
                rec["attempts"] = max(0, rec.get("attempts", 1) - 1)
        save("state.json", state)


def cleanup():
    """Clears the temporary story-media-* branches whose videos are out on every planned page. Nothing else is ever deleted:
    not a published post, not an original file, not the YouTube branches (ytq.py removes those when both sides are done)."""
    from common import branch_needed  # noqa: PLC0415
    live = subprocess.run(["git", "ls-remote", "--heads", "origin", "story-media-*"], capture_output=True, text=True).stdout
    used = {i.get("branch") for i in load("queue.json", [])}
    for b in re.findall(r"refs/heads/(story-media-[\w-]+)", live):
        if b in used and not branch_needed(b):
            subprocess.run(["git", "push", "-q", "origin", "--delete", b], check=False)
            say(f"🧹 {b}: all its videos are posted, cloud copy cleared")


# ---------- check, plan, report ----------
def check():
    have, rows = pages()
    tok = os.environ["STORY_META_TOKEN"].strip()
    d = call("GET", "debug_token", tok, "Read the key's dates", params={"input_token": tok}).get("data", {})
    day = lambda x: dt.datetime.fromtimestamp(x, UTC).strftime("%d %b %Y") if x else "never"
    L = [f"checked: {now().isoformat(timespec='minutes')}", f"key ends: {day(d.get('expires_at'))}",
         f"data access ends: {day(d.get('data_access_expires_at'))}", f"end_ts: {min([x for x in (d.get('expires_at'), d.get('data_access_expires_at')) if x] or [0])}"]
    need = ["pages_show_list", "pages_read_engagement", "pages_manage_posts", "pages_manage_engagement", "pages_read_user_content",
            "instagram_basic", "instagram_content_publish", "instagram_manage_comments"]
    sc = d.get("scopes", [])
    L.insert(1, f"key valid: {'yes' if d.get('is_valid') else 'NO'}, kind: {d.get('type')}")
    L.append("permissions held: " + ", ".join(sorted(sc)))
    L.append("missing permissions: " + (", ".join(x for x in need if x not in sc) or "none"))
    L.append("view counts: " + ("yes" if "read_insights" in sc else "Facebook no") + ", " + ("yes" if "instagram_manage_insights" in sc else "Instagram no"))
    for n, c in load("config.json")["channels"].items():
        p = have.get(n)
        ig = p and p["ig_username"]
        L.append(f"{'✅' if p else '❌'} {c['name']}: Facebook {'reached' if p else 'not reached'}, Instagram "
                 + (f"✅ @{ig}" if p and (ig or "").lower() == c["ig_username"] else f"❌ {'wrong account @' + ig if ig else 'not linked'}"))
        if p and p["ig"]:   # is the profile complete? (read only)
            try:
                f = call("GET", p["ig"], p["token"], "Read the profile", params={"fields": "biography,profile_picture_url,media_count"})
                L.append(f"   profile: picture {'yes' if f.get('profile_picture_url') else 'NO'}, posts {f.get('media_count')}, bio: "
                         + (f.get("biography") or "EMPTY").replace("\n", " / "))
            except (Meta, requests.RequestException) as e:
                L.append(f"   profile: could not be read ({type(e).__name__})")
    mine = [p["id"] for p in have.values()]
    others = [r for r in rows if r["id"] not in mine]
    L.append("other Pages the key reaches: " + (", ".join(sorted(f"{r.get('name')} (Instagram @{(r.get('instagram_business_account') or {}).get('username') or 'none'})" for r in others)) or "none"))
    out = HERE.parent / "status" / "story_check.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    say("\n".join(L))


def report(days=7):
    have, _ = pages()
    state, queue = load("state.json"), {i["id"]: i for i in load("queue.json", [])}
    since = now() - dt.timedelta(days=int(days))
    L = ["## Story channels (Laltain, Sleepy, Lamplight)", "", f"Last {days} days, updated {now().astimezone(ZoneInfo('Asia/Kolkata')):%d %b %Y %-I:%M %p} IST", ""]
    for chan, c in load("config.json")["channels"].items():
        p = have.get(chan)
        L += [f"### {c['name']}", f"Followers: Facebook {p['followers'] if p else '-'}, Instagram {(p or {}).get('ig_followers') or '-'}"]
        for plat in ("facebook", "instagram"):
            for k, r in state.get("posts", {}).items():
                iid, pl = k.split("|")
                if pl != plat or iid not in queue or queue[iid]["channel"] != chan or not r.get("posted_at") or ts(r["posted_at"]) < since:
                    continue
                views, coms = "-", []
                try:
                    if plat == "facebook":
                        d = call("GET", f"{r['object_id']}/video_insights", p["token"], "Views", params={"metric": "blue_reels_play_count"})
                    else:
                        d = call("GET", f"{r['object_id']}/insights", p["token"], "Views", params={"metric": "views"})
                    views = d["data"][0]["values"][0]["value"]
                except (Meta, requests.RequestException, KeyError, IndexError, TypeError):
                    pass
                try:
                    f = "message,from" if plat == "facebook" else "text,username"
                    for x in call("GET", f"{r['object_id']}/comments", p["token"], "Comments", params={"fields": f, "limit": 50}).get("data", []):
                        own = (x.get("from") or {}).get("id") == p["id"] or (x.get("username") or "") == (p["ig_username"] or "?")
                        if not own:
                            coms.append((x.get("message") or x.get("text") or "")[:120].replace("\n", " "))
                except (Meta, requests.RequestException):
                    pass
                L.append(f"- {'✅' if not r.get('comment_error') else '⚠️ no first comment'} {plat}: [{queue[iid]['key']}]({r['url']}), views {views}, comments {len(coms)}")
                L += [f"  - “{t}”" for t in coms[:5]]
        L.append("")
    (HERE.parent / "status" / "story.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    say(f"Report ready: {len(L)} lines")


def plan(days=7, start=None, all_on=False):
    """Simulates the coming days (posts nothing). all_on = as if every page were switched on today."""
    cfg, queue = load("config.json"), load("queue.json", [])
    state = {"posts": dict(load("state.json").get("posts", {}))}
    begin = dt.date.fromisoformat(start) if start else now().astimezone(ZoneInfo("Asia/Kolkata")).date()
    out = []
    for chan, c in cfg["channels"].items():
        for plat in ("facebook", "instagram"):
            if not (all_on or c.get(plat)):
                continue
            tz = ZoneInfo(c["tz"])
            for n in range(int(days)):
                day = begin + dt.timedelta(days=n)
                for hm in c["slots"]:
                    t = dt.datetime(day.year, day.month, day.day, int(hm[:2]), int(hm[3:]), tzinfo=tz)
                    r = ready(chan, plat, queue, state, t, f"{day}|{hm}")
                    if r:
                        state["posts"][f"{r[0]['id']}|{plat}"] = {"url": "x"}
                    out.append((t, chan, plat, r[0]["key"] if r else None))
    return sorted(out)


def main():
    a = sys.argv[1] if len(sys.argv) > 1 else "due"
    try:
        if a == "due":
            st = load("state.json")
            print(len(due()) + sum(bool(p.get("url") and p.get("comment_error") and p.get("comment_tries", 0) < 4) for p in st.get("posts", {}).values()))
        elif a == "run":
            run()
            cleanup()
        elif a == "check":
            check()
        elif a == "report":
            report(*(sys.argv[2:3] or [7]))
        elif a == "media":   # makes the next video of each channel, posts nothing
            q, st = load("queue.json", []), load("state.json")
            for ch in load("config.json")["channels"]:
                it = ready(ch, "facebook", q, st, now())[0]
                media(it)
                say(f"{ch}: {it['id']} ready, {it['_seconds']:.1f} s, {it['_bytes'] / 1e6:.0f} MB")
        elif a == "plan":
            for t, ch, pl, k in plan(*(sys.argv[2:4]), all_on=True):
                print(t.astimezone(ZoneInfo("Asia/Kolkata")).strftime("%a %d %b %I:%M %p IST"), ch, pl, k or "(no video ready)")
    except Exception as e:  # noqa: BLE001 - nothing with a key in it may reach the public log
        say(f"❌ {type(e).__name__}: {clean(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
