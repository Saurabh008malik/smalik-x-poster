import anim
COAST=[(36.2,36.6),(35.9,36.2),(35.78,35.52),(35.95,34.9),(35.84,34.44),(35.5,33.9),(35.2,33.27),(34.98,32.82),(34.75,32.05),(34.45,31.5),(33.8,31.13),(32.6,31.15)]
JORDAN=[(35.65,33.25),(35.6,32.9),(35.57,32.70),(35.53,32.20),(35.55,31.76)]
GALILEE=[(35.53,32.9),(35.65,32.88),(35.64,32.72),(35.57,32.72),(35.53,32.9)]
DEADSEA=[(35.55,31.76),(35.58,31.50),(35.52,31.10),(35.42,31.25),(35.45,31.70),(35.55,31.76)]
# rough Red Sea and Gulf coasts (approximate, for orientation only)
ARAB_RS=[(35.0,29.5),(35.5,28.0),(36.6,26.0),(37.8,24.2),(39.1,22.0),(40.5,19.5),(41.8,17.0),(42.6,15.5),(43.4,12.7)]
AFR_RS=[(32.6,29.9),(33.6,27.7),(34.0,27.0),(34.9,25.0),(35.6,23.9),(37.2,21.0),(37.4,19.5),(38.6,18.0),(39.7,15.5),(41.2,14.0),(43.3,12.5)]
SINAI=[(34.9,29.5),(34.6,28.6),(34.3,28.0),(33.8,28.3),(33.3,28.6),(32.6,29.9)]
ADEN=[(43.4,12.7),(44.5,12.8),(45.5,13.2),(47.0,13.8)]
def m1(out,secs=20):
    stops=[('Cedars of Lebanon',36.05,34.25),('Gebal (Byblos)',35.65,34.12),('Sidon',35.37,33.56),('Tyre',35.2,33.27),('Joppa',34.75,32.05),('Jerusalem',35.23,31.78)]
    return anim.journey_map(out,'Cedars from Lebanon','Logs floated as rafts down the coast to Joppa (2 Chronicles 2:16). Route simplified.',
        stops,(33.9,36.9,31.3,34.7),rivers=[COAST,JORDAN,GALILEE,DEADSEA],secs=secs,
        label_side={'Cedars of Lebanon':'r','Gebal (Byblos)':'l','Sidon':'l','Tyre':'l','Joppa':'l','Jerusalem':'r'})
def m2(out,secs=20):
    stops=[('Saba (Marib)',45.33,15.42),('Najran',44.13,17.49),('Yathrib',39.6,24.47),('Dedan',37.92,26.62),('Edom',35.6,30.4),('Jerusalem',35.23,31.78)]
    return anim.journey_map(out,'The Long Road from Sheba','One likely route along the incense road. Places approximate, route simplified.',
        stops,(31.5,47.5,12.5,32.5),rivers=[COAST,JORDAN,DEADSEA,ARAB_RS,AFR_RS,SINAI,ADEN],secs=secs,
        label_side={'Saba (Marib)':'r','Najran':'r','Yathrib':'r','Dedan':'r','Edom':'r','Jerusalem':'l'})
