"""Facebook Page tools (28 Dec 2026): look at, hide or fix old posts, and count views. Nothing is ever deleted here.

  python tools/fb_pages.py audit            -> status/fb_audit.json: every published post + reel of all seven Pages
  python tools/fb_pages.py apply [limit]    -> does what status/fb_actions.json says: {"hide":[[page,id]], "caption":[[page,id,text]]}
                                               results go to status/fb_actions_done.json (way back: run "unhide")
  python tools/fb_pages.py unhide           -> shows again everything that "apply" hid
  NOTE 28 Dec 2026: Meta refuses to hide a Page's own posts (error 100), so "hide" does not work; "caption" does.
  python tools/fb_pages.py stats            -> status/fb_views/DATE.json: followers + views per reel, for the 6 Jan review
"""
import datetime as dt
import json
import os
import pathlib
import sys
import time

import requests

G = "https://graph.facebook.com/v26.0"
OUT = pathlib.Path(__file__).resolve().parents[1] / "status"
ENV = {"cricket": "", "adda": "ADDA_", "money": "MONEY_", "credit": "CREDIT_"}


def get(path, tok, **p):
    for i in range(4):
        r = requests.get(path if path.startswith("http") else f"{G}/{path}", params={**p, "access_token": tok}, timeout=60)
        if r.status_code < 500 and r.json().get("error", {}).get("code") not in (1, 2, 4, 17, 32):
            break
        time.sleep(8 * (i + 1))
    return r.json()


def pages():
    out = {}
    for k, e in ENV.items():
        pid, tok = os.environ.get(e + "FB_PAGE_ID"), os.environ.get(e + "FB_PAGE_TOKEN")
        if pid and tok:
            out[k] = (pid, get(pid, tok, fields="access_token").get("access_token") or tok)
    st = os.environ.get("STORY_META_TOKEN")
    if st:
        have = {p for p, _ in out.values()}
        for a in get("me/accounts", st, fields="id,name,access_token", limit=100).get("data", []):
            n = a["name"].lower()
            k = "sleepy" if "sleepy" in n else "lamplight" if "lamplight" in n else "laltain" if "laltain" in n else None
            if k and a["id"] not in have:
                out[k] = (a["id"], a["access_token"])
    return out


def walk(path, tok, **p):
    d, rows = get(path, tok, **p), []
    while True:
        if d.get("error"):
            print("::warning::", path, d["error"].get("message", "")[:200])
        rows += d.get("data", [])
        nxt = (d.get("paging") or {}).get("next")
        if not nxt or len(rows) > 3000:
            return rows
        d = get(nxt, tok) if "access_token=" not in nxt else requests.get(nxt, timeout=60).json()


def save(name, data):
    (OUT / name).parent.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")


def audit():
    res = {}
    for k, (pid, tok) in pages().items():
        posts = walk(f"{pid}/published_posts", tok, limit=50,
                     fields="id,created_time,message,is_hidden,privacy{value},status_type,permalink_url,application{name},attachments{media_type,target{id}}")
        vids = walk(f"{pid}/videos", tok, type="uploaded", limit=50,
                    fields="id,created_time,description,length,views,privacy{value},published,status{video_status},permalink_url")
        reels = walk(f"{pid}/video_reels", tok, limit=50,
                     fields="id,created_time,description,length,views,privacy{value},published,status{video_status},permalink_url")
        res[k] = {"posts": posts, "videos": vids, "reels": reels}
        print(k, "posts", len(posts), "videos", len(vids), "reels", len(reels))
    save("fb_audit.json", res)


def post(url, tok, **data):
    for i in range(4):
        r = requests.post(url, data={**data, "access_token": tok}, timeout=60)
        if r.ok:
            return True, ""
        code = (r.json().get("error") or {}).get("code")
        if code not in (1, 2):
            break
        time.sleep(5 * (i + 1))
    return False, r.text[:200]


def apply(limit=None):
    todo = json.loads((OUT / "fb_actions.json").read_text())
    f = OUT / "fb_actions_done.json"
    done = json.loads(f.read_text()) if f.exists() else {}
    toks = pages()
    jobs = [("hide", *x) for x in todo.get("hide", [])] + [("caption", *x) for x in todo.get("caption", [])]
    jobs = [j for j in jobs if not done.get(f"{j[0]}|{j[2]}", {}).get("ok")][:limit]

    def one(j):
        kind, page, oid = j[:3]
        if kind == "hide":
            ok, err = post(f"{G}/{oid}", toks[page][1], is_hidden="true")
        else:
            ok, err = post(f"{G}/{oid}", toks[page][1], **{"message" if "_" in oid else "description": j[3]})
        return f"{kind}|{oid}", {"page": page, "ok": ok, **({"error": err} if err else {})}

    t0, stop = time.time(), 0
    for i, j in enumerate(jobs):   # one by one, saved as it goes: Meta slows down apps that edit too fast
        k, v = one(j)
        done[k] = v
        stop = stop + 1 if not v["ok"] else 0
        if i % 20 == 0:
            print(i, k, v, round(time.time() - t0), "s", flush=True)
            save("fb_actions_done.json", done)
        if stop >= 5 or time.time() - t0 > 1500:
            print("stopping: 5 failures in a row or 25 minutes", v)
            break
    save("fb_actions_done.json", done)
    bad = [v for v in done.values() if not v["ok"]]
    print("done", len(done) - len(bad), "failed", len(bad), bad[:3])


def unhide():
    f = OUT / "fb_actions_done.json"
    done, toks = json.loads(f.read_text()), pages()
    for k, v in done.items():
        if k.startswith("hide|") and v["ok"]:
            ok, err = post(f"{G}/{k[5:]}", toks[v["page"]][1], is_hidden="false")
            v["ok"] = not ok
            print(k, ok, err)
    save("fb_actions_done.json", done)


def stats():
    now = dt.datetime.now(dt.timezone.utc)
    out = {"read_at": now.isoformat(timespec="seconds"), "pages": {}}
    for k, (pid, tok) in pages().items():
        info = get(pid, tok, fields="name,followers_count,fan_count")
        reels = walk(f"{pid}/video_reels", tok, limit=50, fields="id,created_time,views,description,length")
        day = get(f"{pid}/insights", tok, metric="page_media_view", period="day",
                  since=int((now - dt.timedelta(days=14)).timestamp()), until=int(now.timestamp()))
        out["pages"][k] = {"name": info.get("name"), "followers": info.get("followers_count"), "reels": len(reels),
                           "reel_views": sum(r.get("views") or 0 for r in reels),
                           "top": [[r["id"], r.get("views"), (r.get("description") or "")[:60], r.get("length")]
                                   for r in sorted(reels, key=lambda r: -(r.get("views") or 0))[:10]],
                           "since_live": [[r["id"], r["created_time"][:16], r.get("views"), (r.get("description") or "")[:60], r.get("length")]
                                          for r in reels if r.get("created_time", "") >= "2026-12-28T04"],   # posted after the app went live
                           "days": [[v["end_time"][:10], v["value"]] for m in day.get("data", []) for v in m["values"]],
                           "error": (day.get("error") or {}).get("message")}
        print(k, {a: b for a, b in out["pages"][k].items() if a not in ("top", "days", "since_live")})
    save(f"fb_views/{now:%Y-%m-%d-%H%M}.json", out)


def check():
    """Read only: the reels of the last 24 hours with their caption, views and comments -> status/fb_last_reels.json"""
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M")
    out = {}
    for k, (pid, tok) in pages().items():
        r = get(f"{pid}/video_reels", tok, limit=10, fields="id,created_time,views,description,length,comments.limit(5){message,created_time,from}")
        out[k] = [x for x in r.get("data", []) if x.get("created_time", "") >= since] if "data" in r else r
        for x in out[k] if isinstance(out[k], list) else [r]:
            print(k, json.dumps(x, ensure_ascii=False)[:900])
    save("fb_last_reels.json", out)


if __name__ == "__main__":
    a = sys.argv[1:] or ["audit"]
    {"audit": audit, "apply": lambda: apply(int(a[1]) if len(a) > 1 and a[1] else None), "unhide": unhide, "stats": stats, "check": check}[a[0]]()
