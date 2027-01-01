import sys; sys.path.insert(0,'/home/claude/tes'); sys.path.insert(0,'/home/claude/tes/tools')
import anim
from maps import R_for
A='/home/claude/tes/anim/'
P={'Smiljan':(15.32,44.57),'Gospić':(15.37,44.55),'Karlovac':(15.55,45.49),'Graz':(15.44,47.07),'Maribor':(15.65,46.55),'Prague':(14.42,50.08),
'Budapest':(19.04,47.50),'Paris':(2.35,48.86),'Strasbourg':(7.75,48.58),'New York':(-74.0,40.71),'Pittsburgh':(-80.0,40.44),'Chicago':(-87.63,41.88),
'Niagara Falls':(-79.07,43.08),'Colorado Springs':(-104.82,38.83),'Shoreham':(-72.9,40.95)}
def S(names,blank=()): return [('' if n in blank else n,)+P[n] for n in names]
LIFE=['Smiljan','Gospić','Karlovac','Graz','Maribor','Prague','Budapest','Paris','Strasbourg','Paris','New York','Pittsburgh','New York','Chicago','Niagara Falls','Colorado Springs','New York','Shoreham','New York']
def whole(out,title,cap,secs):
    b=(-110.0,24.0,30.0,56.0)
    blank=('Gospić','Karlovac','Graz','Maribor','Prague','Strasbourg','Pittsburgh','Niagara Falls','Shoreham','Chicago')
    st=S(LIFE,blank)
    # only label first occurrence
    seen=set(); st2=[]
    for n,lo,la in st:
        st2.append(('' if n in seen else n,lo,la)); seen.add(n)
    side={'Smiljan':'b','Budapest':'r','Paris':'l','New York':'b','Colorado Springs':'b'}
    return anim.journey_map(out,title,cap,st2,b,land=R_for(b),secs=secs,label_side=side)
def europe(out):
    b=(0.0,22.0,42.8,51.2)
    st=S(['Smiljan','Gospić','Karlovac','Graz','Maribor','Prague','Budapest','Paris','Strasbourg'],('Gospić',))
    side={'Smiljan':'b','Karlovac':'r','Graz':'l','Maribor':'r','Prague':'t','Budapest':'r','Paris':'l','Strasbourg':'t'}
    return anim.journey_map(out,'Europe, 1856 to 1884','From the valley of Smiljan to Paris and Strasbourg (lines simplified)',st,b,land=R_for(b),secs=20.0,label_side=side)
def atlantic(out):
    b=(-80.0,14.0,34.0,56.0)
    st=[('Paris',)+P['Paris'],('',-5.0,48.5),('',-30.0,46.0),('',-55.0,42.5),('New York',)+P['New York']]
    side={'Paris':'r','New York':'b'}
    prior=[P[n] for n in ['Smiljan','Karlovac','Graz','Maribor','Prague','Budapest','Paris','Strasbourg','Paris']]
    return anim.journey_map(out,'Across the Atlantic, June 1884','Paris to New York (route simplified; the ship is not known for certain)',st,b,land=R_for(b),secs=20.0,label_side=side,prior=prior,prior_labels=[('Smiljan',)+P['Smiljan']+('b',),('Budapest',)+P['Budapest']+('r',)])
def america(out):
    b=(-90.0,-70.0,38.6,45.4)
    st=S(['New York','Pittsburgh','New York','Chicago','Niagara Falls'])
    st=[st[0],st[1],('',)+P['New York'],st[3],st[4]]
    side={'New York':'b','Pittsburgh':'b','Chicago':'l','Niagara Falls':'t'}
    return anim.journey_map(out,'New York, Pittsburgh, Chicago, Niagara','1884 to 1896 (lines simplified)',st,b,land=R_for(b),secs=20.0,label_side=side)
if __name__=='__main__':
    which=sys.argv[1:] or ['m0','m1','m2','m3','m4']
    if 'm0' in which: whole(A+'map0.mp4','A Life in Places','The places in tonight\'s story, 1856 to 1943 (lines simplified)',20.0); print('m0',flush=True)
    if 'm1' in which: europe(A+'map1.mp4'); print('m1',flush=True)
    if 'm2' in which: atlantic(A+'map2.mp4'); print('m2',flush=True)
    if 'm3' in which: america(A+'map3.mp4'); print('m3',flush=True)
    if 'm4' in which: whole(A+'map4.mp4','The Current Map','Every place in tonight\'s story, from Smiljan to room 3327 (lines simplified)',24.0); print('m4',flush=True)
