import anim
JORDAN=[(35.65,33.25),(35.64,33.05),(35.60,32.90),(35.57,32.70),(35.55,32.45),(35.53,32.20),(35.52,32.00),(35.55,31.76)]
GALILEE=[(35.52,32.86),(35.60,32.90),(35.65,32.82),(35.63,32.72),(35.57,32.70),(35.52,32.76),(35.52,32.86)]
DEADSEA=[(35.55,31.76),(35.58,31.50),(35.52,31.40),(35.42,31.45),(35.45,31.70),(35.55,31.76)]
COAST=[(35.19,33.30),(35.10,33.05),(34.98,32.82),(34.90,32.50),(34.75,32.05),(34.55,31.70),(34.45,31.50)]
def m1(out,secs=20):
    stops=[('Galilee',35.40,32.78),('Jordan valley',35.53,32.25),('Jericho',35.44,31.87),('Jerusalem',35.23,31.78)]
    return anim.journey_map(out,'Going Up to Jerusalem','One likely pilgrim road from Galilee. Others came by the hill-country road.',
        stops,(34.60,36.05,31.40,33.10),rivers=[JORDAN,GALILEE,DEADSEA,COAST],secs=secs,
        label_side={'Galilee':'l','Jordan valley':'r','Jericho':'r','Jerusalem':'l'})
def m2(out,secs=20):
    stops=[('Mount Hermon',35.86,33.42),('Dan',35.65,33.25),('Sea of Galilee',35.58,32.82),('the Jordan valley',35.55,32.30),('the Dead Sea',35.50,31.55)]
    return anim.journey_map(out,'From the Snows of Hermon','The springs at the foot of the mountain feed the Jordan. Places approximate.',
        stops,(34.80,36.40,31.30,33.60),rivers=[JORDAN,GALILEE,DEADSEA,COAST],secs=secs,
        label_side={'Mount Hermon':'r','Dan':'l','Sea of Galilee':'r','the Jordan valley':'r','the Dead Sea':'r'})
