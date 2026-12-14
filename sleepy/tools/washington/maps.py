import sys; sys.path.insert(0,'/home/claude/gw')
import anim, land
R0=land.rings()
R=[[(lo+k,la) for lo,la in r] for r in R0 for k in (-360,0,360)]
def m1(out,secs=20):
    stops=[('Williamsburg',-76.71,37.27),('Fredericksburg',-77.46,38.30),('Winchester',-78.16,39.19),('Wills Creek',-78.76,39.65),
           ('Forks of the Ohio',-80.01,40.44),('Logstown',-80.24,40.59),('Venango',-79.82,41.40),('Fort Le Boeuf',-80.05,41.93)]
    side={'Williamsburg':'r','Fredericksburg':'r','Winchester':'r','Wills Creek':'r','Forks of the Ohio':'r','Logstown':'l','Venango':'r','Fort Le Boeuf':'r'}
    return anim.journey_map(out,'The Road to Fort Le Boeuf, 1753','From Williamsburg over the mountains to the French fort near Lake Erie (route simplified)',
        stops,(-82.5,-74.5,36.6,43.0),land=R,secs=secs,label_side=side)
def m2(out,secs=20):
    stops=[('Dobbs Ferry',-73.87,41.01),("King's Ferry",-73.96,41.27),('Princeton',-74.66,40.35),('Trenton',-74.76,40.22),('Philadelphia',-75.16,39.95),
           ('Head of Elk',-75.83,39.61),('Baltimore',-76.61,39.29),('Mount Vernon',-77.09,38.71),('Williamsburg',-76.71,37.27),('Yorktown',-76.51,37.24)]
    side={'Dobbs Ferry':'r',"King's Ferry":'r','Princeton':'r','Trenton':'l','Philadelphia':'r','Head of Elk':'r','Baltimore':'r','Mount Vernon':'l','Williamsburg':'l','Yorktown':'r'}
    return anim.journey_map(out,'The March to Yorktown, 1781','From the Hudson River south to Virginia, with a few days at Mount Vernon (route simplified)',
        stops,(-79.5,-71.5,36.5,42.0),land=R,secs=secs,label_side=side)
if __name__=='__main__':
    m1('/home/claude/gw/anim/map1.mp4'); m2('/home/claude/gw/anim/map2.mp4'); print('maps ok')
