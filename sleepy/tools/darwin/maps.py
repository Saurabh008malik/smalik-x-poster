import sys; sys.path.insert(0,'/home/claude/dar')
import anim, land
R=land.rings()
def tri(rs): return [[(lo+k,la) for lo,la in r] for r in rs for k in (-360,0,360)]
def m1(out,secs=20):
    stops=[('Plymouth',-4.14,50.37),('Tenerife',-16.25,28.47),('Cape Verde',-23.5,14.9),('Bahia',-38.5,-12.97),('Rio de Janeiro',-43.2,-22.9),
           ('Montevideo',-56.2,-34.9),('Bahia Blanca',-62.27,-38.7),('Falklands',-58.0,-51.7),('Tierra del Fuego',-68.3,-55.3),
           ('Strait of Magellan',-75.0,-52.6),('Chiloé',-74.0,-42.6),('Valparaíso',-71.6,-33.05),('Callao',-77.15,-12.05),('Galápagos',-90.5,-0.7)]
    side={'Plymouth':'r','Tenerife':'r','Cape Verde':'r','Bahia':'r','Rio de Janeiro':'r','Montevideo':'r','Bahia Blanca':'r','Falklands':'r','Tierra del Fuego':'b',
          'Strait of Magellan':'l','Chiloé':'l','Valdivia':'r','Valparaíso':'l','Callao':'l','Galápagos':'t'}
    return anim.journey_map(out,'The Voyage of the Beagle, 1831 to 1835','Plymouth to the Galápagos: four years along the coasts of South America (route simplified)',
        stops,(-96,2,-58,54),land=tri(R),secs=secs,label_side=side)
def m2(out,secs=20):
    stops=[('Galápagos',269.5,-0.7),('Tahiti',210.6,-17.6),('New Zealand',174.1,-35.3),('Sydney',151.2,-33.9),('Hobart',147.3,-42.9),
           ('King George Sound',117.9,-35.0),('Keeling Islands',96.9,-12.2),('Mauritius',57.5,-20.2),('Cape Town',18.4,-33.9),
           ('St Helena',-5.7,-15.95),('Ascension',-14.4,-7.95),('Bahia',-38.5,-12.97),('Cape Verde',-23.5,14.9),('Azores',-25.7,37.7),('Falmouth',-5.07,50.15)]
    side={'Galápagos':'t','Tahiti':'b','New Zealand':'b','Sydney':'r','Hobart':'b','King George Sound':'b','Keeling Islands':'t','Mauritius':'b','Cape Town':'b',
          'St Helena':'r','Ascension':'t','Bahia':'l','Pernambuco':'l','Cape Verde':'r','Azores':'l','Falmouth':'r'}
    return anim.journey_map(out,'Homeward across the world, 1835 to 1836','From the Galápagos west across three oceans to Falmouth (route simplified)',
        stops,(-62,276,-56,56),land=tri(R),secs=secs,label_side=side)
if __name__=='__main__':
    m1('/home/claude/dar/anim/map1.mp4'); m2('/home/claude/dar/anim/map2.mp4'); print('maps ok')
