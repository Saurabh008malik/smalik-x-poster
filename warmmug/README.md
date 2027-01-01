# ☕ Warm Mug Radio (music channel)

Separate from the cricket and money pages. **Free plan** (no paid music tools):
- **Shorts** (40 s, vertical) on **Mon, Wed, Fri, Sun ~6 AM IST** - `shorts.py`, `warmmug-shorts.yml`
- **Full mix** checked on **Tue & Sat ~6 AM IST** - posts only when 12+ min of new music is waiting
  (about once a month on the free plan) - `build.py`, `warmmug-publish.yml`
- **New music**: a monthly Claude task makes ~6 tracks with vidIQ's free credits and adds them to `inbox.json`.
  Each track gives one mix slot and up to 3 Shorts.

## How it works
1. Claude adds finished tracks to `inbox.json` (name + download link). Only royalty-free / commercially
   licensed music goes in: vidIQ music, or Suno songs made on a **paid** Suno plan.
2. `warmmug-publish.yml` takes up to 60 min of new tracks, crossfades them, levels the volume, draws a cozy
   window scene + thumbnail (`art.py`), renders the video and uploads it with the next title from `titles.txt`,
   a tracklist with chapters, and YouTube's "altered or synthetic content" flag switched on.
3. Posted mixes are logged in `published.json`; their tracks are never reused.
4. If less than 12 min of new music is waiting, nothing is posted that day.

## One-time setup (phone is fine) - Apps Script route (no Google Cloud, no card)
1. script.google.com → New project → paste `appsscript.gs` → Services (+) → YouTube Data API v3 → Add.
2. Run `testConnection` once → allow access → pick the **Warm Mug Radio** channel.
3. Deploy → New deployment → Web app → Execute as **Me**, access **Anyone** → copy the web app URL.
4. GitHub secret `WARMMUG_HOOK` = `<web app URL>?k=<KEY from appsscript.gs>`.
The script refuses to post to any channel whose name isn't Warm Mug Radio.

## Alternative setup - own Google Cloud OAuth client
1. Google Cloud: project → enable **YouTube Data API v3** → OAuth consent screen (External, then **Publish app**)
   → Credentials → OAuth client ID → type **TVs and Limited Input devices**. Put the client ID and secret in
   `oauth_client.json` as `{"client_id": "...", "client_secret": "..."}`.
2. Actions → **Warm Mug Radio - connect YouTube (one time)** → Run → open the run's Summary for the code →
   google.com/device → choose the **Warm Mug Radio** channel → Allow.
3. Test: Actions → **Warm Mug Radio - build and post a mix** → mode `preview` → download the video from Artifacts.

The saved login (`secret/yt_token.enc`) is encrypted with the `CLAUDE_CODE_OAUTH_TOKEN` secret.
If that secret is ever renewed, run the connect workflow again.

## 30-day plan (policy first)

`plan.json` lists the themed mixes and their dates (IST). The 6 AM money job only starts a mix build on a date listed there,
and `build.py` only uses the tracks tagged with that mix in `inbox.json` (`"mix": "<name>"`). Rules that never change:
YouTube guidelines first (no mass-produced or repetitive uploads), AI-music disclosure on, one original title/art/notes per mix,
no track reused across mixes, no claims the audio does not back up. Add a new date to `plan.json` only with new tracks and a new theme.

## Animated Shorts from 30 Nov 2026
`warmmug/anim.py` (called by shorts.py, falls back to the old slow zoom on any error): slow push-in, theme particles (rain, snow, leaves, stars, morning dust), a music-reactive equaliser built from the excerpt itself, the window glow breathing with the bass, and a 4 s end card ("Full mix on the channel", arrow up to the related-video link above the title). First comments now point to that link (links in Shorts comments are not clickable). The laptop-first task sets each Short's Related video to the matching long mix in Studio.

## Creative Shorts, since 28 Dec 2026 (2 a day)
Fourteen drawn-from-zero animated Shorts (18 to 22 s, seamless loop), each with its own scene and idea, moved by the real beats and notes of one of the channel's own tracks. No template and no reused file.
- `creative.json`: the list (slot in IST, title, description, comment, matching long mix, video id, `scheduled`).
- `creative.py`: `upload` sends ready files from branch `wm-creative` as unlisted with the first comment; `cover <day>` tells the old daily job whether both slots are already filled.
- `warmmug-creative.yml`: timers at each slot (`creative.py due`) post a ready Short that nobody uploaded before, public, so a closed laptop never costs a post; only its Related video is then left. Also started by hand with the ids to upload. Slot time and Related video are then set in YouTube Studio; `scheduled: true` is written only after Studio shows it.
- `warmmug-shorts.yml` (old 40 s Shorts): switched off for good on 31 Dec 2026 (Saurabh). It never posts any more; the channel gets only creative Shorts.

## Never upload the same video twice (28 Dec 2026)
Cause of the five double Shorts (27 Nov, 8 and 11 Dec): two upload runs in a row, the second worked from an old copy of the list and
posted the same file minutes later. Closed 23 Dec (every run now takes the newest list). Since 28 Dec every uploader also asks the
channel itself right before an upload (`tools/repeat_check.py`): same title, same file or same music cut = nothing is uploaded, the
item is parked with `repeat_of`, a warning shows, the next item takes the slot. Replacing a video on purpose: `"replaces": "<old id>"`.
Look for repeats: workflow `repeat-check.yml` (scan / test; changes nothing). Uploads by laptop or vidIQ do not pass this check:
first search the channel's list in Studio for the title, the number and the file name, and skip the upload if it is there.
Automatic Shorts: each line in `HOOKS` (shorts.py) is used once only; add new lines before they run out.

## Copyright claims (28 Dec 2026, Saurabh: change the claimed part without asking, now and in future)
- After every upload, long video or Short, and before it goes public: open the channel's Content list in Studio (his Chrome) and read
  the Notices column. "Potential earning limitation" or "Copyright" means a claim: open it, note the time, picture or sound, claimant.
- Then replace that part with something we may use (public domain with a clear source, or our own) while the video is still private.
  Long videos: rebuild only the claimed picture slots, everything else stays frame for frame, then swap with `tools/replace_video.py`
  (its first lines say how). The old version stays private, never deleted, and the two can never both be public.
- A free old painting can still be claimed when a film shows the same one (Henry VIII by Holbein, Caravaggio's Conversion of Paul:
  claimant "LDS"). Prefer less famous pictures, old prints, or our own drawings.
- Disputes, counter-notices and every statement or box in YouTube's claim forms are Saurabh's. Never tick or send one.
