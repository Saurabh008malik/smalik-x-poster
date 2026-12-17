"""Own-product promo lines for the long-form YouTube channels (approved by Saurabh 17 Dec 2026).

Policy first:
- Long videos only. Links in Shorts descriptions/comments are not clickable, so Shorts get nothing.
- One description line per long video, plus a product mention in the first comment of ONE long video a week
  (the first long video scheduled in each ISO week). No other volume is added.
- Honest wording: it says it is our own ebook, no claims, no pressure.
- 20-24 Dec: a quiet Christmas-gift angle. 28 Dec - 5 Jan: a New Year angle.
"""
import datetime as dt

GUMROAD = "https://saurabhspark07.gumroad.com/l/"

PRODUCTS = {
    "sleepy": {
        "name": "Bedtime Biographies Vol One",
        "what": "my own ebook of calm life stories to read before sleep",
        "url": GUMROAD + "xsjwn",
        "lead": "If you'd like something to read on the nights you don't press play",
        "gift": "a quiet Christmas gift for someone who loves history",
        "newyear": "a calm reading habit for the new year",
    },
    "lamplight": {
        "name": "Bedtime Bible Stories for Adults Vol One",
        "what": "my own ebook of gentle Bible stories to read before sleep",
        "url": GUMROAD + "fufdy",
        "lead": "If you'd like something to read on the nights you don't press play",
        "gift": "a gentle Christmas gift for someone who loves Scripture",
        "newyear": "a peaceful evening reading habit for the new year",
    },
    "warmmug": {
        "name": "Cozy Study Planner",
        "what": "my own printable planner to pair with these mixes",
        "url": GUMROAD + "mlqom",
        "lead": "If you like to plan your study sessions before you press play",
        "gift": "a small Christmas gift for a student",
        "newyear": "a fresh start for your study plans this new year",
    },
}


def _date(when):
    if isinstance(when, dt.datetime):
        return when.date()
    if isinstance(when, dt.date):
        return when
    if when:
        return dt.datetime.fromisoformat(str(when).replace("Z", "+00:00")).date()
    return dt.date.today()


def season(when=None):
    d = _date(when)
    if d.month == 12 and 20 <= d.day <= 24:
        return "gift"
    if (d.month == 12 and d.day >= 28) or (d.month == 1 and d.day <= 5):
        return "newyear"
    return ""


def description_line(channel, when=None):
    p = PRODUCTS[channel]
    s = season(when)
    lead = f"📖 {p['name']}: {p[s]}." if s else f"📖 {p['name']}: {p['what']}."
    if s:
        lead += f" It is {p['what']}."
    return f"{lead}\n{p['url']}"


def comment_line(channel, when=None):
    p = PRODUCTS[channel]
    s = season(when)
    extra = f" ({p[s]})" if s else ""
    return f"{p['lead']}: {p['name']}, {p['what']}{extra}. Link in the description."


def with_footer(channel, description, when=None):
    """Adds the product line once, above the hashtags at the end if there are any."""
    if PRODUCTS[channel]["url"] in description:
        return description
    line = description_line(channel, when)
    lines = description.rstrip().split("\n")
    if lines and lines[-1].startswith("#"):
        return "\n".join(lines[:-1]).rstrip() + "\n\n" + line + "\n\n" + lines[-1]
    return description.rstrip() + "\n\n" + line


def is_weekly_pick(item, queue):
    """True for the first long video scheduled in its ISO week."""
    if item.get("kind") != "long":
        return False
    when = item.get("schedule_at") or item.get("publish_after")
    if not when:
        return False
    wk = _date(when).isocalendar()[:2]
    same = [x for x in queue if x.get("kind") == "long" and (x.get("schedule_at") or x.get("publish_after"))
            and _date(x.get("schedule_at") or x.get("publish_after")).isocalendar()[:2] == wk]
    first = min(same, key=lambda x: x.get("schedule_at") or x.get("publish_after"))
    return first is item


def prepare(channel, item, queue):
    """Returns (description, comment) for an upload: product line on long videos, weekly product comment."""
    desc, com = item.get("description", ""), item.get("comment", "") or ""
    if item.get("kind") != "long":
        return desc, com
    when = item.get("schedule_at") or item.get("publish_after")
    desc = with_footer(channel, desc, when)
    if is_weekly_pick(item, queue) and PRODUCTS[channel]["name"] not in com:
        com = (com.rstrip() + "\n\n" if com.strip() else "") + comment_line(channel, when)
    return desc, com
