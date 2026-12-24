import json, collections
B = '/home/claude/lamp15'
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
artists = 'Nicolas Poussin, Titian, Paolo Veronese, Rembrandt, Bartolomé Esteban Murillo, Jacopo Tintoretto, Joachim Patinir, Pieter Bruegel the Elder, Giotto, Leonardo da Vinci, William Holman Hunt, Helene Schjerfbeck, Moritz Daniel Oppenheim, Albert Edelfelt, William-Adolphe Bouguereau, Caspar David Friedrich, Arkhip Kuindzhi, Eugène Delacroix, Vincent van Gogh, Edward Lear, David Roberts, Gustav Bauernfeind, Frederic Edwin Church, Félix Bonfils, Frank Scholten and the American Colony Photo Department'
length = ts(tl['total'])
title = "The Gospel of John for Sleep: The Word, the Wedding at Cana and the Light of the World"
desc = f"""Settle in, dim the lights, and take a long, slow walk through the Gospel of John, retold calmly for sleep. In the beginning was the Word, and a light the darkness could not overcome. A voice by the river Jordan, and a stranger saying, come and see. Six stone jars at a village wedding in Cana. A visitor in the night, and the sound of the wind. A woman at a well at noon. A father's long walk home, and a pool with five porches. Five barley loaves on the green grass, and a boat on a dark lake. The great lamps of the Feast of Tabernacles, and a man who washed in Siloam and saw. The good shepherd, and a friend called Lazarus. Perfume at Bethany, and a basin of water. Don't let your heart be troubled. And then a garden in the morning, and breakfast by a charcoal fire on the shore. The story is told in plain words, with the key passages read from the World English Bible.

🌙 Best with a low volume and the screen dimmed. You can let it play through the night.

CHAPTERS
""" + "\n".join(lines) + f"""

ABOUT THIS VIDEO
The narration is AI-generated (an open-source text-to-speech voice) and is disclosed as altered or synthetic content. The script was written for this channel and checked against the biblical text and standard reference sources. Background notes (the tradition linking the gospel with John and Ephesus, the Rylands papyrus fragment, stone water vessels and the metretes, the Bethesda excavations by Saint Anne's Church, Jacob's well at Nablus, the Capernaum synagogue, the Feast of Tabernacles as described in the Mishnah, the Siloam pool found in 2004, Josephus on the golden vine of the Temple, and John Newton's hymn) follow standard reference sources; uncertain places such as Cana and Bethany beyond the Jordan are named as uncertain, later traditions are labelled as traditions, and the passages missing from the oldest manuscripts are noted. The crucifixion is told briefly and gently. Imagined scenes are framed as imagined. The maps show approximate places and simplified routes.

SCRIPTURE
Scripture quotations are from the World English Bible (public domain), with Yahweh rendered "the Lord", read aloud. Passages read: John 1:1-5; 1:9-14; 1:16-18; 1:19-23; 1:29-34; 1:35-39; 1:40-42; 1:45-51; 2:1-5; 2:6-11; 3:1-8; 3:16-17; 3:19-21; 4:5-15; 4:19-26; 4:28-30; 4:39-42; 4:46-53; 5:1-3; 5:5-9; 6:1-13; 6:16-21; 6:32-35; 6:68-69; 7:37-39; 8:12; 9:1-7; 9:25; 9:35-38; 10:1-4; 10:11; 10:14-15; 11:20-27; 11:32-36; 11:38-44; 12:1-8; 12:12-15; 13:1-5; 13:12-15; 13:34-35; 14:1-3; 14:18; 14:25-27; 15:1-5; 15:9-11; 15:15; 16:33; 19:25-27; 19:41-42; 20:11-18; 20:29; 21:4-13; 20:30-31; 21:25.

IMAGES
Public-domain paintings, engravings, drawings and early photographs from Wikimedia Commons and museum collections (the Library of Congress Matson collection, the Rijksmuseum, the Metropolitan Museum of Art, the Cleveland Museum of Art and others), including works by {artists}. Full list of file pages on request in the comments.

This video is for rest and reflection. It is not medical advice. If you have trouble sleeping regularly, please talk to a doctor.

Subscribe to Lamplight Scripture for calm Bible stories for sleep.

#GospelOfJohn #BibleStoriesForSleep #Epiphany #SleepStory #ScriptureForSleep"""
desc = desc.replace('<', '').replace('>', '')
tags = "gospel of john, john bible, book of john, wedding at cana, water into wine, light of the world, good shepherd, lazarus, nicodemus, woman at the well, bible stories for sleep, john for sleep, bible for sleep, bible sleep stories, fall asleep to the bible, scripture for sleep, christian sleep stories, calm bible reading, epiphany, lamplight scripture"
comment = "Welcome, and goodnight. 🌙 This one is full of small quiet moments: six stone jars filled to the brim, a visitor in the night, a woman leaving her water jar at the well, two words at Bethany, and breakfast by a fire on the beach. Which moment stays with you? And which Bible story should Lamplight Scripture tell next?"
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
thumbnail.jpg (A: John for Sleep) and thumbnail_b.jpg (B: Water into Wine) for Test & compare (both in the GitHub repo folder lamplight/v15)

UPLOAD CHECKLIST (YouTube Studio)
1. Upload video.mp4 (join the parts on branch backup-lamplight-john), set the thumbnail to thumbnail.jpg (add thumbnail_b.jpg in Test & compare if available).
2. Visibility: schedule for Wed 6 Jan 2027 05:30 IST (= Tue 5 Jan 2027 7:00 pm New York = 2027-01-06T00:00:00Z).
3. Audience: No, it's not made for kids.
4. Altered content: Yes (AI-generated voice).
5. Category: Education. Language: English.
6. Playlist: Bible Stories for Sleep.
7. First comment posts automatically; pin it.

SLOT
lamplight 2027-01-06 05:30 IST (2027-01-06T00:00:00Z)

Length: {length}
"""
assert len(title) <= 100 and len(desc) < 5000, (len(title), len(desc))
open(f'{B}/metadata.txt', 'w').write(txt)
json.dump(dict(title=title, comment=comment, length=length), open(f'{B}/meta_out.json','w'))
print(len(title), len(desc), artists); print("\n".join(lines))
