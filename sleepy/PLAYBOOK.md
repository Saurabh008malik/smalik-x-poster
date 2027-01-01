# The Sleepy Biographer: production playbook (how video 1, Benjamin Franklin, was made)

Repeat these steps for every video. Update this file when something improves. Owner: Saurabh. Channel: The Sleepy Biographer (@TheSleepyBiographerHQ, ID UClAFUvhMXPSbgGRavFb1T9w, account saurabh.malik008@gmail.com).

## Rules that never change
1. YouTube policy first: original script every time, AI voice disclosed, "Altered or synthetic content" = Yes, not made for kids, public-domain images only, no invented quotes, no copyrighted music (the fire bed is synthesized by us).
2. Saurabh does passwords, OTPs, OAuth "Allow" clicks and pasting secrets himself. Claude pauses and asks.
3. Short, warm, direct updates. Browser work in his main Chrome. Never use the name Pradeep Raj.
4. Long videos only (about 2 hours, 2 a week: Tue and Fri). Shorts: since 13 Nov 2026 the limit is 1 Short per channel per day (policy first; was 3) cut from the best moments of the long videos, each pointing to its long video (see ytq/ and the ytq workflow). Earlier vidIQ check (Nov 9): Shorts were only 0.2 to 8% of views at similar channels, so watch the Results log and drop them if they bring no long-video views.
5. Repeat what works: after each video, read the numbers and copy the winning pattern (see step 12).

## Pipeline (about 4 to 5 hours of compute per video)
1. **Pick the topic with data.** vidIQ keyword research and outliers (credits: vidiq_keyword_research, vidiq_outliers, vidiq_youtube_search). Prefer a famous person, well documented, with proven sleep-biography videos of 1.5 to 3 hours that got 100K+ views. Score the title with vidiq_score_title. Franklin title: "Benjamin Franklin: The Printer Who Lit Up the World | Biography for Sleep".
2. **Study the proven videos** (vidiq_video_watch is 25 credits, async; poll with vidiq_job_poll; or transcripts). What worked: deep British male RP voice at 90 to 115 words per minute, quiet fireplace bed, warm painterly images with slow zoom, chapters.
3. **Research brief** (brief.md): 12 chapters, timeline, primary and reliable sources (autobiography on Gutenberg, Founders Online, national archives or museums, Britannica), plus a "facts to treat with care" list. Claude's shell cannot reach most sites, so use WebSearch and WebFetch; many sites (youtube.com, wikipedia.org) are blocked in WebFetch, so search for other sources.
4. **Write the script in 12 chapters** (script/ch01.txt to ch12.txt): each about 800 to 1,250 words, "## Chapter N: Title", plain paragraphs, no markdown, no lists. Calm, simple sentences, soft hand-off at the end of each chapter, chapter 12 ends with a gentle goodnight. Numbers and dates spelled out in words ("seventeen hundred and fifty-two"). Frame imagined scenes as imagined. Include honest shadows (for Franklin: slavery, William, the Cockpit). Total about 12,500 words gives about 1 h 55 min.
5. **Fact-check every chapter** against sources and fix before narration. Fact rule (Saurabh, 31 Dec 2026, every long video and Short, religious ones above all): check every fact at a reliable source BEFORE writing the script and again before narration. No fake facts, no misreading or misquoting a scripture, a festival or a tradition, nothing presented as fact that only a later legend says. If a claim can't be confirmed, cut it or say plainly that it is uncertain. Never upload a video or Short with a fact that hasn't been checked; this needs no permission from him, it is always part of the work. Religious topics: quote scripture only from the public-domain text named in the channel rules, give book, chapter and verse, and keep teaching and interpretation clearly separate from what the text says. Typical catches: wrong month or year, anecdotes whose source is a later account ("according to the best-known account"), claims about people nobody documented, invented details (a cat by the fire). No direct quotes except a few short lines from the subject's own public-domain writing, and never fabricated quotes.
6. **Narration** (free, open source): Kokoro TTS via `kokoro_onnx` (files in /home/claude/tts: kokoro-v1.0.onnx, voices-v1.0.bin). Voice `bm_george`, speed 0.74, `lang="en-gb"`. Script: /home/claude/franklin/narrate.py renders sentence by sentence, 1.0 s pause after sentences, 1.6 s after paragraphs, 2.5 s before chapter headings; lines starting `[NARRATOR` are skipped. Render with render_all.py in two parallel processes (odd and even chapters): about 10 to 12 minutes per chapter, about 65 minutes total on 2 cores. Result about 110 wpm.
7. **Images.** The sandbox cannot reach Wikimedia, LoC or the Met. Use Saurabh's Chrome (claude-in-chrome tools): open commons.wikimedia.org, then run JS that searches the Commons API (origin=*), keeps only Public domain, CC0 and "No restrictions" files at least 1000 px wide, fetches 1280 px thumbnails, builds ONE zip in the page (store-only zip writer) and downloads it once to Downloads (Chrome blocks multiple automatic downloads, so never download 90 files one by one). Stage the zip into the sandbox with device_stage_files and unzip into /home/claude/franklin/img. The zip contains sources.json (title, page URL, licence, artist) which feeds the description credits. Make contact sheets (Pillow) to choose and map about 6 to 16 images per chapter (CH_IMGS in assemble.py).
8. **Audio mix** (assemble.py audio): 6 s lead, all chapters, 10 s tail; synthesized fire bed (fire.py, our own, copyright free) at 0.05 under the voice at 0.9, loudnorm I=-20 LUFS, AAC 192k. Saves timeline.json with chapter durations (used for the description timestamps).
9. **Video** (assemble.py video): 1920x1080, 24 fps. Each image is composed once at 2400x1350 (blurred dark background, warm sepia grade, soft shadow, vignette), then a slow zoompan (12 fps then 24 fps, about 52 seconds per image, alternating zoom in, pan, zoom out, closer detail for repeats), fade through black 1.5 s per clip. Title card for the first 6 s. Rendered in 2 parallel ffmpeg workers (preset veryfast, crf 24); concat and mux with the audio, faststart. About 40 to 60 minutes. Check the output with ffprobe (duration equals audio) and view 3 frames.
10. **Thumbnail** (1280x720): Pillow, dark warm background, big serif name, "BIOGRAPHY FOR SLEEP", subject portrait on the right with soft edge (thumb_franklin.jpg is the template). Canva Pro is available if a polish pass is wanted.
11. **Metadata and delivery.** Title (vidIQ-scored), description (what the video is, AI-narration disclosure, chapter timestamps from timeline.json, image and text sources, "not medical advice"), 15 to 20 tags, first comment text (question to the audience plus a gentle "like and subscribe to stay"), playlist, "Altered or synthetic content = Yes", category Education, not made for kids. Put video.mp4, thumbnail.jpg and metadata.txt in Saurabh's Downloads (franklin-ready style folder), and he uploads in Studio (or hand it to the auto-upload, see Auto-upload below).
12. **Learn and repeat.** 48 hours and 7 days after each upload: read views, average view duration, retention and impressions CTR (YouTube Studio, vidIQ video stats). Keep a Results log in Notion. Copy the patterns of the best video: topic type, title formula, thumbnail layout, chapter length, voice speed. Drop what underperforms.

## Tools used
Claude (research, script, fact-check, assembly, orchestration), vidIQ (keywords, competitors, title scores), Kokoro TTS (free voice), ffmpeg, Python with Pillow and numpy, Wikimedia Commons and other public-domain archives (through Saurabh's Chrome), YouTube Studio (Chrome), Notion (blueprint, playbook, results log), GitHub Actions plus an Apps Script (optional auto-upload), Canva (optional thumbnail polish). Not used: Gemini, CapCut.

## Auto-upload (built and tested Nov 9 2026): how a finished video reaches YouTube
The cloud workspace cannot reach YouTube/Google, and GitHub releases, other repos and the file_upload browser tool (10 MB limit) are blocked or too small. What works:
1. `python3 /home/claude/franklin/handover.py <video.mp4> <thumb.jpg> <metadata.txt> <id> <schedule_at_UTC>` splits the video in 90 MB parts, pushes them to a temporary branch `feed-<id>` of the repo Saurabh008malik/smalik-x-poster (about 10 s per 90 MB), adds the item to sleepy/queue.json on main, with the title, description, tags, first comment taken from metadata.txt.
2. Workflow `sleepy-publish.yml` (every 30 min or dispatched with `gh api -X POST repos/Saurabh008malik/smalik-x-poster/actions/workflows/sleepy-publish.yml/dispatches -f ref=main -f 'inputs[action]=publish'`) joins the parts, checks the sha256, asks the Apps Script hook for a 1-hour token (only for The Sleepy Biographer), uploads as PRIVATE with `publishAt` = schedule_at (YouTube makes it public by itself), sets the thumbnail, synthetic-content flag, first comment, then deletes the parts branch.
3. Tested: whoami, token, and a real 5-second unlisted upload that stayed unlisted (so the API project is not locked) and was deleted again (workflow input `uploadtest`).
4. Not possible through the API: pinning the first comment (do it by hand in Studio) and adding to a playlist unless the playlist title matches (the item "playlist" field).
5. Schedule rule from the Notion blueprint: Tue and Fri about 7 pm US Eastern (Nov to Mar = 00:00 UTC next day; summer time = 23:00 UTC). Launch day Tue 17 Nov 2026: Franklin and Leonardo together; Victoria Fri 20 Nov.
Secret: SLEEPY_HOOK (GitHub). If the Apps Script web app is ever redeployed, the URL changes and the secret must be pasted again by Saurabh.

## Known gotchas
- Sandbox network allowlist: only package registries and GitHub; use Chrome for everything else.
- Chrome blocks repeated automatic downloads: build one zip.
- `sleep` over a few seconds is blocked: use Monitor or background until-loops.
- Apps Script editor: set code through `monaco.editor.getModels()[0].setValue(...)`; the manifest appears after ticking "Show appsscript.json" in Project Settings.
- GitHub secrets cannot be set from the sandbox; Saurabh pastes secrets himself.
- GitHub releases, new repos, branch deletion from the sandbox and large file_upload calls are blocked; deleting branches works only inside the Action (GITHUB_TOKEN).
- Ubuntu runner has no ffmpeg by default (apt-get install it where needed).
- WebFetch/shell cannot reach Google endpoints; only the Action and Saurabh's Chrome can.
- BUG caught on video 2: assemble.py cached canvases as /tmp/canvas_NNN.png, so a second video reused the first video's pictures (and its title card). Each video now has its own cache name (/tmp/ld_canvas_ for Leonardo). Always give the cache a per-video prefix, and ALWAYS look at 3 frames of the finished video before delivering.
- Narration, audio mix and video render all need the processor: run them one after the other. Background jobs are stopped after their time limit (2 h), so start long jobs in pieces.
- Temporary backups of finished videos can go to a branch backup-<name> (parts of 90 MB) in the repo; delete them later with the sleepy-publish workflow, action "cleanup".


## ytq (first comments + Shorts, both channels)
- ytq/ytq.py + .github/workflows/ytq.yml; queues ytq/comments.json and ytq/shorts.json. Secrets: SLEEPY_HOOK and LAMPLIGHT_HOOK (Apps Script web app URL + ?k=KEY).
- First comment is posted 60 min after the long video is really public. The API cannot pin: Saurabh pins it by hand in Studio.
- Shorts: 9:16, blurred background + full frame, burned captions, hook line, link to the long video in the description; one per chapter; files wait on temporary feed-shorts-* branches that the workflow deletes when finished.
- Every Short also gets a first comment from the channel with the full-video link (posted right after the Short goes public; retried on later runs if YouTube is not ready; fields comment_done/comment_attempts in ytq/shorts.json).
- Policy: altered/synthetic flag ON, not made for kids, max 1 Short per channel per UTC day (13 Nov 2026: cut from 3 because of the July 2026 repetitive-content policy); use varied passages, hooks and titles (repetitive template content is a risk).
- Run `python ytq/ytq.py whoami` (workflow input action=whoami) after any redeploy of a hook.

## Upgrade 27 Nov 2026 (approved by Saurabh): animation + poster-quality thumbnails, no paid AI video
Applies to The Sleepy Biographer AND Lamplight Scripture, from the next video made.
- **Animated segments with HyperFrames** (skill `hyperframes-video`, free, renders in the cloud workspace; about 3 min of compute per 6 s at 1080p vertical, so plan about 1 to 2 h of render for the animation): an animated title/hook for the first 20 to 40 seconds, an animated chapter card at each chapter start (6 to 8 s, e.g. "CHAPTER FOUR / The Road to Bethlehem"), 1 to 3 journey maps or timelines per video where the story moves (label routes "one likely path" when the source does not record it), and scripture/quote cards. Total about 3 to 5 minutes of animation per video. Sample: Lamplight chapter card + Nazareth to Bethlehem map (sent 27 Nov).
- Keep the calm look: warm dark palette, serif titles (Gloock / Crimson Pro / Instrument Serif), slow eases, no flashes. Sleep viewers must not be jolted.
- Livelier picture sections (free): add very subtle drifting dust, candle glow and film grain over the slow-zoom images.
- **Thumbnails**: design with the `poster-canvas-design` method (bold modern type, one focal image, strong contrast, 3 to 5 words max), still public-domain art. Make 2 variants and use YouTube "Test & compare" when available.
- Paid AI video (moving realistic scenes like Scripture Rebuilt) is on hold until there is a budget; later idea: a 30 to 45 min non-sleep story documentary on Lamplight with an animated hook.

### How the 27 Nov upgrade was done on video 8 (Marie Antoinette, 27 Nov 2026)
- Animations rendered without HyperFrames, with a small free Python renderer (sleepy/tools/marie/anim.py + maps.py, Pillow + numpy piped to ffmpeg): 24 s animated title over a blurred portrait, 7 s chapter cards (CHAPTER N / title, gold rule drawing out), 12 s quote cards (only the subject's own public-domain words, translated, or a clearly labelled myth), 20 s journey maps (route drawn slowly, "route simplified"), drifting dust motes and light grain on every card. About 3 min of animation, about 20 min of compute.
- assemble_ma.py = Lamplight assemble2 (full-frame pictures) + anim_events.json: animations are placed at chapter starts and at the matching paragraph (time estimated from text length), picture slots fill the gaps.
- Fonts: Gloock, Crimson Pro (Google Fonts, from github.com/google/fonts). Thumbnails: thumb.py, two variants (A name + portrait, B myth question), for Test & compare.

## Upgrade 30 Nov 2026 (asked by Saurabh): animated Shorts with fresh HD images + clickable long-video link
Applies to The Sleepy Biographer AND Lamplight Scripture Shorts from now on (and to Warm Mug Radio, see warmmug/README.md).
- **Renderer: `tools/anim_short.py spec.json out.mp4`** (free: Pillow + numpy + ffmpeg, about 2 min per 60 s Short). Full-screen HD pictures with eased Ken Burns and crossfades, hook built word by word, channel chip, progress bar, kinetic captions (the spoken word lights up gold), dust + grain, animated end card ("Full story", arrow up to the related-video link, long video name, Subscribe). Spec: channel, hook, text, images (4-6), long_title, voice/speed. The spoken end line now says the full story is just above the title.
- **Pictures: FRESH for every Short, never the same files as the long video.** Fetch a separate asset set per Short with the fetch-assets workflow (name `<slug>_short_<n>`, `min_width` 1500, `thumb` 2400, 4-6 queries about that Short's exact moment: the document, the place, the people, period engravings/newspapers). Drop any file whose Commons title is in the long video's `image_sources.json`. Public domain / CC0 / "No restrictions" only. Anything under 1500 px on the short side: upscale x4 with OpenCV EDSR (opencv-contrib 4.10 + EDSR_x4.pb from github.com/Saafke/EDSR_Tensorflow) before use. Look at a contact sheet and use only clear, relevant pictures.
- **Engagement**: hook = a question or surprising fact from that moment (max ~8 words); one story beat, 45-75 s; captions inside the Shorts safe zone; vary hooks/titles (repetitive-content policy).
- **Queue**: add `"format": "anim-v3"` to the item in ytq/shorts.json (the publish step then skips the old 27 Nov top overlay). A Short can sit on a feed-shorts-* branch as before or on main as `"file_main": "ytq/anim/<file>.mp4"` (this sandbox can only push to main).
- **Long-video link (links in Shorts comments and descriptions are NOT clickable, YouTube rule since 2023):** the only clickable way is YouTube's **Related video** on each Short (Studio web > Content > Shorts > the Short > Related video > pick the long video > Save; needs advanced features; not in the API). The laptop-first scheduled task sets it on every public Short that lacks it and marks `"related_done": true`. The Short's first comment now says "tap the video link just above this Short's title" and names the long video (ytq.short_comment_text).
- **Remake the queue gradually**: each production run remakes up to 4 already-queued Shorts (earliest first, only ones publishing 2+ days later) in the new format; nothing else in the queue changes.
- **Long videos (when possible, no extra cost):** more variety and sharper pictures: at least 1500 px source (EDSR upscale otherwise), a new picture every 25-45 s instead of ~52 s, no picture repeated within a chapter, prefer engravings/paintings/documents from the exact period and place; keep the calm 27 Nov animation set.

### Notes from video 9 (Elizabeth I, 30 Nov 2026)
- Pictures: 4 fetch-assets sets (eliz1-4, ~230 files, min_width 1500, thumb 2400), 158 used, 18-23 per chapter, none repeated inside a chapter; assemble_ma.py now picks a slot per chapter = chapter length / pictures, clamped to 30-45 s (sleepy/tools/elizabeth/).
- Narration starts while the script is still being written: worker.py waits for chNN.ok, so write and fact-check chapter by chapter and touch the .ok file only after the fixes (don't chain the touch after a heredoc that may fail).
- tools/anim_short.py wrote ~300 MB per Short at crf 19 (dust + grain do not compress); it now caps video at 5 Mbps (about 40 MB per Short).
- 2.4 GB long video: push the backup branch in groups of 7 parts (one push per ~630 MB).
- Lamplight Shorts lamplight-11..24 (v1/v2) have no stored spec, so they cannot be remade with the same text; remake the sleepy ones and v3+ instead.

### Notes from video 10 (Beethoven, 2 Dec 2026)
- Fresh container: Kokoro files come from the kokoro-onnx GitHub release (thewh1teagle/kokoro-onnx, model-files-v1.0) and EDSR_x4.pb from raw.githubusercontent.com; github.com/google/fonts is NOT reachable from a scheduled run, so Gloock and Crimson Pro are taken from npm (@fontsource/gloock, @fontsource/crimson-pro, latin-400 woff2) and converted to .ttf with fontTools (pip fonttools brotli).
- Commons search terms give mixed results; category jobs in the fetch-assets config ({"category": "Portraits of Ludwig van Beethoven", ...}) were much better (bee5: 121 pictures). Several Commons "jpg" files are really PNG with huge text chunks: re-save every picture as real JPEG before use (PngImagePlugin.MAX_TEXT_CHUNK).
- Handwritten letters/manuscripts behind Short captions are unreadable: tone them down first (contrast 0.4 + sepia colorize) before anim_short.py.
- ytq/shorts.json and ytq/comments.json use indent=2; status/yt-buffer.json uses indent=1. Keep the file's own indent when rewriting JSON.

### Notes from video 18 (Tesla, 1 Jan 2027)
- fetch-assets: run ONE set at a time. Six sets in parallel got HTTP 429 on almost every picture and all timed out at 60 min (lost). One set at a time with thumb 1920 gave 0-2 errors (about 20-35 min per set of 40-60 pictures). Keep each set to about 10 queries.
- EDSR x4 takes about 3 min per picture on 2 cores (too slow for 130 pictures). Used OpenCV FSRCNN x2 (FSRCNN_x2.pb from raw.githubusercontent.com/Saafke/FSRCNN_Tensorflow, about 1 s per picture) for pictures under 1500 px (tools/tesla/prep.py).
- Clip names now carry the picture and length (assemble_ma.clip_name), so chapters can be rendered as soon as their pictures are final (renderch.py N ...). Never start a second render while a killed one's ffmpeg may still be writing: two writers on the same .tmp file made 2 corrupt clips (found by decoding every clip).
- Look at every picture on one contact sheet before the final render: search results included a nude mythological painting, a random lady's portrait and modern hotel-room photos.

## Upgrade 25 Dec 2026: make each video clearly different (long videos with a slot AFTER 6 Jan 2027 only)
Applies to The Sleepy Biographer; lamplight/README.md has the matching section for Lamplight Scripture. Do not touch any video, Short, thumbnail or queue item that is already made, queued or scheduled.

**Why**
- YouTube's rule (Help, answer 1311392, "Generic or repetitive content"): content that looks like it is made with a template can't earn, including "AI-generated content made with generic or unoriginal templates, giving the impression of mass production". Reviewers may look at the main theme, the most-viewed and newest videos, and titles, thumbnails and descriptions.
- A claim by another channel, not a YouTube statement: Sleepy History Channel (75K subscribers, same kind of video) posted about a month before 25 Dec 2026 that YouTube disabled its monetization. Its post gives no reason.
- What we found in our own videos 12 to 16: every one opens with "welcome... let your shoulders drop... Tonight we are going to follow the life of...", runs birth to death in 12 chapters of about 12 minutes, and has the same thumbnail (brown background, name on the left, portrait on the right, "BIOGRAPHY FOR SLEEP" label).

**What stays exactly as it is:** voice and speed, slots, 2 long videos a week at most, 1 Short a day, length and chapter count in the job's brief, fact-checking, public-domain pictures, no invented quotes, AI disclosure on, calm pace with no jolts.

**Before writing: a half-page plan (`plan.md` in the video's folder)** that names the five choices below. None of them may be the same as in the video just before, and the shape and the thumbnail layout may not repeat within the last three videos of the channel.

1. **Shape** (what holds the 12 chapters together):
   - A. *A life in order* (the old way): at most one video in four.
   - B. *One night or one year*: start at the moment that decides everything, then go back and forward from it.
   - C. *Places*: each chapter is a room, a house or a town the person knew.
   - D. *Things*: each chapter starts from one real object, letter, notebook or picture.
   - E. *People around them*: each chapter is seen through one person who left a record.
   - F. *A normal day*: from morning to night in that time and place (for "daily life" topics).
2. **Opening** (first 60 to 90 seconds). Start inside the subject: a sound, a place, an object, a question. The welcome comes after that, in fresh words, one or two sentences. Don't use "let your shoulders drop", "Tonight we are going to follow" or "Our story begins in" again.
3. **Point of view.** Write one sentence that says what THIS video thinks about the person, and let the chapters build it. Example: "Galileo's real gift was patience, not genius." It must rest on the sources. Include one passage of 3 to 5 minutes on what historians still disagree about or what nobody knows, with the sources named in the narration.
4. **Chapter pattern.** Chapters don't all do the same job or run the same length: mix long story chapters with short ones (a letter, a walk, a list of small things in a room). No fixed closing line for chapters. Write a new goodnight each time that uses something from this story.
5. **Look.** Choose one colour mood that fits the subject (sea blue, snow, green garden, gold, night sky) for title, chapter cards and quote cards. Use one visual idea made for this video only (a map that grows, a page that fills with handwriting, a building going up), in place of the same card set every time.
   **Thumbnail**, one of: (1) portrait close up, name across the bottom; (2) a scene or place with a small figure; (3) one object, very large; (4) two people facing each other; (5) the old layout, portrait right and name left, at most one video in four. Keep the small channel name so people still recognise it.

**Title, description, first comment:** keep the person's name and the words people search ("for sleep", "fall asleep to"), but don't build every title as "Name: The ... | Biography for Sleep". Write the description's first two sentences and the first comment new each time.

**Check before upload:** put the new plan, opening, chapter list and thumbnail beside the last three videos. If someone could swap the names and not notice, change it. Then add one line to the log.

**Format log** (date | video | shape | point of view | colour | thumbnail layout)
- up to 6 Jan 2027 | videos 1 to 16 | A | none written down | brown | 5
- 26 Dec 2026 | video 17 Shackleton (slot 9 Jan 2027) | B (one night: 27 Oct 1915, back and forward) | his gift was care, not daring; twice he turned back | ice blue / snow, warm lamp accent | 2 (scene: Endurance in the ice, name across the bottom); B = night ship, 'Trapped in the Ice'. One-off visual: a drift map that grows (chapters 7, 9, 10, 11)
- 1 Jan 2027 | video 18 Nikola Tesla (slot 13 Jan 2027) | C (places: twelve places he knew, opening in the Budapest park, 1882) | his real workshop was his own mind; the same inward life that gave us AC left him alone | night violet / electric blue, silver spark accent | 1 (portrait close up, name across the bottom); B = (3) Wardenclyffe tower, 'the tower by the sea'. One-off visual: the current map (a line of light that lights each place like a lamp, at chapters 1, 5, 6, 9, 12). First 56 s all animation (31 Dec rule)

**To undo:** delete this section (or revert its commit). Nothing else depends on it.

## Facebook and Instagram pieces (25 Dec 2026)
Before the big video file is cleared after the YouTube upload: cut 2 or 3 pieces with `story/cut.py` (Instagram up to 3 minutes,
Facebook up to 90 seconds, from chapters the Shorts don't use), and add the new Shorts and pieces to `story/` as `story/README.md` says.

## Upgrade 28 Dec 2026 (his plan): creative Shorts, two a day
Read `creative/README.md` first. In short:
- Since 28 Dec both daily Shorts of The Sleepy Biographer are creative ones, drawn in code from zero. They are uploaded ahead
  (private, YouTube's own schedule), slots 01:30 and 19:30 UTC.
- **31 Dec 2026, his decision: the creative Shorts stay for good, and Shorts cut from the long videos are cancelled.** Never cut, queue or
  upload one again, also where older parts of this file say so. New batches follow the monthly review on the 1st (`creative/README.md`).
- This replaces "max 1 Short a day" above for creative Shorts only: each has its own idea, look, music and pictures.
- Related video is set by hand in Studio and can only point to a long video that is already public.

## Never upload the same video twice (28 Dec 2026)
Cause of the five double Shorts (27 Nov, 8 and 11 Dec): two upload runs in a row, the second worked from an old copy of the list and
posted the same file minutes later. Closed 23 Dec (every run now takes the newest list). Since 28 Dec every uploader also asks the
channel itself right before an upload (`tools/repeat_check.py`): same title, same file or same music cut = nothing is uploaded, the
item is parked with `repeat_of`, a warning shows, the next item takes the slot. Replacing a video on purpose: `"replaces": "<old id>"`.
Look for repeats: workflow `repeat-check.yml` (scan / test; changes nothing). Uploads by laptop or vidIQ do not pass this check:
first search the channel's list in Studio for the title, the number and the file name, and skip the upload if it is there.

## Copyright claims (28 Dec 2026, Saurabh: change the claimed part without asking, now and in future)
- After every upload, long video or Short, and before it goes public: open the channel's Content list in Studio (his Chrome) and read
  the Notices column. "Potential earning limitation" or "Copyright" means a claim: open it, note the time, picture or sound, claimant.
- Then replace that part with something we may use (public domain with a clear source, or our own) while the video is still private.
  Long videos: rebuild only the claimed picture slots, everything else stays frame for frame, then swap with `tools/replace_video.py`
  (its first lines say how). The old version stays private, never deleted, and the two can never both be public.
- A free old painting can still be claimed when a film shows the same one (Henry VIII by Holbein, Caravaggio's Conversion of Paul:
  claimant "LDS"). Prefer less famous pictures, old prints, or our own drawings.
- Disputes, counter-notices and every statement or box in YouTube's claim forms are Saurabh's. Never tick or send one.
