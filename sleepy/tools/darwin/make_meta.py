import json
B = '/home/claude/dar'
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
title = "Charles Darwin: The Quiet Voyage of a Curious Mind | Biography for Sleep"
desc = f"""Fall asleep to the true story of Charles Darwin, the quiet, curious naturalist who sailed around the world on HMS Beagle and then spent forty patient years in a country house in Kent, thinking about how living things come to be. In this calm, slow biography we follow him from his birth in Shrewsbury in 1809, his mother's early death and a boyhood of beetles, birds and a garden-shed laboratory, through medical school in Edinburgh and the happy Cambridge years with his teacher John Stevens Henslow. Then the letter of 1831, the small ship from Plymouth, the Brazilian forest, giant fossils in the cliffs of Patagonia, Tierra del Fuego, the earthquake of 1835, seashells high in the Andes, the tortoises and mockingbirds of the Galápagos, and the long road home across three oceans. Then London, the notebooks, Malthus, his marriage to Emma Wedgwood, Down House and the Sandwalk, the loss of his daughter Annie, eight years of barnacles, Alfred Russel Wallace's letter, On the Origin of Species in 1859, orchids and earthworms, and a resting place in Westminster Abbey in 1882. About {mins} minutes of gentle narration over a quiet fireside sound, with calm animated chapter cards, quote cards and two voyage maps.

🌙 CHAPTERS
""" + "\n".join(lines) + """

📚 SOURCES
- Charles Darwin's own writings (public domain): his Autobiography (written 1876, edited by Francis Darwin in Life and Letters, 1887), Journal of Researches / The Voyage of the Beagle (1839 and 1845 editions), the Beagle diary, his ornithological notes (1836), Notebook B (1837), the marriage notes (1838), On the Origin of Species (1859), The Descent of Man (1871) and The Formation of Vegetable Mould through the Action of Worms (1881)
- Letters from the Darwin Correspondence Project (Cambridge University Library), including Henslow to Darwin (24 August 1831) and Darwin to W. D. Fox (1852)
- Darwin Online (darwin-online.org.uk): timeline and John van Wyhe's itinerary of the Beagle voyage; Robert FitzRoy, Narrative of the Surveying Voyages of HMS Adventure and Beagle (1839)
- Natural History Museum, London (John Edmonstone; the Beagle fossils); English Heritage (Down House); Encyclopaedia Britannica: Charles Darwin
Imagined moments are framed as imagined in the narration. The hard parts of his life (the deaths of his mother and of three of his children, his long illness, slavery in Brazil, the troubling views of his age about race) are included, told calmly and without graphic detail.

🎙 Narration: AI-generated voice (Kokoro, open source). Research, script writing, fact-checking and production: The Sleepy Biographer. This video is labelled as altered/synthetic content. No music recordings are used: the only sound under the voice is a fireside sound synthesized by us.
🖼 Images: public-domain and CC0 paintings, prints, engravings, charts and photographs from Wikimedia Commons (including portraits of Darwin by George Richmond, Julia Margaret Cameron and others, watercolours by Conrad Martens, the Beagle's artist, prints by Johann Moritz Rugendas, plates of fossils, birds, barnacles and orchids, and old views of Shrewsbury, Edinburgh, Cambridge, Valparaíso and Down). Animated title, chapter cards, quote cards and maps (coastlines from Natural Earth, public domain): made by us.

This is a calm history story for rest and sleep. It is not medical, legal or financial advice.

New biography every Tuesday and Friday. Subscribe for more calm history for sleep.

#HistoryForSleep #BiographyForSleep #CharlesDarwin"""
tags = "charles darwin, darwin biography, charles darwin life story, voyage of the beagle, hms beagle, galapagos islands, origin of species, natural selection, darwin documentary, history of science, history for sleep, biography for sleep, fall asleep to history, sleep story for adults, bedtime history, calm biography, history documentary, relaxing history, scientists and inventors for sleep"
comment = "Welcome, and goodnight. 🌙 At Cambridge, young Charles Darwin once had a rare beetle in each hand, saw a third, and popped one into his mouth to free a hand. It squirted something fiery and he lost all three. Which part of his voyage will stay with you? And who should The Sleepy Biographer tell next?"
meta = f"""TITLE
{title}

DESCRIPTION
{desc}

TAGS (comma separated)
{tags}

FIRST COMMENT (post from the channel 60 minutes after it goes public; pin it by hand in Studio)
{comment}

PLAYLIST
Scientists & Inventors for Sleep

UPLOAD CHECKLIST
- Visibility: Schedule, Sat 19 Dec 2026 05:30 IST (= Fri 18 Dec 2026 7:00 PM New York = 2026-12-19T00:00:00Z)
- Altered or synthetic content: Yes
- Made for kids: No
- Category: Education; Language: English
- Thumbnail: thumbnail.jpg (variant B for Test & compare: thumbnail_b.jpg)
- Playlist: Scientists & Inventors for Sleep
- Chapters: on (first at 0:00)
- End screen: Subscribe + best video
- Pin the first comment by hand after it is posted

SLOT
2026-12-19 (Sat 05:30 IST), The Sleepy Biographer
"""
open(B + '/metadata.txt', 'w').write(meta)
json.dump({'title': title, 'description': desc, 'tags': [t.strip() for t in tags.split(',')], 'comment': comment}, open(B + '/meta_out.json', 'w'), indent=1, ensure_ascii=False)
print(len(desc), 'chars desc;', len(tags), 'chars tags;', len(title), 'title')
