# trilha e efeitos: 112,5 BPM (16 quadros por batida). Alegre de manhã, corre ao meio-dia, tensa às 16:30 e 21:00, volta alegre na virada
from sons import *
PANCADAS=((74,4,.3),(758,3,.3),(1005,3,.3),(1095,3,.3)); CAM=-13
def efeitos(X):
    ping=lambda q,g=-12,p=.2: (X(tinido(1760,.35,q),q,g,p),X(tinido(2350,.4,q+1),q+3,g-1,p))
    dm=lambda q,g=-11,p=.2: (X(tinido(1320,.30,q),q,g,p),X(tinido(1980,.35,q+2),q+4,g-1,p),X(pop(500,1400),q,g-4,p))   # aviso do Direct, diferente do WhatsApp
    dm(6,-10); X(baque(.6,50,3),74,-7); X(pop(300,900),74,-9)
    X(madeira(300,.3,2),30,-16); [X(passo(i),36+i*8,-21,.3-.06*i) for i in range(8)]; X(clique(.05,2500,8000,.004,1),150,-18)
    X(pop(260,900),232,-9,.3); ping(246,-14,.3); X(tinido(2600,.5,7),240,-20,.4)
    for i in range(6): X(clique(.05,2500,8000,.004,i),322+i*4,-23,.2)
    dm(352,-10,-.2); X(zunido(.25,700,2200,352),353,-19,.3)
    X(passa(.6,.4,300,2000,.6,3),384,-15); [X(passo(i+3),390+i*7,-19,-.3+.08*i) for i in range(10)]
    X.amb(norm(vento(3.,5,(400,1600))),462,540,-19)
    for q in (430,446,470,486): X(clique(.06,3000,11000,.003,q),q,-20,.3); X(clique(.06,3000,11000,.003,q+1),q+4,-21,.3)   # tesoura
    X(pop(420,1300),496,-10); dm(510,-14,.3)
    for i in range(6): X(clique(.05,2500,8000,.004,i+9),562+i*4,-23,.2)
    dm(590,-10,-.2); X(baque(.5,48,4),630,-12); X(passa(.8,.6,300,1800,.6,4),640,-20)
    X(pop(300,900),710,-11); for_=[X(clique(.05,2500,8000,.004,i+20),720+i*4,-23,.2) for i in range(5)]
    X(pop(700,1500),738,-10,.3); dm(757,-10,-.2); X(baque(.7,44,5),760,-5); X(espanto(.6,3,6),762,-26)
    X(baque(.4,60,3),812,-14); X(baque(.4,60,3),859,-12)
    X(passa(.35,.2,400,2400,.6,4),905,-15); X(pop(380,1100),909,-10); [(X(pop(600+70*i,1300+120*i),q,-13),X(tinido(2090+220*i,.5,5+i),q+2,-14)) for i,q in enumerate((934,950,966))]; X(brilho_(('C6','E6','G6','C7')),1005,-14)
    for q in (1020,1044,1068,1098,1124,1150,1176): X(assobio_cai(.5,900,2600,q),q-12,-24,.3*((q//24)%2*2-1)); X(explode(1.2,q),q,-16,.3*((q//24)%2*2-1))
    X(baque(.4,60,3),1029,-12); X(baque(.4,60,3),1033,-14); X(baque(.4,70,4),1095,-9); X(viva(1.3,7,14),1097,-21); X(aplauso(1.6,3,50),1100,-27); X(pop(400,1200),1142,-10)
def musica(Mu):
    m=Mu(16,2); t=m.toca
    def leve(b0,CH,g=0.,per=True):
        for i,c in enumerate(CH):
            r,*a=c.split(); t('baixo',baixo,b0+i,r,.6,.9,g=-11+g); m.ac('dedo',pizz,b0+i+.5,a,.3,.8,g=-14+g,pan=.2)
            if per: t('perc',bumbo,b0+i,None,None,.6,g=-15+g); t('perc',ganza,b0+i+.5,None,None,.7,g=-19+g,pan=.3,sem=i%4)
    C,A,Fa,Gs='C2 E4 G4 C5','A2 E4 A4 C5','F2 F4 A4 C5','G2 F4 G4 B4'
    # gancho e manhã: leve
    b=m.bi(0); leve(b,[A,A,Fa,Gs],-2,False); m.mel('dedo',piano,b,'E5:1 C5:1 A4:1 B4:1',g=-16)
    b=m.bi(124); leve(b,[C,C,A,A,Fa,Fa,Gs,Gs,C,C,A,Fa,Gs,Gs,C,C],-1); m.mel('dedo',piano,b,'E5:1 G5:.5 C6:.5! B5:1 G5:1 A5:.5 G5:.5 E5:1 D5:1 F5:.5 E5:.5 D5:1 E5:1 G5:.5 C6:.5! B5:1 A5:1 G5:2',g=-15)
    # meio-dia: corre
    b=m.bi(400); leve(b,[C,Gs,A,Fa,C,Gs,A,Fa,C],1.)
    m.mel('sopro',assobio,b,'G5:.5 A5:.5 B5:.5 C6:.5! G5:.5 E5:.5 G5:1 A5:.5 C6:.5 B5:.5 A5:.5 G5:1 E5:.5 G5:.5 C6:1!',g=-18,pan=.15,rev=-10)
    # 16:30 e 21:00: tenso
    for i,(q,c) in enumerate(((548,'A2 E3 C4'),(580,'F2 C3 A3'),(612,'D2 A2 F3'),(644,'E2 B2 G#3'),(676,'A2 E3 C4'),(708,'F2 C3 A3'),(740,'D2 A2 F3'),(772,'E2 B2 G#3'),(804,'A2 E3 C4'),(836,'F2 C3 A3'),(868,'E2 B2 G#3'))): m.ac('cordas',arco,m.b(q),c,2.0,.6+.03*(i%4),g=-18,at=.2,so=.5,corte=1800); t('cel',celesta,m.b(q),('E5','C5','A4','B4')[i%4],1.5,.8,g=-17,pan=.2)
    # virada: alegre de novo
    for i,(q,c) in enumerate(((900,'F3 A3 C4 E4'),(932,'G3 B3 D4 F4'),(964,'A3 C4 E4 G4'),(996,'C4 E4 G4 C5'))): m.ac('cordas',arco,m.b(q),c,2.0,.7+.05*i,g=-18,at=.2,so=.3,corte=2300+200*i); t('dedo',pizz,m.b(q),c.split()[0],.4,.8,g=-11); t('perc',ganza,m.b(q)+1,None,None,.7,g=-18)
    b=m.bi(1028); leve(b,[C,Gs,A,Fa,C,Gs,A,Fa,C,C],1.5); m.mel('sopro',assobio,b,'E5:.5 G5:.5 C6:1! B5:.5 G5:.5 E5:1 A5:.5 C6:.5 E6:1! D6:.5 B5:.5 C6:1!',g=-17,pan=.15,rev=-10)
    for i,c in enumerate(('C3 G3 E4','G2 D3 B3','A2 E3 C4','F2 C3 A3')): m.ac('cordas',arco,b+i*2,c,2.,.7,g=-18,at=.08,so=.3,corte=2800)
    m.ac('dedo',piano,b+10,'C2 C3 E4 G4 C5 E5',1.1,1.2,g=-11); t('perc',bumbo,b+10,None,None,1.,g=-10); return m
