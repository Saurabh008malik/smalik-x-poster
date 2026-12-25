"""How much X API credit is left? (23 Dec 2026)

  python3 tools/xcredits.py          -> prints ok / low / out / unknown
X has a balance endpoint since pay-per-use: GET https://api.x.com/2/usage/credits (app-only token).
The repo and its logs are public, so the amount itself is never printed or saved - only the level (low = under about 4 days of posting).
Env: X_CONSUMER_KEY, X_CONSUMER_SECRET. Uses only the standard library, so it works before any pip install.
"""
import base64
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.x.com"
USD_PER_DAY = float(os.environ.get("X_USD_PER_DAY", "1.0"))  # about 45 posts a day x $0.015 + the re-check read of each post
LOW_DAYS = 4
OUT_USD = 0.02   # less than one post


def _open(req):
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode())


def balance():
    k, s = os.environ["X_CONSUMER_KEY"], os.environ["X_CONSUMER_SECRET"]
    basic = base64.b64encode(f"{urllib.parse.quote(k, safe='')}:{urllib.parse.quote(s, safe='')}".encode()).decode()
    tok = _open(urllib.request.Request(f"{API}/oauth2/token", data=b"grant_type=client_credentials", method="POST", headers={
        "Authorization": f"Basic {basic}", "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8"}))["access_token"]
    d = _open(urllib.request.Request(f"{API}/2/usage/credits", headers={"Authorization": f"Bearer {tok}"}))
    return float(d["data"]["total_balance"])


def status():
    """-> (level, days_left or None)"""
    try:
        b = balance()
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")[:300]
        if e.code == 402 or "CreditsDepleted" in body or "credits" in body.lower() and "deplet" in body.lower():
            return "out", 0
        print("X credit check: HTTP", e.code, body[:120], file=sys.stderr)
        return "unknown", None
    except Exception as e:  # noqa: BLE001
        print("X credit check failed:", type(e).__name__, file=sys.stderr)
        return "unknown", None
    days = int(b / USD_PER_DAY)
    return ("out" if b < OUT_USD else "low" if days < LOW_DAYS else "ok"), days


def level():
    return status()[0]


def spend():
    """26 Dec 2026: what X really costs per day, for the 15-day video trial. The balance itself is only kept encrypted
    (status/x-balance.enc, key from X_CONSUMER_SECRET); status/x-spend.md shows only the dollars used between two checks."""
    import datetime as dt
    import hashlib
    import pathlib
    from cryptography.fernet import Fernet
    st = pathlib.Path(__file__).resolve().parent.parent / "status"
    key = Fernet(base64.urlsafe_b64encode(hashlib.sha256(b"x-balance" + os.environ["X_CONSUMER_SECRET"].encode()).digest()))
    f, rows = st / "x-balance.enc", []
    if f.exists():
        rows = json.loads(key.decrypt(f.read_bytes()))
    rows = (rows + [[dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"), balance()]])[-200:]
    f.write_bytes(key.encrypt(json.dumps(rows).encode()))
    used, hours, days = 0.0, 0.0, {}
    for (t0, b0), (t1, b1) in zip(rows, rows[1:]):
        if b1 <= b0:   # a top-up between two checks is left out
            used += b0 - b1
            hours += (dt.datetime.fromisoformat(t1) - dt.datetime.fromisoformat(t0)).total_seconds() / 3600
            days[t1[:10]] = days.get(t1[:10], 0) + b0 - b1
    out = ["# X API: dollars really used (all three accounts)", ""] + [f"- {d}: ${v:.2f}" for d, v in sorted(days.items())]
    if hours >= 1:
        out += ["", f"Average over {hours:.0f} hours: ${used / hours * 24:.2f} a day, about ${used / hours * 24 * 30:.0f} a month"]
    (st / "x-spend.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    if sys.argv[1:] == ["spend"]:
        spend()
    else:
        print(level())
