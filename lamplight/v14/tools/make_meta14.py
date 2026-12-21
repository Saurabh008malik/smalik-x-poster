import json, collections
B = '/home/claude/lamp14'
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
artists = 'Raphael, Rembrandt, Caravaggio, Nicolas Poussin, Valentin de Boulogne, Giovanni Paolo Panini, Pieter Bruegel the Elder, Giotto, Benozzo Gozzoli, Moretto da Brescia, Adam Elsheimer, Jan Lievens, Jusepe de Ribera, Bartholomeus Breenbergh, Jacob van Ruisdael, Philip Galle, Frederic Edwin Church, David Roberts, Gustav Bauernfeind, Edward Lear, Ivan Aivazovsky, Anton Melbye, Raden Saleh, Thomas Cole, John Linton Chapman, Ippolito Caffi, Jean-Léon Gérôme, Vincent van Gogh and the American Colony Photo Department'
length = ts(tl['total'])
title = "The Book of Acts for Sleep: Peter, Paul and the Road to Rome | Bible Stories for Sleep"
desc = f"""Settle in, dim the lights, and take a long, slow journey through the book of Acts, retold calmly for sleep. A cloud on the Mount of Olives. Wind and fire, and many languages in Jerusalem. A man leaping through the Beautiful Gate. A carriage on the desert road. A light on the way to Damascus, and a basket let down a city wall in the dark. Peter by the sea, and a girl so happy that she forgot to open the door. Lydia by the river, and a song at midnight in prison. Athens, Corinth, Ephesus, and a goodbye on the beach. Two quiet years at Caesarea. And then the storm, the kind strangers of Malta, and the open door of a rented house in Rome. The story is told in plain words, with the key passages read from the World English Bible.

🌙 Best with a low volume and the screen dimmed. You can let it play through the night.

CHAPTERS
""" + "\n".join(lines) + f"""

ABOUT THIS VIDEO
The narration is AI-generated (an open-source text-to-speech voice) and is disclosed as altered or synthetic content. The script was written for this channel and checked against the biblical text and standard reference sources. Background notes (the Feast of Weeks, the bronze gate described by Josephus, Gamaliel in Jewish tradition, the kingdom of Meroe, Straight Street in Damascus, Herod's harbor at Caesarea, Antioch on the Orontes, Ovid's tale of Baucis and Philemon, the Gallio inscription at Delphi, the Temple warning stone in Istanbul, and James Smith's study of the voyage and shipwreck) follow standard reference sources, and uncertain places and dates are named as uncertain. Later traditions are labelled as traditions. Hard passages, such as the death of Stephen, are told honestly and gently. Imagined scenes are framed as imagined. The maps show approximate places and simplified routes.

SCRIPTURE
Scripture quotations are from the World English Bible (public domain), with Yahweh rendered "the Lord", read aloud. Passages read: Luke 1:1-4; Acts 1:3-5; 1:6-11; 1:12-14; 2:1-12; 2:17-18; 2:42-47; 3:1-10; 4:32-37; 5:17-25; 5:38-39; 7:55-60; 8:26-31; 8:32-39; 9:1-9; 9:10-19; 9:26-27; 9:36-42; 10:10-16; 10:30-35; 12:5-10; 12:12-17; 11:22-26; 14:11-18; 16:9-15; 16:25-34; 17:22-28; 18:1-4; 18:9-11; 20:7-12; 20:36-38; 23:11; 26:24-29; 27:13-20; 27:21-26; 27:33-37; 28:1-6; 28:15-16; 28:30-31; Philippians 4:6-7.

IMAGES
Public-domain paintings, engravings, drawings and early photographs from Wikimedia Commons and museum collections (the Rijksmuseum, the Library of Congress Matson and Photochrom collections, the Metropolitan Museum of Art, the Jewish Museum in New York and others), including works by {artists}. Full list of file pages on request in the comments.

This video is for rest and reflection. It is not medical advice. If you have trouble sleeping regularly, please talk to a doctor.

Subscribe to Lamplight Scripture for calm Bible stories for sleep.

#BookOfActs #BibleStoriesForSleep #ApostlePaul #SleepStory #ScriptureForSleep"""
desc = desc.replace('<', '').replace('>', '')
tags = "book of acts, acts of the apostles, acts bible, apostle paul, peter and paul, paul shipwreck, bible stories for sleep, acts for sleep, bible for sleep, pentecost, road to damascus, paul and silas, bible sleep stories, fall asleep to the bible, scripture for sleep, christian sleep stories, calm bible reading, lamplight scripture"
comment = "Welcome, and goodnight. 🌙 So many doors open in this story: a prison gate, a house by the river, a rented room in Rome. Which moment stays with you: the light on the Damascus road, Rhoda leaving Peter at the door, the song at midnight, or the fire on the shore of Malta? And which Bible story should Lamplight Scripture tell next?"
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
thumbnail.jpg (A: Acts for Sleep) and thumbnail_b.jpg (B: 14 Nights at Sea) for Test & compare (both in the GitHub repo folder lamplight/v14)

UPLOAD CHECKLIST (YouTube Studio)
1. Upload video.mp4 (join the parts on branch backup-lamplight-acts), set the thumbnail to thumbnail.jpg (add thumbnail_b.jpg in Test & compare if available).
2. Visibility: schedule for Sat 2 Jan 2027 05:30 IST (= Fri 1 Jan 2027 7:00 pm New York = 2027-01-02T00:00:00Z).
3. Audience: No, it's not made for kids.
4. Altered content: Yes (AI-generated voice).
5. Category: Education. Language: English.
6. Playlist: Bible Stories for Sleep.
7. First comment posts automatically; pin it.

SLOT
lamplight 2027-01-02 05:30 IST (2027-01-02T00:00:00Z)

Length: {length}
"""
assert len(title) <= 100 and len(desc) < 5000, (len(title), len(desc))
open(f'{B}/metadata.txt', 'w').write(txt)
json.dump(dict(title=title, comment=comment, length=length), open(f'{B}/meta_out.json','w'))
print(len(title), len(desc), artists); print("\n".join(lines))
