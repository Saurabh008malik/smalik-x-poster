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
length = ts(tl['total'])
title = "The Psalms for Sleep: Songs of Rest, Trust and Quiet Peace | Bible Stories for Sleep"
desc = f"""Settle in, dim the lights, and listen to some of the oldest songs in the world, the Psalms, read slowly and calmly for sleep. A tree planted by streams of water. A person lying down to sleep in peace. The Lord is my shepherd, green pastures and still waters. The moon and the stars on a dark hillside. The watches of the night in the desert of Judah. Pilgrims climbing the long road up to Jerusalem, singing as they go. A deer at a dry stream under the snows of Hermon. Be still, and know. The whole wide world of creation. The shadow of wings. Watchmen waiting for the morning. And a song about being known completely, even in the dark. About thirty psalms in all, from the World English Bible, with a little gentle history in between.

🌙 Best with a low volume and the screen dimmed. You can let it play through the night.

CHAPTERS
""" + "\n".join(lines) + f"""

ABOUT THIS VIDEO
The narration is AI-generated (an open-source text-to-speech voice) and is disclosed as altered or synthetic content. The script was written for this channel and checked against the text of the Psalms. Background notes (the five books of the Psalter, the psalm headings and their uncertain meaning, Selah, the Songs of Ascents and the fifteen steps in the Mishnah, the night watches, the Dead Sea Scrolls psalm copies, the Rule of Benedict and Compline with Psalms 4, 91 and 134, Psalm 8 on the Apollo 11 goodwill disc, the Gihon spring, Hermon and the springs of the Jordan, Luther's hymn on Psalm 46, Isaac Watts on Psalm 90, the Old Hundredth, the Scottish Psalter of 1650) follow standard reference sources, and uncertain points are named as uncertain. Nothing is invented and no sermon is added. The maps show approximate places and one likely pilgrim road. A few hard lines (Psalm 63:9-11, 90:7-11, 104:35, 139:19-24) are left out or mentioned gently rather than read.

SCRIPTURE
Scripture quotations are from the World English Bible (public domain), lightly adapted for reading aloud: the divine name is rendered as "the Lord". Psalms read: 1; 4; 127:1-2; 131; 23; 100; 95:1-7; 8; 19; 147:3-5; 63:1-8; 16:5-11; 134; 121; 122; 125:1-2; 133; 42; 43; 46; 62:1-8; 104:1-33; 65:9-13; 91; 61; 13; 130; 90:1-6, 12-17; 139:1-18; 103:8-14; 148:1-6; 150.

IMAGES
Public-domain paintings, engravings, manuscripts and early photographs from Wikimedia Commons and museum collections (the Utrecht Psalter, the Bay Psalm Book, the Cleveland Museum of Art, the Library of Congress Matson collection and others), including works by {artists}. Full list of file pages on request in the comments.

This video is for rest and reflection. It is not medical advice. If you have trouble sleeping regularly, please talk to a doctor.

Subscribe to Lamplight Scripture for calm Bible stories for sleep.

#PsalmsForSleep #BibleStoriesForSleep #Psalm23 #SleepStory #ScriptureForSleep"""
desc = desc.replace('<', '').replace('>', '')
tags = "psalms for sleep, bible stories for sleep, psalm 23, psalm 91, psalm 4, psalm 121, psalm 46, be still and know, the lord is my shepherd, psalms of david, bible sleep stories, fall asleep to the bible, scripture for sleep, christian sleep stories, calm bible reading, bedtime bible for adults, lamplight scripture, songs of ascents, psalm 139, psalms read aloud"
comment = "Welcome, and goodnight. 🌙 In peace I will both lay myself down and sleep. Which psalm do you return to at night? And which Bible story should Lamplight Scripture tell next?"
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
thumbnail.jpg (A: The Psalms for Sleep) and thumbnail_b.jpg (B: Lie Down in Peace) for Test & compare

UPLOAD CHECKLIST (YouTube Studio)
1. Upload video.mp4 (join the parts on branch backup-lamplight-psalms), set the thumbnail to thumbnail.jpg (add thumbnail_b.jpg in Test & compare if available).
2. Visibility: schedule for Wed 16 Dec 2026 05:30 IST (= Tue 15 Dec 2026 7:00 pm New York = 2026-12-16T00:00:00Z).
3. Audience: No, it's not made for kids.
4. Altered content: Yes (AI-generated voice).
5. Category: Education. Language: English.
6. Playlist: Bible Stories for Sleep.
7. First comment posts automatically; pin it.

SLOT
lamplight 2026-12-16 05:30 IST (2026-12-16T00:00:00Z)

Length: {length}
"""
assert len(title) <= 100 and len(desc) < 5000, (len(title), len(desc))
open(f'{B}/metadata.txt', 'w').write(txt)
json.dump(dict(title=title, comment=comment, length=length), open(f'{B}/meta_out.json','w'))
print(len(title), len(desc), artists); print("\n".join(lines))
