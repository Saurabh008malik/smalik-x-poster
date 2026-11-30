import anim
THAMES=[(0.25,51.47),(0.05,51.50),(-0.03,51.49),(-0.076,51.505),(-0.087,51.508),(-0.123,51.50),(-0.17,51.48),(-0.215,51.468),(-0.25,51.47),(-0.305,51.459),(-0.307,51.41),(-0.40,51.42),(-0.51,51.43),(-0.57,51.46),(-0.604,51.487),(-0.70,51.52),(-0.78,51.57),(-0.90,51.54),(-0.97,51.465),(-1.08,51.53),(-1.12,51.60),(-1.28,51.67),(-1.26,51.75),(-1.33,51.77)]
THAME=[(-1.12,51.62),(-1.05,51.70),(-0.97,51.745),(-0.85,51.80)]
EVEN=[(-1.33,51.77),(-1.37,51.83),(-1.42,51.87)]
def m1(out,secs=20):
    stops=[('Tower of London',-0.076,51.508),('Richmond',-0.305,51.461),('Windsor',-0.604,51.483),('West Wycombe',-0.805,51.64),('Rycote',-1.02,51.73),('Woodstock',-1.354,51.848)]
    return anim.journey_map(out,'From the Tower to Woodstock, May 1554','The Lady Elizabeth goes under guard to Oxfordshire, 19 to 23 May 1554 (route simplified)',
        stops,(-1.6,0.15,51.30,52.0),rivers=[THAMES,THAME,EVEN],secs=secs,
        label_side={'Tower of London':'b','Richmond':'b','Windsor':'b','West Wycombe':'t','Rycote':'b','Woodstock':'t'})
ENG=[(-5.7,50.07),(-5.2,49.96),(-5.07,50.15),(-4.6,50.33),(-4.14,50.36),(-3.64,50.22),(-3.4,50.62),(-2.94,50.72),(-2.45,50.52),(-1.98,50.70),(-1.55,50.73),(-1.3,50.80),(-1.0,50.80),(-0.79,50.73),(-0.14,50.82),(0.24,50.73),(0.97,50.91),(1.31,51.13),(1.45,51.37),(0.9,51.45),(0.7,51.55),(1.2,51.80),(1.6,52.1),(1.75,52.5)]
WIGHT=[(-1.55,50.68),(-1.3,50.58),(-1.1,50.66),(-1.2,50.76),(-1.55,50.68)]
FRA=[(-4.8,48.35),(-4.5,48.38),(-3.98,48.72),(-3.0,48.83),(-2.0,48.65),(-1.6,48.7),(-1.62,49.65),(-1.26,49.67),(-1.1,49.35),(-0.2,49.3),(0.1,49.49),(1.08,49.92),(1.6,50.25),(1.6,50.73),(1.85,50.95),(2.13,51.0),(2.37,51.04),(2.92,51.23),(3.4,51.4),(3.6,51.6),(4.0,51.9),(4.3,52.2)]
def m2(out,secs=22):
    stops=[('The Lizard',-5.2,49.96),('Plymouth',-4.14,50.36),('Portland Bill',-2.45,50.52),('Isle of Wight',-1.3,50.62),('Calais',1.85,50.95),('Gravelines',2.13,51.0)]
    return anim.journey_map(out,'The Armada in the Channel, summer 1588','Sighted off the Lizard at the end of July; fire ships at Calais; battle off Gravelines (route simplified)',
        stops,(-6.0,3.6,48.9,52.4),rivers=[ENG,WIGHT,FRA],dashed_tail=((2.13,51.0),(2.9,52.15),'North Sea: the long way home'),secs=secs,
        label_side={'The Lizard':'b','Plymouth':'t','Portland Bill':'t','Isle of Wight':'b','Calais':'b','Gravelines':'t'})
if __name__=='__main__':
    import os; os.makedirs('/home/claude/eliz/anim',exist_ok=True)
    m1('/home/claude/eliz/anim/map1.mp4'); m2('/home/claude/eliz/anim/map2.mp4'); print('maps ok')
