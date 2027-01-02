import re, sys, glob, pathlib
sys.path.insert(0,'/home/claude/lamp17/tools')
from web import passage
def clean(t):
    t=re.sub(r"([.,!?;:])’", r"\1", t)
    t=t.replace('“','').replace('”','').replace('‘',"").replace('’',"'").replace('"','')
    t=re.sub(r'\bPraise Yah\b','Praise the Lord',t); t=re.sub(r'\bYah\b','the Lord',t)
    t=t.replace('Lord GOD','Lord God').replace('LORD','Lord')
    t=t.replace('—',', ').replace('TO AN UNKNOWN GOD','To an Unknown God')
    t=t.replace(' (',', ').replace(')',',').replace(',,',',')
    t=t.replace('the Lord, the Lord','the Lord').replace('The the Lord','The Lord').replace('the the Lord','the Lord')
    t=re.sub(r'(?<=[,!] )the Lord(?=[,.!?;])','Lord',t)
    t=t.replace('Now therefore, the Lord our God','Now therefore, Lord our God').replace('“the Lord of Armies, the God of Israel','“Lord of Armies, the God of Israel').replace('saying, the Lord of Armies, the God of Israel','saying, Lord of Armies, the God of Israel')
    t=t.replace("'.",'.').replace("'\"",'');t=re.sub(r'\s+',' ',t).strip()
    t=re.sub(r'([.!?] )([a-z])',lambda m:m.group(1)+m.group(2).upper(),t)
    t=t.replace('the pit, the Lord my God','the pit, Lord my God').replace('for you, the Lord alone','for you, Lord, alone')
    t=t.rstrip(',;: ')
    if t[-1] not in '.!?': t+='.'
    return t[0].upper()+t[1:]
tot=0; scr=0
for f in sys.argv[1:]:
    t=open(f).read()
    def rep(m):
        global scr
        s=clean(passage(m.group(1),m.group(2))); scr+=len(s.split()); return s
    t=re.sub(r'\{\{(\w+) ([\d:\-]+)\}\}', rep, t)
    t=t.replace('’',"'").replace('‘',"'").replace(".'.",'.').replace("'.",'.')
    t=t.replace('Brother Saul, Lord, who','Brother Saul, the Lord, who')
    out=pathlib.Path('/home/claude/lamp17/script')/pathlib.Path(f).name
    out.write_text(t); n=len(re.sub(r'##','',t).split()); tot+=n; print(out.name,n,'words')
print('total',tot,'scripture',scr)
