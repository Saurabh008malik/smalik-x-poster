import sys; sys.path.insert(0,'/home/claude/shk/tools')
import anim, land
R0=land.rings('/home/claude/npmf/wa/package/land-50m.json','land')
from maps import clip
B=(-66.0,-22.0,-78.6,-52.0)
def LAND():
    x0,x1,y0,y1=B[0]-7,B[1]+7,B[2]-3,B[3]+3
    out=[]
    for r0 in R0:
      if min(la for _,la in r0)<-80:
        r0=list(r0)+[(r0[-1][0],-90.0),(r0[0][0],-90.0)]
      for k in (-360,0,360):
        c=clip([(lo+k,max(la,-89.0)) for lo,la in r0],x0,x1,y0,y1)
        if len(c)>2: out.append(c)
    return out
L=LAND()
S1=[('Grytviken',-36.5,-54.28),('pack ice',-26.5,-60.0),('',-22.5,-70.0),('Beset, January 1915',-31.5,-76.55)]
S2=[('Beset, January 1915',-31.5,-76.55),('',-35.0,-77.0),('',-41.0,-75.6),('',-45.5,-74.0),('',-49.0,-71.5),('Ship abandoned, October 1915',-51.5,-69.08),('Endurance sinks',-52.4,-68.65),('Patience Camp',-53.0,-66.5),('',-53.6,-64.0),('Boats launched',-53.9,-62.3)]
S3=[('Boats launched',-53.9,-62.3),('',-55.2,-61.9),('',-55.6,-61.4),('Elephant Island',-54.9,-61.1)]
S4=[('Elephant Island',-54.9,-61.1),('',-50.0,-59.6),('',-44.0,-57.6),('',-39.5,-55.2),('',-37.3,-54.15),('South Georgia',-36.7,-54.16)]
def pts(S): return [(lo,la) for _,lo,la in S]
def lab(S,side): return [s for s in S if s[0]]
def run(name,title,cap,stops,prior,plabels,side):
    st=[(n,lo,la) for n,lo,la in stops]
    # unnamed waypoints: give them empty names (drawn as tiny dots)
    return anim.journey_map(f'/home/claude/shk/anim/{name}.mp4',title,cap,st,B,land=L,secs=20.0,label_side=side,prior=prior,prior_labels=plabels)
side={'Grytviken':'r','Beset, January 1915':'r','Ship abandoned, October 1915':'r','Endurance sinks':'r','Patience Camp':'r','Boats launched':'r','Elephant Island':'l','King Haakon Bay':'b','South Georgia':'r','pack ice':'r'}
if __name__=='__main__':
    run('map1','Into the Weddell Sea','South Georgia to the place where the ice closed, December 1914 to January 1915 (track simplified)',S1,(),[],side)
    run('map2','The Long Drift','Nine months in the ice, then five more on the floes, 1915 to 1916 (track simplified)',S2,pts(S1),[('Grytviken',-36.5,-54.28,'r')],side)
    run('map3','The Boats','Seven days from the ice edge to Elephant Island, April 1916 (route simplified)',S3,pts(S1)+pts(S2),[('Grytviken',-36.5,-54.28,'r'),('Beset',-31.5,-76.55,'r'),('Endurance sinks',-52.4,-68.65,'r')],side)
    run('map4','Eight Hundred Miles','The James Caird to South Georgia, and the walk to Stromness, April and May 1916 (route simplified)',S4,pts(S1)+pts(S2)+pts(S3),[('Beset',-31.5,-76.55,'r'),('Endurance sinks',-52.4,-68.65,'r'),('Patience Camp',-53.0,-66.5,'r')],side)
    print('maps ok')
