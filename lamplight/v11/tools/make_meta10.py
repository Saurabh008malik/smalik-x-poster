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
artists = 'Rembrandt, Bartolomé Esteban Murillo, James Tissot, David Roberts, John Everett Millais, Jacopo Bassano, Pieter Lastman, Godfried Schalcken, Abraham Bosse, Alexandre-Gabriel Decamps, Marten van Valckenborch, the Master of the Prodigal Son, John Singer Sargent, Félix Bonfils, Karimeh Abbud, Frank Scholten and the American Colony Photo Department'
length = ts(tl['total'])
title = "The Parables of Jesus for Sleep: Lost Sheep, Lamps and a Father Who Runs | Bible Stories for Sleep"
desc = f"""Settle in, dim the lights, and listen to the parables of Jesus, the short stories he told by the Sea of Galilee, retold slowly and calmly for sleep. A sower throwing seed across a stony hillside. A farmer who goes to bed while his seed grows. A mustard seed, a lump of leaven, a buried treasure and a pearl. A traveller on the lonely road down to Jericho, and a Samaritan who stops. A shepherd searching the dark hills for one lost sheep. A woman sweeping her house by lamplight for one lost coin. A son walking home, and a father who runs. Lilies of the field and a house on the rock. A great supper with its doors flung open. A knock at midnight. Workers hired at the eleventh hour. Ten young women waiting with their lamps. And the good shepherd who calls his sheep by name. Each story is told in plain words and then read from the World English Bible.

🌙 Best with a low volume and the screen dimmed. You can let it play through the night.

CHAPTERS
""" + "\n".join(lines) + f"""

ABOUT THIS VIDEO
The narration is AI-generated (an open-source text-to-speech voice) and is disclosed as altered or synthetic content. The script was written for this channel and checked against the text of the gospels. Background notes (the Sea of Galilee and Capernaum, the first-century Galilee boat found in 1986, sowing and harvest in the land, leaven and the three measures of flour, buried coin hoards, the Jerusalem to Jericho road and the Wadi Qelt, Samaritans and Mount Gerizim, the denarius, the drachma and the talent, carob pods, the Good Shepherd in the Roman catacombs, Rembrandt's Return of the Prodigal Son, the Church of the Beatitudes, the wise and foolish virgins on cathedral portals, the hours of the working day, sheepfolds and shepherds described by nineteenth-century travellers) follow standard reference sources, and uncertain points are named as uncertain. Imagined scenes are framed as imagined. Nothing is invented and no sermon is added. The maps show approximate places and a simplified route.

SCRIPTURE
Scripture quotations are from the World English Bible (public domain), read aloud. Passages read: Mark 4:1-2, 26-34; Matthew 13:1-9, 18-23, 33, 44-48; Luke 10:25-37; Luke 15:1-32; Matthew 5:14-16; 6:25-34; 7:24-27; Luke 12:16-21; 14:16-24; Luke 11:5-10; 18:1-14; Matthew 18:23-35; 20:1-16; Matthew 25:1-21, 24-25; John 10:1-5, 11-15; Matthew 11:28-30.

IMAGES
Public-domain paintings, engravings and early photographs from Wikimedia Commons and museum collections (the Rijksmuseum, the Brooklyn Museum, the Library of Congress Matson collection and others), including works by {artists}. Full list of file pages on request in the comments.

This video is for rest and reflection. It is not medical advice. If you have trouble sleeping regularly, please talk to a doctor.

Subscribe to Lamplight Scripture for calm Bible stories for sleep.

#ParablesOfJesus #BibleStoriesForSleep #ProdigalSon #SleepStory #ScriptureForSleep"""
desc = desc.replace('<', '').replace('>', '')
tags = "parables of jesus, bible stories for sleep, parables of jesus for sleep, prodigal son, good samaritan, lost sheep, parable of the sower, ten virgins, parable of the talents, good shepherd, bible sleep stories, fall asleep to the bible, scripture for sleep, christian sleep stories, calm bible reading, bedtime bible for adults, lamplight scripture, sea of galilee, gospel of luke, stories jesus told"
comment = "Welcome, and goodnight. 🌙 Come to me, all you who labor and are heavily burdened, and I will give you rest. Which parable has stayed with you the longest? And which Bible story should Lamplight Scripture tell next?"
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
thumbnail.jpg (A: The Parables of Jesus) and thumbnail_b.jpg (B: Lost, and Found) for Test & compare

UPLOAD CHECKLIST (YouTube Studio)
1. Upload video.mp4 (join the parts on branch backup-lamplight-parables), set the thumbnail to thumbnail.jpg (add thumbnail_b.jpg in Test & compare if available).
2. Visibility: schedule for Sat 19 Dec 2026 05:30 IST (= Fri 18 Dec 2026 7:00 pm New York = 2026-12-19T00:00:00Z).
3. Audience: No, it's not made for kids.
4. Altered content: Yes (AI-generated voice).
5. Category: Education. Language: English.
6. Playlist: Bible Stories for Sleep.
7. First comment posts automatically; pin it.

SLOT
lamplight 2026-12-19 05:30 IST (2026-12-19T00:00:00Z)

Length: {length}
"""
assert len(title) <= 100 and len(desc) < 5000, (len(title), len(desc))
open(f'{B}/metadata.txt', 'w').write(txt)
json.dump(dict(title=title, comment=comment, length=length), open(f'{B}/meta_out.json','w'))
print(len(title), len(desc), artists); print("\n".join(lines))
