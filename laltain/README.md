# Laltain Kahaniyan (Hindi family stories), channel @LaltainKahaniyanHQ, account mob.backup.0008

- Plan: 1 long episode every Sunday 8 PM IST (14:30 UTC) + 1 Short a day 7 PM IST (13:30 UTC). Policy: original stories only,
  AI disclosure (containsSyntheticMedia) always on, never made for kids, Hindi metadata, category Film & Animation (1).
- Uploader: laltain/yt.py (copy of lamplight/yt.py, Hindi defaults) run by .github/workflows/laltain-publish.yml twice an hour.
  Items upload as private with schedule_at; `yt.py comments` posts the item's "comment" 60 min after go-live. Pin by hand.
- Hook: laltain/appsscript.gs (+ appsscript.json) under mob.backup.0008; the key is made inside the script (makeKey) and the
  URL from showHookUrl goes into the GitHub secret LALTAIN_HOOK by Saurabh.
- queue.json item: {"id", "kind": "long"|"short", "publish_after", "schedule_at", "release" or "parts_branch"+"parts_dir",
  "video", "thumbnail"/"thumbnail_main", "title", "description", "tags", "comment", "playlist"}
