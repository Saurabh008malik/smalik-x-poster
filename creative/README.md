# Creative Shorts (The Sleepy Biographer + Lamplight Scripture), since 28 Dec 2026

**His word, 31 Dec 2026: this method stays for good.** Two new creative Shorts a day on each channel (as far as usage allows), quality
first, YouTube's repetition rules first. Shorts cut from the long videos are cancelled: never cut, queue or upload one again. The 61
that were left carry `"cancelled"` in `ytq/shorts.json` and never go out. A slot with no creative Short stays empty.
Before a new batch, read the monthly review (1st of each month: own views and how many stay, competitors, trend, audio people like)
and choose ideas and sound from it.

## What a creative Short is
- One idea from the long video. **From the 5 Jan 2027 batch (his word, 31 Dec):** build it mostly from the most animated part of the long
  video, or the part watched the most (retention in Studio). Never a plain trim: new hook, new edit, own music, extra drawing in code.
  (The first 33 were drawn from zero, with nothing taken from the long video.)
- 32 to 46 seconds. The object or person and the question are on screen in the first frame, and the first words name it.
- Every Short has its own look, world, opening, music and colours (stained glass, embroidery, linocut, papercut, sand...).
  Never reuse a scene file as a template: YouTube bars interchangeable videos (Help 1311392).
- Every fact is read at a source first. Bible text from the World English Bible. Say "may", "nobody knows" when that is true.
  Fact rule (Saurabh, 31 Dec 2026, every long video and Short, religious ones above all): check every fact at a reliable source BEFORE writing the script and again before narration. No fake facts, no misreading or misquoting a scripture, a festival or a tradition, nothing presented as fact that only a later legend says. If a claim can't be confirmed, cut it or say plainly that it is uncertain. Never upload a video or Short with a fact that hasn't been checked; this needs no permission from him, it is always part of the work. Scripture lines: check book, chapter and verse against the World English Bible text before rendering.
- Ends by sending viewers to the video link just above the title (the Related video), with a small cue at the lower left.

## How
- Engine backup: project folder `creative-shorts/engine/studio.tgz` (Node + @napi-rs/canvas scenes, Kokoro voice, own music
  and sounds, ffmpeg). `voice.py`, `render.js`, `audio.py`, `qc.sh`. Costs nothing: no vidIQ credits.
- `creative/meta.py` holds titles, dates and texts and writes them into the queue. Videos sit on `feed-shorts-creative-*`.
- `ytq/ytq.py` uploads them ahead (private + YouTube's own schedule time, AI label on). Then set **Related video** in Studio.
- Slots: 01:30 UTC (8:30 PM New York) and 19:30 UTC (7:30 PM London). A Short whose long video is not public yet waits.
- To change a date: edit `creative/meta.py` and the item's `publish_after` in `ytq/shorts.json`; the next run moves it on YouTube
  (`scheduled_for` shows what YouTube has). A 404 on the file means its branch is not pushed yet: the run waits, no attempt is lost.

## Correcting a Short that is already scheduled (31 Dec 2026)
Put the corrected file on a feed branch, change title/description in `ytq/shorts.json`, add `"fix": "new"` (new file) or `"fix": "text"`,
push, then run `repeat-check.yml` with what = short and the ids as channels (`tools/replace_short.py`). The old one leaves its schedule
first and stays private as "OLD VERSION, keep private: ...". Facebook/Instagram: new file on a `story-media-creative-<n>` branch, then
creative_media.json, cuts.json, creative.tsv, `story/build_queue.py`. Set the Related video again on the new video id.
Scene and narration files of the three corrected Shorts (c13, c15, c16) are in the engine backup.
