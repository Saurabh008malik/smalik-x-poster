import json,subprocess
C={'galileo_shorts_a':[('q','Jupiter planet painting Trouvelot',3,'s1t'),('q','Jupiter Galilean moons Voyager',4,'s1v'),('q','Galileo Jupiter observations notes 1610 manuscript',4,'s1m'),('q','Padua night painting moonlight',4,'s1p'),('q','telescope 17th century engraving astronomer',4,'s1e'),
  ('q','Venice Campanile San Marco painting Guardi',5,'s2c'),('q','Venice lagoon ships painting 17th century',5,'s2s'),('q','Doge Leonardo Dona portrait',3,'s2d'),('q','Galileo telescope Doge Venice painting Bertini',3,'s2b')],
 'galileo_shorts_b':[('q','Milky Way photograph night sky public domain',5,'s3m'),('q','Pleiades star cluster',4,'s3p'),('q','Orion nebula Trouvelot',3,'s3o'),('q','starry night painting 19th century',5,'s3n'),
  ('q','Poor Clares convent nun painting 17th century',4,'s4n'),('q','Arcetri Florence hills painting',4,'s4a'),('q','Florence view from Bellosguardo painting',4,'s4f'),('q','nun writing letter painting',4,'s4w'),('q','Tuscan villa garden painting 19th century',4,'s4g')]}
for name,jobs in C.items():
    cfg={'commons':[({'category':v} if k=='c' else {'q':v})|{'n':n,'tag':t} for k,v,n,t in jobs],'min_width':1500,'thumb':2400}
    r=subprocess.run(['gh','api','-X','POST','repos/Saurabh008malik/smalik-x-poster/actions/workflows/fetch-assets.yml/dispatches','-f','ref=main','-f',f'inputs[config]={json.dumps(cfg)}','-f',f'inputs[name]={name}'],capture_output=True,text=True)
    print(name,r.returncode,r.stderr[:200])
