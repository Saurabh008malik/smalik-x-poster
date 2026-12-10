import json, os
from PIL import Image, PngImagePlugin
PngImagePlugin.MAX_TEXT_CHUNK=100*1024*1024; Image.MAX_IMAGE_PIXELS=None
B='/home/claude/lamp11'; RAW=B+'/raw'; O=B+'/simg'
long_titles={s['title'].rsplit('.',1)[0] for s in json.load(open(B+'/image_sources.json'))}
src={}
for d in ('isa1','isa_shorts','isa_shorts2'):
    for s in json.load(open(f'{RAW}/{d}/sources.json')): src[(d,s['file'][:-4])]=s
LT='Isaiah for Sleep: Comfort, My People, and the Promise of Light'
S=[
 dict(id='s1',hook="A burning coal touched the prophet's lips",title="Here I Am, Send Me: Isaiah's Vision in the Temple (Isaiah 6)",
  tags=['isaiah 6','here i am send me','holy holy holy','seraphim','book of isaiah'],
  text="In the year that King Uzziah died, the young Isaiah saw a vision in the temple. The Lord on a high throne, and the seraphim around him, calling to one another. Holy, holy, holy, is the Lord of Armies! The whole earth is full of his glory! Isaiah was terrified. Woe is me, he said, for I am a man of unclean lips. Then one of the seraphim took a live coal from the altar with tongs, and touched his mouth with it. Your iniquity is taken away. Then a voice asked, Whom shall I send? And Isaiah answered, Here I am. Send me!",
  imgs=[('isa_shorts2','pi_001',''),('isa_shorts2','cl_000',''),('isa1','ip_007',''),('isa_shorts2','pi_004','')]),
 dict(id='s2',hook="Two crews dug toward each other in darkness",title="Hezekiah's Tunnel: Two Teams Met in the Dark (2 Kings 20)",
  tags=['hezekiahs tunnel','siloam inscription','gihon spring','king hezekiah','biblical archaeology'],
  text="Under Jerusalem there is a tunnel about a third of a mile long, cut through solid rock about twenty-seven centuries ago. King Hezekiah's workmen dug it to bring the water of the Gihon spring inside the city walls before the Assyrians came. Two teams started at opposite ends and dug toward each other by lamplight. In eighteen eighty, a boy wading in the tunnel found words carved in the wall. They describe the last moments. The workers heard a man's voice calling through the rock. Then pick struck against pick, and the water flowed to the pool. You can still walk through it today, with the spring water around your knees.",
  imgs=[('isa_shorts2','st_045','S'),('isa_shorts2','st_039','S'),('isa_shorts','is_005',''),('isa_shorts','ws_003','')]),
 dict(id='s3',hook="A stray goat, a cave, and Isaiah's scroll",title="The Great Isaiah Scroll: Found in a Cave by the Dead Sea",
  tags=['great isaiah scroll','dead sea scrolls','qumran','book of isaiah','biblical archaeology'],
  text="In the winter of nineteen forty-six into forty-seven, according to the usual account, a young Bedouin shepherd was searching for a stray goat in the cliffs above the Dead Sea. He threw a stone into a cave and heard something break. Inside were tall clay jars, and in some of them, old scrolls wrapped in linen. One was the whole book of Isaiah, all sixty-six chapters, on seventeen sheets of leather sewn together, about twenty-four feet long. Scholars date it to about the second century before Christ, around a thousand years older than any complete copy known before. And chapter by chapter, it tells largely the same book.",
  imgs=[('isa_shorts2','kq_022',''),('isa_shorts','jr_006',''),('isa_shorts','jr_008',''),('isa_shorts2','kq_020',''),('isa_shorts2','df_012','')]),
 dict(id='s4',hook="Messiah's first night was in Dublin",title="Handel's Messiah Opens With Isaiah 40 (Dublin, 1742)",
  tags=['handels messiah','comfort ye my people','isaiah 40','handel','christmas music history'],
  text="In the summer of seventeen forty-one, George Frideric Handel began setting a text his friend Charles Jennens had gathered from the Bible, much of it from Isaiah. By the dates on his own manuscript, he finished in about three and a half weeks. The first performance was in Dublin, on the thirteenth of April, seventeen forty-two, to raise money for prisoners held for debt and for hospitals. So many people wanted to come that ladies were asked not to wear hooped skirts, and gentlemen to leave their swords at home. And the very first words sung are from Isaiah chapter forty. Comfort ye, comfort ye my people.",
  imgs=[('isa_shorts','gh_011',''),('isa_shorts','gh_016',''),('isa_shorts','du_027',''),('isa_shorts','gh_015',''),('isa_shorts','gh_010','')]),
]
os.makedirs(B+'/shorts',exist_ok=True)
for sp in S:
    imgs=[]; meta=[]
    for d,k,m in sp.pop('imgs'):
        s=src[(d,k)]
        if s['title'].rsplit('.',1)[0] in long_titles: print('SKIP used in long',sp['id'],k); continue
        im=Image.open(f'{RAW}/{d}/img/{k}.jpg').convert('RGB'); w,h=im.size
        if m=='S': im=im.crop((int(.04*w),int(.06*h),int(.49*w),int(.94*h)))
        out=f"{O}/{sp['id']}_{k}.jpg"; im.save(out,quality=93); imgs.append(out); meta.append(dict(s,file=os.path.basename(out),asset_set=d))
        print(sp['id'],k,im.size)
    sid=sp.pop('id')
    spec=dict(sp,source=f'isaiah {sid}',channel='lamplight',images=imgs,long_title=LT,voice='am_michael',speed=0.74,lang='en-us',image_sources=meta)
    json.dump(spec,open(f'{B}/shorts/{sid}.json','w'),indent=1,ensure_ascii=False)
    print(sid,len(spec['text'].split()),'words')
