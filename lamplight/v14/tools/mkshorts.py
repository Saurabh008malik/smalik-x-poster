import re,json,sys
sys.path.insert(0,'.')
from quotes14 import QUOTES
from web import passage
n=lambda s: re.sub(r'\W+',' ',s).lower().strip()
for k,(c,l,r,_) in QUOTES.items():
    b,ref=r.rsplit(' ',1); src=n(passage({'Acts':'ACT','Philippians':'PHP'}[b],ref))
    for part in ' '.join(l).split('…'):
        if n(part): assert n(part) in src,(k,part,src)
S={
's1':dict(hook="She left Peter standing at the door",title="Rhoda Left Peter at the Door (Acts 12)",tags=["rhoda bible","peter in prison","acts 12","angel frees peter","bible story"],
 text="Peter was asleep between two soldiers, bound with two chains. It was the night before the king meant to bring him out to the people. Then a light shone in the cell, and an angel woke him, and the chains fell off his hands. They walked past the first guard, and the second. The iron gate to the city opened for them by itself. Alone in the dark street, Peter went to a house where his friends were praying for him. He knocked. A girl named Rhoda knew his voice, and she was so happy that she forgot to open the door. She ran to tell the others. They said, You are crazy. And Peter stood outside, and kept on knocking."),
's2':dict(hook="Who was reading on the desert road?",title="The Stranger on the Desert Road to Gaza (Acts 8)",tags=["philip and the ethiopian","ethiopian eunuch","acts 8","book of isaiah","bible story"],
 text="On an empty desert road, a man sat in his carriage, reading aloud. He looked after all the treasure of the queen of the Ethiopians, and he was going home from Jerusalem, a journey of many weeks. The scroll was the prophet Isaiah, and he could not understand it. Then a stranger ran up beside the wheels. Do you understand what you are reading? asked Philip. How can I, the man said, unless someone explains it to me? And he made room for him to sit. Further on they came to some water. Behold, here is water, he said. What is keeping me from being baptized? So the carriage stopped. And he went on his way rejoicing."),
's3':dict(hook="Why did no prisoner run away?",title="The Midnight Song in the Prison at Philippi (Acts 16)",tags=["paul and silas","paul and silas in prison","acts 16","philippian jailer","bible story"],
 text="Paul and Silas had been beaten, and locked in the inner prison, with their feet in the stocks. At about midnight they were praying and singing hymns, and the other prisoners were listening. Suddenly there was an earthquake. Every door flew open, and every chain came loose. The jailer woke, and was sure that everyone had escaped, and that all was lost. Then a voice called out of the dark. Don't harm yourself, for we are all here. He called for lights, and came in trembling. That same hour of the night he took them home, and washed their wounds, and set food in front of them."),
's4':dict(hook="Fourteen nights lost in a storm",title="Four Anchors and a Wish for Daylight (Acts 27)",tags=["paul shipwreck","shipwreck on malta","acts 27","storm at sea bible","bible story"],
 text="For many days they had seen no sun and no stars. Two hundred and seventy-six people were on one ship, and the storm was driving them across the open sea. On the fourteenth night, at about midnight, the sailors felt that land was near. They were afraid of the rocks. So they let go four anchors from the stern, and wished for daylight. Just before dawn a prisoner named Paul spoke up. He took bread, and gave thanks to God in front of them all, and began to eat. Then they all cheered up, and ate too. When morning came the ship broke apart on a sandbar. But every one of them came safely to land."),
}
for i,(k,v) in enumerate(S.items()):
    v.update(source=f'acts {k}',channel='lamplight',long_title='The Book of Acts for Sleep: Peter, Paul and the Road to Rome',voice='am_michael',speed=0.74,lang='en-us')
    json.dump(v,open(f'../shorts/{k}.json','w'),indent=1); print(k,len(v['text'].split()))
