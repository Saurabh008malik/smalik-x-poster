import json,subprocess
C={'henry_shorts_a':[('q','Cowdray engraving Mary Rose Solent',4,'s1c'),('q','Mary Rose Anthony Roll',4,'s1m'),('q','Portsmouth harbour engraving 18th century',6,'s1p'),('q','Southsea Castle engraving',4,'s1s'),('q','Spithead Solent painting ships',5,'s1w'),
  ('q','Field of the Cloth of Gold engraving Basire',4,'s2b'),('q','Guines camp 1520 tents',4,'s2g'),('q','Francis I king of France portrait Titian',4,'s2f'),('q','Ardres castle',3,'s2a'),('q','Henry VIII meeting Francis I',4,'s2m')],
 'henry_shorts_b':[('q','Anne of Cleves miniature',4,'s3a'),('q','Rochester castle engraving',6,'s3r'),('q','Rochester bridge Medway engraving',4,'s3b'),('q','Henry VIII 1540 portrait',4,'s3h'),('q','Dusseldorf 1585 engraving',3,'s3d'),
  ('q','Vatican Library engraving',5,'s4v'),('q','Biblioteca Apostolica Vaticana Sistine Hall',4,'s4s'),('q','Anne Boleyn portrait National Portrait Gallery',4,'s4a'),('q','Hever Castle engraving',4,'s4h'),('q','Gads Hill Place Dickens',6,'g37'),('q','Gad\'s Hill Higham Kent',4,'g37b')]}
for name,jobs in C.items():
    cfg={'commons':[({'category':v} if k=='c' else {'q':v})|{'n':n,'tag':t} for k,v,n,t in jobs],'min_width':1500,'thumb':2400}
    r=subprocess.run(['gh','api','-X','POST','repos/Saurabh008malik/smalik-x-poster/actions/workflows/fetch-assets.yml/dispatches','-f','ref=main','-f',f'inputs[config]={json.dumps(cfg)}','-f',f'inputs[name]={name}'],capture_output=True,text=True)
    print(name,r.returncode,r.stderr[:200])
