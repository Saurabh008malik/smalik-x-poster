"""Which items may go to Facebook? Settings and the way back: fbplan.json (23 Dec 2026).

  from fbplan import on_facebook, SKIP_NOTE
  python3 fbplan.py cricket flash-1200   -> exit code 0 if that slot goes to Facebook, 1 if not
Any problem with the settings file means "post as before", so a typo can never silence a Page.
"""
import json
import pathlib
import sys

FILE = pathlib.Path(__file__).resolve().parent / "fbplan.json"
SKIP_NOTE = "not on Facebook: 2 reels a day plan (fbplan.json)"


def slots(page):
    """The Page's Facebook slots, or None = no limit"""
    try:
        cfg = json.loads(FILE.read_text(encoding="utf-8"))
        return cfg["pages"][page]["slots"] if cfg.get("mode") == "reels" else None
    except Exception as e:  # noqa: BLE001
        print("fbplan.json not usable, posting as before:", e)
        return None


def on_facebook(page, name, is_video):
    """name = file name like 2026-12-23-05.json or 2026-12-23-evening-reel.json"""
    s = slots(page)
    if s is None:
        return True
    return bool(is_video) and pathlib.Path(name).stem[11:] in s


if __name__ == "__main__":
    s = slots(sys.argv[1])
    sys.exit(0 if s is None or sys.argv[2] in s else 1)
