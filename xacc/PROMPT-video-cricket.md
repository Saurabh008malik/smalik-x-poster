# A video slot on X (@Smalik_wc)

All rules of PROMPT-xflash.md still hold. Write the normal post, the card and the Facebook part as always; the card is the safety net. Then:

1. Pick the strongest cricket moment that is current now: the match being played, the one that just ended, or tonight's match. Best at 1:30 PM: the live or latest match. Best at 9 PM: tonight's match, and never the same story as the 1:30 PM video.
2. Write `/tmp/video.json` and run `python3 xacc/video/render.py x /tmp/video.json queue/DATE-flash-KEY-x.mp4` (about 1 minute). On a WARNING shorten that text and render once more. Max 3 renders.
3. Look at it: `ffmpeg -y -loglevel error -i FILE.mp4 -vf "fps=1,scale=300:-1,tile=6x3" -frames:v 1 /tmp/look.jpg`, then Read /tmp/look.jpg. Text cut off, overlapping or wrong = fix it or leave the video out.
4. Add `"video": "DATE-flash-KEY-x.mp4"` to the queue JSON (top level, beside "image").

## data.json
Always: `layout`, `tag` (like "IND v SL"), `date` (like "2nd T20I, Cuttack"), `headline` (CAPS, max 32 characters, key words in `<em>`), `hook` {"big": max 9 characters, "small": one line}, `takeaway` (max 50 characters, a real question for fans is good), `source`. Never set `look` or `theme`.
Opening number, headline and first line of the post tell the same story. Every number must be in a source; a live score says when it was read ("at tea", "after 32 overs").

- **score** (finished limited-overs match): `teams` in batting order {"name", "note": "20 ov", "runs", "wkts", "color"} and up to 3 `chips` {"big": "82 off 54", "small": player}. When the chase was won add "gap": "Won with 9 balls left". Colours: India #3E8BFF, Australia #FFD447, New Zealand #9AA7B8, England #E5484D, South Africa #35B36B, Sri Lanka #F6B73C, Pakistan #2FA866, West Indies #C2456B, Bangladesh #1FAE6E.
- **bars** (Test match innings, run list, wicket list): 3 to 5 `rows` {"label", "value", "text", "hi": true on one}.
- **number**: one record or milestone: "big", "sub", up to 2 comparison `rows`.
- **list**: exactly 3 `items` {"icon", "fact": max 10 characters, "title": max 34, "detail": max 75, "short": max 38}. Icons: bolt chart people shield globe law.

Look at the last two video posts (`posted/*-flash-*.json` with "video") and use another layout or another kind of story.
Never: match or TV footage, screenshots, photos of players, logos, other people's clips. Never criticise a board, the government or anyone. Never the name of the player listed as banned in PROMPT.md, if it lists one.
