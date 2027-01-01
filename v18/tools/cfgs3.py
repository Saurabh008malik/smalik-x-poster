import json,subprocess,sys
C={
'tes2':[('q','Nikola Tesla portrait',14,'a'),('q','Tesla Colorado Springs',10,'b'),('q','Wardenclyffe Tower',8,'c'),('q','Smiljan',6,'d'),('q','Gospić',6,'e'),('q','Karlovac',6,'f'),('q','Graz 1880',6,'g'),('q','Budapest Városliget',6,'h'),('q','Paris 1885 photograph',6,'i'),('q','Strasbourg 1880',5,'j')],
'tes3':[('q','World Columbian Exposition 1893 night',10,'k'),('q','Columbian Exposition Court of Honor',8,'l'),('q','Niagara Falls 1890s',10,'m'),('q','Adams Power Plant Niagara',6,'n'),('q','New York 1884 photograph',8,'o'),('q','Brooklyn Bridge 1883',6,'p'),('q','Castle Garden',5,'q'),('q','Thomas Edison 1880s portrait',5,'r'),('q','George Westinghouse',5,'s'),('q','Tesla patent',8,'t')],
'tes4':[('q','Waldorf-Astoria 1900s',6,'u'),('q','Fifth Avenue 1900s',8,'v'),('q','Bryant Park 1910s',6,'w'),('q','New York Public Library 1911',6,'x'),('q','Pikes Peak 1890s',8,'y'),('q','Lika Velebit mountains',8,'z'),('q','Prague 1880s photograph',5,'za'),('q','Pittsburgh 1890s',5,'zb'),('q','Electrical Experimenter',6,'zc'),('q','Long Island Sound shore painting',5,'zd')]}
for name in sys.argv[1:]:
    cfg={'commons':[{'q':v,'n':n,'tag':name[-1]+t} for k,v,n,t in C[name]],'min_width':1000,'thumb':1280}
    r=subprocess.run(['gh','api','-X','POST','repos/Saurabh008malik/smalik-x-poster/actions/workflows/fetch-assets.yml/dispatches','-f','ref=main','-f',f'inputs[config]={json.dumps(cfg)}','-f',f'inputs[name]={name}'],capture_output=True,text=True)
    print(name,r.returncode,r.stderr[:200])
