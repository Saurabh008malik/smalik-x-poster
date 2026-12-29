"""Read-only Instagram health check: publishing quota, app usage headers, account basics. No posts, no tokens printed."""
import os, json, requests
G = "https://graph.facebook.com/v26.0"
accts = [("Cricket Ki Baat", "FB_PAGE_ID", "FB_PAGE_TOKEN"), ("Paycheck Truths", "MONEY_FB_PAGE_ID", "MONEY_FB_PAGE_TOKEN"),
         ("Credit Score Truths", "CREDIT_FB_PAGE_ID", "CREDIT_FB_PAGE_TOKEN"), ("Creator Adda", "ADDA_FB_PAGE_ID", "ADDA_FB_PAGE_TOKEN")]
for name, i, t in accts:
    pid, tok = os.environ.get(i), os.environ.get(t)
    print("==", name)
    if not pid or not tok:
        print("  secret missing"); continue
    r = requests.get(f"{G}/{pid}", params={"fields": "instagram_business_account", "access_token": tok}, timeout=30)
    hdr = {k: v for k, v in r.headers.items() if k.lower() in ("x-app-usage", "x-page-usage", "x-business-use-case-usage")}
    print("  page lookup", r.status_code, hdr)
    ig = (r.json().get("instagram_business_account") or {}).get("id") if r.ok else None
    if not ig:
        print("  no IG id:", r.text[:200]); continue
    for label, path, fields in (("account", ig, "username,media_count,followers_count"),
                                ("publishing limit", f"{ig}/content_publishing_limit", "quota_usage,config")):
        q = requests.get(f"{G}/{path}", params={"fields": fields, "access_token": tok}, timeout=30)
        h2 = {k: v for k, v in q.headers.items() if k.lower() in ("x-app-usage", "x-business-use-case-usage")}
        print(f"  {label}:", q.status_code, q.text[:400], h2)
    # 28 Dec 2026: reach of the last 100 posts, to see which reel times work (read-only)
    after, n = None, 0
    while n < 2:
        p = {"fields": "timestamp,media_type,like_count,permalink", "limit": 50, "access_token": tok}
        if after:
            p["after"] = after
        m = requests.get(f"{G}/{ig}/media", params=p, timeout=30)
        for x in (m.json().get("data") or []) if m.ok else []:
            s = requests.get(f"{G}/{x['id']}/insights", params={"metric": "reach", "access_token": tok}, timeout=30)
            v = (((s.json().get("data") or [{}])[0].get("values") or [{}])[0].get("value")) if s.ok else None
            print("  REACH", x["timestamp"], x["media_type"], v, x.get("like_count"), x["permalink"])
        after = ((m.json().get("paging") or {}).get("cursors") or {}).get("after") if m.ok else None
        n += 1
        if not after:
            break
    # 29 Dec 2026: the newest 12 live posts with their comments, to check reels and first comments (read-only)
    m = requests.get(f"{G}/{ig}/media", params={"fields": "timestamp,media_product_type,permalink,comments_count,comments.limit(5){text,username,timestamp}",
                                                "limit": 12, "access_token": tok}, timeout=30)
    print("  LIVE", m.status_code, "" if m.ok else m.text[:200])
    for x in (m.json().get("data") or []) if m.ok else []:
        c = [f"{k.get('username')}: {k.get('text')}" for k in (x.get("comments") or {}).get("data", [])]
        print("  LIVE", x["timestamp"], x.get("media_product_type"), x["permalink"], x.get("comments_count"), c)
