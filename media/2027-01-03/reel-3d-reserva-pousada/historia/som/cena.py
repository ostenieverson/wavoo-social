# som/cena.py : trilha e efeitos da pousada
# trilha e efeitos: 120 BPM (15 quadros por batida). Praia de manhã, correria, silêncio da tarde, grilos à noite, virada alegre com a Nexus IA
from sons import *
PANCADAS=((146,4,.3),(549,3,.3),(754,3,.3),(1118,3,.3)); CAM=-13
def efeitos(X):
    ping=lambda q,g=-12,p=.2: (X(tinido(1760,.35,q),q,g,p),X(tinido(2350,.4,q+1),q+3,g-1,p))   # mensagem do WhatsApp
    mar=lambda q0,q1,g: X.amb(norm(pf(branco((q1-q0)/30.+.5,q0%17),160,700)),q0,q1,g)
    # A fachada: mar, gaivota, notificações pipocando
    mar(0,170,-30); X(grasnido(.35,420,1),20,-24,-.4); X(grasnido(.30,460,2),34,-25,-.4); X(pop(300,900),86,-11)
    for i,q in enumerate((124,132,140,148,156)): ping(q,-12-(i%2),(-.3,.3)[i%2])
    X(baque(.5,52,3),146,-9)
    # B quarto: lençol sacudido
    X(passa(.5,.25,300,2600,.7,3),175,-15); X(passa(.4,.2,300,2200,.7,4),190,-17)
    # C piscina: água e peneira
    mar(192,245,-34); X(passa(.7,.35,120,900,.8,5),206,-15); X(bolinha(.3,6),220,-20)
    # D recepção: celular vibrando sozinho no balcão
    for i in range(3): X(motor(.35,140+i,i),246+i*14,-17); ping(250,-12,-.2); ping(270,-13,-.2)
    # E varanda: cidade de fundo, digitando e enviando
    X.amb(norm(pf(branco(5.,9),120,500)),282,420,-36)
    for i in range(10): X(clique(.05,2500,8000,.004,i),350+i*4,-23,.2)
    ping(394,-11,.2); X(risada(.5,3,300,.12),395,-30,.3)
    # F tarde: relógio e silêncio
    for i,q in enumerate((422,460,498)): X(madeira(1400,.06,i),q,-15); X(pop(300,900),q+2,-13)
    X(baque(.6,44,5),549,-10)
    # G outra pousada: rodinha da mala, portão e latido
    X(rolar(1.2,7),570,-20); X(madeira(260,.3,8),600,-16); X(grasnido(.2,520,9),612,-22,.3); X(grasnido(.18,560,10),620,-22,.3); X(pop(380,1100),597,-10)
    # H noite: grilos, campainha da mensagem e o "tarde demais"
    X.amb(norm(cigarra(5.,11,5200)),632,778,-34); ping(709,-11,.2); ping(744,-12,-.2); X(baque(.7,40,6),754,-9)
    # I virada: cartão entra e linhas se encaixam
    mar(760,1090,-36); X(passa(.35,.2,400,2400,.6,4),790,-15); X(pop(380,1100),795,-10)
    for i,q in enumerate((844,914,1032)): X(pop(600+70*i,1300+120*i),q,-12); X(tinido(2090+220*i,.5,5+i),q+2,-14)
    for q in (936,954,977): X(pop(700,1500),q,-15)
    X(brilho_(('C6','E6','G6','C7')),1049,-14)
    # J fecho
    mar(1068,1209,-32); X(baque(.4,60,3),1114,-12); X(baque(.4,70,4),1146,-9); X(aplauso(1.6,3,50),1150,-27); X(pop(400,1200),1190,-10)
def musica(Mu):
    m=Mu(15,2); t=m.toca
    def praia(b0,CH,g=0.,per=True):
        for i,c in enumerate(CH):
            r,*a=c.split(); t('baixo',baixo,b0+i,r,.5,.9,g=-11+g); m.ac('dedo',pizz,b0+i+.5,a,.25,.8,g=-14+g,pan=-.2); m.ac('dedo',pizz,b0+i+.75,a[1:],.2,.7,g=-17+g,pan=.2)
            if per: t('perc',bumbo,b0+i,None,None,.6,g=-15+g); t('perc',ganza,b0+i+.5,None,None,.7,g=-19+g,pan=.3,sem=i%4); t('perc',ganza,b0+i+.25,None,None,.5,g=-23+g,pan=-.3,sem=(i+2)%4)
    D_,Bm,G_,A_='D2 F#4 A4 D5','B1 F#4 B4 D5','G2 G4 B4 D5','A2 E4 A4 C#5'
    # amanhecer na praia: leve
    b=m.bi(0); praia(b,[D_,D_,Bm,Bm,G_,G_,A_,A_,D_,D_],-3,False); m.mel('dedo',piano,b,'F#5:1 A5:1 D6:1 C#6:1 B5:1 A5:1 G5:1 E5:1 F#5:2',g=-16)
    # correria de manhã e a pergunta da Fernanda: animado
    b=m.bi(150); praia(b,[D_,A_,Bm,G_,D_,A_,Bm,G_,D_,A_,Bm,G_,D_,A_,Bm,G_,D_],0.); m.mel('sopro',assobio,b,'A5:.5 B5:.5 D6:.5! A5:.5 F#5:1 E5:.5 F#5:.5 A5:1 B5:.5 A5:.5 F#5:.5 E5:.5 D5:1 F#5:.5 A5:.5 D6:1! C#6:.5 B5:.5 A5:1 F#5:1 E5:1',g=-18,pan=.15,rev=-10)
    # tarde parada: cordas frias, relógio
    CS=('B2 F#3 D4','G2 D3 B3','E2 B2 G3','F#2 C#3 A#3')
    for i,q in enumerate(range(420,640,30)): m.ac('cordas',arco,m.b(q),CS[i%4],2.0,.6+.03*(i%4),g=-18,at=.2,so=.5,corte=1700)
    # noite: celesta sozinha
    for i,q in enumerate(range(640,770,15)): t('cel',celesta,m.b(q),('D5','A4','F#4','B4','G4','E4','A4','C#5')[i%8],1.2,.7,g=-17,pan=.2)
    # virada: alegre de novo
    for i,(q,c) in enumerate(((782,'G3 B3 D4 F#4'),(812,'A3 C#4 E4 A4'),(842,'D4 F#4 A4 D5'))): m.ac('cordas',arco,m.b(q),c,2.0,.7+.05*i,g=-18,at=.2,so=.3,corte=2300+200*i); t('dedo',pizz,m.b(q),c.split()[0],.4,.8,g=-11); t('perc',ganza,m.b(q)+1,None,None,.7,g=-18)
    b=m.bi(872); praia(b,[D_,A_,Bm,G_,D_,A_,Bm,G_,D_,A_,Bm,G_,D_,A_,Bm,G_,D_,A_,Bm,G_],1.)
    m.mel('sopro',assobio,b,'F#5:.5 A5:.5 D6:1! C#6:.5 A5:.5 F#5:1 B5:.5 D6:.5 F#6:1! E6:.5 C#6:.5 D6:1! F#5:.5 A5:.5 D6:1! C#6:.5 A5:.5 F#5:1 B5:.5 D6:.5 F#6:1! E6:.5 C#6:.5 D6:2!',g=-17,pan=.15,rev=-10)
    b=m.bi(1146)
    for i,c in enumerate(('D3 A3 F#4','A2 E3 C#4')): m.ac('cordas',arco,b+i*2,c,2.,.7,g=-18,at=.08,so=.3,corte=2800)
    m.ac('dedo',piano,b+4,'D2 D3 F#4 A4 D5 F#5',1.1,1.2,g=-11); t('perc',bumbo,b+4,None,None,1.,g=-10); return m
