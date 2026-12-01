import anim
JORDAN=[(35.64,33.05),(35.60,32.90),(35.57,32.70),(35.55,32.45),(35.53,32.20),(35.52,32.00),(35.55,31.76)]
GALILEE=[(35.52,32.86),(35.60,32.90),(35.65,32.82),(35.63,32.72),(35.57,32.70),(35.52,32.76),(35.52,32.86)]
DEADSEA=[(35.55,31.76),(35.58,31.50),(35.52,31.40),(35.42,31.45),(35.45,31.70),(35.55,31.76)]
DEADSEA_FULL=[(35.55,31.76),(35.60,31.40),(35.55,31.10),(35.45,31.05),(35.40,31.30),(35.42,31.60),(35.45,31.72),(35.55,31.76)]
COAST=[(35.19,33.30),(35.10,33.05),(34.98,32.82),(34.90,32.50),(34.75,32.05),(34.55,31.70),(34.45,31.50),(34.20,31.30),(33.80,31.13),(33.20,31.10),(32.57,31.04),(32.30,31.25)]
SUEZ=[(32.55,29.95),(32.70,29.60),(32.90,29.20),(33.15,28.85),(33.40,28.45),(33.60,28.10),(34.00,27.80),(34.25,27.73)]
AQABA_W=[(34.25,27.73),(34.45,28.10),(34.55,28.50),(34.65,28.90),(34.80,29.30),(34.95,29.55)]
AQABA_E=[(35.00,29.53),(34.88,29.10),(34.78,28.60),(34.70,28.05)]
def m1(out,secs=22):
    stops=[('Jezreel',35.33,32.56),('Beersheba',34.79,31.25),('into the wilderness',34.75,30.60),('Horeb (traditional site)',33.97,28.54)]
    return anim.journey_map(out,'Elijah’s Flight to Horeb','One likely path. The text gives forty days and forty nights, not the road.',
        stops,(32.30,36.30,28.10,33.10),rivers=[COAST,JORDAN,GALILEE,DEADSEA_FULL,SUEZ,AQABA_W,AQABA_E],secs=secs,
        label_side={'Jezreel':'r','Beersheba':'r','into the wilderness':'r','Horeb (traditional site)':'b'})
def m2(out,secs=20):
    stops=[('Gilgal',35.22,32.03),('Bethel',35.22,31.93),('Jericho',35.44,31.87),('the Jordan',35.55,31.84)]
    return anim.journey_map(out,'The Last Walk Together','Places approximate. This Gilgal may be a hill town north of Bethel.',
        stops,(34.95,35.85,31.62,32.22),rivers=[JORDAN,DEADSEA],secs=secs,
        label_side={'Gilgal':'t','Bethel':'l','Jericho':'b','the Jordan':'r'})
