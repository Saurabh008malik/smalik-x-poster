import json
B = '/home/claude/gal'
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
title = "Galileo: The Man Who Looked Up at the Stars | Biography for Sleep"
desc = f"""Fall asleep to the true story of Galileo Galilei, the musician's son from Pisa who turned a simple spyglass toward the night sky and changed how we see the universe. In this calm, slow biography we follow him from his birth in Pisa in February 1564, his father Vincenzo's lute and experiments with strings, the forest abbey of Vallombrosa and his student years in Pisa, to the happy years in Padua with his garden, his workshop, his rolling balls on sloping boards, and his friends Sagredo and Sarpi. Then the spyglass of 1609: the climb up the bell tower of Saint Mark's in Venice, the mountains and valleys of the Moon, the countless stars of the Milky Way, and the cold January nights of 1610 when he watched four small moons circling Jupiter. We follow him home to Florence and to Rome, through the sunspots and the phases of Venus, his letters on scripture and nature, The Assayer and the great Dialogue, the trial of 1633, told slowly and calmly, and his last years at Arcetri near his beloved daughter, Sister Maria Celeste, blind but still thinking about pendulums and the motion of falling things. About {mins} minutes of gentle narration over a quiet fireside sound, with calm animated chapter cards, quote cards and two journey maps.

🌙 CHAPTERS
""" + "\n".join(lines) + """

📚 SOURCES
- Galileo's own writings: Sidereus Nuncius (The Starry Messenger, 1610), Letters on Sunspots (1613), Letter to the Grand Duchess Christina (1615), The Assayer (1623), Dialogue Concerning the Two Chief World Systems (1632), Two New Sciences (1638); quotations are our own translations
- Vincenzo Viviani's account of Galileo's life (1654); John Milton, Areopagitica (1644); the letters of Sister Maria Celeste
- Museo Galileo, Florence; The Galileo Project, Rice University; Stanford Encyclopedia of Philosophy: Galileo Galilei; Encyclopaedia Britannica: Galileo; NASA: the Galileo mission to Jupiter
Stories that come from a single or later source (the swinging lamp in Pisa cathedral, the weights dropped from the leaning tower, "and yet it moves") are told as stories, and imagined moments are framed as imagined. The trial of 1633 is told calmly and without graphic detail.

🎙 Narration: AI-generated voice (Kokoro, open source). Research, script writing, fact-checking and production: The Sleepy Biographer. This video is labelled as altered/synthetic content. No music recordings are used: the only sound under the voice is a fireside sound synthesized by us.
🖼 Images: public-domain paintings, prints, manuscripts, maps and NASA images from Wikimedia Commons, the Library of Congress, the Rijksmuseum, The Metropolitan Museum of Art, the National Gallery of Art and other open collections. Animated title, chapter cards, quote cards and maps (coastlines from Natural Earth, public domain): made by us.

This is a calm history story for rest and sleep. It is not medical, legal or financial advice.

New biography every Tuesday and Friday. Subscribe for more calm history for sleep.

#HistoryForSleep #BiographyForSleep #Galileo"""
tags = "galileo, galileo galilei, galileo biography, galileo life story, history of astronomy, science history, telescope history, moons of jupiter, sidereus nuncius, pisa, padua, florence, scientists and inventors for sleep, history for sleep, biography for sleep, fall asleep to history, sleep story for adults, bedtime history, calm biography"
comment = "Welcome, and goodnight. 🌙 On the night of 7 January 1610, Galileo saw three little stars beside Jupiter, and kept looking, night after night, until he understood they were moons. Have you ever seen Jupiter's moons yourself, even through binoculars? And who should The Sleepy Biographer tell next?"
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
- Visibility: Schedule, Wed 6 Jan 2027 05:30 IST (= Tue 5 Jan 2027 7:00 PM New York = 2027-01-06T00:00:00Z)
- Altered or synthetic content: Yes
- Made for kids: No
- Category: Education; Language: English
- Thumbnail: thumbnail.jpg (variant B for Test & compare: thumbnail_b.jpg)
- Playlist: Scientists & Inventors for Sleep
- Chapters: on (first at 0:00)
- End screen: Subscribe + best video
- Pin the first comment by hand after it is posted

SLOT
2027-01-06 (Wed 05:30 IST), The Sleepy Biographer
"""
open(B + '/metadata.txt', 'w').write(meta)
json.dump({'title': title, 'description': desc, 'tags': [t.strip() for t in tags.split(',')], 'comment': comment}, open(B + '/meta_out.json', 'w'), indent=1, ensure_ascii=False)
print(len(desc), 'chars desc;', len(tags), 'chars tags;', len(title), 'title')
