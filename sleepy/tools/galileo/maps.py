import sys; sys.path.insert(0,'/home/claude/gal/tools')
import anim, land
R0=land.rings('/home/claude/npmf/wa/package/countries-50m.json','countries')
def clip(ring,x0,x1,y0,y1):
    def cl(pts,inside,inter):
        out=[]
        for i in range(len(pts)):
            a,b=pts[i-1],pts[i]
            if inside(b):
                if not inside(a): out.append(inter(a,b))
                out.append(b)
            elif inside(a): out.append(inter(a,b))
        return out
    def ix(x):
        return lambda a,b:(x,a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0]))
    def iy(y):
        return lambda a,b:(a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1]),y)
    p=ring
    for ins,it in ((lambda q:q[0]>=x0,ix(x0)),(lambda q:q[0]<=x1,ix(x1)),(lambda q:q[1]>=y0,iy(y0)),(lambda q:q[1]<=y1,iy(y1))):
        if not p: break
        p=cl(p,ins,it)
    return p
def R_for(b):
    x0,x1,y0,y1=b[0]-7,b[1]+7,b[2]-3,b[3]+3
    out=[]
    for r0 in R0:
      for k in (-360,0,360):
        c=clip([(lo+k,la) for lo,la in r0],x0,x1,y0,y1)
        if len(c)>2: out.append(c)
    return out
def m1(out,secs=20):
    stops=[('Pisa',10.40,43.72),('Florence',11.26,43.77),('Bologna',11.34,44.49),('Padua',11.88,45.41),('Venice',12.33,45.44)]
    side={'Pisa':'l','Florence':'b','Bologna':'l','Padua':'l','Venice':'r'}
    return anim.journey_map(out,'From Tuscany to Padua, 1592','Over the Apennines to the University of Padua, in the Republic of Venice (route simplified)',
        stops,(8.6,14.4,42.6,46.4),land=R_for((8.6,14.4,42.6,46.4)),secs=secs,label_side=side)
def m2(out,secs=20):
    stops=[('Florence',11.26,43.77),('Siena',11.33,43.32),('Ponte a Centina',11.87,42.74),('Viterbo',12.10,42.42),('Rome',12.50,41.90)]
    side={'Florence':'r','Siena':'l','Ponte a Centina':'r','Viterbo':'l','Rome':'r'}
    return anim.journey_map(out,'The Road to Rome, 1633','South from Florence, with weeks of plague quarantine at the border; home later by way of Siena (route simplified)',
        stops,(9.6,14.2,41.4,44.4),land=R_for((9.6,14.2,41.4,44.4)),secs=secs,label_side=side)
if __name__=='__main__':
    m1('/home/claude/gal/anim/map1.mp4'); m2('/home/claude/gal/anim/map2.mp4'); print('maps ok')
