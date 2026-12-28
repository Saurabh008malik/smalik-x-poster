# Creative Shorts (The Sleepy Biographer + Lamplight Scripture), since 28 Dec 2026

His plan, 28 Dec: from 28 Dec to 3 Jan (New York dates) both daily Shorts of each channel are creative ones. The Shorts cut from the long
videos stay in `ytq/shorts.json` as `"reserve": true`. They go out only on a day with no creative Short, or when a creative
one missed its slot. After the week he decides whether they come back.

## What a creative Short is
- One idea from the long video, drawn and animated from zero in code. No clip, photo or picture from the long video.
- 32 to 46 seconds. The object or person and the question are on screen in the first frame, and the first words name it.
- Every Short has its own look, world, opening, music and colours (stained glass, embroidery, linocut, papercut, sand...).
  Never reuse a scene file as a template: YouTube bars interchangeable videos (Help 1311392).
- Every fact is read at a source first. Bible text from the World English Bible. Say "may", "nobody knows" when that is true.
- Ends by sending viewers to the video link just above the title (the Related video), with a small cue at the lower left.

## How
- Engine backup: project folder `creative-shorts/engine/studio.tgz` (Node + @napi-rs/canvas scenes, Kokoro voice, own music
  and sounds, ffmpeg). `voice.py`, `render.js`, `audio.py`, `qc.sh`. Costs nothing: no vidIQ credits.
- `creative/meta.py` holds titles, dates and texts and writes them into the queue. Videos sit on `feed-shorts-creative-*`.
- `ytq/ytq.py` uploads them ahead (private + YouTube's own schedule time, AI label on). Then set **Related video** in Studio.
- Slots: 01:30 UTC (8:30 PM New York) and 19:30 UTC (7:30 PM London). A Short whose long video is not public yet waits.
- To change a date: edit `creative/meta.py` and the item's `publish_after` in `ytq/shorts.json`; the next run moves it on YouTube
  (`scheduled_for` shows what YouTube has). A 404 on the file means its branch is not pushed yet: the run waits, no attempt is lost.
