import json,subprocess,sys
C={
'shk7':[('q','Hurley Endurance ice 1915',40,'k7a'),('q','Hurley Imperial Trans-Antarctic Expedition',40,'k7b'),('q','Hurley Elephant Island',15,'k7c'),('q','Hurley Antarctic 1915 dogs',15,'k7d'),('q','Endurance expedition 1915 photograph',20,'k7e'),('q','Hurley Patience Camp',8,'k7f'),('q','Hurley Ocean Camp',8,'k7g'),('q','Hurley South Georgia',12,'k7h')],
'shk8':[('q','Edward Adrian Wilson watercolour',25,'k8w'),('q','Discovery expedition 1901 Scott photograph',20,'k8d'),('q','Nimrod 1907 Cape Royds hut',12,'k8c'),('q','Ponting Antarctic photograph',25,'k8p'),('q','Antarctic iceberg photograph 1910',15,'k8i'),('q','Weddell Sea ice',12,'k8s'),('q','Antarctic Peninsula mountains',12,'k8m'),('q','South Shetland Islands',10,'k8h')],
'shk9':[('q','County Kildare landscape',10,'k9k'),('q','Athy Kildare',6,'k9a'),('q','Dublin Georgian street 19th century',8,'k9d'),('q','Trinity College Dublin 19th century',6,'k9t'),('q','Crystal Palace Sydenham',10,'k9c'),('q','sailing ship Cape Horn storm painting',10,'k9h'),('q','four-masted barque photograph',10,'k9b'),('q','Dundee harbour 1900',6,'k9u'),('q','Lyttelton harbour 1900s',6,'k9l'),('q','Punta Arenas 1910s',6,'k9p'),('q','Montevideo 1920s',4,'k9m'),('q','Sandefjord',6,'k9s')],
'shk_short_a':[('q','Aivazovsky storm sea',6,'sa1'),('q','ninth wave painting storm',3,'sa2'),('q','Southern Ocean waves storm',4,'sa3'),('q','sextant antique',4,'sa4'),('q','lifeboat storm painting 19th century',4,'sa5'),
  ('q','Beardmore Glacier',5,'sb1'),('q','Antarctic polar plateau',4,'sb2'),('q','ship biscuit hardtack',3,'sb3'),('q','Frank Wild explorer',4,'sb4')],
'shk_short_b':[('q','glass plate negative camera antique',4,'sc1'),('q','Hurley camera photographer portrait',4,'sc2'),('q','dark room photography 1910s',3,'sc3'),('q','pack ice floe photograph',4,'sc4'),
  ('q','South Georgia glacier mountains',6,'sd1'),('q','Stromness South Georgia',4,'sd2'),('q','Allardyce Range',3,'sd3'),('q','full moon snow mountains night',4,'sd4'),('q','King Haakon Bay',3,'sd5')]}
sel=sys.argv[1:] or list(C)
for name in sel:
    jobs=C[name]
    cfg={'commons':[({'category':v} if k=='c' else {'q':v})|{'n':n,'tag':t} for k,v,n,t in jobs],'min_width':1500,'thumb':2400}
    r=subprocess.run(['gh','api','-X','POST','repos/Saurabh008malik/smalik-x-poster/actions/workflows/fetch-assets.yml/dispatches','-f','ref=main','-f',f'inputs[config]={json.dumps(cfg)}','-f',f'inputs[name]={name}'],capture_output=True,text=True)
    print(name,r.returncode,r.stderr[:200])
