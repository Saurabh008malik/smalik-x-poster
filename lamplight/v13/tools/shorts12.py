import json, os, sys
sys.path.insert(0, '/home/claude/lamp13/tools')
from PIL import Image, PngImagePlugin
from autocrop import crop as acrop
PngImagePlugin.MAX_TEXT_CHUNK = 100*1024*1024; Image.MAX_IMAGE_PIXELS = None
A = '/home/claude/assets'; B = '/home/claude/lamp13'; O = B + '/simg'
os.makedirs(O, exist_ok=True); os.makedirs(B + '/shorts', exist_ok=True)
long_titles = {s['title'].rsplit('.', 1)[0] for s in json.load(open(B + '/image_sources.json'))}
src = {}
for d in ('sol_shorts', 'sol10', 'psalms3', 'psalms4', 'sol6'):
    for s in json.load(open(f'{A}/{d}/sources.json')): src[(d, s['file'][:-4])] = s
LT = 'Solomon for Sleep: Wisdom, the Temple and a Time for Everything'
S = [
 dict(id='s1', hook="One baby, two mothers, and a sword",
  title="The Judgment of Solomon: Two Mothers and One Baby (1 Kings 3)",
  tags=['judgment of solomon', 'king solomon', 'wisdom of solomon', '1 kings 3', 'bible story'],
  text="Two women stood before King Solomon with one living baby between them. Each had given birth, three days apart, and in the night one baby had died. Now both said the living child was theirs, and there were no witnesses. So the young king said, Bring me a sword. Divide the living child in two, and give half to each. One woman cried out, Oh, my lord, give her the living child, and in no way kill him! The other said, He shall be neither mine nor yours. Divide him. And Solomon said, Give her the living child, and definitely do not kill him. She is his mother. All Israel heard of it, and saw the wisdom of God in him.",
  imgs=[('sol_shorts', 'jg_012', 'A'), ('sol_shorts', 'us_002', ''), ('sol_shorts', 'us_008', ''), ('sol_shorts', 'us_005', 'A'), ('sol_shorts', 'jg_019', '')]),
 dict(id='s2', hook="A temple built without one hammer heard?",
  title="No Hammer Was Heard: How Solomon's Temple Was Built (1 Kings 6:7)",
  tags=['solomons temple', 'first temple', '1 kings 6', 'king solomon', 'bible history'],
  text="Solomon's temple in Jerusalem took seven years to build. Cedar from the mountains of Lebanon, great stones from the hills, gold on the walls. But the book of First Kings records a strange and peaceful detail. The stones were prepared at the quarry, before they were brought to the site. And no hammer or ax or any tool of iron was heard in the house while it was under construction. Block by block, it rose in near silence. Inside, the cedar walls were carved with cherubim, palm trees and open flowers, like a garden. A house of prayer, built quietly.",
  imgs=[('sol_shorts', 'tp_046', 'A'), ('sol_shorts', 'sq_038', 'F'), ('sol_shorts', 'sm_034', ''), ('sol_shorts', 'tp_042', 'A'), ('sol_shorts', 'tp_039', 'A')]),
 dict(id='s3', hook="Why did a queen cross Arabia?",
  title="The Queen of Sheba Visits Solomon: Not Even Half Was Told Me (1 Kings 10)",
  tags=['queen of sheba', 'king solomon', '1 kings 10', 'sheba', 'bible story'],
  text="Far to the south, in Sheba, the land of frankincense, a queen heard of King Solomon's wisdom. So she set out for Jerusalem with a very great caravan, camels carrying spices, gold and precious stones. She came to test him with hard questions, and she talked with him about all that was in her heart. Solomon answered all her questions. When she had seen it all, she said, I didn't believe the words until I came and my eyes had seen it. Behold, not even half was told me! Then she turned, and went home to her own land.",
  imgs=[('sol_shorts', 'qe_026', 'A'), ('sol_shorts', 'qe_030', 'A'), ('sol_shorts', 'ks_024', 'A'), ('sol_shorts', 'qe_028', 'A')]),
 dict(id='s4', hook="Solomon's name is on a psalm about sleep",
  title="He Gives Sleep to His Loved Ones (Psalm 127)",
  tags=['psalm 127', 'bible verse for sleep', 'king solomon', 'unless the lord builds the house', 'psalms'],
  text="Psalm one hundred twenty-seven is one of the songs pilgrims sang on the road to Jerusalem, and its heading gives it Solomon's name. The king remembered for building the temple speaks about building. Unless the Lord builds the house, they labor in vain who build it. It is vain for you to rise up early, to stay up late, eating the bread of toil, for he gives sleep to his loved ones. And here is a lovely detail. As a baby, Solomon was given a second name, Jedidiah, beloved of the Lord. The word for loved ones in this psalm comes from the same Hebrew root. Rest is a gift.",
  imgs=[('psalms3', 'il_062', ''), ('sol6', 'nm_033', ''), ('psalms3', 'ak_021', ''), ('psalms3', 'ai_000', ''), ('psalms4', 'ht_005', '')]),
]
for sp in S:
    imgs = []; meta = []
    for d, k, m in sp.pop('imgs'):
        s = src[(d, k)]
        if s['title'].rsplit('.', 1)[0] in long_titles: print('SKIP used in long', sp['id'], k); continue
        p = f'{A}/{d}/img/{k}.jpg'; out = f"{O}/{sp['id']}_{k}.jpg"
        if m == 'A':
            acrop(p, out); im = Image.open(out).convert('RGB')
            ow, oh = Image.open(p).size
            if im.width * im.height < 0.45 * ow * oh: im = Image.open(p).convert('RGB'); m = 'F'
        else:
            im = Image.open(p).convert('RGB')
        w, h = im.size
        if m == 'F': im = im.crop((int(.05*w), int(.05*h), int(.95*w), int(.95*h)))
        if max(im.size) > 3000: im.thumbnail((3000, 3000), Image.LANCZOS)
        im.save(out, quality=93); imgs.append(out); meta.append(dict(s, file=os.path.basename(out), asset_set=d))
        print(sp['id'], k, im.size)
    sid = sp.pop('id')
    spec = dict(sp, source=f'solomon {sid}', channel='lamplight', images=imgs, long_title=LT, voice='am_michael', speed=0.74, lang='en-us', image_sources=meta)
    json.dump(spec, open(f'{B}/shorts/{sid}.json', 'w'), indent=1, ensure_ascii=False)
    print(sid, len(spec['text'].split()), 'words')
