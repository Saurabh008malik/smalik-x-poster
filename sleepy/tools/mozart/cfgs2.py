import json,subprocess,sys
C={
'moz5':[('q','Schinkel Zauberflöte stage design',8,'m5z'),('q','Zauberflöte 1791 Papageno Schikaneder engraving',4,'m5p'),('q','Don Giovanni Commendatore painting 19th century',6,'m5d'),('q','Burgtheater Michaelerplatz 18th century',5,'m5b'),('q','Estates Theatre Prague engraving',4,'m5e'),('q','Charles Bridge Prague 18th century',6,'m5c'),('q','Prague castle Hradschin 18th century view',5,'m5h'),('q','Baden bei Wien 19th century',5,'m5w'),('q','Sturnus vulgaris illustration plate',4,'m5s'),('q','Thomaskirche Leipzig 18th century',4,'m5l'),('q','Sanssouci 18th century',4,'m5q'),('q','Freihaustheater auf der Wieden',3,'m5f')],
'moz6':[('q','Canaletto London Thames',8,'m6t'),('q','Buckingham House 18th century',4,'m6b'),('q','Queen Charlotte Zoffany',4,'m6q'),('q','George III portrait Ramsay',4,'m6g'),('q','Ranelagh Gardens Rotunda',4,'m6r'),('q','Chelsea 18th century engraving',5,'m6c'),('q','Sistine Chapel interior engraving',5,'m6s'),('q','Pope Clement XIV portrait',3,'m6p'),('q','Archduchess Maria Antonia 1762 portrait',4,'m6m'),('q','Maria Theresa family Meytens',4,'m6f'),('q','Palais Royal Paris 18th century',5,'m6a'),('q','Saint-Eustache Paris engraving',4,'m6e'),('q','Augsburg 18th century engraving',5,'m6u'),('q','Salzburg Sattler panorama',4,'m6z')],
}
for name,jobs in C.items():
    cfg={'commons':[({'category':v} if k=='c' else {'q':v})|{'n':n,'tag':t} for k,v,n,t in jobs],'min_width':1500,'thumb':2400}
    r=subprocess.run(['gh','api','-X','POST','repos/Saurabh008malik/smalik-x-poster/actions/workflows/fetch-assets.yml/dispatches','-f','ref=main','-f',f'inputs[config]={json.dumps(cfg)}','-f',f'inputs[name]={name}'],capture_output=True,text=True)
    print(name,r.returncode,r.stderr[:200])
