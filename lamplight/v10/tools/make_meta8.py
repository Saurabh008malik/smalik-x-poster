import json, collections
B = '/home/claude/lamp10'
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
BAD=('Daderot','Rijksmuseum','Internet Archive','Matson','Marie-Lan','Unknown','unknown','Coyau','Descouens','NYPL','anonymous','Anonymous','Google','Museum','Library','Byzantine Institute','After ')
arts = collections.Counter(i['artist'].strip().split(chr(10))[0].strip() for i in src if i['file'] in used and i['artist'].strip() and not any(b in i['artist'] for b in BAD) and 3<len(i['artist'].strip().split(chr(10))[0].strip())<60)
artists = ', '.join(a for a, _ in arts.most_common(14))
artists = artists.replace('Caracciolo, L', 'L. Caracciolo')
length = ts(tl['total'])
title = "Elijah and Elisha: Fire on the Mountain and a Still Small Voice | Bible Stories for Sleep"
desc = f"""Settle in, dim the lights, and listen to the stories of two prophets of ancient Israel, Elijah and Elisha, told slowly and calmly for sleep. A kingdom without rain. A prophet fed by ravens beside a quiet brook. A widow's jar of flour that never quite ran out. Fire on Mount Carmel, and a small cloud like a man's hand rising out of the sea. A tired man asleep under a broom tree, and an angel who woke him with warm bread. A great wind, an earthquake, a fire, and after the fire, a still small voice. A cloak thrown over a young man at his plough, a chariot of fire by the Jordan, a little room with a bed, a table, a chair and a lamp, and a proud general who washed seven times in the river. A gentle retelling from First and Second Kings, with the key passages read from scripture itself.

🌙 Best with a low volume and the screen dimmed. You can let it play through the night.

CHAPTERS
""" + "\n".join(lines) + f"""

ABOUT THIS VIDEO
The narration is AI-generated (an open-source text-to-speech voice) and is disclosed as altered or synthetic content. The retelling was written for this channel and checked against the text of 1 and 2 Kings. Background notes (Omri and Samaria, the Mesha Stele and the Kurkh Monolith, Baal as a storm god, Josephus quoting Menander on a drought in the days of Ethbaal, Zarephath and the Sarafand excavations, El Muhraqa on Carmel, the broom tree, Horeb and the traditional site at Jebel Musa, Elisha's Fountain at Jericho, the rivers of Damascus) follow standard reference sources, and uncertain places and readings are named as uncertain. Nothing is invented and no sermon is added. The journey maps show one likely route; the text does not record the roads taken. Hard passages (1 Kings 18:40, the death of Naboth) are summarized gently rather than read.

SCRIPTURE
Scripture quotations are from the World English Bible (public domain), lightly adapted for reading aloud: the divine name is rendered as "the Lord". Passages read: 1 Kings 16:29-33; 17:1-24; 18:1-39, 41-46 (verse 40 summarized); 19:1-21; 21:1-4, 27-29; 2 Kings 2:1-14, 19-22; 4:1-10, 18-21, 32-37; 5:1-4, 9-14; 6:15-17; 13:14.

IMAGES
Public-domain engravings, paintings and early photographs from Wikimedia Commons and museum collections (Rijksmuseum, Cleveland Museum of Art, the Library of Congress Matson collection and others), including works by {artists}. Full list of file pages on request in the comments.

This video is for rest and reflection. It is not medical advice. If you have trouble sleeping regularly, please talk to a doctor.

Subscribe to Lamplight Scripture for calm Bible stories for sleep.

#BibleStoriesForSleep #Elijah #Elisha #SleepStory #ScriptureForSleep"""
desc = desc.replace('<', '').replace('>', '')
tags = "bible stories for sleep, elijah, elisha, elijah and elisha, still small voice, mount carmel, chariot of fire, 1 kings, 2 kings, elijah fed by ravens, widow of zarephath, naaman, fall asleep to the bible, bible sleep stories, christian sleep stories, scripture for sleep, bedtime bible stories for adults, calm bible reading, lamplight scripture, prophets of the bible"
comment = "Welcome, and goodnight. 🌙 After the wind, the earthquake and the fire, a still small voice. Where in the world are you listening from tonight? And which Bible story should Lamplight Scripture tell next?"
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
thumbnail.jpg (A: Elijah & Elisha) and thumbnail_b.jpg (B: A Still Small Voice) for Test & compare

UPLOAD CHECKLIST (YouTube Studio)
1. Upload video.mp4 (join the parts on branch backup-lamplight-elijah), set the thumbnail to thumbnail.jpg (add thumbnail_b.jpg in Test & compare if available).
2. Visibility: schedule for Sat 12 Dec 2026 05:30 IST (= Fri 11 Dec 2026 7:00 pm New York = 2026-12-12T00:00:00Z).
3. Audience: No, it's not made for kids.
4. Altered content: Yes (AI-generated voice).
5. Category: Education. Language: English.
6. Playlist: Bible Stories for Sleep.
7. First comment posts automatically; pin it.

SLOT
lamplight 2026-12-12 05:30 IST (2026-12-12T00:00:00Z)

Length: {length}
"""
assert len(title) <= 100 and len(desc) < 5000, (len(title), len(desc))
open(f'{B}/metadata.txt', 'w').write(txt)
json.dump(dict(title=title, comment=comment, length=length), open(f'{B}/meta_out.json','w'))
print(len(title), len(desc), artists); print("\n".join(lines))
