import json,subprocess
C={'mozart_shorts_a':[('q','Panini interior Saint Peter Rome',4,'s1p'),('q','Sistine Chapel Holy Week 18th century',4,'s1s'),('q','Gregorio Allegri',3,'s1a'),('q','Rome Piazza San Pietro 18th century painting',4,'s1r'),
  ('q','Schonbrunn Palace 18th century painting',5,'s2s'),('q','Emperor Francis I Stephen portrait',4,'s2f'),('q','Maria Theresa portrait 1760s',4,'s2m'),('q','Vienna Danube 18th century painting',4,'s2v')],
 'mozart_shorts_b':[('q','common starling Naumann plate',4,'s3n'),('q','starling bird painting',5,'s3b'),('q','Vienna Domgasse Figarohaus',3,'s3d'),('q','18th century bird cage painting',4,'s3c'),
  ('q','Daines Barrington',3,'s4b'),('q','Philosophical Transactions Royal Society 1770',3,'s4p'),('q','cat 18th century painting',5,'s4c'),('q','harpsichord Kirckman 1760s',4,'s4h'),('q','London 18th century street engraving Soho',4,'s4l')]}
for name,jobs in C.items():
    cfg={'commons':[({'category':v} if k=='c' else {'q':v})|{'n':n,'tag':t} for k,v,n,t in jobs],'min_width':1500,'thumb':2400}
    r=subprocess.run(['gh','api','-X','POST','repos/Saurabh008malik/smalik-x-poster/actions/workflows/fetch-assets.yml/dispatches','-f','ref=main','-f',f'inputs[config]={json.dumps(cfg)}','-f',f'inputs[name]={name}'],capture_output=True,text=True)
    print(name,r.returncode,r.stderr[:200])
