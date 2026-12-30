# Story channels on Facebook and Instagram (25 Dec 2026)

Laltain Kahaniyan, The Sleepy Biographer, Lamplight Scripture. Shorts first; every post points to the YouTube channel.

**Switches:** `story/config.json`. A page posts only when its switch is `true` and `start` has a date. Way back: switch to `false`.

**Rules built in** (Meta's own pages, read 25 Dec 2026)
- 2 posts a day per account (Laltain 1, few Shorts ready), one more from day 15 only without any complaint from Meta and with a week of videos ready.
  Meta's limits are far higher (Facebook 30 reels, Instagram 100 posts in 24 h by API), but its creator guide says a few a
  week for beginners and up to 2-3 a day later, and it cuts the reach of repeated and near-copied videos.
- Facebook reels by API: 3 to 90 seconds. Instagram reels: up to 15 minutes and 300 MB.
- AI label (`is_ai_generated`) always on, plus one line in the caption. At most 5 hashtags, no links in captions.
- A slot that passed is cancelled, never made up. The same video never goes out twice (state.json + the page's own list).
- "Slow down / spam / blocked" from Meta = that page rests 7 days by itself (status/health.md says so).

**Files:** `src/*.tsv` captions and questions, `build_queue.py` makes `queue.json`, `poster.py` posts, `endcard.py` swaps the
YouTube end card for a page end card, `test_story.py` pretend runs. Key: secret `STORY_META_TOKEN` (check: workflow action `check`).

**Creative week (his ask, 28 Dec 2026):** from the 28 Dec 4 PM New York slot to 3 Jan (New York dates) both daily posts of Sleepy and
Lamplight are the new animated Shorts of `creative/`, the same day as on YouTube. Each has its own `slot` in `src/creative.tsv`
(`day|time`, New York). **31 Dec 2026, his word:** trimmed Shorts are over here too: the 54 left were
taken out (files still on feed-shorts-lamplight-10..18, sleepy-11..18, unused). Add no trimmed Short again; from 5 Jan only new creative ones. Missed creative ones go out first after that. The last spoken line ("just above this title") only fits
YouTube, so `creative.py` ends the
video before it, adds the page end card, and the finished files wait on `story-media-creative-*` branches (`src/creative_media.json`).
**More creative Shorts:** lines in `src/creative.tsv`, cut times in `cuts.json`, run `creative.py`, push the files, list them in
`creative_media.json`, run `build_queue.py`. Warm Mug Radio has no Page or Instagram.

**New videos (whoever makes the next episode or long video):**
1. English Shorts: keep them in the `feed-shorts-*` branch, add a line to `src/<channel>.tsv` and the cut time (pause after the
   last story sentence, before the YouTube end part) to `src/cuts.json`, then run `build_queue.py`.
2. Laltain Shorts: end text "पूरी कहानी YouTube पर @LaltainKahaniyanHQ", put them in a `story-media-laltain-N` branch and in `src/laltain_media.json`.
3. Long videos: BEFORE the big file is cleared after the YouTube upload, cut the pieces with `story/cut.py`
   (Instagram up to 3 minutes, Facebook up to 90 seconds; each from a different chapter than the Shorts, so nothing is a near-copy).
4. Full stories over 90 seconds go to Instagram only: the Facebook call for longer videos has no documented AI label.
