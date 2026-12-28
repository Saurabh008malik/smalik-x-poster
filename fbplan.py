"""Which items may go to Facebook and Instagram? Settings and the way back: fbplan.json (Facebook 23 Dec, Instagram 28 Dec 2026).

  from fbplan import on_facebook, on_instagram, SKIP_NOTE, IG_SKIP_NOTE
  python3 fbplan.py cricket flash-1200             -> exit code 0 if that slot goes to Facebook, 1 if not
  python3 fbplan.py cricket flash-2230 instagram   -> the same for Instagram
  python3 fbplan.py make money                     -> what the daily maker of that page makes: reels, two-reels or all
Any problem with the settings file means "post as before", so a typo can never silence a Page.
"""
import json
import pathlib
import sys

FILE = pathlib.Path(__file__).resolve().parent / "fbplan.json"
SKIP_NOTE = "not on Facebook: 2 reels a day plan (fbplan.json)"
IG_SKIP_NOTE = "not on Instagram: reels only plan, 3 a day (fbplan.json)"


def slots(page, where="facebook"):
    """The page's slots on Facebook or Instagram, or None = no limit"""
    try:
        cfg = json.loads(FILE.read_text(encoding="utf-8"))
        if where == "instagram":
            cfg = cfg.get("instagram") or {}
            if page not in (cfg.get("pages") or {}):
                return None
        return cfg["pages"][page]["slots"] if cfg.get("mode") == "reels" else None
    except Exception as e:  # noqa: BLE001
        print("fbplan.json not usable, posting as before:", e, file=sys.stderr)
        return None


def _allowed(page, name, is_video, where):
    """name = file name like 2026-12-23-05.json or 2026-12-23-evening-reel.json"""
    s = slots(page, where)
    if s is None:
        return True
    return bool(is_video) and pathlib.Path(name).stem[11:] in s


def on_facebook(page, name, is_video):
    return _allowed(page, name, is_video, "facebook")


def on_instagram(page, name, is_video):
    return _allowed(page, name, is_video, "instagram")


def make_mode(page):
    """"reels" = the daily maker makes only the 4 reels; "two-reels" = only the two that Facebook gets (01 and 05); "all" = cards and text posts too (also when anything is unclear)"""
    try:
        cfg = json.loads(FILE.read_text(encoding="utf-8"))
        if cfg.get("mode") != "reels" or (page in cfg["instagram"]["pages"] and cfg["instagram"].get("mode") != "reels"):
            return "all"
        m = cfg["make"].get(page)
        return m if m in ("reels", "two-reels") else "all"
    except Exception as e:  # noqa: BLE001
        print("fbplan.json not usable, making everything as before:", e, file=sys.stderr)
        return "all"


def to_make(page, posts):
    """[(file number, post)]. Reels only: cards and text posts are dropped and the reels keep the numbers 01, 03, 05, 07."""
    mode = make_mode(page)
    if mode == "all":
        return list(enumerate(posts, 1))
    if mode == "two-reels":   # only the two reels Facebook gets: 01 and 05
        return [(n, p) for n, p in zip((1, 5), [p for p in posts if p.get("reel") and p.get("card")])]
    return [(2 * i + 1, p) for i, p in enumerate([p for p in posts if p.get("reel") and p.get("card")][:4])]


if __name__ == "__main__":
    if sys.argv[1] == "make":   # python3 fbplan.py make money   -> prints reels or all
        print(make_mode(sys.argv[2]))
        sys.exit(0)
    s = slots(sys.argv[1], sys.argv[3] if len(sys.argv) > 3 else "facebook")
    sys.exit(0 if s is None or sys.argv[2] in s else 1)
