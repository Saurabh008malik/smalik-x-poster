import json
B = '/home/claude/hn'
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
title = "Henry VIII: The Golden Prince and His Six Queens | Biography for Sleep"
desc = f"""Fall asleep to the true story of King Henry the Eighth of England, the golden prince who loved music and jousting, married six times, broke with Rome and changed England for centuries. In this calm, slow biography we follow him from his birth at Greenwich Palace in 1491 and a childhood at Eltham, where the scholar Erasmus met him at eight, to the sudden death of his brother Arthur, a Midsummer coronation with Catherine of Aragon, the tournament of Sir Loyal Heart, the Mary Rose and the new navy, Flodden and the Battle of the Spurs, Cardinal Wolsey and Hampton Court, and the Field of the Cloth of Gold. Then the King's Great Matter: Anne Boleyn, Catherine kneeling at Blackfriars, the break with Rome, Thomas More and Thomas Cromwell, Jane Seymour and the long-awaited prince, the closing of the monasteries and the English Bible, Holbein's portraits, Anne of Cleves on New Year's Day 1540, Catherine Howard and Catherine Parr, the siege of Boulogne, the sinking of the Mary Rose, and a last winter night at Whitehall in January 1547. About {mins} minutes of gentle narration over a quiet fireside sound, with calm animated chapter cards, quote cards and two journey maps.

🌙 CHAPTERS
""" + "\n".join(lines) + """

📚 SOURCES
- Letters and Papers, Foreign and Domestic, of the Reign of Henry VIII and the Calendars of State Papers (Spain and Venice), via British History Online
- George Cavendish, The Life and Death of Cardinal Wolsey; Edward Hall's Chronicle (Henry's speech to Parliament, Christmas Eve 1545); John Foxe, Acts and Monuments (all public domain)
- The correspondence of Erasmus; Historic Royal Palaces (Hampton Court, the Tower of London); Royal Collection Trust; National Portrait Gallery; The Mary Rose Trust; Westminster Abbey; Encyclopaedia Britannica: Henry VIII
Imagined moments are framed as imagined in the narration, and stories that come from a single or later source (the wrestling match at the Field of the Cloth of Gold, Catherine Parr's escape from arrest) are told as stories. The hard parts of his reign are included and told calmly: the executions of queens and ministers, the Pilgrimage of Grace and the closing of the monasteries.

🎙 Narration: AI-generated voice (Kokoro, open source). Research, script writing, fact-checking and production: The Sleepy Biographer. This video is labelled as altered/synthetic content. No music recordings are used: the only sound under the voice is a fireside sound synthesized by us.
🖼 Images: public-domain paintings, drawings, prints and manuscripts from Wikimedia Commons, the Rijksmuseum, The Metropolitan Museum of Art, the Cleveland Museum of Art, the Yale Center for British Art, the Library of Congress and the Royal Museums Greenwich (including works by Hans Holbein the Younger, Wenceslaus Hollar, Joos van Cleve, Juan de Flandes, Michel Sittow, Jean Clouet, Titian, Thomas Girtin and the Anthony Roll). Animated title, chapter cards, quote cards and maps (coastlines from Natural Earth, public domain): made by us.

This is a calm history story for rest and sleep. It is not medical, legal or financial advice.

New biography every Tuesday and Friday. Subscribe for more calm history for sleep.

#HistoryForSleep #BiographyForSleep #HenryVIII"""
tags = "henry viii, henry viii biography, king henry viii, six wives of henry viii, tudors, tudor history, anne boleyn, catherine of aragon, hampton court, mary rose, field of the cloth of gold, kings and queens for sleep, british history for sleep, history for sleep, biography for sleep, fall asleep to history, sleep story for adults, bedtime history, calm biography"
comment = "Welcome, and goodnight. 🌙 Henry the Eighth was born beside the river at Greenwich and loved music all his life; some songs from his court still carry his name. Which of his six queens would you like to hear more about? And who should The Sleepy Biographer tell next?"
meta = f"""TITLE
{title}

DESCRIPTION
{desc}

TAGS (comma separated)
{tags}

FIRST COMMENT (post from the channel 60 minutes after it goes public; pin it by hand in Studio)
{comment}

PLAYLIST
Kings & Queens for Sleep

UPLOAD CHECKLIST
- Visibility: Schedule, Wed 30 Dec 2026 05:30 IST (= Tue 29 Dec 2026 7:00 PM New York = 2026-12-30T00:00:00Z)
- Altered or synthetic content: Yes
- Made for kids: No
- Category: Education; Language: English
- Thumbnail: thumbnail.jpg (variant B for Test & compare: thumbnail_b.jpg)
- Playlist: Kings & Queens for Sleep
- Chapters: on (first at 0:00)
- End screen: Subscribe + best video
- Pin the first comment by hand after it is posted

SLOT
2026-12-30 (Wed 05:30 IST), The Sleepy Biographer
"""
open(B + '/metadata.txt', 'w').write(meta)
json.dump({'title': title, 'description': desc, 'tags': [t.strip() for t in tags.split(',')], 'comment': comment}, open(B + '/meta_out.json', 'w'), indent=1, ensure_ascii=False)
print(len(desc), 'chars desc;', len(tags), 'chars tags;', len(title), 'title')
