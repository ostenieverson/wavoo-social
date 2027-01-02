# som/cena.py : trilha e efeitos. 120 BPM (15 quadros por batida): noite quieta, tensão, virada com groove
from sons import *
PANCADAS=((350,4,.3),(586,4,.3),(759,3,.3),(1095,3,.3)); CAM=-13
def efeitos(X):
    ping=lambda q,g=-12,p=.2: (X(tinido(1760,.35,q),q,g,p),X(tinido(2350,.4,q+1),q+3,g-1,p))
    grilo=lambda a,b,g=-34: X.amb(norm(cigarra((b-a)/30.+.5,a%13,5200)),a,b,g); rua=lambda a,b,g=-34: X.amb(norm(pf(branco((b-a)/30.+.5,a%11),90,420)),a,b,g)
    grilo(0,186); ping(16,-9,-.3); X(ronco(1.1,2),62,-19); X(motor(.35,140,1),20,-20,-.3)
    X(moeda(.6,1400,3),150,-26); X(madeira(900,.15,2),176,-15); rua(186,338); X(rolar(1.6,7),200,-25,.4)
    for i in range(9): X(clique(.05,2500,8000,.004,i),262+i*3,-24,.2)
    ping(288,-11,.2); X.amb(norm(pf(branco(2.4,5),50,120)),328,388,-36); X(motor(.35,140,4),332,-17); X(motor(.35,140,5),362,-18); X(baque(.6,44,5),350,-10)
    rua(379,473,-36); ping(396,-12,-.2); ping(446,-10,.2); X(pop(380,1100),446,-12)
    rua(464,603,-36); [X(grasnido(.14,900+80*i,i),470+i*9,-29,.4) for i in range(3)]; ping(538,-11,.2); ping(580,-10,-.2); X(baque(.7,40,6),586,-8)
    X(motor(3.4,46,9),600,-15); X(passa(1.6,.8,120,1500,.7,4),632,-16); X(baque(.5,52,3),651,-10)
    X(pop(500,1300),713,-10); X(moeda(.8,3150,2),714,-15); X(baque(.6,44,8),759,-8)
    grilo(787,985,-35); X.amb(norm(crepita(7.,30,3,0.)),787,985,-33); X(passa(.35,.2,400,2400,.6,4),796,-15)
    for i,q in enumerate((806,851,940)): X(pop(600+70*i,1300+120*i),q,-11); X(tinido(2090+220*i,.5,5+i),q+2,-14)
    X(brilho_(('C6','E6','G6','C7')),948,-14)
    rua(985,1091,-37); X(pop(400,1200),1042,-10); X(tinido(2640,.6,3),1044,-14)
    X(baque(.4,60,3),1095,-11); X(baque(.4,70,4),1117,-10); X(aplauso(1.5,3,50),1141,-27); X(pop(400,1200),1139,-10)
def musica(Mu):
    m=Mu(15,2); t=m.toca
    def groove(b0,CH,g=0.,per=True):
        for i,c in enumerate(CH):
            r,*a=c.split(); t('baixo',baixo,b0+i,r,.5,.9,g=-10+g); t('baixo',baixo,b0+i+.75,r,.2,.7,g=-13+g); m.ac('dedo',pizz,b0+i+.5,a,.25,.8,g=-14+g,pan=-.2)
            if per: t('perc',bumbo,b0+i,None,None,.8,g=-12+g); t('perc',ganza,b0+i+.5,None,None,.8,g=-17+g,pan=.3,sem=i%4); t('perc',ganza,b0+i+.25,None,None,.5,g=-22+g,pan=-.3,sem=(i+2)%4)
    Am,F_,C_,G_='A1 C4 E4 A4','F2 C4 F4 A4','C2 C4 E4 G4','G1 B3 D4 G4'
    for i,q in enumerate(range(0,90,15)): t('cel',celesta,m.b(q),('A4','C5','E5','D5','C5','E4')[i%6],1.3,.7,g=-17,pan=.2)
    b=m.bi(90); groove(b,[Am,Am,F_,F_,C_,C_,G_,G_,Am,Am,F_,F_,C_,C_,G_,G_],-3)
    for i,q in enumerate(range(340,470,30)): m.ac('cordas',arco,m.b(q),('A2 E3 C4','F2 C3 A3','D2 A2 F3','E2 B2 G#3','E2 B2 G#3')[i%5],2.,.65,g=-17,at=.2,so=.5,corte=1700)
    b=m.bi(480); groove(b,[C_,C_,G_,G_,Am,Am],-3)
    for i,q in enumerate(range(583,780,30)): m.ac('cordas',arco,m.b(q),('A2 E3 C4','F2 C3 A3','D2 A2 F3','E2 B2 G#3')[i%4],2.,.65,g=-17,at=.2,so=.5,corte=1700)
    for i,(q,c) in enumerate(((765,'E3 G#3 B3'),(778,'E3 B3 E4'))): m.ac('cordas',arco,m.b(q),c,.9,.8,g=-16,at=.1,so=.2,corte=2400)
    b=m.bi(791); groove(b,[C_,C_,G_,G_,Am,Am,F_,F_,C_,C_,G_,G_,Am,Am,F_,F_,C_,C_,G_,G_],1.)
    m.mel('sopro',assobio,b,'E5:.5 G5:.5 C6:1! B5:.5 G5:.5 D5:1 C5:.5 E5:.5 A5:1! G5:.5 F5:.5 A5:1 E5:.5 G5:.5 C6:1! B5:.5 G5:.5 D5:1 C5:.5 E5:.5 A5:1! G5:.5 F5:.5 A5:1 G5:.5 E5:.5 C5:1 D5:.5 G5:.5 B5:1',g=-19,pan=.15,rev=-10)
    b=m.bi(1095); groove(b,[C_,F_,G_],1.); m.ac('dedo',piano,b+3,'C2 C3 E4 G4 C5 E5',1.1,1.2,g=-10); t('perc',bumbo,b+3,None,None,1.,g=-10); return m
