import json
B = '/home/claude/shk'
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
title = "Shackleton's Endurance: Ice, Patience and the Long Way Home | Fall Asleep to History"
desc = f"""Listen to the ice. On the evening of 27 October 1915, twenty-eight men climbed down from a crushed wooden ship onto a floating field of ice in the Weddell Sea, and their leader, Ernest Shackleton, wrote that the task now was to reach land with all of them. This slow, calm story begins on that night, goes back to his childhood in County Kildare, his years at sea, the Discovery expedition with Scott, his own Nimrod expedition and his turn back just 97 miles from the South Pole on 9 January 1909, and then follows the Endurance into the ice: the long winter in the Ritz, Ocean Camp and Patience Camp, the boats to Elephant Island, the 800-mile voyage of the James Caird, the walk across South Georgia, and the rescue of every man. It ends quietly at Grytviken and with the ship found upright on the sea floor in 2022. About {mins} minutes of gentle narration over a quiet fireside sound, with calm animated chapter cards, quote cards and a drift map that grows as the story goes on.

🌙 CHAPTERS
""" + "\n".join(lines) + """

📚 SOURCES
- Ernest Shackleton, South: The Story of Shackleton's Last Expedition 1914-1917 (1919, public domain; quotations on screen are his own words); The Heart of the Antarctic (1909)
- Hugh Robert Mill, The Life of Sir Ernest Shackleton (1923), including Frank Wild's diary of 31 January 1909
- Scott Polar Research Institute (Cambridge); Royal Museums Greenwich; James Caird Society; Endurance22 (Falklands Maritime Heritage Trust); Cool Antarctica; Encyclopaedia Britannica
- The famous "Men wanted for hazardous journey" advertisement is discussed as a story: no copy from 1914 has ever been found; its earliest known printing is in Carl Hopkins Elmore's Quit You Like Men (1944).
Stories that come from later or single accounts are told as stories, and imagined moments are framed as imagined.

🎙 Narration: AI-generated voice (Kokoro, open source). Research, script writing, fact-checking and production: The Sleepy Biographer. This video is labelled as altered/synthetic content. No music recordings are used: the only sound under the voice is a fireside sound synthesized by us.
🖼 Images: public-domain photographs by Frank Hurley and other expedition members, paintings and prints from Wikimedia Commons, the State Library of New South Wales, the Library of Congress and other open collections. Animated title, chapter cards, quote cards and the drift map (coastlines from Natural Earth, public domain): made by us.

This is a calm history story for rest and sleep. It is not medical, legal or financial advice.

New calm history every Tuesday and Friday. Subscribe for more stories to fall asleep to.

#HistoryForSleep #Shackleton #Antarctica"""
tags = "shackleton, ernest shackleton, endurance, shackleton endurance, endurance expedition, antarctica history, james caird, elephant island, south georgia, frank hurley, polar exploration, explorers for sleep, history for sleep, fall asleep to history, sleep story for adults, bedtime history, calm biography, boring history for sleep"
comment = "Goodnight, and welcome aboard. 🌙 On 9 January 1909, 118 years ago today, Shackleton turned back 97 miles from the South Pole rather than risk his men. Would you have turned back? And which explorer or life should we tell slowly next?"
meta = f"""TITLE
{title}

DESCRIPTION
{desc}

TAGS (comma separated)
{tags}

FIRST COMMENT (post from the channel 60 minutes after it goes public; pin it by hand in Studio)
{comment}

PLAYLIST
Explorers & Adventurers for Sleep

UPLOAD CHECKLIST
- Visibility: Schedule, Sat 9 Jan 2027 05:30 IST (= Fri 8 Jan 2027 7:00 PM New York = 2027-01-09T00:00:00Z)
- Altered or synthetic content: Yes
- Made for kids: No
- Category: Education; Language: English
- Thumbnail: thumbnail.jpg (variant B for Test & compare: thumbnail_b.jpg)
- Playlist: Explorers & Adventurers for Sleep
- Chapters: on (first at 0:00)
- End screen: Subscribe + best video
- Pin the first comment by hand after it is posted

SLOT
2027-01-09 (Sat 05:30 IST), The Sleepy Biographer
"""
open(B + '/metadata.txt', 'w').write(meta)
json.dump({'title': title, 'description': desc, 'tags': [t.strip() for t in tags.split(',')], 'comment': comment}, open(B + '/meta_out.json', 'w'), indent=1, ensure_ascii=False)
print(len(desc), 'chars desc;', len(tags), 'chars tags;', len(title), 'title')
