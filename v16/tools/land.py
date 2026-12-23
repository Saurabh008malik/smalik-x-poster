import json
def rings(path='/home/claude/npmf/wa/package/land-50m.json', obj='land'):
    t=json.load(open(path)); sc=t['transform']['scale']; tr=t['transform']['translate']
    arcs=[]
    for a in t['arcs']:
        x=y=0; pts=[]
        for dx,dy in a:
            x+=dx; y+=dy; pts.append((x*sc[0]+tr[0], y*sc[1]+tr[1]))
        arcs.append(pts)
    def arc(i): return arcs[i] if i>=0 else arcs[~i][::-1]
    out=[]
    for g in t['objects'][obj]['geometries']:
        polys=g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]
        for poly in polys:
            for ring in poly[:1]:
                pts=[]
                for i in ring: pts+=arc(i)
                un=[pts[0]]; off=0
                for a,b in zip(pts,pts[1:]):
                    if b[0]-a[0]>180: off-=360
                    elif a[0]-b[0]>180: off+=360
                    un.append((b[0]+off,b[1]))
                out.append(un)
    return out
def shifted(rs, cut):
    """unwrap longitudes: lon > cut -> lon-360"""
    return [[(lo-360 if lo>cut else lo, la) for lo,la in r] for r in rs]
