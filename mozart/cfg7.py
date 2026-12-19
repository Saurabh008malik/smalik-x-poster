import json,subprocess
C={'hen7':[('q','Henry VIII Holbein portrait',25,'h7p'),('q','Henry VIII portrait 16th century painting',20,'h7q'),('q','Henry VII Henry VIII Holbein cartoon Whitehall',4,'h7w'),('q','young Henry VIII portrait',6,'h7y'),
 ('q','Catherine of Aragon portrait painting',8,'h7a'),('q','Jane Seymour Holbein portrait',6,'h7s'),('q','Anne of Cleves Holbein',6,'h7c'),('q','Catherine Parr portrait painting',6,'h7r'),
 ('q','Thomas Wolsey portrait painting',6,'h7o'),('q','Thomas Cromwell Holbein',5,'h7m'),('q','Thomas Cranmer portrait Flicke',5,'h7n'),('q','Mary I of England portrait princess',6,'h7i'),('q','Elizabeth I as princess portrait Scrots',4,'h7e'),('q','Henry Fitzroy Duke of Richmond miniature',3,'h7f'),('q','Charles Brandon Mary Tudor portrait',4,'h7b'),('q','Henry VII portrait Sittow',4,'h7h'),('q','Edward VI child portrait',5,'h7x'),('q','Field of the Cloth of Gold painting',4,'h7g')]}
for name,jobs in C.items():
    cfg={'commons':[({'category':v} if k=='c' else {'q':v})|{'n':n,'tag':t} for k,v,n,t in jobs],'min_width':1500,'thumb':2400}
    r=subprocess.run(['gh','api','-X','POST','repos/Saurabh008malik/smalik-x-poster/actions/workflows/fetch-assets.yml/dispatches','-f','ref=main','-f',f'inputs[config]={json.dumps(cfg)}','-f',f'inputs[name]={name}'],capture_output=True,text=True)
    print(name,r.returncode,r.stderr[:200])
