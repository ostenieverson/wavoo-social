# trilha e efeitos do "te confirmo depois": 112,5 BPM (16 quadros por batida)
from sons import *
PANCADAS=((391,4,.3),(692,6,.5),(908,3,.3),(1000,3,.3)); CAM=-13
CHEGA=[240,254,264,273,281,288,294,299,303,307,310,313]
def efeitos(X):
    X.amb(gente_(6.3,18,4),304,488,-25); X.amb(norm(vento(4.,2)),471,598,-34); X.amb(norm(vento(6.,3)),580,756,-32)
    ping=lambda q,g=-12,p=.2: (X(tinido(1760,.35,q),q,g,p),X(tinido(2350,.4,q+1),q+3,g-1,p))
    ping(24,-12,-.3); X(pop(420,1300),82,-9,.3); X(pop(700,1500),86,-17); [X(clique(.05,2500,8000,.004,i),66+i*4,-24,.2) for i in range(4)]
    for q in (187,210): X(capim(.22,q),q,-19,-.2); X(papel(.3,q),q+4,-24)
    X(pop(260,900),216,-9,.3); [X(pop(520+45*i,1250+60*i),q,-13+.3*i,(-.4,.4)[i%2]) for i,q in enumerate(CHEGA)]
    for k in (389,403,416):
        for i in range(6): X(tinido(1480 if i%2 else 1230,.16,i),k+i*1.6,-9,-.2)
    X(espanto(.7,3,12),428,-20); X(boing(.5,150,14),430,-14)
    ping(516,-12,-.3); X(pop(300,760),562,-11); X(gemido(.5,150,.75,4,.4),568,-22)
    X(pop(420,1200),640,-12,.3); ping(691,-8,-.3); X(baque(.9,44,5),693,-3); X(bigorna(1.1,330,3),693,-15)
    X(boing(.4,240,12),828,-17); X(passa(.35,.2,400,2400,.6,4),858,-15); X(pop(380,1100),863,-10); [X(clique(.05,2500,8000,.004,i),874+i*4,-22,.2) for i in range(7)]
    X(tinido(2090,.5,5),908,-9); X(tinido(2790,.6,6),911,-9); X(pop(600,1300),928,-14); X(pop(680,1450),936,-14)
    X(brilho_(('C6','E6','G6','C7')),984,-13); X(viva(1.3,7,14),986,-20); X(aplauso(1.6,3,50),990,-25); X(baque(.4,60,3),1000,-12); X(baque(.4,70,4),1006,-10); X(pop(400,1200),1026,-10)
def musica(Mu):
    m=Mu(16,3); t=m.toca
    def leve(b0,CH,g=0.,per=True):
        for i,c in enumerate(CH):
            r,*a=c.split(); t('baixo',baixo,b0+i,r,.6,.9,g=-11+g); m.ac('dedo',pizz,b0+i+.5,a,.3,.8,g=-14+g,pan=.2)
            if per: t('perc',bumbo,b0+i,None,None,.6,g=-15+g); t('perc',ganza,b0+i+.5,None,None,.7,g=-19+g,pan=.3,sem=i%4)
    C,A,Fa,Gs='C2 E4 G4 C5','A2 E4 A4 C5','F2 F4 A4 C5','G2 F4 G4 B4'
    leve(0,[C,C,A,A,Fa,Gs,C]); m.mel('sopro',assobio,0,'E5:.5 G5:.5 C6:1! B5:.5 A5:.5 G5:1 A5:.5 C6:.5 G5:1',g=-19,pan=.15,rev=-10)
    b=m.bi(115); leve(b,[C,Gs,A,Fa,C,Gs,A,Fa]); m.mel('dedo',piano,b,'G4:.5 C5:.5 E5:.5 G5:.5! F5:.5 D5:.5 B4:.5 D5:.5 E5:.5 C5:.5 A4:.5 C5:.5 F5:1! E5:.5 D5:.5',g=-14)
    b=m.b(243)      # as conversas chegam: sobe
    for i in range(9): t('dedo',pizz,b+i*.5,['E4','F4','G4','G#4','A4','A#4','B4','C5','C#5'][i],.3,.7+.05*i,g=-9); t('perc',bumbo,b+i*.5,None,None,.5+.05*i,g=-15)
    b=m.bi(318)     # correria
    for i in range(20): t('baixo',baixo,b+i*.5,['A2','A2','C3','A2','D3','A2','D#3','E3'][i%8],.35,.9,g=-11); (i%2) and t('perc',caixa_,b+i*.5,None,None,.7,g=-18,sem=i%5); t('perc',ganza,b+i*.5,None,None,.7,g=-19,sem=i%4)
    for i in range(10): m.ac('dedo',pizz,b+i+.5,('C4 E4 A4','D4 F4 A4')[i%4>1],.3,.9,g=-13,pan=.2)
    m.ac('cordas',arco,m.b(430),'A3 D#4 F#4',3.0,.8,g=-17,trem=11,at=1.2,so=.1,corte=3000)
    for i,(c,mm) in enumerate((('A3 C4 E4','E5'),('F3 A3 C4','C5'),('D3 A3 F4','A4'),('E3 G#3 D4','B4'))): m.ac('cordas',arco,m.b(484)+i*1.65,c,1.8,.6,g=-19,at=.3,so=.5,corte=1900); t('cel',celesta,m.b(484)+i*1.65,mm,1.5,.8,g=-15,pan=.2)
    for i,(c,mm) in enumerate((('A2 E3 C4','C5'),('F2 C3 A3','A4'),('D3 A3 F4','F4'))): m.ac('cordas',arco,m.b(594)+i*1.75,c,1.9,.6,g=-19,at=.3,so=.4,corte=1700); t('cel',celesta,m.b(594)+i*1.75,mm,1.5,.8,g=-15)
    m.mudo.append((672,692)); b=m.b(693); m.ac('sopro',metal_,b,'A2 E3 A3 C4',1.0,.9,g=-14,rev=-7); m.mel('cel',celesta,m.b(706),'E5:.7 C5:.7 A4:1.4',g=-15)
    for i,(q,c) in enumerate(((752,'F3 A3 C4 E4'),(781,'G3 B3 D4 F4'),(811,'A3 C4 E4 G4'),(841,'F3 A3 C4 E4'))): m.ac('cordas',arco,m.b(q),c,2.0,.7+.05*i,g=-18,at=.25,so=.3,corte=2200+200*i); i>1 and t('dedo',pizz,m.b(q),c.split()[0],.4,.8,g=-11)
    b=m.bi(864); leve(b,[C,C,A,Fa,Gs,Gs]); m.mel('dedo',piano,b,'C5:.5 E5:.5 G5:.5! E5:.5 A5:.5 G5:.5 E5:.5 C5:.5 F5:.5 A5:.5 B5:.5! D6:.5',g=-13)
    b=m.bi(962); leve(b,[C,Gs,A,Fa,C,Gs,A,Fa,C,Gs],1.5); m.mel('sopro',assobio,b,'E5:.5 G5:.5 C6:1! B5:.5 G5:.5 E5:1 A5:.5 C6:.5 E6:1! D6:.5 B5:.5 C6:1! E6:.5 G6:.5',g=-17,pan=.15,rev=-10)
    for i,c in enumerate(('C3 G3 E4','G2 D3 B3','A2 E3 C4','F2 C3 A3','C3 G3 E4')): m.ac('cordas',arco,b+i*2,c,2.,.7,g=-18,at=.08,so=.3,corte=2800)
    m.ac('dedo',piano,b+10,'C2 C3 E4 G4 C5 E5',1.2,1.2,g=-11); t('perc',bumbo,b+10,None,None,1.,g=-10); return m
