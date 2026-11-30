import json, sys
sys.path.insert(0,'/home/claude/eliz')
import anim
B='/home/claude/eliz'
ch={int(k):v for k,v in json.load(open(B+'/ch_imgs.json')).items()}
titles={n:open(f'{B}/script/ch{n:02d}.txt').readline().split(':',1)[1].strip() for n in range(1,13)}
I=lambda f: B+'/img/'+f
anim.title_card(B+'/anim/title.mp4','THE SLEEPY BIOGRAPHER','Elizabeth I','From the Tower to the Throne','A calm biography for sleep  ·  AI-generated narration',I(ch[1][0])); print('title',flush=True)
for n in range(2,13): anim.chapter_card(f'{B}/anim/ch{n:02d}.mp4',n,titles[n],I(ch[n][0])); print('card',n,flush=True)
Q=[('q_tide',['“…your Highness’s most faithful subject,','that hath been from the beginning,','and will be to my end.”'],'Elizabeth to Queen Mary, the Tide Letter, 17 March 1554','tower_009.jpg'),
('q_window',['“Much suspected by me,','nothing proved can be.”'],'Lines said to have been scratched on a window at Woodstock','kenil_033.jpg'),
('q_psalm',['“This is the Lord’s doing,','and it is marvellous in our eyes.”'],'Psalm 118: the verse said to be hers, later on her gold coins','hat_002.jpg'),
('q_tilbury',['“I have the heart and stomach of a king,','and of a king of England too.”'],'Elizabeth at Tilbury, August 1588, as one listener wrote it down','armada_009.jpg'),
('q_golden',['“This I count the glory of my crown,','that I have reigned with your loves.”'],'The Golden Speech, Whitehall, 30 November 1601','whall_031.jpg'),
('q_tomb',['“Partners in throne and grave,','here we sleep, Elizabeth and Mary, sisters,','in hope of the resurrection.”'],'Their tomb in Westminster Abbey (translated from the Latin)','tomb_038.jpg')]
for name,lines,attr,img in Q: anim.quote_card(f'{B}/anim/{name}.mp4',lines,attr,I(img)); print(name,flush=True)
print('all done',flush=True)
