"""Pinterest poster - one pin per fresh item, each account only ever posts its own brand's content.

Accounts (secret names hold OAuth tokens - never printed, never committed):
  lamplight  Lamplight Scripture   PINTEREST_REFRESH_LAMPLIGHT   <- ytq/shorts.json + lamplight/queue.json (YouTube thumbnails -> youtube link)
  sleepy     The Sleepy Biographer PINTEREST_REFRESH_SLEEPY     <- ytq/shorts.json + sleepy/queue.json
  warmmug    Warm Mug Radio        PINTEREST_REFRESH_WARMMUG    <- warmmug/published.json + warmmug/shorts.json
  paycheck   Paycheck Truths       PINTEREST_REFRESH_PAYCHECK   <- money/posted (Page photo -> public image url)
  credit     Credit Score Truths   PINTEREST_REFRESH_CREDIT     <- usfin/credit/posted
  adda       Creator Adda          PINTEREST_REFRESH_ADDA       <- adda/posted (image posts only)
App secrets: PINTEREST_APP_ID, PINTEREST_APP_SECRET.  PINTEREST_API_BASE defaults to https://api.pinterest.com/v5
(use https://api-sandbox.pinterest.com/v5 while the app only has Trial access - pins made there are private).
Rules: <= DAILY_CAP pins per account per 24 h, only items newer than MAX_AGE_H (a missed slot is never posted late),
board is created once per account (public). Ledger: status/pinterest_done.json (no secrets).
Run: python pinterest/poster.py [dry|first]   (dry = list only; first = one test pin per account, age ignored)
"""
import base64
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

API = os.environ.get("PINTEREST_API_BASE", "https://api.pinterest.com/v5").rstrip("/")
LEDGER = ROOT / "status" / "pinterest_done.json"
MAX_AGE_H = float(os.environ.get("PINTEREST_MAX_AGE_H", "30"))
DAILY_CAP = int(os.environ.get("PINTEREST_DAILY_CAP", "6"))

ACCOUNTS = [
    dict(key="lamplight", name="Lamplight Scripture", board="Bible Stories for Sleep", refresh="PINTEREST_REFRESH_LAMPLIGHT"),
    dict(key="sleepy", name="The Sleepy Biographer", board="Biographies for Sleep", refresh="PINTEREST_REFRESH_SLEEPY"),
    dict(key="warmmug", name="Warm Mug Radio", board="Cozy Jazz Hop & Lofi", refresh="PINTEREST_REFRESH_WARMMUG"),
    dict(key="paycheck", name="Paycheck Truths", board="Real Money Talk", refresh="PINTEREST_REFRESH_PAYCHECK"),
    dict(key="credit", name="Credit Score Truths", board="Credit Score Basics", refresh="PINTEREST_REFRESH_CREDIT"),
    dict(key="adda", name="Creator Adda", board="YouTube Tips (Hinglish)", refresh="PINTEREST_REFRESH_ADDA"),
]


def ts(v):
    try:
        t = dt.datetime.fromisoformat(v.replace("Z", "+00:00"))
        return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)
    except Exception:
        return None


def yt_id(url):
    m = re.search(r"(?:youtu\.be/|v=)([\w-]{11})", url or "")
    return m.group(1) if m else None


def yt_item(vid, title, desc, when, key):
    return dict(id=f"{key}/{vid}", when=when, title=title, desc=desc,
                link=f"https://www.youtube.com/watch?v={vid}", image=f"https://i.ytimg.com/vi/{vid}/maxresdefault.jpg")


def items_for(a):
    k, out = a["key"], []
    j = lambda p: json.loads((ROOT / p).read_text())
    if k in ("lamplight", "sleepy"):
        for s in j("ytq/shorts.json"):
            if s.get("channel") == k and s.get("video_id") and s.get("posted_at"):
                out.append(yt_item(s["video_id"], s["title"], re.sub(r"\{LONG_URL\}", s.get("long_url") or "", s.get("description", "")), ts(s["posted_at"]), k))
        for q in j(f"{k}/queue.json"):
            if q.get("video_id") and q.get("posted_at"):
                out.append(yt_item(q["video_id"], q["title"], q.get("description", ""), ts(q["posted_at"]), k))
    elif k == "warmmug":
        for p in ("warmmug/published.json", "warmmug/shorts.json"):
            for s in j(p):
                v = yt_id(s.get("url"))
                if v and s.get("date"):
                    out.append(yt_item(v, s["title"], "Cozy instrumental jazz hop and lofi for studying, working and slowing down. No lyrics. All music is AI-generated.", ts(s["date"] + "T00:00:00+00:00"), k))
    else:
        import igpost  # lazy: only brand accounts with Page photos need it
        d = {"paycheck": ("money/posted", "MONEY_FB"), "credit": ("usfin/credit/posted", "CREDIT_FB"), "adda": ("adda/posted", "ADDA_FB")}[k]
        pid, ptok = os.environ.get(d[1] + "_PAGE_ID"), os.environ.get(d[1] + "_PAGE_TOKEN")
        for f in sorted((ROOT / d[0]).glob("*.json")):
            it = json.loads(f.read_text())
            when = ts(it.get("done_at") or it.get("publish_at") or "")
            if not when or not it.get("image") or not it.get("facebook_url"):
                continue
            cap = ((it.get("facebook") or {}).get("caption")) or it.get("caption") or ""
            cap = re.sub(r"\s*#\w+", "", cap).strip()
            out.append(dict(id=f"{k}/{f.name}", when=when, title=(cap.split("\n")[0] or a["name"])[:95], desc=cap[:780],
                            link=it["facebook_url"], image=("PAGE", pid, ptok, ROOT / d[0] / it["image"]), igpost=igpost))
    return sorted(out, key=lambda x: x["when"])


def token(refresh_tok):
    basic = base64.b64encode(f"{os.environ['PINTEREST_APP_ID']}:{os.environ['PINTEREST_APP_SECRET']}".encode()).decode()
    r = requests.post(f"{API}/oauth/token", timeout=30, headers={"Authorization": f"Basic {basic}"},
                      data={"grant_type": "refresh_token", "refresh_token": refresh_tok})
    if not r.ok:
        raise RuntimeError(f"token refresh failed {r.status_code}: {r.text[:200]}")
    return r.json()["access_token"]


def board_id(tok, name):
    h = {"Authorization": f"Bearer {tok}"}
    r = requests.get(f"{API}/boards", headers=h, timeout=30, params={"page_size": 100})
    r.raise_for_status()
    for b in r.json().get("items", []):
        if b["name"] == name:
            return b["id"]
    r = requests.post(f"{API}/boards", headers=h, timeout=30, json={"name": name, "privacy": "PUBLIC"})
    r.raise_for_status()
    return r.json()["id"]


def create_pin(tok, bid, it):
    img = it["image"]
    if isinstance(img, tuple):  # Page photo -> public URL (same trick as the Threads/Instagram posters)
        _, pid, ptok, path = img
        if not (pid and ptok and path.exists()):
            raise RuntimeError("no Page photo access for this image")
        img = it["igpost"].public_image_url(pid, ptok, path)
    body = dict(board_id=bid, title=it["title"][:100], description=it["desc"][:800], link=it["link"],
                media_source=dict(source_type="image_url", url=img))
    r = requests.post(f"{API}/pins", headers={"Authorization": f"Bearer {tok}"}, timeout=60, json=body)
    if not r.ok:
        raise RuntimeError(f"pin failed {r.status_code}: {r.text[:300]}")
    return r.json()["id"]


def run(mode=""):
    dry, first = mode == "dry", mode == "first"
    ledger = json.loads(LEDGER.read_text()) if LEDGER.exists() else {"done": [], "log": [], "first": []}
    ledger.setdefault("first", [])
    done, now, changed = set(ledger["done"]), dt.datetime.now(dt.timezone.utc), False
    for a in ACCOUNTS:
        rt = os.environ.get(a["refresh"])
        if not rt and not dry:
            print(f"[{a['key']}] no Pinterest token yet - skipped")
            continue
        recent = [t for t in ledger["log"] if t.startswith(a["key"] + "|") and
                  now - dt.datetime.fromisoformat(t.split("|")[1]) < dt.timedelta(hours=24)]
        todo = []
        for it in items_for(a):
            if it["id"] in done:
                continue
            if not first and now - it["when"] > dt.timedelta(hours=MAX_AGE_H):
                done.add(it["id"]); changed = True          # too old - never posted late
                continue
            todo.append(it)
        if first:
            if a["key"] in ledger["first"]:
                print(f"[{a['key']}] first-pin test already done"); continue
            all_items = items_for(a)
            todo = all_items[-1:] if all_items else []
        todo = todo[: max(0, DAILY_CAP - len(recent))]
        for it in todo:
            print(f"[{a['key']}] {it['id']}: {it['title'][:60]!r} -> {it['link']}")
            if dry:
                continue
            try:
                tok = token(rt)
                pin = create_pin(tok, board_id(tok, a["board"]), it)
                print(f"   pin id {pin}")
                done.add(it["id"]); recent.append(f"{a['key']}|{now.isoformat()}")
                ledger["log"].append(f"{a['key']}|{now.isoformat()}")
                if first:
                    ledger["first"].append(a["key"])
                changed = True
            except Exception as e:  # never break other accounts
                print(f"   FAILED: {e}")
    ledger["done"] = sorted(done)[-4000:]
    ledger["log"] = [x for x in ledger["log"] if now - dt.datetime.fromisoformat(x.split("|")[1]) < dt.timedelta(days=3)]
    if changed and not dry:
        LEDGER.parent.mkdir(exist_ok=True)
        LEDGER.write_text(json.dumps(ledger, indent=1))


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else "")
