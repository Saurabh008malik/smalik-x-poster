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
artists = 'David Roberts, Ivan Aivazovsky, Maarten van Heemskerck, Philip Galle, Jean-Léon Gérôme, Carlo Antonio Tavella, Gustave Doré, Caspar David Friedrich, Willem van de Velde the Younger, Jan Porcellis, Félix Bonfils, Aleijadinho, Johann Wolfgang Baumgartner and the plates of Austen Henry Layard'
length = ts(tl['total'])
import re as _re, glob as _g
_ps=[]
for _f in sorted(_g.glob(B+'/draft/ch*.txt')):
    for _c,_r in _re.findall(r'\{\{(\w+) ([\d:\-]+)\}\}', open(_f).read()): _ps.append(_r)
BK=dict(JON='Jonah',GEN='Genesis',EXO='Exodus',PSA='Psalm',PRO='Proverbs',JOL='Joel',JER='Jeremiah',EZK='Ezekiel',ACT='Acts',MAT='Matthew',LUK='Luke')
BK['2KI']='2 Kings'; BK['2CH']='2 Chronicles'; BK['1KI']='1 Kings'
_ps=[]
for _f in sorted(_g.glob(B+'/draft/ch*.txt')):
    for _c,_r in _re.findall(r'\{\{(\w+) ([\d:\-]+)\}\}', open(_f).read()):
        s=BK[_c]+' '+_r
        if s not in _ps: _ps.append(s)
PASSAGES='; '.join(_ps)
title = "Jonah and the Great Fish: The Long Road to Nineveh | A Calm Bible Story for Sleep"
desc = f"""A ship is breaking up in a storm, and far down in the hold a man is fast asleep. "What do you mean, sleeper?" This is the story of Jonah, told slowly for sleep, one place at a time along his road.

From the hill village of Gath-hepher in Galilee, down to the old port of Joppa, out onto the sea toward Tarshish, into the deep for three days and three nights, up onto the dry land, along the long road east past Damascus and over the Euphrates, into the streets of Nineveh, and out to a little shelter on the east side of the city, under a plant that came up in a night. Told in plain words, with most of the book of Jonah read from the World English Bible along the way. The thread through it all: a mercy wider than the one who carries it, and a book that ends with God's question.

🌙 Best with a low volume and the screen dimmed. You can let it play through the night.

CHAPTERS
""" + "\n".join(lines) + f"""

ABOUT THIS VIDEO
The narration is AI-generated (an open-source text-to-speech voice) and is disclosed as altered or synthetic content. The script was written for this channel and checked against the biblical text and standard reference sources. Background notes (Gath-hepher and Jerome's note on Jonah's tomb, Jeroboam II, Joppa and Josephus, the ships of Tarshish and where Tarshish may have been, Nineveh, Kuyunjik and Nebi Yunus, Sennacherib's city and Layard's excavations, the Yom Kippur reading, the sign of Jonah in Matthew and Luke, Jonah in early Christian art, the Talmud on who wrote down the Twelve, the Septuagint's "three days", and Augustine's letter to Jerome about the gourd and the ivy) follow standard reference sources. Traditions are labelled as traditions, and the places where readers and scholars disagree are told as open questions. The journey from the sea to Nineveh is not described in the Bible: that chapter is imagined and framed as imagined, and the maps show one likely route, simplified.

SCRIPTURE
Scripture quotations are from the World English Bible (public domain), with Yahweh rendered "the Lord", read aloud. Passages read: {PASSAGES}.

IMAGES
Public-domain paintings, engravings, drawings, reliefs and early photographs from Wikimedia Commons and museum collections (the Rijksmuseum, the Metropolitan Museum of Art, Royal Museums Greenwich and others), including works by {artists}. Full list of file pages on request in the comments.

This video is for rest and reflection. It is not medical advice. If you have trouble sleeping regularly, please talk to a doctor.

Subscribe to Lamplight Scripture for calm Bible stories for sleep.

#Jonah #BibleStoriesForSleep #OldTestament #SleepStory #ScriptureForSleep"""
desc = desc.replace('<', '').replace('>', '')
tags = "jonah, jonah and the whale, jonah and the great fish, story of jonah, book of jonah, prophet jonah, nineveh, jonah bible story, sign of jonah, minor prophets, bible stories for sleep, fall asleep to the bible, bible for sleep, bible sleep stories, scripture for sleep, christian sleep stories, calm bible reading, old testament stories, lamplight scripture"
comment = "Sleep well. 🌊 The book of Jonah ends not with an answer but with a question: Shouldn't I be concerned for that great city? Which stop on Jonah's road stayed with you: the sailors rowing hard to save him, the song from inside the fish, the king of Nineveh sitting in ashes, or the little plant that came up in a night? And which Bible story should we tell next?"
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
thumbnail.jpg (A: the ship in the storm, JONAH across the bottom) and thumbnail_b.jpg (B: the great fish, The Long Road to Nineveh) for Test & compare (both in the GitHub repo folder lamplight/v17)

UPLOAD CHECKLIST (YouTube Studio)
1. Upload video.mp4 (join the parts on branch backup-lamplight-jonah), set the thumbnail to thumbnail.jpg (add thumbnail_b.jpg in Test & compare if available).
2. Visibility: schedule for Wed 13 Jan 2027 05:30 IST (= Tue 12 Jan 2027 7:00 pm New York = 2027-01-13T00:00:00Z).
3. Audience: No, it's not made for kids.
4. Altered content: Yes (AI-generated voice).
5. Category: Education. Language: English.
6. Playlist: Bible Stories for Sleep.
7. First comment posts automatically; pin it.

SLOT
lamplight 2027-01-13 05:30 IST (2027-01-13T00:00:00Z)

Length: {length}
"""
assert len(title) <= 100 and len(desc) < 5000, (len(title), len(desc))
open(f'{B}/metadata.txt', 'w').write(txt)
json.dump(dict(title=title, comment=comment, length=length), open(f'{B}/meta_out.json','w'))
print(len(title), len(desc), artists); print("\n".join(lines))
