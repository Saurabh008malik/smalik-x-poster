import anim
from maps12 import COAST, JORDAN, GALILEE, DEADSEA
EUPH=[(38.3,37.6),(38.05,37.0),(38.0,36.8),(38.2,36.4),(38.6,36.0),(39.0,35.95),(39.6,35.8),(40.15,35.33),(40.8,34.8)]
BALIKH=[(39.05,36.9),(39.1,36.4),(39.0,35.95)]
JABBOK=[(36.08,32.06),(35.95,32.17),(35.75,32.2),(35.6,32.15),(35.55,32.12)]
def m1(out,secs=20):
    stops=[('Beersheba',34.79,31.25),('Bethel',35.24,31.93),('Damascus',36.29,33.51),('Haran',39.03,36.86)]
    return anim.journey_map(out,'Jacob Goes North','From Beersheba to Haran, about five hundred miles. One likely route; places approximate.',
        stops,(33.4,41.0,30.4,37.9),rivers=[COAST,JORDAN,GALILEE,DEADSEA,EUPH,BALIKH],secs=secs,
        label_side={'Beersheba':'l','Bethel':'l','Damascus':'r','Haran':'r'})
def m2(out,secs=20):
    stops=[('Gilead (Mizpah)',35.85,32.35),('Mahanaim',35.7,32.22),('Penuel (Jabbok)',35.66,32.17),('Succoth',35.6,32.2),('Shechem',35.28,32.21),('Bethel',35.24,31.93),('Bethlehem',35.2,31.7),('Hebron',35.1,31.53)]
    return anim.journey_map(out,'The Road Home','From the hills of Gilead to Hebron. Several places are uncertain; route simplified.',
        stops,(34.3,36.6,31.0,32.9),rivers=[COAST,JORDAN,GALILEE,DEADSEA,JABBOK],secs=secs,
        label_side={'Gilead (Mizpah)':'r','Mahanaim':'r','Penuel (Jabbok)':'r','Succoth':'l','Shechem':'l','Bethel':'l','Bethlehem':'l','Hebron':'l'})
