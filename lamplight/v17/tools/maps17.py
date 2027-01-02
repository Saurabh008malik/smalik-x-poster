import anim
from maps14 import LEVANT, CYPRUS
from maps12 import JORDAN, GALILEE, DEADSEA, COAST
EUPHRATES=[(38.3,37.9),(38.1,37.3),(37.9,36.9),(38.05,36.6),(38.2,36.3),(38.6,36.0),(39.0,35.95),(39.6,35.85),(40.15,35.35),(40.4,35.0),(40.95,34.45),(41.45,34.4),(42.0,34.1),(42.5,33.9),(43.3,33.3),(44.0,32.8),(44.4,32.4)]
TIGRIS=[(40.2,38.0),(41.2,37.5),(42.2,37.3),(42.6,36.9),(43.05,36.5),(43.15,36.2),(43.3,35.8),(43.55,35.4),(43.8,34.9),(44.2,34.2),(44.4,33.4),(44.5,32.9)]
def road_all(out, secs=20):
    stops=[('Gath-hepher',35.33,32.74),('Joppa',34.75,32.05),('Damascus',36.3,33.51),('Hamath',36.75,35.13),('Aleppo',37.16,36.2),('Euphrates',38.0,36.83),('Harran',39.03,36.87),('Nineveh',43.15,36.36)]
    return anim.journey_map(out,'Jonah\u2019s Long Road','Down to Joppa, out to sea, then the long road east. One likely route; the book does not say which way he went.',
        stops,(32.0,44.2,31.2,37.6),rivers=[LEVANT,CYPRUS,JORDAN,GALILEE,DEADSEA,EUPHRATES,TIGRIS],dashed_tail=((34.75,32.05),(32.3,32.4),'toward Tarshish',1),secs=secs,
        label_side={'Gath-hepher':'l','Joppa':'b','Damascus':'r','Hamath':'l','Aleppo':'l','Euphrates':'l','Harran':'a','Nineveh':'r'})
def road_joppa(out, secs=20):
    stops=[('Gath-hepher',35.33,32.74),('Joppa',34.75,32.05)]
    return anim.journey_map(out,'Down to Joppa','From the hills of Galilee down to the sea (Jonah 1:3). Gath-hepher: the traditional site near Nazareth. Route simplified.',
        stops,(33.9,35.9,31.6,33.1),rivers=[LEVANT,JORDAN,GALILEE,DEADSEA],dashed_tail=((34.75,32.05),(33.95,32.3),'toward Tarshish',1),secs=secs,
        label_side={'Gath-hepher':'a','Joppa':'l'})
def road_east(out, secs=22):
    stops=[('the coast',34.8,32.3),('Galilee',35.55,32.85),('Damascus',36.3,33.51),('Hamath',36.75,35.13),('Aleppo',37.16,36.2),('Euphrates',38.0,36.83),('Harran',39.03,36.87),('Tigris',42.9,36.6),('Nineveh',43.15,36.36)]
    return anim.journey_map(out,'The Long Road East','One likely path around the desert, along the Fertile Crescent to the Tigris. The book of Jonah does not describe the journey; route simplified.',
        stops,(33.8,44.2,31.6,37.6),rivers=[LEVANT,JORDAN,GALILEE,DEADSEA,EUPHRATES,TIGRIS],secs=secs,
        label_side={'the coast':'l','Galilee':'r','Damascus':'r','Hamath':'l','Aleppo':'l','Euphrates':'l','Harran':'a','Tigris':'a','Nineveh':'r'})
