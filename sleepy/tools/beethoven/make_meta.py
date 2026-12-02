import json
B = '/home/claude/bee'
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
title = "Beethoven: Music Out of Silence | Biography for Sleep"
desc = f"""Fall asleep to the true story of Ludwig van Beethoven, the boy from Bonn who became the most admired composer of his age, and who went on writing music through the long years in which he slowly lost his hearing. In this calm, slow biography we follow him from a December birth in a narrow house on the Rhine in 1770, through a hard childhood at the keyboard, his teacher Christian Gottlob Neefe, the Breuning family and the loss of his mother, to Vienna in 1792 and the lessons with Haydn. Then the young virtuoso in the salons of the princes, the first whisper of deafness, the Heiligenstadt Testament of 1802, the Eroica and Fidelio, the freezing four-hour concert of December 1808, the letter to the Immortal Beloved, his nephew Karl and the conversation books, the first performance of the Ninth Symphony in May 1824, the late quartets, and a last winter in Vienna in 1827. About {mins} minutes of gentle narration over a quiet fireside sound, with calm animated chapter cards, quote cards and two journey maps.

🌙 CHAPTERS
""" + "\n".join(lines) + """

📚 SOURCES
- Beethoven's own letters and documents (public domain): the letters to Franz Wegeler of 29 June and 16 November 1801, the Heiligenstadt Testament (6 and 10 October 1802), the letter to the Immortal Beloved (6 and 7 July 1812), his travel notebook of 1792, the inscriptions in the scores of the Missa Solemnis and the String Quartet in A minor, Op. 132
- Franz Wegeler and Ferdinand Ries, Biographische Notizen über Ludwig van Beethoven (1838); Gerhard von Breuning, Aus dem Schwarzspanierhause (1874); Alexander Wheelock Thayer, The Life of Ludwig van Beethoven (English edition 1921); Christian Gottlob Neefe's report in Cramer's Magazin der Musik (1783); Franz Grillparzer's funeral oration (1827)
- Beethoven-Haus Bonn (the birth house, the ear trumpets, the conversation books and the digital archive); Wien Museum (the Pasqualati House and the Heiligenstadt Testament House); UNESCO Memory of the World (the Ninth Symphony autograph)
- Encyclopaedia Britannica: Ludwig van Beethoven; Symphony No. 9; Fidelio
Stories that come from later accounts (Mozart's words about the young Beethoven, the torn title page of the Eroica, the pillows in the cellar in 1809, the meeting with the Empress at Teplitz, the singer who turned him round at the Ninth, the thunderstorm at the end) are marked as such in the narration. The hard parts of his life (his father's drinking, his deafness, the fight over his nephew) are included, told calmly and without graphic detail.

🎙 Narration: AI-generated voice (Kokoro, open source). Research, script writing, fact-checking and production: The Sleepy Biographer. This video is labelled as altered/synthetic content. No music recordings are used: the only sound under the voice is a fireside sound synthesized by us.
🖼 Images: public-domain and CC0 paintings, prints, engravings, manuscripts and photographs from Wikimedia Commons (including portraits of Beethoven by Joseph Karl Stieler, Willibrord Joseph Mähler and others, old views of Bonn, Vienna, Heiligenstadt, Baden and Teplitz, and pages from his own manuscripts and sketchbooks). Animated title, chapter cards, quote cards and maps: made by us.

This is a calm history story for rest and sleep. It is not medical, legal or financial advice.

New biography every Tuesday and Friday. Subscribe for more calm history for sleep.

#HistoryForSleep #BiographyForSleep #Beethoven"""
tags = "beethoven, ludwig van beethoven, beethoven biography, beethoven life story, beethoven deafness, ninth symphony, ode to joy, heiligenstadt testament, classical composers, history for sleep, biography for sleep, fall asleep to history, sleep story for adults, bedtime history, calm biography, history documentary, relaxing history, artists and writers for sleep"
comment = "Welcome, and goodnight. 🌙 By the time the Ninth Symphony was first played in 1824, Beethoven could no longer hear the orchestra, and a young singer had to turn him round so he could see the audience cheering. Which part of his story will stay with you? And who should The Sleepy Biographer tell next?"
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
- Visibility: Schedule, Wed 16 Dec 2026 05:30 IST (= Tue 15 Dec 2026 7:00 PM New York = 2026-12-16T00:00:00Z)
- Altered or synthetic content: Yes
- Made for kids: No
- Category: Education; Language: English
- Thumbnail: thumbnail.jpg (variant B for Test & compare: thumbnail_b.jpg)
- Playlist: Artists & Writers for Sleep
- Chapters: on (first at 0:00)
- End screen: Subscribe + best video
- Pin the first comment by hand after it is posted

SLOT
2026-12-16 (Wed 05:30 IST), The Sleepy Biographer
"""
open(B + '/metadata.txt', 'w').write(meta)
json.dump({'title': title, 'description': desc, 'tags': [t.strip() for t in tags.split(',')], 'comment': comment}, open(B + '/meta_out.json', 'w'), indent=1, ensure_ascii=False)
print(len(desc), 'chars desc;', len(tags), 'chars tags;', len(title), 'title')
