import json
B = '/home/claude/tes'
tl = json.load(open(B + '/timeline.json'))
durs = {int(k): v for k, v in tl['durs'].items()}
names = [open(f'{B}/script/ch{n:02d}.txt').readline().split(':', 1)[1].strip() for n in range(1, 13)]
def ts(s):
    s = int(s); h, m, sec = s // 3600, s % 3600 // 60, s % 60
    return f"{h}:{m:02d}:{sec:02d}" if h else f"{m}:{sec:02d}"
lines = []; t = tl['lead']
for n in range(1, 13):
    lines.append(f"{'0:00' if n == 1 else ts(t)} {n}. {names[n-1]}"); t += durs[n]
mins = round(tl['total'] / 60)
title = "Nikola Tesla in Twelve Places | A Calm History Story to Fall Asleep To"
desc = f"""A park in Budapest at sunset, a stick, and lines drawn in the sand: that is where this story of Nikola Tesla begins. Instead of running from birth to death, it visits twelve places he knew, one chapter each: the parish house in Smiljan, Gospić and Karlovac, the lecture hall in Graz, Paris and a station in Strasbourg, the Edison works in New York, his own laboratory on Liberty Street, the White City of the 1893 Chicago fair, Niagara Falls, the wooden laboratory in Colorado Springs, the tower at Wardenclyffe, and at last room 3327 of the Hotel New Yorker, with pigeons on the ledge. Along the way it asks one quiet question: what did it mean to carry your whole workshop inside your head? It also looks honestly at the legends: who really invented radio, what the Supreme Court decided in 1943, the fifty-thousand-dollar story, the signals from Mars and the "death ray". About {mins} minutes of gentle narration over a soft fireside sound, with a calm animated opening, chapter cards, quote cards in Tesla's own words, and a map of his life that lights up place by place.

🌙 CHAPTERS
""" + "\n".join(lines) + """

📚 SOURCES
- Nikola Tesla, My Inventions (Electrical Experimenter, 1919, public domain; every quotation on screen is his own words from it)
- Tesla Science Center at Wardenclyffe; Nikola Tesla Memorial Centre, Smiljan; Nikola Tesla Museum, Belgrade; Graz University of Technology (Tesla at TU Graz); Tesla Universe timeline
- PBS American Experience and PBS Tesla: Master of Lightning; Library of Congress; Encyclopaedia Britannica
- US Supreme Court, Marconi Wireless Telegraph Co. of America v. United States, 320 U.S. 1 (21 June 1943)
- John J. O'Neill, Prodigal Genius (1944), for the pigeon stories, told here as his account
Stories that come from Tesla's own later memories or from single accounts (the midnight storm, the fifty-thousand-dollar joke, the Colorado blackout, the white pigeon) are told as stories, and imagined moments are framed as imagined.

🎙 Narration: AI-generated voice (Kokoro, open source). Research, script writing, fact-checking and production: The Sleepy Biographer. This video is labelled as altered/synthetic content. No music recordings are used: the only sound under the voice is a fireside sound synthesized by us.
🖼 Images: public-domain photographs, patent drawings, engravings and paintings from Wikimedia Commons and the open collections it draws on (Library of Congress and others). Animated title, chapter cards, quote cards and the map of his life (coastlines and borders from Natural Earth, public domain): made by us.

This is a calm history story for rest and sleep. It is not medical, legal or financial advice.

New calm history every Tuesday and Friday. Subscribe for more stories to fall asleep to.

#HistoryForSleep #NikolaTesla #SleepStory"""
tags = "nikola tesla, tesla biography, tesla for sleep, nikola tesla story, history of electricity, alternating current, war of the currents, wardenclyffe tower, tesla coil, inventors for sleep, scientists for sleep, history for sleep, fall asleep to history, sleep story for adults, bedtime history, calm biography, boring history for sleep, the sleepy biographer"
comment = "Goodnight, and thank you for listening. 🌙 Tesla died 84 years ago this month, in room 3327 of the Hotel New Yorker. Of the twelve places tonight, which would you most like to stand in for one evening: the park in Budapest, the barn in Colorado, or the tower by the sea? And whose life should we visit next?"
meta = f"""TITLE
{title}

DESCRIPTION
{desc}

TAGS (comma separated)
{tags}

FIRST COMMENT (post from the channel 60 minutes after it goes public; pin it by hand in Studio)
{comment}

PLAYLIST
Scientists & Inventors for Sleep

UPLOAD CHECKLIST
- Visibility: Schedule, Wed 13 Jan 2027 05:30 IST (= Tue 12 Jan 2027 7:00 PM New York = 2027-01-13T00:00:00Z)
- Altered or synthetic content: Yes
- Made for kids: No
- Category: Education; Language: English
- Thumbnail: thumbnail.jpg (variant B for Test & compare: thumbnail_b.jpg)
- Playlist: Scientists & Inventors for Sleep
- Chapters: on (first at 0:00)
- End screen: Subscribe + best video
- Pin the first comment by hand after it is posted

SLOT
2027-01-13 (Wed 05:30 IST), The Sleepy Biographer
"""
open(B + '/metadata.txt', 'w').write(meta)
json.dump({'title': title, 'description': desc, 'tags': [t.strip() for t in tags.split(',')], 'comment': comment}, open(B + '/meta_out.json', 'w'), indent=1, ensure_ascii=False)
print(len(desc), 'chars desc;', len(tags), 'chars tags;', len(title), 'title')
