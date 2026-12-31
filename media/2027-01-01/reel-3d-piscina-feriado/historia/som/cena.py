# trilha e efeitos: 112,5 BPM (16 quadros por batida). Alegre de manhã, corre no recado, tensa no 'tarde demais' e na academia da outra rua, volta alegre na virada
# Base: som da ótica (29/12), que veio do pet shop e da confeitaria. W leva confeitaria -> pet shop -> ótica -> oficina -> academia -> esta voz (âncoras = início das frases em som/tempo.txt)
from sons import *
import numpy as _np
_ANC=((0,0),(108,108),(189,151),(270,222),(342,298),(412,382),(507,456),(570,505),(639,587),(711,694),(824,725),(865,812),(985,901),(1080,1064),(1167,1132),(1227,1197))
_PA=((0,0),(108,111),(151,138),(222,202),(298,259),(382,321),(456,425),(505,482),(587,535),(640,580),(694,688),(725,702),(812,735),(853,770),(901,800),(996,874),(1064,944),(1090,969),(1132,1031),(1197,1096))
_OT=((0,0),(111,169),(138,202),(202,263),(259,322),(321,373),(388,435),(432,508),(485,548),(535,600),(580,643),(688,727),(735,787),(770,829),(800,865),(856,924),(944,1050),(969,1082),(1031,1131),(1096,1208))
_VA=((0, 0), (169, 150), (202, 187), (263, 239), (322, 291), (373, 355), (435, 432), (508, 483), (548, 537), (600, 588), (643, 621), (727, 697), (787, 754), (829, 789), (865, 844), (1050, 988), (1082, 1049), (1131, 1088), (1208, 1154))
_NV=((0,0),(150,120),(187,164),(239,245),(291,306),(355,392),(432,454),(483,511),(537,542),(588,588),(621,620),(697,695),(754,742),(789,781),(844,805),(988,1008),(1049,1069),(1088,1105),(1154,1178))
def _i(q,T): return float(_np.interp(q,[a for a,b in T],[b for a,b in T]))
def W(q): return int(round(_i(_i(_i(_i(_i(q,_ANC),_PA),_OT),_VA),_NV)))
class _XW:
    def __init__(s,X): s.X=X
    def __call__(s,som,q,*a,**k): return s.X(som,W(q),*a,**k)
    def amb(s,som,q0,q1,*a,**k): return s.X.amb(som,W(q0),W(q1),*a,**k)
PANCADAS=((47,4,.3),(702,3,.3),(874,3,.3),(969,3,.3)); CAM=-13
def efeitos(X):
    # sons dos cenários desta história (quadros desta voz): passos até a porta, porta de aço, água e passarinho, celular vibrando
    [X(passo(i),112+i*7,-20,.1) for i in range(5)]
    for i in range(16): X(clique(.05,900,5000,.012,i),168+i*3,-19,.1)
    X(baque(.6,58,5),221,-8); X(pancada(150,.7,.6,3),221,-20)
    for a_,b_ in ((240,388),(582,742)): X.amb(norm(pf(branco(5.,7),250,1100)),a_,b_,-38)
    for i in range(3): X(norm(pf(branco(.42,i+3),90,320)),382+i*26,-17)
    X=_XW(X)
    ping=lambda q,g=-12,p=.2: (X(tinido(1760,.35,q),q,g,p),X(tinido(2350,.4,q+1),q+3,g-1,p))   # mensagem do WhatsApp
    ping(4,-10); X(pop(300,900),30,-10); X(baque(.6,50,3),62,-7); X(pop(260,800),62,-9)
    X(madeira(300,.3,2),30,-17); [X(passo(i),36+i*8,-21,.3-.06*i) for i in range(8)]; X(clique(.05,2500,8000,.004,1),150,-18)
    X(pop(260,900),226,-9,.3); ping(238,-14,.3)
    for i in range(6): X(clique(.05,2500,8000,.004,i),318+i*4,-23,.2)
    ping(344,-10,-.2); X(zunido(.25,700,2200,344),345,-19,.3)
    X(passa(.6,.4,300,2000,.6,3),389,-15)
    X(pop(420,1300),389,-10); X(baque(.45,56,3),465,-11); X(pop(520,1500),513,-10,.2)
    for i in range(6): X(clique(.05,2500,8000,.004,i+9),660+i*4,-23,.2)
    ping(670,-10,-.2); ping(690,-11,-.2); X(baque(.5,48,4),700,-12); X(passa(.8,.6,300,1800,.6,4),722,-20)
    X(pop(300,900),778,-11); [X(clique(.05,2500,8000,.004,i+20),788+i*3,-23,.2) for i in range(5)]
    X(pop(700,1500),800,-10,.3); ping(824,-10,-.2); X(baque(.7,44,5),827,-5); X(espanto(.6,3,6),829,-26)
    X(baque(.4,60,3),872,-14); X(baque(.4,60,3),927,-12)
    X(passa(.35,.2,400,2400,.6,4),978,-15); X(pop(380,1100),983,-10); [(X(pop(600+70*i,1300+120*i),q,-13),X(tinido(2090+220*i,.5,5+i),q+2,-14)) for i,q in enumerate((1020,1034,1048))]; X(brilho_(('C6','E6','G6','C7')),1051,-14)
    X(baque(.4,60,3),1080,-12); X(baque(.4,60,3),1084,-14); X(baque(.4,70,4),1114,-9); X(aplauso(1.6,3,50),1119,-27); X(pop(400,1200),1166,-10)
def musica(Mu):
    m=Mu(16,2); t=m.toca; _b,_bi=m.b,m.bi; m.b=lambda q:_b(W(q)); m.bi=lambda q:_bi(W(q))
    def leve(b0,CH,g=0.,per=True):
        for i,c in enumerate(CH):
            r,*a=c.split(); t('baixo',baixo,b0+i,r,.6,.9,g=-11+g); m.ac('dedo',pizz,b0+i+.5,a,.3,.8,g=-14+g,pan=.2)
            if per: t('perc',bumbo,b0+i,None,None,.6,g=-15+g); t('perc',ganza,b0+i+.5,None,None,.7,g=-19+g,pan=.3,sem=i%4)
    C,A,Fa,Gs='C2 E4 G4 C5','A2 E4 A4 C5','F2 F4 A4 C5','G2 F4 G4 B4'
    # gancho e manhã: leve
    b=m.bi(0); leve(b,[A,A,Fa,Gs],-2,False); m.mel('dedo',piano,b,'E5:1 C5:1 A4:1 B4:1',g=-16)
    b=m.bi(108); leve(b,[C,C,A,A,Fa,Fa,Gs,Gs,C,C,A,Fa,Gs,Gs,C,Gs],-1); m.mel('dedo',piano,b,'E5:1 G5:.5 C6:.5! B5:1 G5:1 A5:.5 G5:.5 E5:1 D5:1 F5:.5 E5:.5 D5:1 E5:1 G5:.5 C6:.5! B5:1 A5:1 G5:2',g=-15)
    # meio-dia: corre (e as duas frases do "responde" por cima)
    b=m.bi(400); leve(b,[C,Gs,A,Fa,C,Gs,A,Fa,C,Gs,A,Fa,C],1.)
    m.mel('sopro',assobio,b,'G5:.5 A5:.5 B5:.5 C6:.5! G5:.5 E5:.5 G5:1 A5:.5 C6:.5 B5:.5 A5:.5 G5:1 E5:.5 G5:.5 C6:1! G5:.5 A5:.5 B5:.5 C6:.5! A5:1 G5:1 E5:1',g=-18,pan=.15,rev=-10)
    # 17:00 e 20:00: tenso
    CS=('A2 E3 C4','F2 C3 A3','D2 A2 F3','E2 B2 G#3')
    for i,q in enumerate(range(640,970,32)): m.ac('cordas',arco,m.b(q),CS[i%4],2.0,.6+.03*(i%4),g=-18,at=.2,so=.5,corte=1800); t('cel',celesta,m.b(q),('E5','C5','A4','B4')[i%4],1.5,.8,g=-17,pan=.2)
    # virada: alegre de novo
    for i,(q,c) in enumerate(((970,'F3 A3 C4 E4'),(1002,'G3 B3 D4 F4'),(1034,'C4 E4 G4 C5'))): m.ac('cordas',arco,m.b(q),c,2.0,.7+.05*i,g=-18,at=.2,so=.3,corte=2300+200*i); t('dedo',pizz,m.b(q),c.split()[0],.4,.8,g=-11); t('perc',ganza,m.b(q)+1,None,None,.7,g=-18)
    b=m.bi(1066); leve(b,[C,Gs,A,Fa,C,Gs,A,Fa],1.5); m.mel('sopro',assobio,b,'E5:.5 G5:.5 C6:1! B5:.5 G5:.5 E5:1 A5:.5 C6:.5 E6:1! D6:.5 B5:.5 C6:1!',g=-17,pan=.15,rev=-10)
    for i,c in enumerate(('C3 G3 E4','G2 D3 B3','A2 E3 C4','F2 C3 A3')): m.ac('cordas',arco,b+i*2,c,2.,.7,g=-18,at=.08,so=.3,corte=2800)
    m.ac('dedo',piano,b+8,'C2 C3 E4 G4 C5 E5',1.1,1.2,g=-11); t('perc',bumbo,b+8,None,None,1.,g=-10); return m
