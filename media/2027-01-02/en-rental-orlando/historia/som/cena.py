# som/cena.py : trilha e efeitos. 120 BPM (15 quadros por batida), tropical, pausa no silêncio, virada com groove
from sons import *
PANCADAS=((36,4,.3),(728,4,.3),(782,3,.3),(1114,3,.3)); CAM=-13
def efeitos(X):
    ping=lambda q,g=-12,p=.2: (X(tinido(1760,.35,q),q,g,p),X(tinido(2350,.4,q+1),q+3,g-1,p)); rua=lambda a,b,g=-35: X.amb(norm(pf(branco((b-a)/30.+.5,a%11),90,420)),a,b,g)
    rua(0,67); [X(grasnido(.14,900+80*i,i),12+i*10,-28,.4) for i in range(3)]; X(baque(.6,44,5),36,-9)
    X.amb(norm(vento(2.4,4)),67,125,-27); X(pop(420,1200),78,-11); rua(125,209,-36); X(motor(3.2,58,3),118,-20,.2); X(pop(380,1100),178,-11)
    X.amb(gente_(1.6,8,2),209,245,-34); X(tinido(2090,.6,3),212,-14); X(papel(.4,2),232,-20); X(pop(380,1100),224,-12)
    X(passa(1.3,.6,900,6000,.8,4),246,-17,-.2); X(bolinha(.8,6),262,-18,.2)
    for q in (300,353,376,404): ping(q,-10,-.2); X(motor(.3,140+q%5,q%7),q+6,-18,-.2)
    X.amb(norm(vento(6.4,7)),421,605,-29); [X(pop(500+90*i,1400),459+i*4,-15) for i in range(3)]; X(pop(420,1200),447,-11); ping(537,-10,.2)
    for i in range(8): X(clique(.05,2500,8000,.004,i),518+i*2,-25,.2)
    X.amb(norm(pf(branco(5.2,5),50,120)),605,753,-37); ping(612,-11,-.2); [X(pop(300+60*i,800),q,-12) for i,q in enumerate((668,678,688))]; X(baque(.7,42,6),728,-7)
    rua(753,811,-34); X(pop(400,1200),768,-13); X(baque(.5,52,3),782,-10); [X(madeira(1400,.06,i),q,-13) for i,q in enumerate((818,842,862))]; X(vento(2.,9),820,-26); X(baque(.5,48,4),850,-10)
    X(passa(.35,.2,400,2400,.6,4),905,-15)
    for i,q in enumerate((939,955,973,1006)): X(pop(600+70*i,1300+120*i),q,-11); X(tinido(2090+220*i,.5,5+i),q+2,-14)
    X(brilho_(('C6','E6','G6','C7')),1020,-14); rua(1109,1267,-36)
    X(baque(.4,60,3),1114,-11); X(baque(.4,70,4),1164,-10); X(aplauso(1.6,3,50),1206,-26); X(pop(400,1200),1204,-10)
def musica(Mu):
    m=Mu(15,2); t=m.toca
    def groove(b0,CH,g=0.,per=True):
        for i,c in enumerate(CH):
            r,*a=c.split(); t('baixo',baixo,b0+i,r,.5,.9,g=-10+g); m.ac('dedo',pizz,b0+i+.5,a,.25,.8,g=-13+g,pan=-.2); m.ac('dedo',pizz,b0+i+.75,a[1:],.2,.7,g=-16+g,pan=.2)
            if per: t('perc',bumbo,b0+i,None,None,.7,g=-13+g); t('perc',ganza,b0+i+.5,None,None,.8,g=-17+g,pan=.3,sem=i%4); t('perc',ganza,b0+i+.25,None,None,.5,g=-21+g,pan=-.3,sem=(i+2)%4)
    G_,C_,D_,Em='G2 B3 D4 G4','C2 C4 E4 G4','D2 A3 D4 F#4','E2 B3 E4 G4'
    b=m.bi(0); groove(b,[G_,G_,C_,C_],-3)
    for i,q in enumerate(range(67,125,15)): t('cel',celesta,m.b(q),('G5','D5','B4','D5')[i%4],1.2,.7,g=-16,pan=.2)
    b=m.bi(125); groove(b,[G_,G_,D_,D_,Em,Em,C_,C_,G_,G_,D_,D_,Em,Em,C_,C_,G_,D_,Em,C_],-1.)
    for i,q in enumerate(range(421,605,15)): t('cel',celesta,m.b(q),('G5','D5','B4','D5','E5','C5','G4','C5')[i%8],1.2,.7,g=-16,pan=.2)
    for i,q in enumerate(range(605,720,30)): m.ac('cordas',arco,m.b(q),('E2 B2 G3','C3 G3 E4','A2 E3 C4','B2 F#3 D#4')[i%4],2.,.65,g=-17,at=.2,so=.4,corte=1700)
    for i,q in enumerate(range(760,885,30)): m.ac('cordas',arco,m.b(q),('E2 B2 G3','C3 G3 E4','A2 E3 C4','B2 F#3 D#4')[i%4],2.,.65,g=-18,at=.2,so=.5,corte=1600)
    b=m.bi(900); groove(b,[G_,G_,D_,D_,Em,Em,C_,C_,G_,G_,D_,D_,Em,Em,C_,C_,G_,G_,D_,D_],1.)
    m.mel('sopro',assobio,b,'D5:.5 G5:.5 B5:1! A5:.5 G5:.5 F#5:1 G5:.5 B5:.5 E6:1! D6:.5 B5:.5 C6:1 D5:.5 G5:.5 B5:1! A5:.5 G5:.5 F#5:1 G5:.5 B5:.5 E6:1! D6:.5 B5:.5 G5:2!',g=-19,pan=.15,rev=-10)
    b=m.bi(1204); m.ac('dedo',piano,b,'G2 G3 B4 D5 G5 B5',1.3,1.2,g=-10); t('perc',bumbo,b,None,None,1.,g=-10); groove(b+1,[G_],-2); return m
