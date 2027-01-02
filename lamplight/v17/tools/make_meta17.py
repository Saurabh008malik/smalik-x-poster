import json, collections
B = '/home/claude/lamp17'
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
artists = 'Gerbrand van den Eeckhout, Rembrandt, Joshua Reynolds, John Singleton Copley, Jan Victors, Samuel van Hoogstraten, Nicolas Poussin, Claude Lorrain, Paolo Veronese, Maerten van Heemskerck, Hans Holbein the Younger, James Tissot, Gustave Doré, John Rogers Herbert, David Roberts, Caspar David Friedrich, Arkhip Kuindzhi, Ivan Aivazovsky, Jean-François Millet, Anton Mauve and the American Colony Photo Department'
length = ts(tl['total'])
import re as _re, glob as _g
_ps=[]
for _f in sorted(_g.glob(B+'/draft/ch*.txt')):
    for _c,_r in _re.findall(r'\{\{(\w+) ([\d:\-]+)\}\}', open(_f).read()): _ps.append(_r)
PASSAGES='1 Samuel '+'; '.join(_ps)
title = "Fall Asleep to the Story of Samuel: A Lamp in the Temple and a Voice in the Night"
desc = f"""A lamp is burning low in the house of the Lord at Shiloh, and a boy hears his name in the dark. This is the story of Samuel, told slowly for sleep, from his mother's silent prayer to the day all Israel gathered to mourn him at his house in Ramah.

We follow one man the whole way: Hannah pouring out her soul by the doorpost, a little robe brought up the hill every year, the old priest Eli and his sons, the night of the call and the words "Speak, for your servant hears", a runner from the battle, two cows lowing on the road to Beth Shemesh, water poured out at Mizpah and a stone called Ebenezer, the elders asking for a king, a tall young man looking for lost donkeys and a night on a roof, "Whose ox have I taken?", and the youngest son called in from the sheep at Bethlehem. Told in plain words, with the key passages read from the World English Bible. The thread through it all: Samuel listens first, and only then speaks.

🌙 Best with a low volume and the screen dimmed. You can let it play through the night.

CHAPTERS
""" + "\n".join(lines) + f"""

ABOUT THIS VIDEO
The narration is AI-generated (an open-source text-to-speech voice) and is disclosed as altered or synthetic content. The script was written for this channel and checked against the biblical text and standard reference sources. Background notes (Tel Shiloh and its excavations, Aphek, Ashdod, Tel Beth Shemesh, Mizpah, Bethel and Gilgal, Joshua Reynolds' The Infant Samuel, Robert Robinson's hymn, Nebi Samwil, the Talmud on who wrote the book, the Septuagint, the Samuel scroll from Qumran Cave 4, and the old debate about Endor) follow standard reference sources; uncertain places such as Ramah, Mizpah and Gilgal are named as uncertain, traditions are labelled as traditions, and the hard passages are told briefly and honestly. Imagined scenes are framed as imagined. The maps show approximate places and simplified routes.

SCRIPTURE
Scripture quotations are from the World English Bible (public domain), with Yahweh rendered "the Lord", read aloud. Passages read: {PASSAGES}.

IMAGES
Public-domain paintings, engravings, drawings and early photographs from Wikimedia Commons and museum collections (the Library of Congress Matson collection, the Rijksmuseum, the Metropolitan Museum of Art, the Cleveland Museum of Art and others), including works by {artists}. Full list of file pages on request in the comments.

This video is for rest and reflection. It is not medical advice. If you have trouble sleeping regularly, please talk to a doctor.

Subscribe to Lamplight Scripture for calm Bible stories for sleep.

#Samuel #BibleStoriesForSleep #OldTestament #SleepStory #ScriptureForSleep"""
desc = desc.replace('<', '').replace('>', '')
tags = "samuel, prophet samuel, story of samuel, 1 samuel, hannah, hannah prayer, eli and samuel, speak lord your servant hears, ark of the covenant, saul anointed king, samuel anoints david, bible stories for sleep, fall asleep to the bible, bible for sleep, bible sleep stories, scripture for sleep, christian sleep stories, calm bible reading, old testament stories, lamplight scripture"
comment = "Goodnight, and welcome. 🌙 Samuel's whole life seems to turn on one quiet sentence: Speak, for your servant hears. Which moment stayed with you: Hannah's silent prayer, the little robe every year, the boy running three times to Eli's bed, or the cows lowing on the road home? And which Bible story should Lamplight Scripture tell next?"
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
thumbnail.jpg (A: Samuel, portrait close up) and thumbnail_b.jpg (B: the temple lamp, The Voice in the Night) for Test & compare (both in the GitHub repo folder lamplight/v17)

UPLOAD CHECKLIST (YouTube Studio)
1. Upload video.mp4 (join the parts on branch backup-lamplight-samuel), set the thumbnail to thumbnail.jpg (add thumbnail_b.jpg in Test & compare if available).
2. Visibility: schedule for Sat 9 Jan 2027 05:30 IST (= Fri 8 Jan 2027 7:00 pm New York = 2027-01-09T00:00:00Z).
3. Audience: No, it's not made for kids.
4. Altered content: Yes (AI-generated voice).
5. Category: Education. Language: English.
6. Playlist: Bible Stories for Sleep.
7. First comment posts automatically; pin it.

SLOT
lamplight 2027-01-09 05:30 IST (2027-01-09T00:00:00Z)

Length: {length}
"""
assert len(title) <= 100 and len(desc) < 5000, (len(title), len(desc))
open(f'{B}/metadata.txt', 'w').write(txt)
json.dump(dict(title=title, comment=comment, length=length), open(f'{B}/meta_out.json','w'))
print(len(title), len(desc), artists); print("\n".join(lines))
