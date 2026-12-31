# trilha e efeitos: 112,5 BPM (16 quadros por batida). Escola alegre em dezembro, sinos no Natal, silêncio frio nas férias, ônibus e sinal na outra escola, virada alegre no Kanban
from sons import *
PANCADAS=((118,4,.3),(712,3,.3),(771,3,.3),(1115,3,.3)); CAM=-13
def efeitos(X):
    ping=lambda q,g=-12,p=.2: (X(tinido(1760,.35,q),q,g,p),X(tinido(2350,.4,q+1),q+3,g-1,p))   # mensagem do WhatsApp
    # A fachada: rua de dia, notificação e selos
    X.amb(norm(pf(branco(6.,7),200,900)),0,160,-38); X(pop(300,900),12,-10); ping(86,-10); X(pop(260,800),118,-9); X(baque(.6,50,3),118,-8)
    # B sala de aula: giz na lousa
    for i in range(7): X(norm(pf(branco(.05,i+11),2500,7000)),160+i*5,-24,.2)
    X(pop(420,1300),178,-11)
    # C cozinha: digitando e enviando
    for i in range(8): X(clique(.05,2500,8000,.004,i),262+i*4,-23,.2)
    ping(279,-11,.2)
    # D recepção: resposta e "vou ver"
    for i in range(7): X(clique(.05,2500,8000,.004,i+20),336+i*4,-23,-.2)
    ping(352,-11,-.2); ping(400,-12,.2)
    # E noite de Natal: sininhos e mensagens chegando, rolando para baixo
    X(brilho_(('E6','G6','C7')),446,-18); [ping(q,-15-(i%3),(-.3,.3)[i%2]) for i,q in enumerate((463,478,492,506,516,526,536,543,550,556))]
    X(passa(.9,.6,300,2400,.6,4),506,-19); X(passa(.9,.6,300,2400,.6,5),526,-19); X(passa(.8,.5,300,2400,.6,6),543,-18)
    # F sala vazia: relógio
    for i in range(5): X(madeira(1400,.06,i),568+i*12,-22)
    X(pop(300,900),566,-12)
    # G outra escola: ônibus passando, sinal da escola, passos
    X(passa(2.2,1.2,80,600,.8,7),612,-15); X(tinido(1320,1.2,3),640,-16); X(tinido(1320,1.2,4),652,-17); [X(passo(i),664+i*8,-20,.1) for i in range(6)]; X(baque(.5,48,4),712,-11)
    # H virada: quadro entra e cards se encaixam
    X(passa(.35,.2,400,2400,.6,4),766,-15); X(pop(380,1100),771,-10)
    for i,q in enumerate((806,820,829,834,848)): X(pop(500+60*i,1300+100*i),q,-14)
    for i,q in enumerate((882,905,925)): X(pop(600+70*i,1300+120*i),q,-12); X(tinido(2090+220*i,.5,5+i),q+2,-14)
    X(passa(.4,.3,400,2000,.6,8),1002,-14); X(pop(700,1500),1014,-11); X(brilho_(('C6','E6','G6','C7')),1064,-14)
    # I fecho
    X(baque(.4,60,3),1115,-12); X(baque(.4,60,3),1141,-12); X(baque(.4,70,4),1175,-9); X(aplauso(1.6,3,50),1180,-27); X(pop(400,1200),1220,-10)
def musica(Mu):
    m=Mu(16,2); t=m.toca
    def leve(b0,CH,g=0.,per=True):
        for i,c in enumerate(CH):
            r,*a=c.split(); t('baixo',baixo,b0+i,r,.6,.9,g=-11+g); m.ac('dedo',pizz,b0+i+.5,a,.3,.8,g=-14+g,pan=.2)
            if per: t('perc',bumbo,b0+i,None,None,.6,g=-15+g); t('perc',ganza,b0+i+.5,None,None,.7,g=-19+g,pan=.3,sem=i%4)
    C,A,Fa,Gs='C2 E4 G4 C5','A2 E4 A4 C5','F2 F4 A4 C5','G2 F4 G4 B4'
    # gancho: leve
    b=m.bi(0); leve(b,[C,C,A,A,Fa,Fa,Gs,Gs],-2,False); m.mel('dedo',piano,b,'E5:1 G5:1 C6:1 B5:1 A5:1 G5:1 F5:1 D5:1',g=-16)
    # escola e casa: alegre
    b=m.bi(152); leve(b,[C,Gs,A,Fa,C,Gs,A,Fa,C,Gs,A,Fa,C,Gs,A,Fa,C,Gs],0.); m.mel('sopro',assobio,b,'G5:.5 A5:.5 B5:.5 C6:.5! G5:.5 E5:.5 G5:1 A5:.5 C6:.5 B5:.5 A5:.5 G5:1 E5:.5 G5:.5 C6:1! G5:.5 A5:.5 B5:.5 C6:.5! A5:1 G5:1 E5:1',g=-18,pan=.15,rev=-10)
    # Natal: celesta, a lista descendo
    for i,q in enumerate(range(440,560,16)): t('cel',celesta,m.b(q),('G5','E5','C5','A4','F5','D5','B4','G4')[i%8],1.2,.8,g=-16,pan=.2)
    # férias e outra escola: tenso e frio
    CS=('A2 E3 C4','F2 C3 A3','D2 A2 F3','E2 B2 G#3')
    for i,q in enumerate(range(560,760,32)): m.ac('cordas',arco,m.b(q),CS[i%4],2.0,.6+.03*(i%4),g=-18,at=.2,so=.5,corte=1800)
    # virada: alegre de novo
    for i,(q,c) in enumerate(((766,'F3 A3 C4 E4'),(798,'G3 B3 D4 F4'),(830,'C4 E4 G4 C5'))): m.ac('cordas',arco,m.b(q),c,2.0,.7+.05*i,g=-18,at=.2,so=.3,corte=2300+200*i); t('dedo',pizz,m.b(q),c.split()[0],.4,.8,g=-11); t('perc',ganza,m.b(q)+1,None,None,.7,g=-18)
    b=m.bi(862); leve(b,[C,Gs,A,Fa,C,Gs,A,Fa,C,Gs,A,Fa,C,Gs,A,Fa,C,Gs,A,Fa,C,Gs,A,Fa],1.)
    m.mel('sopro',assobio,b,'E5:.5 G5:.5 C6:1! B5:.5 G5:.5 E5:1 A5:.5 C6:.5 E6:1! D6:.5 B5:.5 C6:1! E5:.5 G5:.5 C6:1! B5:.5 G5:.5 E5:1 A5:.5 C6:.5 E6:1! D6:.5 B5:.5 C6:2!',g=-17,pan=.15,rev=-10)
    b=m.bi(1166)
    for i,c in enumerate(('C3 G3 E4','G2 D3 B3')): m.ac('cordas',arco,b+i*2,c,2.,.7,g=-18,at=.08,so=.3,corte=2800)
    m.ac('dedo',piano,b+4,'C2 C3 E4 G4 C5 E5',1.1,1.2,g=-11); t('perc',bumbo,b+4,None,None,1.,g=-10); return m
