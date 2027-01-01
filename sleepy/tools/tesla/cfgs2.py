import json,subprocess,sys
C={
'tes7':[('q','Nikola Tesla portrait',30,'t7a'),('q','Nikola Tesla 1890',15,'t7b'),('q','Tesla Colorado Springs laboratory',20,'t7c'),('q','Tesla magnifying transmitter',10,'t7d'),('q','Tesla oscillator',10,'t7e'),('q','Tesla Wardenclyffe',12,'t7f'),('q','Tesla lecture high frequency',10,'t7g'),('q','Tesla induction motor patent',10,'t7h')],
'tes8':[('q','Edward Dean Adams power plant Niagara generators',12,'t8a'),('q','Niagara Falls 1896',12,'t8b'),('q','Columbian Exposition night',15,'t8c'),('q','Electricity Building 1893 interior',10,'t8d'),('q','Hotel New Yorker 1930',6,'t8e'),('q','Waldorf Astoria 1900 Fifth Avenue',8,'t8f'),('q','Bryant Park pigeons',6,'t8g'),('q','Liberty Street New York 1880s',6,'t8h'),('q','Brooklyn Bridge 1883',10,'t8i'),('q','Colorado Springs 1900 photograph',10,'t8j')]}
sel=sys.argv[1:] or list(C)
for name in sel:
    cfg={'commons':[{'q':v,'n':n,'tag':t} for k,v,n,t in C[name]],'min_width':900,'thumb':1920}
    r=subprocess.run(['gh','api','-X','POST','repos/Saurabh008malik/smalik-x-poster/actions/workflows/fetch-assets.yml/dispatches','-f','ref=main','-f',f'inputs[config]={json.dumps(cfg)}','-f',f'inputs[name]={name}'],capture_output=True,text=True)
    print(name,r.returncode,r.stderr[:200])
