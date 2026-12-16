import sys; sys.path.insert(0,'/home/claude/hn')
import anim, land
R0=land.rings()
R=[[(lo+k,la) for lo,la in r] for r in R0 for k in (-360,0,360)]
def m1(out,secs=20):
    stops=[('Greenwich',0.00,51.48),('Canterbury',1.08,51.28),('Dover',1.31,51.13),('Calais',1.86,50.95),('Guînes',1.87,50.87)]
    side={'Greenwich':'l','Canterbury':'t','Dover':'l','Calais':'r','Guînes':'b'}
    return anim.journey_map(out,'To the Field of the Cloth of Gold, 1520','From Greenwich through Kent, across the narrow sea to Calais and the camp at Guînes, near Ardres (route simplified)',
        stops,(-0.6,2.9,50.55,51.75),land=R,secs=secs,label_side=side)
def m2(out,secs=20):
    stops=[('Düsseldorf',6.77,51.23),('Antwerp',4.40,51.22),('Bruges',3.22,51.21),('Gravelines',2.13,50.99),('Calais',1.86,50.95),('Deal',1.40,51.22),('Canterbury',1.08,51.28),('Rochester',0.50,51.39),('Greenwich',0.00,51.48)]
    side={'Düsseldorf':'r','Antwerp':'t','Bruges':'t','Gravelines':'b','Calais':'b','Deal':'b','Canterbury':'b','Rochester':'t','Greenwich':'l'}
    return anim.journey_map(out,'Anne of Cleves Comes to England, 1539','From the Rhineland through Antwerp and Calais, over the sea to Deal, and on to Rochester and Greenwich (route simplified)',
        stops,(-0.7,7.4,50.2,52.3),land=R,secs=secs,label_side=side)
if __name__=='__main__':
    m1('/home/claude/hn/anim/map1.mp4'); m2('/home/claude/hn/anim/map2.mp4'); print('maps ok')
