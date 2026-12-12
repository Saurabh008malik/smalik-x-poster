import json
B = '/home/claude/gw'
tl = json.load(open(B + '/timeline.json'))
durs = {int(k): v for k, v in tl['durs'].items()}
names = [open(f'{B}/script/ch{n:02d}.txt').readline().split(':', 1)[1].strip() for n in range(1, 13)]
def ts(s):
    s = int(s); h, m, sec = s // 3600, s % 3600 // 60, s % 60
    return f"{h}:{m:02d}:{sec:02d}" if h else f"{m}:{sec:02d}"
lines = []; t = tl['lead']
for n in range(1, 13):
    lines.append(f"{'0:00' if n == 1 else ts(t)} {n}. {names[n-1]}"); t += durs[n]
mins = round(tl['total'] / 60)
title = "George Washington: The Quiet Farmer Who Crossed the Delaware | Biography for Sleep"
desc = f"""Fall asleep to the true story of George Washington, the Virginia surveyor and farmer who led an army through eight hard years, crossed the icy Delaware on Christmas night 1776, and then gave his power back and went home. In this calm, slow biography we follow him from a farm on Popes Creek in 1732 and a boyhood at Ferry Farm on the Rappahannock, to surveying the Shenandoah at sixteen, a winter journey to a French fort and a fall into the icy Allegheny, Fort Necessity and Braddock's defeat, and a quiet marriage to Martha Custis at Mount Vernon. Then the long road to revolution: command at Cambridge, the guns from Ticonderoga, the night retreat across the East River in the fog, the storm on the Delaware and the morning at Trenton, the huts of Valley Forge, Yorktown, the spectacles at Newburgh, and the Christmas Eve homecoming of 1783. Then the Constitution, the first presidency, the Farewell Address, and a last ride through the snow at Mount Vernon in December 1799. This Christmas marks 250 years since the crossing of the Delaware. About {mins} minutes of gentle narration over a quiet fireside sound, with calm animated chapter cards, quote cards and two journey maps.

🌙 CHAPTERS
""" + "\n".join(lines) + """

📚 SOURCES
- George Washington's own writings (public domain): his diaries, The Journal of Major George Washington (1754), his letters and his will, as published by Founders Online (founders.archives.gov, National Archives)
- George Washington's Mount Vernon: Digital Encyclopedia (mountvernon.org), including the crossing of the Delaware, the Battle of Trenton, the death of George Washington and Tobias Lear's account of his last day
- National Park Service (nps.gov): Valley Forge, Fort Necessity and Jumonville Glen
- Thomas Paine, The American Crisis (December 1776, public domain); Library of Congress; Encyclopaedia Britannica: George Washington
Imagined moments are framed as imagined in the narration, and old stories that may not be true (the cherry tree, the card game at Trenton, the tune at Yorktown) are called stories. The hard parts of his life are included and told calmly: war, loss, and the enslaved people whose work built Mount Vernon, including Ona Judge, who escaped to freedom in 1796.

🎙 Narration: AI-generated voice (Kokoro, open source). Research, script writing, fact-checking and production: The Sleepy Biographer. This video is labelled as altered/synthetic content. No music recordings are used: the only sound under the voice is a fireside sound synthesized by us.
🖼 Images: public-domain paintings, prints and engravings from Wikimedia Commons, the Library of Congress, the New York Public Library, the National Archives and The Metropolitan Museum of Art (including works by Gilbert Stuart, Charles Willson Peale, John Trumbull, Emanuel Leutze, Thomas Sully, Edward Savage, Junius Brutus Stearns, Daniel Huntington and Paul Weber). Animated title, chapter cards, quote cards and maps (coastlines from Natural Earth, public domain): made by us.

This is a calm history story for rest and sleep. It is not medical, legal or financial advice.

New biography every Tuesday and Friday. Subscribe for more calm history for sleep.

#HistoryForSleep #BiographyForSleep #GeorgeWashington"""
tags = "george washington, george washington biography, washington crossing the delaware, battle of trenton, valley forge, mount vernon, american revolution, founding fathers, first president, martha washington, christmas sleep story, american history for sleep, history for sleep, biography for sleep, fall asleep to history, sleep story for adults, bedtime history, calm biography, american lives for sleep"
comment = "Welcome, and goodnight. 🌙 On Christmas night 1776, the password in Washington's army was Victory or Death, and this year marks 250 years since that crossing of the icy Delaware. Have you ever stood at a place from this story, like Mount Vernon or Valley Forge? And who should The Sleepy Biographer tell next?"
meta = f"""TITLE
{title}

DESCRIPTION
{desc}

TAGS (comma separated)
{tags}

FIRST COMMENT (post from the channel 60 minutes after it goes public; pin it by hand in Studio)
{comment}

PLAYLIST
American Lives for Sleep

UPLOAD CHECKLIST
- Visibility: Schedule, Sat 26 Dec 2026 05:30 IST (= Fri 25 Dec 2026 7:00 PM New York = 2026-12-26T00:00:00Z)
- Altered or synthetic content: Yes
- Made for kids: No
- Category: Education; Language: English
- Thumbnail: thumbnail.jpg (variant B for Test & compare: thumbnail_b.jpg)
- Playlist: American Lives for Sleep
- Chapters: on (first at 0:00)
- End screen: Subscribe + best video
- Pin the first comment by hand after it is posted

SLOT
2026-12-26 (Sat 05:30 IST), The Sleepy Biographer
"""
open(B + '/metadata.txt', 'w').write(meta)
json.dump({'title': title, 'description': desc, 'tags': [t.strip() for t in tags.split(',')], 'comment': comment}, open(B + '/meta_out.json', 'w'), indent=1, ensure_ascii=False)
print(len(desc), 'chars desc;', len(tags), 'chars tags;', len(title), 'title')
