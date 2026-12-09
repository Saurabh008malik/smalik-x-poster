import json
B = '/home/claude/hca'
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
title = "Hans Christian Andersen: The Storyteller of Winter Tales | Biography for Sleep"
desc = f"""Fall asleep to the true story of Hans Christian Andersen, the shoemaker's son from Odense who became the world's best-loved teller of fairy tales. In this calm, slow biography we follow him from a one-room home in Odense in 1805, his father's puppet theatre and his mother's washing stone by the river, to Copenhagen at fourteen with thirteen rigsdaler and an enormous dream: the dancer who thought he was mad, the singer who took him in, hungry years at the Royal Theatre, and the kind Jonas Collin. Then the hard school years in Slagelse and Elsinore, the long road south to Rome and Naples, and the thin little booklet of 1835 that began everything: The Tinderbox, The Princess and the Pea, Thumbelina, The Little Mermaid and The Emperor's New Clothes. Then Jenny Lind and The Nightingale, The Ugly Duckling, and the winter tales published just before Christmas 1844, The Fir Tree and The Snow Queen, and The Little Match Girl a year later. Then fame across Europe, Charles Dickens, paper cuts and long journeys, the night Odense was lit up in his honour in 1867, and a last quiet summer at Rolighed by the sea in 1875. About {mins} minutes of gentle narration over a quiet fireside sound, with calm animated chapter cards, quote cards and two journey maps.

🌙 CHAPTERS
""" + "\n".join(lines) + """

📚 SOURCES
- Hans Christian Andersen's own writings (public domain): The Fairy Tale of My Life (Mit Livs Eventyr, 1855; earlier German version 1847, English by Mary Howitt as The True Story of My Life, 1847) and his fairy tales and stories (1835 to 1872)
- The H.C. Andersen Centre, University of Southern Denmark (andersen.sdu.dk): chronology, year-by-year timeline, letters and list of the tales with their publication dates
- H.C. Andersen Information (hcandersen-homepage.dk): dates in the life of H.C. Andersen
- Encyclopaedia Britannica: Hans Christian Andersen; Odense City Museums (H.C. Andersen's House and Childhood Home)
Imagined moments are framed as imagined in the narration. The hard parts of his life (poverty, his father's early death, his mother's struggles, loneliness and unhappy loves) are included, told calmly and gently.

🎙 Narration: AI-generated voice (Kokoro, open source). Research, script writing, fact-checking and production: The Sleepy Biographer. This video is labelled as altered/synthetic content. No music recordings are used: the only sound under the voice is a fireside sound synthesized by us.
🖼 Images: public-domain paintings, prints, illustrations and photographs from Wikimedia Commons (including a portrait of Andersen by Carl Bloch, lithographs and photographs from the 1860s and 1870s, illustrations by Vilhelm Pedersen, Lorenz Frølich, Hans Tegner and others, Andersen's own paper cuts and drawings, and paintings of Copenhagen, Elsinore, Rome and Naples by Eckersberg, Købke, Constantin Hansen and others of the Danish Golden Age). Animated title, chapter cards, quote cards and maps (coastlines from Natural Earth, public domain): made by us.

This is a calm history story for rest and sleep. It is not medical, legal or financial advice.

New biography every Tuesday and Friday. Subscribe for more calm history for sleep.

#HistoryForSleep #BiographyForSleep #HansChristianAndersen"""
tags = "hans christian andersen, andersen biography, hans christian andersen life story, fairy tales, the snow queen, the ugly duckling, the little mermaid, the fir tree, christmas sleep story, denmark history, history for sleep, biography for sleep, fall asleep to history, sleep story for adults, bedtime history, calm biography, history documentary, relaxing history, artists and writers for sleep"
comment = "Welcome, and goodnight. 🌙 When Hans Christian Andersen left Odense at fourteen, a fortune teller told his mother that one day the whole town would be lit up in his honour. Forty eight years later, it was. Which of his fairy tales did you grow up with? And who should The Sleepy Biographer tell next?"
meta = f"""TITLE
{title}

DESCRIPTION
{desc}

TAGS (comma separated)
{tags}

FIRST COMMENT (post from the channel 60 minutes after it goes public; pin it by hand in Studio)
{comment}

PLAYLIST
Artists & Writers for Sleep

UPLOAD CHECKLIST
- Visibility: Schedule, Wed 23 Dec 2026 05:30 IST (= Tue 22 Dec 2026 7:00 PM New York = 2026-12-23T00:00:00Z)
- Altered or synthetic content: Yes
- Made for kids: No
- Category: Education; Language: English
- Thumbnail: thumbnail.jpg (variant B for Test & compare: thumbnail_b.jpg)
- Playlist: Artists & Writers for Sleep
- Chapters: on (first at 0:00)
- End screen: Subscribe + best video
- Pin the first comment by hand after it is posted

SLOT
2026-12-23 (Wed 05:30 IST), The Sleepy Biographer
"""
open(B + '/metadata.txt', 'w').write(meta)
json.dump({'title': title, 'description': desc, 'tags': [t.strip() for t in tags.split(',')], 'comment': comment}, open(B + '/meta_out.json', 'w'), indent=1, ensure_ascii=False)
print(len(desc), 'chars desc;', len(tags), 'chars tags;', len(title), 'title')
