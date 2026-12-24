import anim
from maps12 import COAST, JORDAN, GALILEE, DEADSEA
def m1(out,secs=20):
    stops=[('Bethany beyond the Jordan',35.55,31.84),('Jericho',35.44,31.86),('along the Jordan valley',35.55,32.35),('Nazareth',35.30,32.70),('Cana',35.35,32.79),('Capernaum',35.57,32.88)]
    return anim.journey_map(out,'From the River to the Wedding','From the Jordan up to Galilee (John 1-2). Bethany beyond the Jordan and Cana: places uncertain; route simplified.',
        stops,(34.3,36.3,31.4,33.3),rivers=[COAST,JORDAN,GALILEE,DEADSEA],secs=secs,
        label_side={'Bethany beyond the Jordan':'r','Jericho':'l','along the Jordan valley':'r','Nazareth':'l','Cana':'l','Capernaum':'r'})
def m2(out,secs=20):
    stops=[('Jerusalem',35.23,31.78),('Bethel',35.22,31.93),('Sychar, Jacob\'s well',35.28,32.21),('Samaria hills',35.20,32.40),('Cana',35.35,32.79)]
    return anim.journey_map(out,'The Road Through Samaria','From Jerusalem north to Galilee (John 4). Places approximate; route simplified.',
        stops,(34.3,36.3,31.4,33.2),rivers=[COAST,JORDAN,GALILEE,DEADSEA],secs=secs,
        label_side={'Jerusalem':'r','Bethel':'l','Sychar, Jacob\'s well':'r','Samaria hills':'l','Cana':'r'})
