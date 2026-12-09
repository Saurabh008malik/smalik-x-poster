import sys; sys.path.insert(0,'/home/claude/hca')
import anim, land
R0=land.rings()
R=[[(lo+k,la) for lo,la in r] for r in R0 for k in (-360,0,360)]
def m1(out,secs=20):
    stops=[('Copenhagen',12.57,55.68),('Hamburg',9.99,53.55),('Paris',2.35,48.86),('Le Locle',6.75,47.06),('Simplon Pass',8.03,46.25),('Milan',9.19,45.46),
           ('Genoa',8.93,44.41),('Florence',11.26,43.77),('Rome',12.50,41.90),('Naples',14.27,40.85)]
    side={'Copenhagen':'r','Hamburg':'r','Paris':'l','Le Locle':'l','Simplon Pass':'r','Milan':'r','Genoa':'l','Florence':'r','Rome':'l','Naples':'r'}
    return anim.journey_map(out,'The Journey South, 1833 to 1834','From Copenhagen through Paris and over the Alps to Rome and Naples (route simplified)',
        stops,(-2,20,39,57),land=R,secs=secs,label_side=side)
def m2(out,secs=20):
    stops=[('Copenhagen',12.57,55.68),('Leipzig',12.37,51.34),('Munich',11.58,48.14),('Rome',12.50,41.90),('Naples',14.27,40.85),('Malta',14.51,35.90),
           ('Athens',23.73,37.98),('Smyrna',27.14,38.42),('Constantinople',28.98,41.01),('Black Sea',30.6,43.0),('Danube',24.0,44.0),('Vienna',16.37,48.21),('Copenhagen',12.57,55.68)]
    side={'Copenhagen':'r','Leipzig':'r','Munich':'l','Rome':'l','Naples':'r','Malta':'b','Athens':'b','Smyrna':'r','Constantinople':'r','Black Sea':'r','Danube':'t','Vienna':'r'}
    return anim.journey_map(out,"A Poet's Bazaar, 1840 to 1841",'To Greece and Constantinople, home by the Black Sea and the Danube (route simplified)',
        stops,(6,34,34,57),land=R,secs=secs,label_side=side)
if __name__=='__main__':
    m1('/home/claude/hca/anim/map1.mp4'); m2('/home/claude/hca/anim/map2.mp4'); print('maps ok')
