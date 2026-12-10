import anim
JORDAN=[(35.65,33.25),(35.64,33.05),(35.62,32.92),(35.57,32.70),(35.55,32.45),(35.53,32.20),(35.52,32.00),(35.55,31.76)]
GALILEE=[(35.52,32.86),(35.56,32.89),(35.60,32.90),(35.65,32.84),(35.64,32.75),(35.62,32.71),(35.57,32.70),(35.53,32.77),(35.52,32.86)]
DEADSEA=[(35.55,31.76),(35.58,31.50),(35.52,31.40),(35.42,31.45),(35.45,31.70),(35.55,31.76)]
COAST=[(35.19,33.30),(35.10,33.05),(34.98,32.82),(34.90,32.50),(34.75,32.05),(34.55,31.70),(34.45,31.50)]
def m1(out,secs=20):
    stops=[('Nazareth',35.30,32.70),('Magdala',35.515,32.825),('Gennesaret',35.535,32.85),('Capernaum',35.575,32.88),('Bethsaida',35.63,32.91)]
    return anim.journey_map(out,'Down to the Lake of Galilee','From Nazareth to the fishing towns of the northern shore. Route simplified.',
        stops,(35.22,35.72,32.62,32.98),rivers=[JORDAN,GALILEE],secs=secs,
        label_side={'Nazareth':'l','Magdala':'l','Gennesaret':'l','Capernaum':'r','Bethsaida':'r'})
def m2(out,secs=20):
    stops=[('Jerusalem',35.23,31.78),('Bethany',35.262,31.771),('the Wadi Qelt',35.37,31.84),('Jericho',35.44,31.87)]
    return anim.journey_map(out,'The Road Down to Jericho','About seventeen miles, and more than three thousand feet down. Route simplified.',
        stops,(35.12,35.62,31.68,31.98),rivers=[JORDAN,DEADSEA],secs=secs,
        label_side={'Jerusalem':'l','Bethany':'t','the Wadi Qelt':'r','Jericho':'r'})
