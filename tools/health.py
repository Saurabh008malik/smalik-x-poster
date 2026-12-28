"""One page that says whether everything is posting: status/health.md (23 Dec 2026).

  python3 tools/health.py        -> refresh when older than 3 hours     --force -> refresh now
Run by the watchdog. Uses only the repo's own records plus one free look at the X credit level, so it costs nothing.
The repo is public: no amounts, no keys, only levels, counts and dates. Lines that start with "ACTION" need Saurabh.
"""
import datetime as dt
import glob
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
OUT = ROOT / "status" / "health.md"
UTC = dt.timezone.utc
IST = dt.timezone(dt.timedelta(minutes=330))
NOW = dt.datetime.now(UTC)
DAY_AGO = NOW - dt.timedelta(hours=24)


def j(f):
    try:
        return json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}


def when(s, tz=UTC):
    try:
        t = dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        return t if t.tzinfo else t.replace(tzinfo=tz)
    except ValueError:
        return None


def slots(tz, times, prefix, folder):
    """Slots that closed in the last 24 h and have no post -> list of names"""
    missed, due = [], 0
    for back in (1, 0):
        day = (NOW.astimezone(tz) - dt.timedelta(days=back)).date()
        for hm in (times(day) if callable(times) else times):
            t = dt.datetime(day.year, day.month, day.day, int(hm[:2]), int(hm[3:]), tzinfo=tz)
            if t < DAY_AGO or t + dt.timedelta(minutes=75) > NOW:
                continue
            due += 1
            if not (ROOT / folder / f"{prefix}{day}-{hm[:2]}{hm[3:]}.json").exists():
                missed.append(t.astimezone(IST).strftime("%d %b %-I:%M %p"))
    return due, missed


def story(act, rows):
    """Story channels on Facebook + Instagram (25 Dec 2026): stock, rests asked by Meta, set-up problems, failed videos."""
    try:
        cfg, state, queue = j(ROOT / "story/config.json"), j(ROOT / "story/state.json"), j(ROOT / "story/queue.json")
        posts = state.get("posts", {})
        rows.append("\n## Story channels (Facebook + Instagram)")
        for ch, c in cfg.get("channels", {}).items():
            for pl in ("facebook", "instagram"):
                k, name = f"{ch}|{pl}", f"{c['name']} {pl.title()}"
                if not (c.get(pl) and c.get("start")):
                    rows.append(f"- {name}: switched off"); continue
                left = [i for i in queue if i["channel"] == ch and pl in i.get("platforms", ["facebook", "instagram"]) and not posts.get(f"{i['id']}|{pl}", {}).get("url")]
                day = [p for x, p in posts.items() if x.endswith("|" + pl) and str(p.get("slot", "")).startswith(k + "|") and p.get("posted_at") and when(p["posted_at"]) > DAY_AGO]
                rows.append(f"- {name}: {len(day)} posted in 24 h, {len(left)} videos left")
                rest = state.get("paused", {}).get(k)
                if rest and when(rest["until"]) > NOW:
                    act.append(f"ACTION: {name} rests until {when(rest['until']).astimezone(IST):%d %b}: Meta asked to slow down")
                if not (rest and when(rest["until"]) > DAY_AGO):
                    from zoneinfo import ZoneInfo  # noqa: PLC0415
                    tz, sent = ZoneInfo(c["tz"]), {p.get("slot") for p in posts.values() if p.get("url")}
                    for n in (0, 1, 2):   # slots whose posting time closed in the last 24 h with nothing published
                        d = NOW.astimezone(tz).date() - dt.timedelta(days=n)
                        for hm in c["slots"]:
                            t = dt.datetime(d.year, d.month, d.day, int(hm[:2]), int(hm[3:]), tzinfo=tz)
                            shut = t + dt.timedelta(minutes=cfg["window_minutes"] + 20)
                            if d.isoformat() >= c["start"] and DAY_AGO < shut <= NOW and f"{k}|{d}|{hm}" not in sent:
                                act.append(f"ACTION: {name} missed its {t.astimezone(IST):%d %b %-I:%M %p} IST post")
                if k in state.get("setup", {}):
                    act.append(f"ACTION: {name}: {state['setup'][k]['why'][:140]}")
                if len(left) < 2 * len(c["slots"]):
                    act.append(f"ACTION: {name} has only {len(left)} videos left")
        bad = [x for x, p in posts.items() if p.get("attempts", 0) >= 3 and not p.get("url")]
        if bad:
            act.append(f"ACTION: story channels gave up on {', '.join(bad[:5])}")
        f = ROOT / "status/story_check.md"
        m = re.search(r"end_ts: (\d{9,})", f.read_text()) if f.exists() else None
        if m:
            end = dt.datetime.fromtimestamp(int(m.group(1)), UTC)
            rows.append(f"- Key good until {end.astimezone(IST):%d %b %Y}")
            if (end - NOW).days <= 14:
                act.append(f"ACTION: the story channels' Meta key ends on {end.astimezone(IST):%d %b %Y}")
    except Exception as e:  # noqa: BLE001 - this part must never stop the health page
        rows.append(f"- story channels: could not be read ({type(e).__name__})")


def main():
    if "--force" not in sys.argv and OUT.exists():
        m = re.search(r"checked: (\S+)", OUT.read_text())
        if m and when(m.group(1)) and NOW - when(m.group(1)) < dt.timedelta(hours=3):
            print("Health page is fresh."); return
    act, rows = [], []
    # X API credit
    try:
        import xcredits
        lv = xcredits.level()
    except Exception:  # noqa: BLE001
        lv = "unknown"
    rows.append(f"- X API credit: {lv}")
    if lv in ("low", "out"):
        act.append(f"ACTION: X API credit is {'finished, X posts have stopped' if lv == 'out' else 'low, under about 4 days left'}. Top up at console.x.com")
    # X slots
    rows.append("\n## X slots, last 24 hours")
    cfg = j(ROOT / "xacc" / "accounts.json")
    for a in ("wsp", "inf"):
        c = cfg[a]; tz = dt.timezone(dt.timedelta(minutes=c["tz_offset_minutes"]))

        def times(day, c=c):
            fixed = c.get("weekend_slots" if day.weekday() >= 5 else "week_slots")
            if fixed and str(day) >= c.get("slots_from", ""):
                return sorted(fixed)
            days = (day - dt.date.fromisoformat(c["go_live"])).days
            n = next(n for d, n in c["ramp"] if days < d)
            if day.weekday() >= 5:
                n = max(2, round(n * c.get("weekend_factor", 1)))
            return sorted(c["slots"][:n])
        due, miss = slots(tz, times, f"{a}-", "xacc/posted")
        rows.append(f"- {c['name']}: {due - len(miss)} of {due} posted" + (f"; missed (IST): {', '.join(miss)}" if miss else ""))
    due, miss = 0, []
    for back in (1, 0):
        day = (NOW.astimezone(IST) - dt.timedelta(days=back)).date()
        items = [(h, m, f"flash-{h:02d}{m:02d}") for h, m in ((7, 30), (9, 0), (10, 30), (12, 0), (13, 30), (15, 0), (16, 30), (18, 0), (21, 0), (22, 30))]
        for h, m, n in items + [(8, 41, "morning"), (19, 41, "evening")]:
            t = dt.datetime(day.year, day.month, day.day, h, m, tzinfo=IST)
            if t < DAY_AGO or t + dt.timedelta(minutes=75) > NOW:
                continue
            due += 1
            d = j(ROOT / "posted" / f"{day}-{n}.json")
            if not d or not (d.get("x_url") or "x" not in d.get("platforms", ["x"])):
                miss.append(t.strftime("%d %b %-I:%M %p"))
    rows.append(f"- @Smalik_wc: {due - len(miss)} of {due} posted" + (f"; missed on X (IST): {', '.join(miss)}" if miss else ""))
    # Facebook + Instagram
    rows.append("\n## Facebook and Instagram, last 24 hours")
    plan = j(ROOT / "fbplan.json")
    for name, base, key in (("Cricket Ki Baat", ROOT, "cricket"), ("Paycheck Truths", ROOT / "money", "money"),
                            ("Credit Score Truths", ROOT / "usfin/credit", "credit"), ("Creator Adda", ROOT / "adda", "adda")):
        # Reel plans (fbplan.json): did each planned reel go out? Posts left out on purpose never count as missed.
        def planned(cfg, field):
            want, gone = 0, []
            pl = cfg.get("pages", {}).get(key) if cfg.get("mode") == "reels" else None
            if pl:
                tz = dt.timezone(dt.timedelta(minutes=pl["tz_offset_minutes"]))
                for back in (1, 0):
                    day = (NOW.astimezone(tz) - dt.timedelta(days=back)).date()
                    for s, hm in zip(pl["slots"], pl["at"]):
                        t = dt.datetime(day.year, day.month, day.day, int(hm[:2]), int(hm[3:]), tzinfo=tz)
                        if t < DAY_AGO or t + dt.timedelta(minutes=90) > NOW or str(day) < cfg.get("since", ""):
                            continue
                        want += 1
                        if not j(base / "posted" / f"{day}-{s}.json").get(field):
                            gone.append(t.astimezone(IST).strftime("%d %b %-I:%M %p"))
            return f" ({want - len(gone)} of {want} planned reels" + (f", missed: {', '.join(gone)}" if gone else "") + ")" if want else ""
        fb = ig = nofc = 0; igerr = set(); skipped = failed = 0
        for f in glob.glob(str(base / "posted" / "*.json")):
            d = j(f); t = when(d.get("done_at") or d.get("posted_at"), IST)
            if not t or t < DAY_AGO:
                continue
            u = str(d.get("facebook_url") or "")
            fb += bool(u); ig += bool(d.get("instagram_url"))
            has = d.get("first_comment") or (d.get("facebook") or {}).get("first_comment")
            nofc += bool(u) and ("first comment" in u or not has)
            nofc += "first comment" in str(d.get("instagram_url") or "")
            e = str(d.get("instagram_error") or "")
            if e and not e.startswith("paused"):
                igerr.add("not linked to the Page" if "No Instagram account linked" in e else "upload error at Meta")
        for f in glob.glob(str(base / "skipped" / "*.json")):
            t = when(j(f).get("skipped_at")); skipped += bool(t and t > DAY_AGO)
        for f in glob.glob(str(base / "failed" / "*.json")):
            d = j(f); t = when(d.get("done_at") or d.get("posted_at"), IST); failed += bool(t and t > DAY_AGO)
        rows.append(f"- {name}: {fb} Facebook" + planned(plan, "facebook_url") + f", {ig} Instagram" + planned(plan.get("instagram", {}), "instagram_url") + (f"; {skipped} slots cancelled" if skipped else "") + (f"; {failed} failed" if failed else "")
                    + (f"; {nofc} without a first comment" if nofc else "; all first comments in") + (f"; Instagram: {', '.join(sorted(igerr))}" if igerr else ""))
        if "not linked to the Page" in igerr:
            act.append(f"ACTION: the Instagram account of {name} is not linked to its Facebook Page, so nothing goes to that Instagram")
    # YouTube queues
    rows.append("\n## YouTube, ready until")
    ends = {}
    for d in j(ROOT / "ytq" / "shorts.json") or []:
        ends.setdefault(f"{d['channel'].title()} Shorts", []).append(when(d["publish_after"]))
    for n, f in (("Laltain Kahaniyan", "laltain"), ("Lamplight Scripture long videos", "lamplight"), ("The Sleepy Biographer long videos", "sleepy")):
        ends[n] = [when(d.get("schedule_at") or d["publish_after"]) for d in j(ROOT / f / "queue.json") or []]
    for n, ts in ends.items():
        last = max((t for t in ts if t), default=None)
        if last:
            rows.append(f"- {n}: {last.astimezone(IST):%d %b %Y}")
            if last - NOW < dt.timedelta(days=5):
                act.append(f"ACTION: {n} has less than 5 days ready")
    for n, f in (("Laltain Kahaniyan", "laltain"), ("Lamplight Scripture", "lamplight"), ("The Sleepy Biographer", "sleepy")):
        bad = [d["id"] for d in j(ROOT / f / "queue.json") or [] if not d.get("done") and d.get("attempts", 0) >= 4 or d.get("comment_attempts", 0) >= 8]
        if bad:
            act.append(f"ACTION: {n}: upload or comment gave up on {', '.join(bad)}")
    # Meta access
    rows.append("\n## Meta access")
    ds = [int(x) for f in (ROOT / "status").glob("*_token.txt") for x in re.findall(r"data_access_expires_at: (\d{9,})", f.read_text())]
    if ds:
        end = dt.datetime.fromtimestamp(min(ds), UTC); left = (end - NOW).days
        rows.append(f"- Facebook and Instagram access runs until {end.astimezone(IST):%d %b %Y} ({left} days)")
        if left <= 14:
            act.append(f"ACTION: Facebook and Instagram access ends on {end.astimezone(IST):%d %b %Y}. It has to be renewed before that")
    story(act, rows)
    head = f"# Posting health\n\nchecked: {NOW:%Y-%m-%dT%H:%M:%SZ} ({NOW.astimezone(IST):%d %b, %-I:%M %p} IST)\n\n"
    OUT.write_text(head + ("\n".join(act) if act else "No action needed.") + "\n\n" + "\n".join(rows) + "\n", encoding="utf-8")
    print(OUT.read_text())


if __name__ == "__main__":
    main()
