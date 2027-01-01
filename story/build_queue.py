"""Builds story/queue.json from the caption tables in story/src and the YouTube queues.

  python story/build_queue.py        (safe to run again: it never touches state.json, so nothing goes out twice)
Caption rules (Meta, 25 Dec 2026): at most five hashtags, caption about this very video, AI voice disclosed.
Links: Facebook captions carry the full YouTube channel link (his ask, 28 Dec 2026); Instagram captions keep the @handle
(links are not clickable there) and Instagram comments carry no link.
"""
import json
import pathlib

from common import HERE, load, save

ROOT = HERE.parent
CHAN = {
    "sleepy": {"handle": "@TheSleepyBiographerHQ", "outro": "True stories for quiet nights",
               "fb_cta": "🌙 The full bedtime biography is on YouTube: https://www.youtube.com/@TheSleepyBiographerHQ",
               "ig_cta": "🌙 Full bedtime biography on YouTube: @TheSleepyBiographerHQ\nSave this one for tonight.",
               "ai": "Narration is AI-generated. The story is based on historical sources.", "tags": "#BedtimeStories #SleepStory"},
    "lamplight": {"handle": "@LamplightScriptureHQ", "outro": "Bible stories for a quiet night",
                  "fb_cta": "🕯️ The full story, told slowly for sleep, is on YouTube: https://www.youtube.com/@LamplightScriptureHQ",
                  "ig_cta": "🕯️ Full story for sleep on YouTube: @LamplightScriptureHQ\nSave this one for tonight.",
                  "ai": "Scripture: World English Bible. Narration is AI-generated.", "tags": "#BibleStories #BedtimePrayer"},
}
LALTAIN_YT = "https://www.youtube.com/@LaltainKahaniyanHQ"
LALTAIN_AI = "यह कहानी काल्पनिक है। चित्र, एनीमेशन और आवाज़ AI की मदद से बने हैं।"
TEASERS = {"lk-short-0101": ("2027-01-01T00:00:00Z", "3 जनवरी"), "lk-short-0102": ("2027-01-01T00:00:00Z", "3 जनवरी"),
           "lk-short-0103": ("2027-01-01T00:00:00Z", "3 जनवरी"), "lk-short-0109": ("2027-01-09T00:00:00Z", "10 जनवरी"),
           "lk-short-0110": ("2027-01-09T00:00:00Z", "10 जनवरी")}
FULL = {  # the whole story in one vertical video; Instagram only until Facebook's long-video AI label is proven (README)
    "ep002": ("lk-full-ep1", "दीनू काका की छतरी", "माँ की एक पुरानी छतरी, और उसके हत्थे में छुपी एक चिट्ठी। पूरी कहानी, शुरू से आख़िर तक।",
              "इस कहानी का कौन-सा पल आपके दिल को छू गया?"),
    "ep004": ("lk-full-ep3", "अधूरा स्वेटर", "बेटे ने कहा, इस बार स्वेटर मत बुनना। माँ ने फिर भी बुना। पूरी कहानी, शुरू से आख़िर तक।",
              "अपनी माँ के लिए एक बात कमेंट में लिखिए।"),
    "ep005": ("lk-full-ep4", "लाल परी", "दादाजी, पोता, और एक पतंग जो कभी नहीं कटती थी। पूरी कहानी, शुरू से आख़िर तक।",
              "आपने पहली पतंग किसके साथ उड़ाई थी?"),
}

MORE = {"lamplight-c21-alphabet": {
    "head": "Hear more of", "line": "on YouTube",
    "fb": "🕯️ Other psalms, read slowly for sleep, are on YouTube: ",
    "ig": "🕯️ Other psalms for sleep on YouTube: @LamplightScriptureHQ\nSave this one for tonight.",
    "comment": "More psalms on YouTube", "ig_comment": "More psalms are on our YouTube channel, @LamplightScriptureHQ"},
        "lamplight-c15-sand": {
    "head": "Hear more of", "line": "on YouTube",   # end card, creative.py
    "fb": "🕯️ More of the Gospel of John, told slowly for sleep, is on YouTube: ",
    "ig": "🕯️ More of the Gospel of John for sleep on YouTube: @LamplightScriptureHQ\nSave this one for tonight.",
    "comment": "More of the Gospel of John on YouTube", "ig_comment": "More of the Gospel of John is on our YouTube channel, @LamplightScriptureHQ"}}


def bold(s):
    o = []
    for c in s:
        if "A" <= c <= "Z":
            o.append(chr(0x1D5D4 + ord(c) - 65))
        elif "a" <= c <= "z":
            o.append(chr(0x1D5EE + ord(c) - 97))
        elif "0" <= c <= "9":
            o.append(chr(0x1D7EC + ord(c) - 48))
        else:
            o.append(c)
    return "".join(o)


def table(name):
    for ln in (HERE / "src" / f"{name}.tsv").read_text(encoding="utf-8").splitlines():
        if ln.strip():
            yield ln.split("\t")


LEAD = {"sleepy": ["sleepy-50", "sleepy-46"], "lamplight": ["lamplight-44", "lamplight-63"]}   # the first posts of a new page


def mixed(chan, items):
    """Never two posts in a row about the same person or book: first the lead posts, then one from each story in turn."""
    lead = [i for x in LEAD[chan] for i in items if i["id"] == x]
    nth, rest = {}, []
    for i in items:
        if i not in lead:
            k = i["card"]["story"]
            nth[k] = nth.get(k, 0) + 1
            rest.append((nth[k], i["not_before"], i["id"], i))
    return lead + [r[3] for r in sorted(rest, key=lambda r: r[:3])]


def english(chan, shorts, longs, cuts):
    c, out = CHAN[chan], []
    for num, body, ask, tags in table(chan):
        s = shorts[f"{chan}-{num}"]
        lv = next(v for v in longs if s["link_title_contains"].lower() in v["title"].lower() and not v["title"].startswith("OLD VERSION"))
        f = pathlib.Path(s["file"]).name
        n = len(tags.split())
        base = " ".join([tags] + c["tags"].split())
        hook = s["hook"].replace("'stars'", "“stars”")
        out.append({
            "id": s["id"], "channel": chan, "branch": s["branch"], "file": s["file"], "cut": cuts[f],
            "card": {"handle": c["handle"], "story": lv["title"].split("|")[0].strip(), "outro": c["outro"]},
            "not_before": lv["schedule_at"], "key": hook,
            "facebook": {"caption": f"{bold(hook)}\n\n{body}\n\n{c['fb_cta']}\n{c['ai']}\n\n{base}",
                         "comment": f"{ask} 👇\n\nFull story on YouTube: https://youtu.be/{lv['video_id']}"},
            "instagram": {"caption": f"{bold(hook)}\n\n{body}\n\n{c['ig_cta']}\n{c['ai']}\n\n{base}" + (" #Reels" if n < 3 else ""),
                          "comment": f"{ask} 💬 The full story is on our YouTube channel, {c['handle']}"},
        })
    return mixed(chan, out)


def creative(shorts):
    """The new animated Shorts (his ask, 28 Dec 2026): each has its own slot, the same day as on YouTube. Trimmed ones wait.
    src/creative.tsv: id, slot, text, question, tags, day the long video comes out (only when it is not public yet)"""
    out, media = [], load("src/creative_media.json", {})
    for fid, slot, body, ask, tags, soon in table("creative"):
        chan = fid.split("-")[0]
        c, s = CHAN[chan], shorts[fid]
        base = " ".join([tags] + c["tags"].split())
        yt = "https://www.youtube.com/" + c["handle"]
        fb, ig = c["fb_cta"], c["ig_cta"]
        full = "Full story on YouTube"
        if fid in MORE:   # the long video does not tell this very scene (fact check, 31 Dec 2026)
            fb, ig, full = MORE[fid]["fb"] + yt, MORE[fid]["ig"], MORE[fid]["comment"]
        if soon:   # teaser: the long video is not public yet, so nothing may say "is on YouTube"
            icon = fb.split()[0]
            fb = f"{icon} The full story, told slowly for sleep, comes to YouTube on {soon}: {yt}"
            ig = f"{icon} The full story comes to YouTube on {soon}: {c['handle']}\nSave this one for tonight."
        out.append({
            "id": fid, "channel": chan, "branch": media.get(fid), "file": f"{fid}.mp4",   # finished files, made by creative.py
            "slot": slot, "not_before": "2026-12-28T00:00:00Z", "key": s["title"],
            "facebook": {"caption": f"{bold(s['title'])}\n\n{body}\n\n{fb}\n{c['ai']}\n\n{base}",
                         "comment": f"{ask} 👇\n\n" + (f"Full story on YouTube from {soon}: {yt}" if soon else f"{full}: {s['long_url']}")},
            "instagram": {"caption": f"{bold(s['title'])}\n\n{body}\n\n{ig}\n{c['ai']}\n\n{base}",
                          "comment": f"{ask} 💬 " + (f"The full story comes to our YouTube channel on {soon}, {c['handle']}" if soon else MORE[fid]["ig_comment"] if fid in MORE else f"The full story is on our YouTube channel, {c['handle']}")},
        })
    assert len({(i["channel"], i["slot"]) for i in out}) == len(out), "two creative Shorts share a slot"
    return out


def laltain(eps):
    titles = {v["schedule_at"][:10]: v["title"].replace("#Shorts", "").strip() for v in eps.values() if v["kind"] == "short" and v["id"] != "short001"}
    heads = {x["id"]: titles[x["date"]] for x in load("src/laltain_shorts.json", [])}
    media = load("src/laltain_media.json", {})
    out, seen = [], set()

    def item(fid, hook, body, ask, ep, tags, nb, cta, full=False):
        e = eps[ep]
        ai = LALTAIN_AI
        return {"id": fid, "channel": "laltain", "branch": media.get(fid), "file": f"{fid}.mp4", "not_before": nb, "key": hook,
                **({"platforms": ["instagram"]} if full else {}),
                "facebook": {"caption": f"{hook}\n\n{body}\n\n🏮 {cta.replace('@LaltainKahaniyanHQ', LALTAIN_YT)}\n{ai}\n\n{tags}",
                             "comment": f"{ask} 👇" + (f"\n\nपूरी कहानी यहाँ देखिए: https://youtu.be/{e['video_id']}" if fid not in TEASERS else f"\n\nहर रविवार नई कहानी: {LALTAIN_YT}")},
                "instagram": {"caption": f"{hook}\n\n{body}\n\n🏮 {cta}\n{ai}\n\n{tags} #Reels",
                              "comment": f"{ask} 💬 हर रविवार नई कहानी, YouTube पर @LaltainKahaniyanHQ"}}

    rows = list(table("laltain"))
    for i, (fid, body, ask, ep) in enumerate(rows):
        hook = heads[fid]
        nb = eps[ep]["schedule_at"]
        cta = "पूरी कहानी YouTube पर: @LaltainKahaniyanHQ"
        if fid in TEASERS:
            nb, day = TEASERS[fid]
            cta = f"पूरी कहानी रविवार, {day}, रात 8 बजे YouTube पर: @LaltainKahaniyanHQ"
        out.append(item(fid, hook, body, ask, ep, "#HindiKahani #EmotionalStory #LaltainKahaniyan", nb, cta))
        seen.add(fid)
        if i + 1 == len(rows) or rows[i + 1][3] != ep:   # after the last Short of a story: the whole story
            fid2, name, b2, a2 = FULL[ep]
            out.append(item(fid2, f"{name} | पूरी कहानी", b2, a2, ep, "#HindiKahani #EmotionalStory #LaltainKahaniyan",
                            eps[ep]["schedule_at"], "ऐसी और कहानियाँ YouTube पर: @LaltainKahaniyanHQ", full=True))
    return out


def main():
    j = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))
    shorts = {s["id"]: s for s in j("ytq/shorts.json")}
    cuts = load("src/cuts.json")
    q = laltain({v["id"]: v for v in j("laltain/queue.json")})
    longs = {chan: [v for v in j(f"{chan}/queue.json") if v["kind"] == "long"] for chan in ("sleepy", "lamplight")}
    q += creative(shorts)
    for chan in longs:
        q += english(chan, shorts, longs[chan], cuts)
    ids, keys = [i["id"] for i in q], [(i["channel"], i["key"]) for i in q]
    assert len(ids) == len(set(ids)) and len(keys) == len(set(keys)), "a video or a hook is in the list twice"
    for i in q:
        for p in ("facebook", "instagram"):
            cap = i[p]["caption"]
            assert cap.count("#") <= 5 and len(cap) < 2100, (i["id"], p)
            assert ("http" not in cap) if p == "instagram" else (cap.count("https://www.youtube.com/@") == 1), (i["id"], p)
        assert "http" not in i["instagram"]["comment"], i["id"]
    save("queue.json", q)
    for c in ("laltain", "sleepy", "lamplight"):
        n = [i for i in q if i["channel"] == c]
        print(c, len(n), "videos,", sum("instagram" in i.get("platforms", ["instagram"]) for i in n), "for Instagram,",
              sum("facebook" in i.get("platforms", ["facebook"]) for i in n), "for Facebook")


if __name__ == "__main__":
    main()
