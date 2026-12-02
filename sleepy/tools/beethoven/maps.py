import anim
RHINE=[(6.95,51.0),(7.10,50.73),(7.25,50.6),(7.59,50.36),(7.65,50.15),(7.9,50.0),(8.05,49.98),(8.27,50.0),(8.45,49.6),(8.5,49.3),(8.3,49.0)]
MAIN=[(8.27,50.0),(8.68,50.11),(9.15,50.0),(9.6,49.9),(9.93,49.79),(10.2,49.95),(10.6,50.05)]
DANUBE=[(10.9,48.73),(11.4,48.76),(11.9,48.92),(12.10,49.01),(12.5,48.85),(12.95,48.7),(13.46,48.57),(13.9,48.45),(14.29,48.31),(14.8,48.2),(15.3,48.25),(15.6,48.4),(16.0,48.33),(16.37,48.21),(16.9,48.12),(17.1,48.14)]
def m1(out,secs=20):
    stops=[('Bonn',7.10,50.73),('Koblenz',7.59,50.36),('Frankfurt',8.68,50.11),('Würzburg',9.93,49.79),('Nuremberg',11.08,49.45),('Regensburg',12.10,49.01),('Passau',13.46,48.57),('Linz',14.29,48.31),('Vienna',16.37,48.21)]
    return anim.journey_map(out,'From Bonn to Vienna, November 1792','About a week by coach, through a Rhineland at war (route simplified)',
        stops,(6.6,17.0,47.8,51.1),rivers=[RHINE,MAIN,DANUBE],secs=secs,
        label_side={'Bonn':'t','Koblenz':'l','Frankfurt':'t','Würzburg':'t','Nuremberg':'t','Regensburg':'t','Passau':'b','Linz':'t','Vienna':'b'})
VLTAVA=[(14.4,49.4),(14.42,49.8),(14.42,50.08),(14.43,50.3),(14.47,50.35)]
ELBE=[(15.8,50.0),(15.2,50.15),(14.8,50.2),(14.47,50.35),(14.2,50.5),(14.05,50.65),(13.9,50.8),(13.75,51.0)]
DAN2=[(15.0,48.22),(15.6,48.4),(16.0,48.33),(16.37,48.21),(16.9,48.12)]
def m2(out,secs=20):
    stops=[('Vienna',16.37,48.21),('Znojmo',16.05,48.86),('Jihlava',15.59,49.40),('Prague',14.42,50.08),('Teplitz',13.83,50.64)]
    return anim.journey_map(out,'Vienna to Teplitz, summer 1812','To the Bohemian spa by way of Prague; the letter was written on arrival (route simplified)',
        stops,(13.2,17.2,47.9,51.0),rivers=[VLTAVA,ELBE,DAN2],secs=secs,
        label_side={'Vienna':'b','Znojmo':'r','Jihlava':'r','Prague':'l','Teplitz':'t'})
if __name__=='__main__':
    import os; os.makedirs('/home/claude/bee/anim',exist_ok=True)
    m1('/home/claude/bee/anim/map1.mp4'); m2('/home/claude/bee/anim/map2.mp4'); print('maps ok')
