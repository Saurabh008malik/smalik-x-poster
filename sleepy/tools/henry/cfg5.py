import json,subprocess,sys
C={
'hen5':[('c','Westminster Tournament Roll',10,'h5j'),('q','Embarkation of Henry VIII at Dover painting',4,'h5d'),('q','The Family of Henry VIII painting Royal Collection',4,'h5f'),('c','Psalter of Henry VIII',8,'h5p'),('c','Palace of Placentia',8,'h5g'),('c','Eltham Palace',8,'h5e'),('c','Ludlow Castle in art',6,'h5l'),('c','Tintern Abbey in art',10,'h5t'),('c','Fountains Abbey in art',8,'h5f2'),('c','Rievaulx Abbey in art',6,'h5r'),('c','Hampton Court Palace in art',12,'h5h'),('c','Old St Paul\'s Cathedral',8,'h5s')],
'hen6':[('q','Cowdray engraving Solent 1545',4,'h6c'),('q','Cowdray engraving siege Boulogne 1544',4,'h6b'),('q','Holbein Thomas More family drawing',4,'h6m'),('c','Utopia (book)',5,'h6u'),('c','Hever Castle',6,'h6h'),('c','Kimbolton Castle',5,'h6k'),('q','Peterborough Cathedral engraving',5,'h6p'),('q','Leicester Abbey ruins engraving',4,'h6l'),('q','Richmond Palace Wyngaerde',5,'h6r'),('q','Windsor Castle engraving Hollar',6,'h6w'),('q','Whitehall Palace Hollar',5,'h6x'),('q','Tower of London Hollar',5,'h6t'),('q','Glastonbury Abbey ruins print',5,'h6g'),('q','Henry VIII letter Anne Boleyn',4,'h6a'),('q','Assertio Septem Sacramentorum',4,'h6s'),('q','Calais 1545 map',4,'h6z')],
}
for name,jobs in C.items():
    cfg={'commons':[({'category':v} if k=='c' else {'q':v})|{'n':n,'tag':t} for k,v,n,t in jobs],'min_width':1500,'thumb':2400}
    r=subprocess.run(['gh','api','-X','POST','repos/Saurabh008malik/smalik-x-poster/actions/workflows/fetch-assets.yml/dispatches','-f','ref=main','-f',f'inputs[config]={json.dumps(cfg)}','-f',f'inputs[name]={name}'],capture_output=True,text=True)
    print(name,r.returncode,r.stderr[:200])
