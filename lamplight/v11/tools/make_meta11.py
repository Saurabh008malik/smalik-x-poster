import json, collections
B = '/home/claude/lamp11'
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
artists = 'Michelangelo, Taddeo Gaddi, Ugolino di Nerio, Lorenzo Monaco, Perugino, Piero della Francesca, Antonio Balestra, Gustave Doré, Edward Hicks, David Roberts, Edward Lear, Frederic Edwin Church, Gustav Bauernfeind, Domenico Veneziano, Andrea Mantegna, Peter Paul Rubens, Rembrandt, Félix Bonfils, Daniel B. Shepp and the American Colony Photo Department'
#, Bartolomé Esteban Murillo, James Tissot, David Roberts, John Everett Millais, Jacopo Bassano, Pieter Lastman, Godfried Schalcken, Abraham Bosse, Alexandre-Gabriel Decamps, Marten van Valckenborch, the Master of the Prodigal Son, John Singer Sargent, Félix Bonfils, Karimeh Abbud, Frank Scholten and the American Colony Photo Department'
length = ts(tl['total'])
title = "Isaiah for Sleep: Comfort, My People, and the Promise of Light | Bible Stories for Sleep"
desc = f"""Settle in, dim the lights, and spend a long, slow evening with the book of the prophet Isaiah, retold calmly for sleep. A young man in the temple in the year King Uzziah died, hearing the seraphim sing holy, holy, holy. A song about a vineyard. A frightened king by the upper pool, and a child named Immanuel. The people who walked in darkness seeing a great light. A green shoot from the stump of Jesse, and the wolf lying down with the lamb. The Assyrian army outside Jerusalem, and King Hezekiah spreading a letter before the Lord. A tunnel cut through the rock, and a shadow on the steps. Then the gentle voice of chapter forty: comfort, comfort my people. Wings like eagles. Feet on the mountains bringing good news. Arise, shine, for your light has come. And at the end, a scroll found in a cave by the Dead Sea, and some of Isaiah's quietest words of rest. The story is told in plain words, with the key passages read from the World English Bible.

🌙 Best with a low volume and the screen dimmed. You can let it play through the night.

CHAPTERS
""" + "\n".join(lines) + f"""

ABOUT THIS VIDEO
The narration is AI-generated (an open-source text-to-speech voice) and is disclosed as altered or synthetic content. The script was written for this channel and checked against the text of Isaiah and standard reference sources. Background notes (Jerusalem and the Gihon spring in the 700s BC, Uzziah in 2 Chronicles 26, the Syro-Ephraimite war, Sennacherib's campaign of 701 BC, the Taylor Prism and the Lachish reliefs in the British Museum, Herodotus, Hezekiah's tunnel and the Siloam inscription found in 1880, the Babylonian exile and the Al-Yahudu tablets, Cyrus and the Cyrus Cylinder, Ezra, Handel's Messiah and its first performance in Dublin on 13 April 1742, Edward Hicks and the Peaceable Kingdom, the seven haftarot of consolation, Saint Jerome, the Great Isaiah Scroll from Qumran Cave 1 and the Shrine of the Book) follow standard reference sources, and uncertain points are named as uncertain. Different readings of Isaiah (one author or several, the Immanuel sign, the suffering servant) are described, not decided. Imagined scenes are framed as imagined. Nothing is invented and no sermon is added. The maps show approximate places and simplified routes.

SCRIPTURE
Scripture quotations are from the World English Bible (public domain), with Yahweh rendered "the Lord", read aloud. Passages read: Isaiah 1:1; 2:2-5; 5:1-7; 6:1-8; 7:1-4, 10-14; 9:2-7; 11:1-10; 37:14-20, 33-38; 38:1-8; 40:1-11, 25-31; 41:10; 43:1-3; 44:24-28; 45:1; 52:7-10; 53:1-6; 55:1-3, 8-13; 60:1-5, 19-20; 61:1-3; 26:3; 30:15; 32:17-18; 46:4; 54:10; 66:13; 35:1-10; 2 Kings 20:20; 2 Chronicles 32:30; Luke 4:16-21.

IMAGES
Public-domain paintings, engravings, reliefs and early photographs from Wikimedia Commons and museum collections (the Library of Congress Matson collection, the Metropolitan Museum of Art, the National Gallery of Art and others), including works by {artists}. Full list of file pages on request in the comments.

This video is for rest and reflection. It is not medical advice. If you have trouble sleeping regularly, please talk to a doctor.

Subscribe to Lamplight Scripture for calm Bible stories for sleep.

#Isaiah #BibleStoriesForSleep #Advent #SleepStory #ScriptureForSleep"""
desc = desc.replace('<', '').replace('>', '')
tags = "isaiah, book of isaiah, bible stories for sleep, isaiah for sleep, comfort my people, isaiah 40, isaiah 9, prince of peace, advent bible reading, christmas bible stories, peaceable kingdom, hezekiah, dead sea scrolls, great isaiah scroll, bible sleep stories, fall asleep to the bible, scripture for sleep, christian sleep stories, calm bible reading, lamplight scripture"
comment = "Welcome, and goodnight. 🌙 Those who wait for the Lord will renew their strength. Which words of Isaiah have stayed with you the longest? And which Bible story should Lamplight Scripture tell next?"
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
thumbnail.jpg (A: Isaiah) and thumbnail_b.jpg (B: Comfort, My People) for Test & compare

UPLOAD CHECKLIST (YouTube Studio)
1. Upload video.mp4 (join the parts on branch backup-lamplight-isaiah), set the thumbnail to thumbnail.jpg (add thumbnail_b.jpg in Test & compare if available).
2. Visibility: schedule for Wed 23 Dec 2026 05:30 IST (= Tue 22 Dec 2026 7:00 pm New York = 2026-12-23T00:00:00Z).
3. Audience: No, it's not made for kids.
4. Altered content: Yes (AI-generated voice).
5. Category: Education. Language: English.
6. Playlist: Bible Stories for Sleep.
7. First comment posts automatically; pin it.

SLOT
lamplight 2026-12-23 05:30 IST (2026-12-23T00:00:00Z)

Length: {length}
"""
assert len(title) <= 100 and len(desc) < 5000, (len(title), len(desc))
open(f'{B}/metadata.txt', 'w').write(txt)
json.dump(dict(title=title, comment=comment, length=length), open(f'{B}/meta_out.json','w'))
print(len(title), len(desc), artists); print("\n".join(lines))
