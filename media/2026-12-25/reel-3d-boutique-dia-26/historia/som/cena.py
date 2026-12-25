# trilha e efeitos: 112,5 BPM (16 quadros por batida)
from sons import *
PANCADAS=((842,4,.3),(1009,3,.3),(1115,3,.3)); CAM=-13
def efeitos(X):
    ping=lambda q,g=-12,p=.2: (X(tinido(1760,.35,q),q,g,p),X(tinido(2350,.4,q+1),q+3,g-1,p))
    X.amb(norm(vento(6.,3)),0,150,-30)
    for i,q in enumerate((10,30,48,66,76)): ping(q,-11+.4*i,(-.3,.3)[i%2]); X(pop(420+40*i,1200+60*i),q,-15)
    X(passa(.8,.6,300,2200,.6,4),86,-17); X(baque(.6,50,3),112,-7); X(pop(300,900),112,-9)
    X(madeira(300,.3,2),160,-15); X(papel(.3,2),214,-26); X(pop(260,900),238,-9,.3); X(espanto(.5,3,8),258,-24)
    for q0,qe in ((346,416),(522,592),(672,738)):
        ping(q0,-13,-.3); [X(clique(.05,2500,8000,.004,i),qe-26+i*4,-23,.2) for i in range(6)]; X(pop(420,1300),qe,-9,.3); X(pop(700,1500),qe+4,-17); X(zunido(.25,700,2200,qe),qe+1,-19,.3)
    for q in (331,512,650): X(pop(500,1500),q,-13,-.3); X(tinido(2090,.4,q),q,-17,-.3)
    X(brilho_(('C6','E6','G6')),452,-18); X(brilho_(('E6','G6','C7')),772,-18)
    for i,f in enumerate((1980,2490,1980,2490)): X(tinido(f,.6,i),838+i*4,-10+.5*i,.3)   # sininho da porta
    X(baque(.4,60,3),842,-11); X(viva(1.2,7,10),848,-24); [X(passo(i),812+i*8,-20,.4-.07*i) for i in range(8)]
    X(passa(.35,.2,400,2400,.6,4),926,-15); X(pop(380,1100),930,-10); [(X(pop(600+70*i,1300+120*i),q,-13),X(tinido(2090+220*i,.5,5+i),q+2,-14)) for i,q in enumerate((956,976,996))]; X(brilho_(('C6','E6','G6','C7')),1009,-14)
    X(baque(.4,60,3),1057,-12); X(baque(.4,60,3),1061,-14); X(baque(.4,70,4),1115,-9); X(viva(1.3,7,14),1117,-20); X(aplauso(1.6,3,50),1120,-26); X(pop(400,1200),1157,-10)
def musica(Mu):
    m=Mu(16,2); t=m.toca
    def leve(b0,CH,g=0.,per=True):
        for i,c in enumerate(CH):
            r,*a=c.split(); t('baixo',baixo,b0+i,r,.6,.9,g=-11+g); m.ac('dedo',pizz,b0+i+.5,a,.3,.8,g=-14+g,pan=.2)
            if per: t('perc',bumbo,b0+i,None,None,.6,g=-15+g); t('perc',ganza,b0+i+.5,None,None,.7,g=-19+g,pan=.3,sem=i%4)
    C,A,Fa,Gs='C2 E4 G4 C5','A2 E4 A4 C5','F2 F4 A4 C5','G2 F4 G4 B4'
    # noite de Natal: celesta e cordas
    for i,(c,mm) in enumerate((('A3 C4 E4','E5'),('F3 A3 C4','C5'),('D3 A3 F4','A4'),('E3 G#3 D4','B4'),('E3 G#3 D4','E5'))): m.ac('cordas',arco,i*1.85,c,2.0,.6,g=-18,at=.2,so=.5,corte=2000); t('cel',celesta,i*1.85,mm,1.5,.9,g=-12,pan=.2); t('cel',celesta,i*1.85+.9,('C5','A4','F4','G#4','B4')[i],1.,.7,g=-15,pan=.2)
    b=m.bi(155); leve(b,[C,C,A,A,Fa,Fa,Gs,Gs,A,Fa],-1,False); m.mel('dedo',piano,b,'E5:1 G5:.5 C6:.5! B5:1 G5:1 A5:.5 G5:.5 E5:1 D5:1 F5:.5 E5:.5 D5:1',g=-15)
    for k,q in enumerate((326,502,642)):
        b=m.bi(q); leve(b,([C,Gs,A,Fa]*3)[:11 if k==0 else 9 if k==1 else 10],.4*k); m.mel(('dedo','sopro','dedo')[k],(piano,assobio,piano)[k],b,('G4:.5 C5:.5 E5:.5 G5:.5! F5:.5 D5:.5 B4:.5 D5:.5 E5:.5 C5:.5 A4:.5 C5:.5 F5:1! E5:.5 D5:.5','E5:.5 G5:.5 C6:1! B5:.5 A5:.5 G5:1 A5:.5 C6:.5 G5:1 F5:1','C5:.5 E5:.5 G5:.5! E5:.5 A5:.5 G5:.5 E5:.5 C5:.5 F5:.5 A5:.5 B5:.5! D6:.5')[k],g=-14 if k!=1 else -18,pan=.1)
    b=m.bi(803)
    for i in range(5): t('dedo',pizz,b+i*.5,['G4','A4','B4','C5','D5'][i],.3,.7+.07*i,g=-9); t('perc',bumbo,b+i*.5,None,None,.5+.06*i,g=-15)
    b=m.b(842); leve(b,[C,Gs,A,Fa,Gs],1.); m.ac('sopro',metal_,b,'C4 E4 G4 C5',1.0,.8,g=-17,rev=-7); m.mel('sopro',assobio,b+1,'G5:.5 C6:.5 E6:1! D6:.5 B5:.5 C6:1',g=-18,pan=.15,rev=-10)
    for i,(q,c) in enumerate(((922,'F3 A3 C4 E4'),(954,'G3 B3 D4 F4'),(986,'A3 C4 E4 G4'),(1014,'F3 A3 C4 E4'))): m.ac('cordas',arco,m.b(q),c,2.0,.7+.05*i,g=-18,at=.2,so=.3,corte=2300+200*i); t('dedo',pizz,m.b(q),c.split()[0],.4,.8,g=-11); t('perc',ganza,m.b(q)+1,None,None,.7,g=-18)
    b=m.bi(1052); leve(b,[C,Gs,A,Fa,C,Gs,A,Fa,C],1.5); m.mel('sopro',assobio,b,'E5:.5 G5:.5 C6:1! B5:.5 G5:.5 E5:1 A5:.5 C6:.5 E6:1! D6:.5 B5:.5 C6:1!',g=-17,pan=.15,rev=-10)
    for i,c in enumerate(('C3 G3 E4','G2 D3 B3','A2 E3 C4','F2 C3 A3')): m.ac('cordas',arco,b+i*2,c,2.,.7,g=-18,at=.08,so=.3,corte=2800)
    m.ac('dedo',piano,b+9,'C2 C3 E4 G4 C5 E5',1.1,1.2,g=-11); t('perc',bumbo,b+9,None,None,1.,g=-10); return m
