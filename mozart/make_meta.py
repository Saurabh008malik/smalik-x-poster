import json
B = '/home/claude/mz'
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
title = "Mozart: The Boy Who Heard Music Everywhere | Biography for Sleep"
desc = f"""Fall asleep to the true story of Wolfgang Amadeus Mozart, the boy from Salzburg who heard music everywhere and grew into one of the most loved composers who ever lived. In this calm, slow biography we follow him from his birth in a tall house on the Getreidegasse in January 1756, his sister Nannerl's music book and his father Leopold's lessons, to a kiss for the Empress Maria Theresa at Schönbrunn, the long grand tour to Paris, Versailles and London, a quiet summer in Chelsea where he wrote his first symphony, and the journeys over the Alps to Italy, where he wrote down Allegri's Miserere from memory and directed his opera Mitridate in Milan at fourteen. Then the harder years: Salzburg under Archbishop Colloredo, Mannheim and Aloysia Weber, his mother's death in Paris in 1778, and the break that set him free in Vienna. We meet Constanze, the starling that sang his concerto, Joseph Haydn's famous words to Leopold, The Marriage of Figaro, Prague and Don Giovanni, the last three symphonies, and the autumn of 1791, with The Magic Flute, the Clarinet Concerto and the unfinished Requiem. About {mins} minutes of gentle narration over a quiet fireside sound, with calm animated chapter cards, quote cards and two journey maps.

🌙 CHAPTERS
""" + "\n".join(lines) + """

📚 SOURCES
- The letters of the Mozart family (Leopold, Wolfgang, Anna Maria and Nannerl), in public-domain and standard translations; Nannerl's reminiscences and Johann Andreas Schachtner's letter of 1792
- Daines Barrington, Account of a Very Remarkable Young Musician (Philosophical Transactions of the Royal Society, 1770); Franz Xaver Niemetschek's Life of Mozart (1798); Georg Nikolaus Nissen's biography (1828); Michael Kelly's Reminiscences (1826); the Haydn biographies by Griesinger and Dies
- Otto Erich Deutsch, Mozart: A Documentary Biography; International Mozarteum Foundation, Salzburg; Mozarthaus Vienna; Encyclopaedia Britannica: Wolfgang Amadeus Mozart
Imagined moments are framed as imagined in the narration, and stories that come from a single or later source (the fall at Schönbrunn and Marie Antoinette, the "too many notes" remark, the overture to Don Giovanni written overnight, the Requiem sung at his bedside) are told as stories. Hard parts are told calmly: illness on the road, the deaths of his mother and children, money worries and his early death.

🎙 Narration: AI-generated voice (Kokoro, open source). Research, script writing, fact-checking and production: The Sleepy Biographer. This video is labelled as altered/synthetic content. No music recordings are used: the only sound under the voice is a fireside sound synthesized by us.
🖼 Images: public-domain paintings, prints, manuscripts and maps from Wikimedia Commons, the Rijksmuseum, The Metropolitan Museum of Art, the National Gallery of Art, the Bibliothèque nationale de France and other open collections (including works by Pietro Antonio Lorenzoni, Johann Nepomuk della Croce, Carmontelle, Barbara Krafft, Bernardo Bellotto, Canaletto, Giovanni Battista Piranesi, Thomas Gainsborough and Karl Friedrich Schinkel). Animated title, chapter cards, quote cards and maps (coastlines from Natural Earth, public domain): made by us.

This is a calm history story for rest and sleep. It is not medical, legal or financial advice.

New biography every Tuesday and Friday. Subscribe for more calm history for sleep.

#HistoryForSleep #BiographyForSleep #Mozart"""
tags = "mozart, wolfgang amadeus mozart, mozart biography, mozart life story, classical music history, composer biography, salzburg, vienna, the magic flute, marriage of figaro, nannerl mozart, leopold mozart, artists and writers for sleep, history for sleep, biography for sleep, fall asleep to history, sleep story for adults, bedtime history, calm biography"
comment = "Welcome, and goodnight. 🌙 When Mozart was a small boy he liked to climb up to the keyboard and look for notes that sounded well together, and smile when he found them. Which piece of his music do you love most? And who should The Sleepy Biographer tell next?"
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
- Visibility: Schedule, Sat 2 Jan 2027 05:30 IST (= Fri 1 Jan 2027 7:00 PM New York = 2027-01-02T00:00:00Z)
- Altered or synthetic content: Yes
- Made for kids: No
- Category: Education; Language: English
- Thumbnail: thumbnail.jpg (variant B for Test & compare: thumbnail_b.jpg)
- Playlist: Artists & Writers for Sleep
- Chapters: on (first at 0:00)
- End screen: Subscribe + best video
- Pin the first comment by hand after it is posted

SLOT
2027-01-02 (Sat 05:30 IST), The Sleepy Biographer
"""
open(B + '/metadata.txt', 'w').write(meta)
json.dump({'title': title, 'description': desc, 'tags': [t.strip() for t in tags.split(',')], 'comment': comment}, open(B + '/meta_out.json', 'w'), indent=1, ensure_ascii=False)
print(len(desc), 'chars desc;', len(tags), 'chars tags;', len(title), 'title')
