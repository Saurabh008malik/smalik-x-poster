"""Shared by the story robot and by ytq/ytq.py (which must not delete a video that these pages still need)."""
import datetime as dt
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
UTC = dt.timezone.utc
PLATFORMS = ("facebook", "instagram")


def load(name, default=None):
    p = HERE / name
    if not p.exists():
        return {} if default is None else default
    return json.loads(p.read_text(encoding="utf-8"))


def save(name, data):
    (HERE / name).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def ts(s):
    t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=UTC)


def finished(item, plat, state):
    """True when this video will not be used on this platform any more."""
    if plat not in item.get("platforms", PLATFORMS):
        return True
    p = state.get("posts", {}).get(f"{item['id']}|{plat}", {})
    return bool(p.get("url")) or p.get("attempts", 0) >= 3


def branch_needed(branch, now=None):
    """Does a Facebook/Instagram post still need a video in this branch? Any problem = keep it (True)."""
    try:
        now = now or dt.datetime.now(UTC)
        cfg = load("config.json")
        if now.date().isoformat() > cfg["keep_media_until"]:
            return False
        state = load("state.json")
        return any(not finished(i, p, state) for i in load("queue.json", []) if i.get("branch") == branch for p in PLATFORMS)
    except Exception as e:  # noqa: BLE001
        print("story queue not readable, keeping the media:", type(e).__name__)
        return True
