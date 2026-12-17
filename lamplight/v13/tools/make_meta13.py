import json, collections
B = '/home/claude/lamp13'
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
artists = 'Rembrandt, William Blake, Eugène Delacroix, James Tissot, Gustave Doré, Paolo Veronese, Ferdinand Bol, Guercino, Benjamin West, Bartholomeus Breenbergh, Hendrick ter Brugghen, Jacob Jordaens, Govert Flinck, Arent de Gelder, Claude Lorrain, Jean-Baptiste Camille Corot, Jan Victors, Wenceslaus Hollar, Julius Schnorr von Carolsfeld, David Roberts, Caspar David Friedrich, Vincent van Gogh, Thomas Cole, Anton Mauve, Jean-François Millet, Arkhip Kuindzhi and the American Colony Photo Department'
length = ts(tl['total'])
title = "Jacob for Sleep: The Ladder, the Wrestling and the Road Home | Bible Stories for Sleep"
desc = f"""Settle in, dim the lights, and spend a long, slow evening with Jacob, retold calmly for sleep. A girl at a well who watered ten thirsty camels. Twin brothers and a bowl of red lentil stew. Isaac digging the old wells again until he found room. A blessing stolen in a dark tent. A young man running from home who slept with a stone for a pillow and saw a stairway to heaven: I am with you, and will keep you, wherever you go. Rachel at the well, and seven years that seemed like a few days. Leah, the sister who was not chosen, and was seen. Twenty years of frost and heat, and sleep that fled from his eyes. A heap of stones in the hills of Gilead: the Lord watch between me and you. A long night of wrestling at the river Jabbok, and a new name, Israel. A brother who ran to meet him. And the road home to Bethel, Bethlehem and Hebron. The story is told in plain words, with the key passages read from the World English Bible.

🌙 Best with a low volume and the screen dimmed. You can let it play through the night.

CHAPTERS
""" + "\n".join(lines) + f"""

ABOUT THIS VIDEO
The narration is AI-generated (an open-source text-to-speech voice) and is disclosed as altered or synthetic content. The script was written for this channel and checked against the biblical text and standard reference sources. Background notes (Haran and its ruins, Beersheba, Bethel and the village of Beitin, the river Jabbok, today the Zarqa, Gilead and its balm, Shechem and Jacob's Well, Rachel's Tomb near Bethlehem, the cave of Machpelah at Hebron, Victorian Mizpah jewelry, and the 1841 hymn Nearer, My God, to Thee by Sarah Flower Adams) follow standard reference sources, and uncertain places are named as uncertain. One rabbinic legend about Leah is told and labelled as a legend. Hard passages, such as the stolen blessing and the events at Shechem, are described honestly and gently. Imagined scenes are framed as imagined. Nothing is invented and no sermon is added. The maps show approximate places and simplified routes.

SCRIPTURE
Scripture quotations are from the World English Bible (public domain), with Yahweh rendered "the Lord", read aloud. Passages read: Genesis 24:12-20, 63-67; 25:21-34; 26:2-5, 18-25; 27:1-4, 18-38; 28:10-22; 29:1-35; 30:22-30; 31:3, 17-24, 38-49, 55; 32:1-2, 9-12, 22-31; 33:1-4, 8-11, 17-20; 35:6-7, 9-12, 16-20, 27-29; 48:15-16; Numbers 6:24-26.

IMAGES
Public-domain paintings, engravings, drawings and early photographs from Wikimedia Commons and museum collections (the Rijksmuseum, the Library of Congress Matson and Photochrom collections, the Metropolitan Museum of Art, the Jewish Museum in New York and others), including works by {artists}. Full list of file pages on request in the comments.

This video is for rest and reflection. It is not medical advice. If you have trouble sleeping regularly, please talk to a doctor.

Subscribe to Lamplight Scripture for calm Bible stories for sleep.

#JacobsLadder #BibleStoriesForSleep #Genesis #SleepStory #ScriptureForSleep"""
desc = desc.replace('<', '').replace('>', '')
tags = "jacob, jacobs ladder, jacob and esau, jacob and rachel, jacob wrestling with god, bible stories for sleep, jacob for sleep, book of genesis, genesis for sleep, israel name, bethel, bible sleep stories, fall asleep to the bible, scripture for sleep, christian sleep stories, calm bible reading, lamplight scripture"
comment = "Welcome, and goodnight. 🌙 I am with you, and will keep you, wherever you go. Which part of Jacob's story stays with you: the stairway at Bethel, the seven years for Rachel, the night at the river, or Esau running to meet him? And which Bible story should Lamplight Scripture tell next?"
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
thumbnail.jpg (A: Jacob for Sleep) and thumbnail_b.jpg (B: Jacob's Ladder) for Test & compare (both in the GitHub repo folder lamplight/v13)

UPLOAD CHECKLIST (YouTube Studio)
1. Upload video.mp4 (join the parts on branch backup-lamplight-jacob), set the thumbnail to thumbnail.jpg (add thumbnail_b.jpg in Test & compare if available).
2. Visibility: schedule for Wed 30 Dec 2026 05:30 IST (= Tue 29 Dec 2026 7:00 pm New York = 2026-12-30T00:00:00Z).
3. Audience: No, it's not made for kids.
4. Altered content: Yes (AI-generated voice).
5. Category: Education. Language: English.
6. Playlist: Bible Stories for Sleep.
7. First comment posts automatically; pin it.

SLOT
lamplight 2026-12-30 05:30 IST (2026-12-30T00:00:00Z)

Length: {length}
"""
assert len(title) <= 100 and len(desc) < 5000, (len(title), len(desc))
open(f'{B}/metadata.txt', 'w').write(txt)
json.dump(dict(title=title, comment=comment, length=length), open(f'{B}/meta_out.json','w'))
print(len(title), len(desc), artists); print("\n".join(lines))
