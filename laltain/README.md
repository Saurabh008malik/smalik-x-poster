# Laltain Kahaniyan (Hindi family stories), channel @LaltainKahaniyanHQ, account mob.backup.0008

- Plan: 1 long episode every Sunday 8 PM IST (14:30 UTC) + 1 Short a day 7 PM IST (13:30 UTC). Policy: original stories only,
  AI disclosure (containsSyntheticMedia) always on, never made for kids, Hindi metadata, category Film & Animation (1).
- Uploader: laltain/yt.py (copy of lamplight/yt.py, Hindi defaults) run by .github/workflows/laltain-publish.yml twice an hour.
  Items upload as private with schedule_at; `yt.py comments` posts the item's "comment" 60 min after go-live. Pin by hand.
- Hook: laltain/appsscript.gs (+ appsscript.json) under mob.backup.0008; the key is made inside the script (makeKey) and the
  URL from showHookUrl goes into the GitHub secret LALTAIN_HOOK by Saurabh.
- queue.json item: {"id", "kind": "long"|"short", "publish_after", "schedule_at", "release" or "parts_branch"+"parts_dir",
  "video", "thumbnail"/"thumbnail_main", "title", "description", "tags", "comment", "playlist"}

## Thumbnail style (28 Dec 2026, every long episode)
- 1280x720 JPG, under 2 MB, kept on main in laltain/thumbs/<id>.jpg (set "thumbnail_main" on new queue items).
- One big emotional face from the episode art on the right (mirror if needed), saturation and contrast up, sharp.
- Left: 2 lines of big yellow Hindi (Baloo 2 ExtraBold, black outline), 2-4 words that raise a question the title does not answer; honest to the story.
- Under it a red label with white text (story name or hook), then an optional circled object from the story (the mystery item).
- Lantern logo chip bottom-left. Nothing important bottom-right (timestamp).
- Builder: laltain/thumbs/source/make_thumbs.py (Pillow, free, no vidIQ credits). Check every thumbnail at full size and at phone size before use.
- yt.py: if YouTube refuses the thumbnail at upload, it is kept on main (thumb_main) and retried every 6 h until set.

## Never upload the same video twice (28 Dec 2026)
Cause of the five double Shorts (27 Nov, 8 and 11 Dec): two upload runs in a row, the second worked from an old copy of the list and
posted the same file minutes later. Closed 23 Dec (every run now takes the newest list). Since 28 Dec every uploader also asks the
channel itself right before an upload (`tools/repeat_check.py`): same title, same file or same music cut = nothing is uploaded, the
item is parked with `repeat_of`, a warning shows, the next item takes the slot. Replacing a video on purpose: `"replaces": "<old id>"`.
Look for repeats: workflow `repeat-check.yml` (scan / test; changes nothing). Uploads by laptop or vidIQ do not pass this check:
first search the channel's list in Studio for the title, the number and the file name, and skip the upload if it is there.
