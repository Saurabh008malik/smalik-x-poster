import json
B = '/home/claude/eliz'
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
title = "Elizabeth I: From the Tower to the Throne | Biography for Sleep"
desc = f"""Fall asleep to the true story of Elizabeth I, the daughter of Henry the Eighth and Anne Boleyn who lost her mother before she was three, was questioned and watched as a girl, was sent to the Tower of London by her own sister, and then reigned over England for forty-four years. In this calm, slow biography we follow her from a September birth at Greenwich Palace in 1533, through a childhood of country houses and books, the schoolroom of Roger Ascham and the kindness of Catherine Parr, the storm over Thomas Seymour, the Tide Letter and the Tower in 1554, the long wait at Woodstock and Hatfield, and the coronation of January 1559. Then the young queen and the question of a husband, Robert Dudley, Mary Queen of Scots, Drake and the summer of the Armada, the age of Gloriana and Shakespeare, the Golden Speech, and a last quiet spring at Richmond in 1603. About {mins} minutes of gentle narration over a quiet fireside sound, with calm animated chapter cards, quote cards and two journey maps.

🌙 CHAPTERS
""" + "\n".join(lines) + """

📚 SOURCES
- Elizabeth's own letters and speeches (public domain): the Tide Letter to Queen Mary, 17 March 1554 (The National Archives); her letters to Edward Seymour, 1549; the Tilbury speech of August 1588 (as written down by Leonel Sharp); the Golden Speech, 30 November 1601
- Lady Margaret Bryan's letter to Thomas Cromwell, 1536; Sir Robert Tyrwhitt's reports to the council, 1549 (State Papers, as printed in Haynes's State Papers, 1740)
- Roger Ascham, The Scholemaster (1570) and his Latin letters; Nicholas Hilliard, A Treatise Concerning the Arte of Limning (about 1600)
- John Foxe, Acts and Monuments (1563 onwards) and Raphael Holinshed's Chronicles, used with care for the Tower and Woodstock stories; John Stow, Annales (the funeral, 1603); John Manningham's diary (1603)
- Royal Collection Trust; Westminster Abbey (the tomb of Elizabeth I and Mary I); Historic Royal Palaces (the Tower of London, Hampton Court); Bodleian Library (The Glass of the Sinful Soul, 1544)
- Encyclopaedia Britannica: Elizabeth I; the Spanish Armada; Mary, Queen of Scots; the Elizabethan Settlement
Stories that come from later accounts or tradition (Traitors' Gate in the rain, the oak tree at Hatfield, the Woodstock window, Drake's game of bowls, the last sign about her successor) are marked as such in the narration. The darker sides of the reign (the execution of Catholics, the war in Ireland, John Hawkins's slave voyages) are included, told calmly and without graphic detail.

🎙 Narration: AI-generated voice (Kokoro, open source). Research, script writing, fact-checking and production: The Sleepy Biographer. This video is labelled as altered/synthetic content.
🖼 Images: public-domain and CC0 paintings, prints, engravings, maps and photographs from Wikimedia Commons (including the Armada, Ditchley and coronation portraits of Elizabeth I, works by and after Hans Holbein, Nicholas Hilliard and Isaac Oliver, Christopher Saxton's county maps, paintings of the Spanish Armada, and old views of the Tower of London, Hatfield, Richmond, Nonsuch, Kenilworth and Westminster Abbey). Animated title, chapter cards, quote cards and maps: made by us. Fireside sound: synthesized by us.

This is a calm history story for rest and sleep. It is not medical, legal or financial advice.

New biography every Tuesday and Friday. Subscribe for more calm history for sleep.

#HistoryForSleep #BiographyForSleep #ElizabethI"""
tags = "elizabeth i, elizabeth i biography, queen elizabeth i, tudor history, the tudors, anne boleyn, henry viii, tower of london, spanish armada, mary queen of scots, history for sleep, biography for sleep, fall asleep to history, sleep story for adults, bedtime history, calm biography, history documentary, relaxing history, kings and queens for sleep"
comment = "Welcome, and goodnight. 🌙 In March 1554, Elizabeth wrote to her sister so slowly and carefully that the tide turned on the Thames and her barge could not reach the Tower until the next day. Which part of her story will stay with you? And who should The Sleepy Biographer tell next?"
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
- Visibility: Schedule, Sat 12 Dec 2026 05:30 IST (= Fri 11 Dec 2026 7:00 PM New York = 2026-12-12T00:00:00Z)
- Altered or synthetic content: Yes
- Made for kids: No
- Category: Education; Language: English
- Thumbnail: thumbnail.jpg (variant B for Test & compare: thumbnail_b.jpg)
- Playlist: Kings & Queens for Sleep
- Chapters: on (first at 0:00)
- End screen: Subscribe + best video
- Pin the first comment by hand after it is posted

SLOT
2026-12-12 (Sat 05:30 IST), The Sleepy Biographer
"""
open(B + '/metadata.txt', 'w').write(meta)
json.dump({'title': title, 'description': desc, 'tags': [t.strip() for t in tags.split(',')], 'comment': comment}, open(B + '/meta_out.json', 'w'), indent=1, ensure_ascii=False)
print(len(desc), 'chars desc;', len(tags), 'chars tags;', len(title), 'title')
