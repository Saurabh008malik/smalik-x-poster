import sys; sys.path.insert(0,'/home/claude/mz')
import anim, land
R0=land.rings()
R=[[(lo+k,la) for lo,la in r] for r in R0 for k in (-360,0,360)]
def m1(out,secs=20):
    stops=[('Salzburg',13.05,47.80),('Munich',11.58,48.14),('Augsburg',10.90,48.37),('Frankfurt',8.68,50.11),('Cologne',6.96,50.94),('Brussels',4.35,50.85),('Paris',2.35,48.86),('Calais',1.86,50.95),('London',-0.13,51.51)]
    side={'Salzburg':'r','Munich':'b','Augsburg':'l','Frankfurt':'r','Cologne':'r','Brussels':'t','Paris':'b','Calais':'r','London':'l'}
    return anim.journey_map(out,'The Grand Tour, 1763 to 1766','From Salzburg along the Rhine to Paris and across the sea to London (route simplified; the way home ran through the Netherlands, France and Switzerland)',
        stops,(-1.6,14.2,46.6,52.6),land=R,secs=secs,label_side=side)
def m2(out,secs=20):
    stops=[('Salzburg',13.05,47.80),('Innsbruck',11.40,47.27),('Verona',10.99,45.44),('Mantua',10.79,45.16),('Milan',9.19,45.46),('Bologna',11.34,44.49),('Florence',11.26,43.77),('Rome',12.50,41.90),('Naples',14.27,40.85)]
    side={'Salzburg':'r','Innsbruck':'r','Verona':'r','Mantua':'b','Milan':'l','Bologna':'r','Florence':'l','Rome':'l','Naples':'r'}
    return anim.journey_map(out,'Father and Son in Italy, 1769 to 1771','Over the Brenner Pass to Verona, Milan, Bologna, Florence, Rome and Naples (route simplified)',
        stops,(7.6,16.4,40.3,48.2),land=R,secs=secs,label_side=side)
if __name__=='__main__':
    m1('/home/claude/mz/anim/map1.mp4'); m2('/home/claude/mz/anim/map2.mp4'); print('maps ok')
