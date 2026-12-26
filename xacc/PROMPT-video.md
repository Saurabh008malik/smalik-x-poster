# A video slot (Wall St Pulse and The Inference)

Quality first: this is one of only two videos today. Rules 1 to 3 of the account's own prompt file (fresh, no repeats, accurate) all still hold.

1. **Pick one story that is stronger as motion than as a card**: a race between lines, a jump, a gap, a countdown of three stories. If today has none, make the normal card and leave "video" out.
2. **Write the normal post and card first** (Rules 4 to 6). The card is the safety net if X refuses the video.
3. **Write `/tmp/video.json`** and render: `python3 xacc/video/render.py ACCT /tmp/video.json xacc/queue/ACCT-DATE-KEY.mp4` (ACCT = wsp or inf; about 1 minute). On a WARNING shorten that text and render once more. Max 3 renders.
4. **Look at it**: `ffmpeg -y -loglevel error -i FILE.mp4 -vf "fps=1,scale=300:-1,tile=6x3" -frames:v 1 /tmp/look.jpg`, then Read /tmp/look.jpg. Text cut off, overlapping or wrong = fix it or leave the video out.
5. Add `"video": "ACCT-DATE-KEY.mp4"` to the queue JSON beside "image". The post text must add something the video doesn't say, and may end with one honest question.

## data.json
Always: `layout`, `tag` (1 to 3 words), `date`, `headline` (CAPS, max 36 characters, key words in `<em>`), `hook` {"big": the one number or name that stops the scroll, max 9 characters, "small": one line that raises a question or says what the number is}, `takeaway` (max 55 characters), `source`. Never set `look` or `theme`: they change by themselves. For a falling market add "direction": "down".
The opening number, the headline and the first line of the post must point at the same story. Every number shown must be in a source.

- **line** (best for Wall St Pulse): real history drawn as a race. 1 to 3 `series`: {"name", "fred": id, "hi": true on the one the story is about, "add": [["YYYY-MM-DD", newest close]]}, plus "start" (and "mode": "level" for a rate or a price, with "unit" or "prefix"). Ids and help: top of `xacc/video/series.py`. Check the printed first and last numbers against the news before using them.
- **bars**: 3 to 5 `rows` {"label", "value": number, "text": as shown, "hi": true on one}. All values must have the same sign and unit.
- **list** (best for The Inference): exactly 3 `items` {"icon", "fact": max 10 characters, "title": max 34 characters, "detail": max 75 characters, "short": max 38 characters}. Icons: phone chip deal shield robot law money chart globe code people bolt.
- **number**: "big", "sub", and up to 2 comparison `rows` like bars.

Look at the last video posts of this account (`xacc/posted/ACCT-*.json` with "video") and use another layout or another kind of story than the last one. Examples: `xacc/video/samples/`.
Never: match or TV footage, logos, photos, other people's clips, advice to buy or sell, price predictions.
