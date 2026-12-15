import anim
EUPH=[(38.3,37.6),(38.0,36.85),(38.2,36.2),(39.0,35.95),(40.1,35.33),(40.9,34.47),(41.9,34.35),(42.4,34.1),(43.3,33.42),(43.78,33.35),(44.42,32.54),(45.3,31.8),(46.26,31.05)]
TIG=[(42.4,37.4),(42.7,36.9),(43.15,36.36),(43.26,35.46),(43.87,34.2),(44.38,33.31),(45.0,32.9),(45.8,32.5),(46.7,31.6)]
COAST=[(36.2,36.6),(35.9,36.2),(35.78,35.52),(35.95,34.9),(35.84,34.44),(35.5,33.9),(35.2,33.27),(34.98,32.82),(34.75,32.05),(34.45,31.5),(33.8,31.13)]
JORDAN=[(35.65,33.25),(35.57,32.70),(35.53,32.20),(35.55,31.76)]
DEADSEA=[(35.55,31.76),(35.58,31.50),(35.52,31.40),(35.42,31.45),(35.45,31.70),(35.55,31.76)]
R=[EUPH,TIG,COAST,JORDAN,DEADSEA]
def m1(out,secs=20):
    stops=[('Nineveh',43.15,36.36),('Carchemish',38.01,36.83),('Sidon',35.37,33.56),('Lachish',34.85,31.56),('Jerusalem',35.23,31.78)]
    return anim.journey_map(out,'The Assyrian Army Marches West','701 BC: Sennacherib comes down the coast to Lachish. Route simplified.',
        stops,(33.6,45.0,30.8,37.8),rivers=R,secs=secs,
        label_side={'Nineveh':'r','Carchemish':'t','Sidon':'l','Lachish':'l','Jerusalem':'r'})
def m2(out,secs=20):
    stops=[('Babylon',44.42,32.54),('the Euphrates',40.9,34.47),('Tadmor',38.27,34.56),('Damascus',36.29,33.51),('Jerusalem',35.23,31.78)]
    return anim.journey_map(out,'The Long Road Home from Babylon','One likely route for the returning exiles. Route simplified.',
        stops,(33.6,45.6,30.8,37.0),rivers=R,secs=secs,
        label_side={'Babylon':'r','the Euphrates':'b','Tadmor':'t','Damascus':'r','Jerusalem':'l'})
