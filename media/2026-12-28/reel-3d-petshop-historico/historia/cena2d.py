# cena2d.py : "O jeito de sempre" (pet shop). Personagens ilustrativos
# Poses e câmeras vêm da confeitaria (27/12); os tempos de lá são levados aos desta voz por M (som/tempo.txt)
from wavoo2d import *
import plano
M=plano.M
EL['toninho']=pessoa('#9A948E','#6A645E',avental(AZ,'#F4E8D2'),h=1.0,saia=0,coque=0,w=(.225,.33))
EL['carla']=pessoa('#B8542A','#7A3418',ROXO,h=.96,saia=0,coque=1,w=(.215,.32))
EL['cli1']=pessoa('#D89A4A','#9A6420',LARA,h=.96,saia=1,coque=0,w=(.215,.32)); EL['cli2']=pessoa('#241C22','#120E12',VERD,h=1.0,saia=0,coque=0,w=(.215,.32))
def rm(K,m): return {m(q):v for q,v in K.items()}
def rc(L,m): return [(m(q),*r) for q,*r in L]
def zap(c,x,y,r,a=1.): c.drawPath(el(x,y,r,r),FF('#25B864',a)); c.drawPath(el(x,y,r*.55,r*.55),S(r*.13,'#FFFFFF',a)); c.drawPath(pol([(x-r*.45,y+r*.30),(x-r*.62,y+r*.66),(x-r*.22,y+r*.52)]),FF('#FFFFFF',a))
def wa(Q,q,L,quem,q0,fim,y=245):
    """conversa do WhatsApp com cabeçalho (ícone + nome). L=[(q,texto,hora,eu)]"""
    if not q0<=q<fim: return
    def fn(c):
        k=salta(q-q0,.9,.42,.5); c.save(); c.translate(540,y+40); c.scale(k,k); c.translate(-540,-(y+40)); g=ret(70,y,1010,y+80,40); c.drawPath(g,S(10)); c.drawPath(g,FF('#128C66')); zap(c,122,y+40,26); txt(c,quem,166,y+54,38,'#FFFFFF','Bold'); txt(c,'WhatsApp',990,y+54,30,'#D8FFE8','Bold',1.); c.restore()
        yy=y+114
        for qe,s,h,eu in L:
            if q<qe: continue
            W=690; X=1080-70-W if eu else 70; yy+=balao(c,X,yy,W,s,h,eu,max(.02,salta(q-qe,1.,.42,.55)))+34
    Q.pinta(fn,alfa=min(1,(fim-q)/5))
def pilula(Q,q,q0,q1,y,s,cor='#1B2440',w=260):
    if not q0<=q<q1: return
    k=salta(q-q0,1.,.35,.5); Q.pinta(lambda c:(c.save(),c.translate(540,y),c.scale(k,k),c.drawPath(ret(-w,-48,w,48,48),S(11)),c.drawPath(ret(-w,-48,w,48,48),FF(cor)),txt(c,s,0,15,44,'#FFFFFF','Bold',.5),c.restore()),alfa=min(1,(q1-q)/4))
def frase(Q,q,q0,s,y,t=88,cor='#FFFFFF',fim=9999):
    if not q0<=q<fim: return
    k=salta(q-q0,.9,.36,.48); Q.pinta(lambda c:(c.save(),c.translate(540,y),c.scale(k,k),letra(c,s,0,0,t,cor,larg=960),c.restore()),alfa=min(1,(fim-q)/4))
def cartao(c,y,k,ini,cor,rotulo,texto):
    """cartão branco: bolinha com a inicial, rótulo cinza e a frase em negrito"""
    c.save(); c.translate(540,y+70); c.scale(k,k); c.translate(-540,-(y+70)); r=ret(90,y,990,y+140,44); c.drawPath(ret(95,y+12,995,y+154,44),bonecos.SOMB(.40,9)); c.drawPath(r,S(11)); c.drawPath(r,FF('#FFFFFF'))
    c.drawPath(el(170,y+70,46,46),FF(cor)); txt(c,ini,170,y+88,50,'#FFFFFF','Bold',.5); txt(c,rotulo,240,y+58,34,'#6A7486','SemiBold'); txt(c,texto,240,y+112,48,'#1B2333','Bold'); c.restore()
def selo(c,x,y,ang,k,s,cor,w,t=62):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(k,k); c.drawPath(ret(-w,-54,w,54,22),S(12)); c.drawPath(ret(-w,-54,w,54,22),FF(cor)); letra(c,s,0,0,t,'#FFFFFF',larg=2*w-40); c.restore()
# ------------------------------------------------------------ A : 08:00, o Seu Toninho abre o pet shop
sA=M(0,262,0,212)
@uma
def _A():
    K={0:dict(E=(-.42,.9),D=(.42,.9),r=24,cab=4),36:dict(cab=-5),88:dict(E=(-.22,.44,-.02),r=8,cab=8),110:dict(cab=0,E=(-.42,.9)),196:dict(D=(.40,.40,-.10),ramp=5),214:dict(D=(.16,.48,-.32),E=(-.18,.46,-.34),fr=6,cab=5,r=0),246:dict(cab=-3)}
    return Ator2('toninho',rc([(0,(-.95,1.84)),(36,(-.95,1.84)),(100,(-.30,1.84)),(262,(-.30,1.84))],sA),rm(K,sA),
        rc([(0,'feliz'),(70,'sorri'),(124,'calmo'),(214,'esperto')],sA),0,212,U=.62,sem=4,frente=lambda c,s,q:(fone(mao='D',ang=-8)(c,s,q) if q>=sA(200) else None),olhar=rc([(0,(1.0,.6,1.4)),(100,None)],sA))
def A(Q,q):
    pinta(Q,q,[_A()])
    if q<100:   # gancho: o pedido que ninguém sabe atender
        k=salta(q-4,.9,.42,.55); a=min(1,(100-q)/5)
        def g(c):
            c.save(); c.translate(540,330); c.scale(k,k); c.translate(-540,-330); r=ret(90,250,990,410,40); c.drawPath(ret(95,262,995,424,40),bonecos.SOMB(.40,9)); c.drawPath(r,S(11)); c.drawPath(r,FF('#FFFFFF')); zap(c,178,330,44); txt(c,'Carla',248,315,42,p='Bold'); txt(c,'Banho na Pipoca? Do jeito de sempre.',248,370,34,'#5E6A7E','Medium'); txt(c,'08:02',960,312,30,'#25A05A','Bold',1.); c.restore()
            if q>=30: selo(c,330,505,-6,salta(q-30,1.,.45,.6),'JEITO DE SEMPRE?','#2563EB',250,56)
            if q>=56: selo(c,730,640,5,salta(q-56,1.,.45,.6),'NINGUÉM SABE','#E8322E',230,62)
        Q.pinta(g,alfa=a)
    hora(Q,q,108,205,'08:00')
    lista(Q,q,183,(.38,1.34,.945),[('Rô','Tosa do Thor sábado?','#2E9E6E','07:52',1),('Davi','Tem ração de 15 kg?','#F08A24','07:40',1),('Lia','Obrigada, ficou lindo!','#2563EB','ontem',0),('Gui','Leva e traz no sábado?','#8450C8','ontem',0),('Bel','Coleira tamanho P?','#C84040','ontem',0),('Nando','Vou ver e te aviso','#A07038','ontem',0),('Su','Banho às 15h, ok?','#2E8FD8','ontem',0)],titulo_='WhatsApp',nao_lidas=2,destaque=None,esc=.82)
# ------------------------------------------------------------ B : 08:02, a Carla manda no WhatsApp da loja (a Pipoca no sofá)
mB=plano.mB
@uma
def _B():
    K={471:dict(E=(-.20,.45,-.36),D=(.14,.48,-.30),ag=.48,r=-6,fr=4),500:dict(cab=5),514:dict(fr=9,cab=-4),526:dict(E=(-.10,.50,-.30),cab=4),540:dict(fr=2,E=(.62,.25,.10),cab=-7),556:dict(E=(-.20,.45,-.36),fr=7),584:dict(cab=5)}
    return Ator2('carla',[(194,(.55,1.12,.0))],rm(K,mB),[(194,'sorri'),(240,'esperto'),(300,'feliz'),(350,'sorri')],194,372,U=.60,sem=6,pes='sentado',frente=fone(ang=-6),sombra=0,olhar=[(194,(.66,.4,.9)),(306,None),(336,(.66,.4,.9))])
def B(Q,q):
    m=_B(); p,z,f=proj(q,(.66,.62,1.12)); pinta(Q,q,[m],frente=.75); Q.brilho(float(p[0]),float(p[1])-60,150,'#A0E8C0',.28)
    hora(Q,q,222,364,'08:02'); wa(Q,q,[(300,'Bom dia! Banho na Pipoca hoje? Do jeito de sempre.','08:02',True)],'Pet do Toninho',276,365)
# ------------------------------------------------------------ C : cadê o jeito de sempre? A Bia sabia, e a Bia tá de férias
sC=M(382,545,354,580)
@uma
def _C():
    K={382:dict(E=(-.42,.9),D=(.42,.9),r=40),432:dict(r=20,cab=-4),462:dict(r=-10,E=(-.62,.22,.30),D=(.30,.40,.05),cab=-6,ramp=4),490:dict(E=(-.70,.18,.36),cab=4),510:dict(E=(-.62,.24,.28),cab=-5),528:dict(E=(-.70,.18,.36),cab=3)}
    t=Ator2('toninho',rc([(382,(-1.35,1.0)),(398,(-1.30,1.05)),(432,(.35,1.95)),(462,(1.30,3.05)),(545,(1.30,3.05))],sC),rm(K,sC),
        [(354,'duvida'),(400,'esperto'),(462,'susto'),(510,'duvida'),(545,'cansado')],354,580,U=.62,sem=8,frente=lambda c,s,q:fone(mao='D',ang=-8)(c,s,q) if q>=500 else None,olhar=rc([(382,None),(466,(1.05,2.4,1.4))],sC))
    c1=Ator2('cli1',[(354,(-.95,2.38,.0))],{354:dict(E=(-.28,.52,-.25),D=(.28,.52,-.25),ag=.48,r=0),410:dict(cab=5),490:dict(cab=-5)},[(354,'calmo'),(440,'sorri')],354,580,U=.60,sem=3,pes='sentado',sombra=0)
    c2=Ator2('cli2',[(354,(1.05,2.38,.0))],{354:dict(E=(-.28,.52,-.25),D=(.28,.52,-.25),ag=.48,r=0),470:dict(cab=-6),530:dict(cab=4)},[(354,'sorri'),(475,'feliz')],354,580,U=.60,sem=5,pes='sentado',sombra=0)
    return t,c1,c2
def C(Q,q):
    pinta(Q,q,list(_C())); hora(Q,q,382,470,'08:05')
    if 389<=q<575:
        a=min(1,(575-q)/4)
        def g(c):
            cartao(c,250,salta(q-389,1.,.38,.5),'B',ROSA[1],'Quem sabia o jeito de sempre:','A Bia, atendente')
            if q>=465: selo(c,540,500,-4,salta(q-465,1.,.45,.6),'BIA DE FÉRIAS','#F08A24',250,64)
            if q>=513: cartao(c,620,salta(q-513,1.,.38,.5),'B',ROSA[1],'E a conversa da Carla ficou:','no celular da Bia')
        Q.pinta(g,alfa=a)
# ------------------------------------------------------------ D : meio-dia, a Carla responde tudo de novo
mD=plano.mD
@uma
def _D():
    K={471:dict(E=(-.20,.45,-.36),D=(.14,.48,-.30),ag=.48,r=-6,fr=4),500:dict(cab=5),514:dict(fr=9,cab=-4),526:dict(E=(-.10,.50,-.30),cab=4),540:dict(fr=2,E=(.62,.25,.10),cab=-7),556:dict(E=(-.20,.45,-.36),fr=7),566:dict(E=(.46,.30,-.45),fr=12,cab=9,s=-.05),584:dict(cab=5)}
    return Ator2('carla',[(562,(.55,1.12,.0))],rm(K,mD),[(562,'neutro'),(628,'duvida'),(650,'duvida'),(664,'cansado'),(690,'triste')],562,700,U=.60,sem=7,pes='sentado',frente=fone(ang=-6),sombra=0,olhar=[(562,(.66,.4,.9)),(640,None),(660,(.66,.4,.9))])
def D(Q,q):
    m=_D(); p,z,f=proj(q,(.66,.62,1.12)); pinta(Q,q,[m],frente=.75); Q.brilho(float(p[0]),float(p[1])-60,150,'#A0E8C0',.26)
    hora(Q,q,587,692,'12:00'); wa(Q,q,[(626,'Oi Carla! Qual o porte dela?','12:01',False),(646,'Que horário? Qual shampoo? E a tosa?','12:01',False)],'Pet do Toninho',600,693)
# ------------------------------------------------------------ E : 12:05, o Toninho lê a resposta
mE=plano.mE
@uma
def _E():
    K={580:dict(E=(.36,.34,-.62),D=(.30,.34,-.62),ag=.48,fr=16,r=8,s=-.06,cab=5),622:dict(D=(.14,.50,-.30),fr=8,s=0,cab=-3),646:dict(E=(-.16,.48,-.36)),676:dict(fr=12,cab=4),700:dict(E=(.60,.20,.22),D=(.34,.44,-.12),fr=-9,cab=0,ramp=3),716:dict(fr=-4,cab=-6),732:dict(E=(.38,.30,-.60),D=(.24,.42,-.55),fr=20,cab=11,s=-.07,ramp=9)}
    return Ator2('toninho',[(682,(.15,.28,.0))],rm(K,mE),[(682,'esperto'),(704,'sorri'),(727,'susto'),(745,'triste')],682,800,U=.62,sem=7,pes='sentado',frente=fone(ang=-6),sombra=0,olhar=[(682,(.2,-.9,.2)),(700,(.28,-.6,.95)),(727,None),(748,(.1,-.8,.1))])
def E(Q,q):
    p,z,f=proj(q,(.26,-.34,1.05)); pinta(Q,q,[_E()],frente=.75); Q.brilho(float(p[0]),float(p[1])-50,150,'#A0E8C0',.30*min(1,max(0,q-690)/8))
    hora(Q,q,694,792,'12:05'); wa(Q,q,[(694,'Que horário? Qual shampoo? E a tosa?','12:01',True),(725,'Deixa, levo em outro lugar.','12:05',False)],'Carla',690,794)
# ------------------------------------------------------------ F : não faltou banho. Faltou histórico
sF=M(790,905,782,895)
@uma
def _F():
    K={790:dict(E=(-.42,.9),D=(.42,.9),r=0,cab=-6,fr=6),830:dict(cab=4,E=(-.20,.45,-.10),D=(.20,.45,-.10)),859:dict(E=(-.34,.10,.42),D=(.34,.10,.42),cab=-8,ramp=5),884:dict(E=(-.42,.9),D=(.42,.9),cab=2)}
    return Ator2('toninho',[(782,(.0,1.84))],rm(K,sF),rc([(790,'triste'),(830,'duvida'),(859,'triste'),(884,'cansado')],sF),782,895,U=.62,sem=9,olhar=[(782,None)])
def F(Q,q):
    pinta(Q,q,[_F()]); hora(Q,q,800,887,'12:06')
    frase(Q,q,812,'NÃO FALTOU BANHO.',300,86,'#FFFFFF',889)
    frase(Q,q,853,'FALTOU HISTÓRICO.',410,84,'#FFD23E',889)
# ------------------------------------------------------------ G : a virada, a conversa e o histórico ficam na empresa
mG=plano.mG; sG=M(887,1030,877,1050)
@uma
def _G():
    K={911:dict(E=(-.42,.9),D=(.42,.9),r=8),930:dict(D=(.72,.15,.48),fr=-3,cab=-6,ramp=4),960:dict(D=(.40,.50,-.05),cab=5),988:dict(D=(.70,.15,.50),cab=-5,ramp=4),1010:dict(E=(-.62,.2,.32),D=(.62,.2,.32),cab=4),1036:dict(cab=-4)}
    return Ator2('toninho',[(877,(-.10,1.86)),(1058,(-.10,1.86))],rm(K,mG),rc([(887,'calmo'),(906,'esperto'),(940,'sorri'),(986,'feliz')],sG),877,1058,U=.62,sem=9,olhar=rc([(887,None),(910,(.2,-.6,2.3)),(984,None)],sG))
def G(Q,q):
    pinta(Q,q,[_G()]); painel(Q,q,903,1052,'Caixa de entrada',[(939,'Carla','Banho da Pipoca hoje?','#C8286A','Responsável','Toninho'),(1010,'Histórico da Carla','20/12: Pipoca sem perfume, tosa baixa','#2E9E6E','Atendeu','Bia')],'A conversa fica na empresa',y=140)
# ------------------------------------------------------------ H : fachada de dia e a frase-tese
mH=plano.mH; sH=M(1012,1204,1040,1196)
@uma
def _H():
    Kl={1035:dict(E=(-.42,.9),D=(.60,.30,.05),r=20),1060:dict(D=(.74,.05,.55),r=6,cab=-6,ramp=5),1072:dict(D=(.52,.05,.60),ramp=5),1084:dict(D=(.74,.05,.55),ramp=5),1096:dict(D=(.42,.55,-.05),cab=5),1118:dict(D=(.70,.10,.45),E=(-.70,.10,.45),pula=.10,ramp=4),1128:dict(pula=0),1146:dict(D=(.74,.05,.55),E=(-.42,.9),cab=-5,ramp=5),1160:dict(D=(.52,.05,.60),ramp=5),1174:dict(D=(.74,.05,.55),ramp=5),1188:dict(D=(.52,.05,.60),ramp=5)}
    return Ator2('toninho',[(1040,(-.42,.25))],rm(Kl,mH),rc([(1012,'sorri'),(1036,'feliz'),(1074,'orgulho'),(1095,'feliz')],sH),1040,1196,U=.62,sem=3,olhar=rc([(1012,(.8,.2,1.4)),(1030,None)],sH))
def H(Q,q):
    pinta(Q,q,[_H()])
    confete(Q,q,1092,(.35,.2,1.5),60,(2.6,1.6),2.0,4,100); fecho(Q,q,1064,('CLIENTE','NÃO QUER'),'CONTAR DUAS VEZES.',1090,1132,t1=84,t2=80)
