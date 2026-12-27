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
