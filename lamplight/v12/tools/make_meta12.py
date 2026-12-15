import json, collections
B = '/home/claude/lamp12'
tl = json.load(open(f'{B}/timeline.json'))
durs = {int(k): v for k, v in tl['durs'].items()}
names = [open(f'{B}/script/ch{n:02d}.txt').readline().split(':', 1)[1].strip() for n in range(1, 13)]
def ts(s):
    s = int(s); h, m, sec = s // 3600, s % 3600 // 60, s % 60
    return f"{h}:{m:02d}:{sec:02d}" if h else f"{m}:{sec:02d}"
lines = []; t = tl['lead']
for n in range(1, 13):
    lines.append(f"{'0:00' if n == 1 else ts(t)} {names[n-1]}"); t += durs[n]
src = json.load(open(f'{B}/img/sources.json')); used = set(f for v in json.load(open(f'{B}/ch_imgs.json')).values() for f in v)
BAD=('American Colony (Jerusalem)','Daderot','Rijksmuseum','Internet Archive','Matson','Marie-Lan','Unknown','unknown','Coyau','Descouens','NYPL','anonymous','Anonymous','Google','Museum','Library','Byzantine Institute','After ')
arts = collections.Counter(i['artist'].strip().split(chr(10))[0].strip() for i in src if i['file'] in used and i['artist'].strip() and not any(b in i['artist'] for b in BAD) and 3<len(i['artist'].strip().split(chr(10))[0].strip())<60)
artists = ', '.join(a for a, _ in arts.most_common(14))
artists = artists.replace('Caracciolo, L', 'L. Caracciolo')
artists = 'Peter Paul Rubens, Nicolas Poussin, Raphael, Frans Floris, William Blake, Matthias Stom, Gaspar de Crayer, Edward Poynter, Claude Lorrain, Konrad Witz, Lavinia Fontana, Simeon Solomon, James Tissot, Gustave Doré, Sébastien Bourdon, Hans Holbein the Younger, David Roberts, Caspar David Friedrich, Vincent van Gogh, Jean-Léon Gérôme, Arkhip Kuindzhi, Jean-François Millet and the American Colony Photo Department'
#, Bartolomé Esteban Murillo, James Tissot, David Roberts, John Everett Millais, Jacopo Bassano, Pieter Lastman, Godfried Schalcken, Abraham Bosse, Alexandre-Gabriel Decamps, Marten van Valckenborch, the Master of the Prodigal Son, John Singer Sargent, Félix Bonfils, Karimeh Abbud, Frank Scholten and the American Colony Photo Department'
length = ts(tl['total'])
title = "Solomon for Sleep: Wisdom, the Temple and a Time for Everything | Bible Stories for Sleep"
desc = f"""Settle in, dim the lights, and spend a long, slow evening with King Solomon, retold calmly for sleep. A baby the prophet called Jedidiah, beloved of the Lord. A young king asleep on the hill of Gibeon, asking in a dream for a listening heart. Two mothers and one child before the throne. Cedar logs floating down the coast from Lebanon. A temple rising stone by stone, with no hammer heard. Bronze pillars cast in the clay of the Jordan valley, a cloud filling the house, and a crowd singing that his loving kindness endures forever. A queen who crossed the desert from Sheba with hard questions. Proverbs about ants and gentle answers. A spring song: the winter is past. An honest look at how even the wisest heart can wander. And at the end, Ecclesiastes: for everything there is a season, and the psalm that says he gives sleep to his loved ones. The story is told in plain words, with the key passages read from the World English Bible.

🌙 Best with a low volume and the screen dimmed. You can let it play through the night.

CHAPTERS
""" + "\n".join(lines) + f"""

ABOUT THIS VIDEO
The narration is AI-generated (an open-source text-to-speech voice) and is disclosed as altered or synthetic content. The script was written for this channel and checked against the biblical text and standard reference sources. Background notes (Solomon's reign around 970 to 930 BC, Gibeon and the pool at el-Jib, the Phoenicians of Tyre and Byblos and the cedars of Lebanon, temples with a similar plan such as Ain Dara, Zedekiah's Cave, copper from the Arabah, the Sabaeans of Marib and the incense trade, the Kebra Nagast and other later legends of the Queen of Sheba, the division of the kingdom, Shishak, and the later history of the Temple Mount) follow standard reference sources, and uncertain points are named as uncertain. Questions of authorship (Proverbs, the Song of Songs, Ecclesiastes) and different readings are described, not decided. Imagined scenes are framed as imagined. Nothing is invented and no sermon is added. The maps show approximate places and simplified routes.

SCRIPTURE
Scripture quotations are from the World English Bible (public domain), with Yahweh rendered "the Lord", read aloud. Passages read: 2 Samuel 12:24-25; 1 Kings 1:38-40; 2:1-4; 3:3-28; 4:20, 24-25, 29-34; 5:2-9, 12, 17-18; 6:1-3, 7, 18, 29-30, 38; 7:13-14, 21-26, 46-47; 8:1-6, 9-11, 22-23, 27-30, 54-57; 10:1-10, 22; 11:1-4, 9-13, 29-31, 41-43; 2 Chronicles 1:10; 3:1; 5:13-14; Proverbs 1:1, 7; 3:5-6, 13-18, 21-24; 4:18; 6:6-8; 15:1; 16:9; 17:22; 25:1, 11, 25; 30:24-28; Song of Songs 1:1; 2:1, 8-13; 8:6-7; Psalm 72:6-7; Psalm 127:1-2; Psalm 4:8; Ecclesiastes 1:1-7; 3:1-8, 11; 5:12; 9:7; 11:7; 12:13; Matthew 6:28-29; 12:42.

IMAGES
Public-domain paintings, engravings, prints and early photographs from Wikimedia Commons and museum collections (the Rijksmuseum, the Library of Congress Matson collection, the Metropolitan Museum of Art, the Cleveland Museum of Art and others), including works by {artists}. Full list of file pages on request in the comments.

This video is for rest and reflection. It is not medical advice. If you have trouble sleeping regularly, please talk to a doctor.

Subscribe to Lamplight Scripture for calm Bible stories for sleep.

#KingSolomon #BibleStoriesForSleep #Ecclesiastes #SleepStory #ScriptureForSleep"""
desc = desc.replace('<', '').replace('>', '')
tags = "king solomon, solomon, wisdom of solomon, bible stories for sleep, solomon for sleep, judgment of solomon, queen of sheba, solomons temple, book of proverbs, song of songs, ecclesiastes, a time for everything, psalm 127, bible sleep stories, fall asleep to the bible, scripture for sleep, christian sleep stories, calm bible reading, lamplight scripture"
comment = "Welcome, and goodnight. 🌙 For everything there is a season, and he gives sleep to his loved ones. Which of Solomon's sayings has stayed with you the longest? And which Bible story should Lamplight Scripture tell next?"
txt = f"""TITLE
{title}

DESCRIPTION
{desc}

TAGS (comma separated)
{tags}

FIRST COMMENT (posted automatically 60 minutes after it goes public via ytq/comments.json; pin it by hand)
{comment}

PLAYLIST
Bible Stories for Sleep

THUMBNAILS
thumbnail.jpg (A: Solomon for Sleep) and thumbnail_b.jpg (B: A Time for Everything) for Test & compare

UPLOAD CHECKLIST (YouTube Studio)
1. Upload video.mp4 (join the parts on branch backup-lamplight-solomon), set the thumbnail to thumbnail.jpg (add thumbnail_b.jpg in Test & compare if available).
2. Visibility: schedule for Sat 26 Dec 2026 05:30 IST (= Fri 25 Dec 2026 7:00 pm New York = 2026-12-26T00:00:00Z).
3. Audience: No, it's not made for kids.
4. Altered content: Yes (AI-generated voice).
5. Category: Education. Language: English.
6. Playlist: Bible Stories for Sleep.
7. First comment posts automatically; pin it.

SLOT
lamplight 2026-12-26 05:30 IST (2026-12-26T00:00:00Z)

Length: {length}
"""
assert len(title) <= 100 and len(desc) < 5000, (len(title), len(desc))
open(f'{B}/metadata.txt', 'w').write(txt)
json.dump(dict(title=title, comment=comment, length=length), open(f'{B}/meta_out.json','w'))
print(len(title), len(desc), artists); print("\n".join(lines))
