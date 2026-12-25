"""Threads mirror - posts each page's fresh Facebook post to that page's own Threads profile (30 Nov 2026 design).

Per account (own name/username only - nothing is ever shared between accounts):
  ckb      Cricket Ki Baat   @realcricketkibaat   <- ./posted        (secret THREADS_TOKEN_CKB)
  paycheck Paycheck Truths   @paychecktruths      <- ./money/posted  (secret THREADS_TOKEN_PAYCHECK)
  credit   Credit Score Truths @creditscoretruths <- ./usfin/credit/posted (secret THREADS_TOKEN_CREDIT)
  adda     Creator Adda      @real_creator_adda   <- ./adda/posted   (secret THREADS_TOKEN_ADDA)
Rules: only items that went live in the last MAX_AGE_H hours (a missed slot is never posted late),
at most DAILY_CAP posts per account per 24 h, image posts get a public image URL from the Page's own photo hosting,
reels/videos are mirrored as text (first comment goes as the first reply). Missing token = that account is skipped quietly.
Dedup ledger: status/threads_done.json (no secrets).  Run: python threads/mirror.py [dry]
"""
import datetime as dt
import json
import os
import re
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import igpost  # noqa: E402

TH = "https://graph.threads.net/v1.0"
GRAPH = "https://graph.facebook.com/v26.0"
LEDGER = ROOT / "status" / "threads_done.json"
MAX_AGE_H = float(os.environ.get("THREADS_MAX_AGE_H", "4"))
DAILY_CAP = int(os.environ.get("THREADS_DAILY_CAP", "8"))
# PAUSED (26 Dec 2026, Saurabh's yes): Meta suspended ckb, paycheck and credit on Threads on 3 Dec, so nothing is
# sent for them. Their tokens stay in the repo secrets. To switch one back on, delete its paused=True (only that).
ACCOUNTS = [
    dict(key="ckb", name="Cricket Ki Baat", token="THREADS_TOKEN_CKB", dir="posted",
         page_id="FB_PAGE_ID", page_token="FB_PAGE_TOKEN", paused=True),
    dict(key="paycheck", name="Paycheck Truths", token="THREADS_TOKEN_PAYCHECK", dir="money/posted",
         page_id="MONEY_FB_PAGE_ID", page_token="MONEY_FB_PAGE_TOKEN", paused=True),
    dict(key="credit", name="Credit Score Truths", token="THREADS_TOKEN_CREDIT", dir="usfin/credit/posted",
         page_id="CREDIT_FB_PAGE_ID", page_token="CREDIT_FB_PAGE_TOKEN", paused=True),
    dict(key="adda", name="Creator Adda", token="THREADS_TOKEN_ADDA", dir="adda/posted",
         page_id="ADDA_FB_PAGE_ID", page_token="ADDA_FB_PAGE_TOKEN"),
]


def _ok(r, what):
    if not r.ok:
        raise RuntimeError(f"{what} failed {r.status_code}: {r.text[:300]}")
    return r.json()


def parse_time(item):
    for k in ("done_at", "posted_at", "created_at", "publish_at"):
        v = item.get(k)
        if v:
            try:
                t = dt.datetime.fromisoformat(v)
                return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)
            except ValueError:
                pass
    return None


def make_text(item):
    t = ((item.get("facebook") or {}).get("caption")) or item.get("caption") or item.get("text") or ""
    tags = re.findall(r"#\w+", t)
    t = re.sub(r"\s*#\w+", "", t).strip()          # Threads uses ONE topic tag
    if tags:
        t = f"{t}\n\n{tags[0]}"
    if len(t) > 480:
        t = t[:470].rsplit(" ", 1)[0] + "…"
    return t


def first_comment(item):
    return item.get("first_comment") or (item.get("instagram") or {}).get("first_comment")


def th_post(token, **data):
    c = _ok(requests.post(f"{TH}/me/threads", timeout=60, data={**data, "access_token": token}), "Threads container")["id"]
    if data.get("media_type") == "IMAGE":
        for _ in range(20):
            s = requests.get(f"{TH}/{c}", timeout=30, params={"fields": "status,error_message", "access_token": token}).json()
            if s.get("status") == "FINISHED":
                break
            if s.get("status") in ("ERROR", "EXPIRED"):
                raise RuntimeError(f"Threads image processing failed: {s}")
            time.sleep(5)
    else:
        time.sleep(3)
    return _ok(requests.post(f"{TH}/me/threads_publish", timeout=60,
                             data={"creation_id": c, "access_token": token}), "Threads publish")["id"]


def page_token(page_id, tok):
    r = requests.get(f"{GRAPH}/{page_id}", params={"fields": "access_token", "access_token": tok}, timeout=30)
    return r.json().get("access_token") if r.ok and r.json().get("access_token") else tok


def run(dry=False, first=False):
    ledger = json.loads(LEDGER.read_text()) if LEDGER.exists() else {"done": [], "log": []}
    ledger.setdefault("first", [])
    done = set(ledger["done"])
    now = dt.datetime.now(dt.timezone.utc)
    changed = False
    for a in ACCOUNTS:
        if a.get("paused"):
            # live items are marked done while paused, so switching back on never posts a backlog
            for f in sorted((ROOT / a["dir"]).glob("*.json")):
                key = f"{a['key']}/{f.name}"
                if key in done:
                    continue
                item = json.loads(f.read_text())
                if parse_time(item) and (item.get("facebook_url") or item.get("x_url") or item.get("facebook_skipped")):
                    done.add(key)
                    changed = True
            print(f"[{a['key']}] paused - nothing sent to Threads")
            continue
        token = os.environ.get(a["token"])
        if not token:
            print(f"[{a['key']}] no Threads token yet - skipped")
            continue
        d = ROOT / a["dir"]
        if first:
            # one-time launch test: post the account's newest item once (age ignored), then never again
            if a["key"] in ledger["first"]:
                print(f"[{a['key']}] first-post test already done")
                continue
            files = [f for f in sorted(d.glob("*.json"))
                     if (lambda i: parse_time(i) and (i.get("facebook_url") or i.get("x_url") or i.get("facebook_skipped")))(json.loads(f.read_text()))]
            if not files:
                continue
            f = files[-1]
            item = json.loads(f.read_text())
            text = make_text(item)
            print(f"[{a['key']}] FIRST POST TEST {f.name}: {text[:70]!r}")
            if dry:
                continue
            try:
                kw = dict(media_type="TEXT", text=text)
                img = item.get("image") and (d / item["image"])
                pid, ptok = os.environ.get(a["page_id"]), os.environ.get(a["page_token"])
                if img and img.exists() and pid and ptok:
                    kw = dict(media_type="IMAGE", text=text,
                              image_url=igpost.public_image_url(pid, page_token(pid, ptok), img))
                media = th_post(token, **kw)
                print(f"   posted threads id {media}")
                ledger["first"].append(a["key"])
                done.add(f"{a['key']}/{f.name}")
                ledger["log"].append(f"{a['key']}|{now.isoformat()}")
                changed = True
            except Exception as e:
                print(f"   FAILED: {e}")
            continue
        recent = [t for t in ledger["log"] if t.startswith(a["key"] + "|") and
                  now - dt.datetime.fromisoformat(t.split("|")[1]) < dt.timedelta(hours=24)]
        for f in sorted(d.glob("*.json")):
            key = f"{a['key']}/{f.name}"
            if key in done:
                continue
            item = json.loads(f.read_text())
            t = parse_time(item)
            if not t or not (item.get("facebook_url") or item.get("x_url") or item.get("facebook_skipped")):
                continue
            if now - t > dt.timedelta(hours=MAX_AGE_H):
                done.add(key)            # too old: never posted late, never revisited
                changed = True
                continue
            if len(recent) >= DAILY_CAP:
                print(f"[{a['key']}] daily cap reached")
                break
            text = make_text(item)
            if not text:
                continue
            print(f"[{a['key']}] {f.name}: {text[:60]!r} image={item.get('image')} video={item.get('video')}")
            if dry:
                continue
            try:
                kw = dict(media_type="TEXT", text=text)
                img = item.get("image") and (d / item["image"])
                pid, ptok = os.environ.get(a["page_id"]), os.environ.get(a["page_token"])
                if img and img.exists() and pid and ptok:
                    kw = dict(media_type="IMAGE", text=text,
                              image_url=igpost.public_image_url(pid, page_token(pid, ptok), img))
                media = th_post(token, **kw)
                fc = first_comment(item)
                if fc:
                    time.sleep(4)
                    th_post(token, media_type="TEXT", text=fc[:480], reply_to_id=media)
                print(f"   posted threads id {media}")
                done.add(key)
                recent.append(f"{a['key']}|{now.isoformat()}")
                ledger["log"].append(f"{a['key']}|{now.isoformat()}")
                changed = True
            except Exception as e:  # never break other accounts
                print(f"   FAILED: {e}")
    # newest 3000 per account (file names start with the date). One shared limit dropped adda's entries first
    # (first by alphabet), which would have made Creator Adda post old items again.
    ledger["done"] = sorted(k for a in ACCOUNTS
                            for k in sorted(x for x in done if x.startswith(a["key"] + "/"))[-3000:])
    ledger["log"] = [x for x in ledger["log"] if now - dt.datetime.fromisoformat(x.split("|")[1]) < dt.timedelta(days=3)]
    if changed and not dry:
        LEDGER.parent.mkdir(exist_ok=True)
        LEDGER.write_text(json.dumps(ledger, indent=1))


if __name__ == "__main__":
    run(dry=len(sys.argv) > 1 and sys.argv[1] == "dry", first=len(sys.argv) > 1 and sys.argv[1] == "first")
