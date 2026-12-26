# cena2d.py : "Ninguém respondeu a Marta" (confeitaria). Personagens ilustrativos
# Poses e câmeras vêm do reel do salão (26/12); os tempos do salão são levados aos desta voz por sX (M)
from wavoo2d import *
import plano
M=plano.M
EL['cida']=pessoa('#8A847E','#5A544E',avental(ROSA,'#F4E8D2'),h=.95,saia=1,coque=1,w=(.225,.33))
EL['leo']=pessoa('#2A1E18','#140E0A',avental(VERD,'#F4E8D2'),h=1.0,saia=0,coque=0,w=(.215,.32))
EL['marta']=pessoa('#6A3A1E','#3E200E',AZ,h=.96,saia=0,coque=1,w=(.215,.32))
EL['cli1']=pessoa('#D89A4A','#9A6420',LARA,h=.96,saia=1,coque=0,w=(.215,.32)); EL['cli2']=pessoa('#241C22','#120E12',ROXO,h=1.0,saia=1,coque=0,w=(.215,.32))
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
def pensa(c,y,k,ini,cor,nome,fala):
    """cartão de pensamento: bolinha com a inicial, nome e a frase entre aspas"""
    c.save(); c.translate(540,y+70); c.scale(k,k); c.translate(-540,-(y+70)); r=ret(90,y,990,y+140,44); c.drawPath(ret(95,y+12,995,y+154,44),bonecos.SOMB(.40,9)); c.drawPath(r,S(11)); c.drawPath(r,FF('#FFFFFF'))
    c.drawPath(el(170,y+70,46,46),FF(cor)); txt(c,ini,170,y+88,50,'#FFFFFF','Bold',.5); txt(c,nome+' pensa:',240,y+58,34,'#6A7486','SemiBold'); txt(c,fala,240,y+112,50,'#1B2333','Bold')
    for i,(dx,dy,rr) in enumerate(((760,-6,14),(790,-30,9),(812,-48,6))): c.drawPath(el(dx,y+dy,rr,rr),FF('#FFFFFF')); c.drawPath(el(dx,y+dy,rr,rr),S(4))
    c.restore()
# ------------------------------------------------------------ A : 07:30, a Dona Cida abre a confeitaria com o Léo
@uma
def _A():
    cida=Ator2('cida',[(0,(-.95,1.84)),(36,(-.95,1.84)),(100,(-.42,1.84)),(262,(-.42,1.84))],{0:dict(E=(-.42,.9),D=(.42,.9),r=24,cab=4),36:dict(cab=-5),88:dict(E=(-.22,.44,-.02),r=8,cab=8),110:dict(cab=0,E=(-.42,.9)),196:dict(D=(.40,.40,-.10),ramp=5),214:dict(D=(.16,.48,-.32),E=(-.18,.46,-.34),fr=6,cab=5,r=0),246:dict(cab=-3)},
        [(0,'feliz'),(70,'sorri'),(124,'calmo'),(214,'esperto')],0,262,U=.62,sem=4,frente=lambda c,s,q:(fone(mao='D',ang=-8)(c,s,q) if q>=200 else None),olhar=[(0,(1.0,.6,1.4)),(100,None)])
    leo=Ator2('leo',[(0,(1.38,2.30)),(262,(1.38,2.30))],{0:dict(E=(-.42,.9),D=(.42,.9),r=20,cab=3),150:dict(cab=-4),236:dict(E=(-.60,.30,.05),r=30,cab=-6,ramp=4),252:dict(E=(-.42,.9),cab=0)},
        [(0,'calmo'),(120,'sorri'),(236,'feliz')],0,262,U=.62,sem=11,olhar=[(0,(.4,1.2,1.4)),(236,None)])
    return cida,leo
def A(Q,q):
    pinta(Q,q,list(_A()))
    if q<104:   # gancho: a mensagem que dois viram
        k=salta(q-4,.9,.42,.55); a=min(1,(104-q)/5)
        def g(c):
            c.save(); c.translate(540,330); c.scale(k,k); c.translate(-540,-330); r=ret(90,250,990,410,40); c.drawPath(ret(95,262,995,424,40),bonecos.SOMB(.40,9)); c.drawPath(r,S(11)); c.drawPath(r,FF('#FFFFFF')); zap(c,178,330,44); txt(c,'Marta',248,315,42,p='Bold'); txt(c,'Vocês fazem bolo pro dia 31?',248,370,36,'#5E6A7E','Medium'); txt(c,'09:10',960,312,30,'#25A05A','Bold',1.); c.restore()
            if q>=30: e=salta(q-30,1.,.45,.6); c.save(); c.translate(320,505); c.rotate(-6); c.scale(e,e); c.drawPath(ret(-210,-54,210,54,22),S(12)); c.drawPath(ret(-210,-54,210,54,22),FF('#2563EB')); letra(c,'VISTO POR 2',0,0,62,'#FFFFFF',larg=380); c.restore()
            if q>=62: e=salta(q-62,1.,.45,.6); c.save(); c.translate(720,520); c.rotate(5); c.scale(e,e); c.drawPath(ret(-240,-58,240,58,22),S(12)); c.drawPath(ret(-240,-58,240,58,22),FF('#E8322E')); letra(c,'0 RESPOSTAS',0,0,66,'#FFFFFF',larg=440); c.restore()
        Q.pinta(g,alfa=a)
    hora(Q,q,108,250,'07:30')
    lista(Q,q,226,(.38,1.34,.945),[('Ana','Retiro às 10h, ok?','#2E9E6E','07:22',1),('Paulo','Tem brigadeiro hoje?','#F08A24','07:10',1),('Rita','Torta de limão sábado?','#2563EB','ontem',0),('Gil','Obrigado, tava ótimo!','#8450C8','ontem',0),('Jô','Quanto o cento de doce?','#C84040','ontem',0),('Nina','Vou confirmar','#A07038','ontem',0),('Bel','Faz bolo sem lactose?','#2E8FD8','ontem',0)],titulo_='WhatsApp',nao_lidas=2,destaque=None,esc=.82)
# ------------------------------------------------------------ B : 09:10, a Marta manda no WhatsApp da loja
mB=plano.mB
@uma
def _B():
    K={471:dict(E=(-.20,.45,-.36),D=(.14,.48,-.30),ag=.48,r=-6,fr=4),500:dict(cab=5),514:dict(fr=9,cab=-4),526:dict(E=(-.10,.50,-.30),cab=4),540:dict(fr=2,E=(.62,.25,.10),cab=-7),556:dict(E=(-.20,.45,-.36),fr=7),584:dict(cab=5)}
    return Ator2('marta',[(244,(.55,1.12,.0))],rm(K,mB),[(244,'sorri'),(290,'esperto'),(344,'feliz'),(384,'sorri')],244,405,U=.60,sem=6,pes='sentado',frente=fone(ang=-6),sombra=0,olhar=[(244,(.66,.4,.9)),(352,None),(376,(.66,.4,.9))])
def B(Q,q):
    m=_B(); p,z,f=proj(q,(.66,.62,1.12)); pinta(Q,q,[m],frente=.75); Q.brilho(float(p[0]),float(p[1])-60,150,'#A0E8C0',.28)
    hora(Q,q,270,397,'09:10'); wa(Q,q,[(344,'Oi! Vocês fazem bolo pro dia 31? Preciso de 3 kg','09:10',True)],'Doces da Cida',318,398)
# ------------------------------------------------------------ C : meio-dia, forno cheio e fila. "O Léo responde" / "a tia responde"
sC=M(382,545,387,635)
@uma
def _C():
    K={382:dict(E=(-.42,.9),D=(.42,.9),r=40),432:dict(r=20,cab=-4),462:dict(r=-10,E=(-.62,.22,.30),D=(.30,.40,.05),cab=-6,ramp=4),490:dict(E=(-.70,.18,.36),cab=4),510:dict(E=(-.62,.24,.28),cab=-5),528:dict(E=(-.70,.18,.36),cab=3)}
    cida=Ator2('cida',rc([(382,(-1.35,1.0)),(398,(-1.30,1.05)),(432,(.35,1.95)),(462,(1.30,3.05)),(545,(1.30,3.05))],sC),rm(K,sC),
        rc([(382,'susto'),(420,'esperto'),(470,'feliz'),(500,'cansado'),(520,'sorri')],sC),387,635,U=.62,sem=8,frente=lambda c,s,q:bandeja(c,s,q) if q>=sC(462) else None,olhar=rc([(382,None),(466,(1.05,2.4,1.4))],sC))
    c1=Ator2('cli1',[(387,(-.95,2.38,.0))],{387:dict(E=(-.28,.52,-.25),D=(.28,.52,-.25),ag=.48,r=0),440:dict(cab=5),520:dict(cab=-5)},[(387,'calmo'),(470,'sorri')],387,635,U=.60,sem=3,pes='sentado',sombra=0)
    c2=Ator2('cli2',[(387,(1.05,2.38,.0))],{387:dict(E=(-.28,.52,-.25),D=(.28,.52,-.25),ag=.48,r=0),500:dict(cab=-6),560:dict(cab=4)},[(387,'sorri'),(505,'feliz')],387,635,U=.60,sem=5,pes='sentado',sombra=0)
    return cida,c1,c2
def bandeja(c,s,q):
    """bandeja com uma fatia de bolo na mão esquerda"""
    x,y=[float(v) for v in s.J['E']]; c.save(); c.translate(x,y-.04); g=ret(-.26,-.03,.26,.03,.02); c.drawPath(g,S(.04)); c.drawPath(g,FF('#C8D0DC'))
    f=pol([(-.12,-.03),(.12,-.03),(.06,-.17),(-.10,-.15)]); c.drawPath(f,S(.035)); c.drawPath(f,FF('#F8C8D8')); c.drawLine(-.11,-.08,.10,-.08,S(.03,'#E8507A')); c.drawPath(el(.0,-.19,.03,.03),FF('#D01830')); c.restore()
def C(Q,q):
    pinta(Q,q,list(_C())); hora(Q,q,412,500,'12:00')
    titulo(Q,q,446,490,'CORRERIA!',P=(1.05,2.3,2.05),t=96)
    if 506<=q<630:
        a=min(1,(630-q)/4)
        def g(c):
            pensa(c,260,salta(q-507,1.,.38,.5),'C',ROSA[1],'Cida','"O Léo responde."')
            if q>=570: pensa(c,450,salta(q-570,1.,.38,.5),'L',VERD[1],'Léo','"A tia responde."')
        Q.pinta(g,alfa=a)
# ------------------------------------------------------------ D : 17:00, a Marta insiste. Ninguém responde
mD=plano.mD
@uma
def _D():
    K={471:dict(E=(-.20,.45,-.36),D=(.14,.48,-.30),ag=.48,r=-6,fr=4),500:dict(cab=5),514:dict(fr=9,cab=-4),526:dict(E=(-.10,.50,-.30),cab=4),540:dict(fr=2,E=(.62,.25,.10),cab=-7),556:dict(E=(-.20,.45,-.36),fr=7),566:dict(E=(.46,.30,-.45),fr=12,cab=9,s=-.05),584:dict(cab=5)}
    return Ator2('marta',[(617,(.55,1.12,.0))],rm(K,mD),[(617,'duvida'),(650,'neutro'),(680,'duvida'),(712,'triste'),(736,'duvida')],617,750,U=.60,sem=7,pes='sentado',frente=fone(ang=-6),sombra=0,olhar=[(617,(.66,.4,.9)),(690,None),(710,(.66,.4,.9))])
def D(Q,q):
    m=_D(); p,z,f=proj(q,(.66,.62,1.12)); pinta(Q,q,[m],frente=.75); Q.brilho(float(p[0]),float(p[1])-60,150,'#A0E8C0',.26)
    hora(Q,q,641,742,'17:00'); wa(Q,q,[(617,'Oi! Vocês fazem bolo pro dia 31? Preciso de 3 kg','09:10',True),(684,'Oi?? Ainda dá tempo de encomendar?','17:00',True)],'Doces da Cida',617,743)
    pilula(Q,q,711,743,1200,'Ninguém responde')
# ------------------------------------------------------------ E : 20:00, a Dona Cida responde tarde
mE=plano.mE; sE=M(647,808,732,872)
@uma
def _E():
    K={580:dict(E=(.36,.34,-.62),D=(.30,.34,-.62),ag=.48,fr=16,r=8,s=-.06,cab=5),622:dict(D=(.14,.50,-.30),fr=8,s=0,cab=-3),646:dict(E=(-.16,.48,-.36)),676:dict(fr=12,cab=4),700:dict(E=(.60,.20,.22),D=(.34,.44,-.12),fr=-9,cab=0,ramp=3),716:dict(fr=-4,cab=-6),732:dict(E=(.38,.30,-.60),D=(.24,.42,-.55),fr=20,cab=11,s=-.07,ramp=9)}
    return Ator2('cida',[(732,(.15,.28,.0))],rm(K,mE),[(732,'cansado'),(784,'neutro'),(800,'sorri'),(826,'susto'),(842,'triste')],732,872,U=.62,sem=7,pes='sentado',frente=lambda c,s,q:(fone(ang=-6)(c,s,q),lagrimas(c,s,q,852,874)),sombra=0,olhar=[(732,(.2,-.9,.2)),(772,(.28,-.6,.95)),(826,None),(846,(.1,-.8,.1))])
def E(Q,q):
    p,z,f=proj(q,(.26,-.34,1.05)); pinta(Q,q,[_E()],frente=.75); (Q.brilho(float(p[0]),float(p[1])-50,150,'#A0E8C0',.30*min(1,(q-780)/8)) if q>780 else None)
    a,b,_=proj(q,(0,1.25,2.5)); Q.brilho(float(a[0]),float(a[1]),190,'#FFC060',.30+.03*math.sin(q*.5))
    hora(Q,q,756,864,'20:00'); wa(Q,q,[(782,'Oi?? Ainda dá tempo de encomendar?','17:00',False),(800,'Oi Marta! Dá sim, faço o seu','20:02',True),(824,'Já encomendei em outro lugar. Obrigada!','20:03',False)],'Marta',778,866)
# ------------------------------------------------------------ F : não faltou bolo. Faltou dono pra conversa
sF=M(790,905,854,978)
@uma
def _F():
    K={790:dict(E=(-.42,.9),D=(.42,.9),r=0,cab=-6,fr=6),830:dict(cab=4,E=(-.20,.45,-.10),D=(.20,.45,-.10)),859:dict(E=(-.34,.10,.42),D=(.34,.10,.42),cab=-8,ramp=5),884:dict(E=(-.42,.9),D=(.42,.9),cab=2)}
    return Ator2('cida',[(854,(.0,1.84))],rm(K,sF),rc([(790,'triste'),(830,'duvida'),(859,'triste'),(884,'cansado')],sF),854,978,U=.62,sem=9,olhar=[(854,None)])
def F(Q,q):
    pinta(Q,q,[_F()]); hora(Q,q,866,968,'20:05')
    frase(Q,q,872,'NÃO FALTOU BOLO.',300,86,'#FFFFFF',970)
    frase(Q,q,927,'FALTOU DONO',410,96,'#FFD23E',970); frase(Q,q,950,'PRA CONVERSA.',515,96,'#FFD23E',970)
# ------------------------------------------------------------ G : a virada, cada conversa com responsável
mG=plano.mG; sG=M(887,1030,960,1078)
@uma
def _G():
    K={911:dict(E=(-.42,.9),D=(.42,.9),r=8),930:dict(D=(.72,.15,.48),fr=-3,cab=-6,ramp=4),960:dict(D=(.40,.50,-.05),cab=5),988:dict(D=(.70,.15,.50),cab=-5,ramp=4),1010:dict(E=(-.62,.2,.32),D=(.62,.2,.32),cab=4),1036:dict(cab=-4)}
    return Ator2('cida',[(960,(-.10,1.86)),(1078,(-.10,1.86))],rm(K,mG),rc([(887,'calmo'),(906,'esperto'),(940,'sorri'),(986,'feliz')],sG),960,1078,U=.62,sem=9,olhar=rc([(887,None),(910,(.2,-.6,2.3)),(984,None)],sG))
def G(Q,q):
    pinta(Q,q,[_G()]); painel(Q,q,983,1072,'Caixa de entrada',[(1020,'Marta','WhatsApp: Bolo pro dia 31?','#2563EB','Responsável','Léo'),(1034,'Rita','Instagram: Torta de limão sábado?','#C13584','Responsável','Cida'),(1048,'Paulo','WhatsApp: Cento de brigadeiro','#2E9E6E','Responsável','Léo')],'Cada conversa com um responsável',y=140)
# ------------------------------------------------------------ H : fachada de noite, fogos e a frase-tese
mH=plano.mH; sH=M(1012,1204,1060,1226)
@uma
def _H():
    Kl={1035:dict(E=(-.42,.9),D=(.60,.30,.05),r=20),1060:dict(D=(.74,.05,.55),r=6,cab=-6,ramp=5),1072:dict(D=(.52,.05,.60),ramp=5),1084:dict(D=(.74,.05,.55),ramp=5),1096:dict(D=(.42,.55,-.05),cab=5),1118:dict(D=(.70,.10,.45),E=(-.70,.10,.45),pula=.10,ramp=4),1128:dict(pula=0),1146:dict(D=(.74,.05,.55),E=(-.42,.9),cab=-5,ramp=5),1160:dict(D=(.52,.05,.60),ramp=5),1174:dict(D=(.74,.05,.55),ramp=5),1188:dict(D=(.52,.05,.60),ramp=5)}
    Kb={1035:dict(E=(-.34,.95),D=(.42,.9),r=-24),1062:dict(cab=6,r=-6),1100:dict(D=(.70,.08,.50),cab=-6,ramp=5),1118:dict(pula=.14,ramp=3),1128:dict(pula=0),1150:dict(D=(.54,.08,.58),ramp=5),1164:dict(D=(.70,.08,.50),ramp=5),1180:dict(cab=5)}
    l=Ator2('cida',[(1060,(-.42,.25))],rm(Kl,mH),rc([(1012,'sorri'),(1036,'feliz'),(1074,'orgulho'),(1095,'feliz')],sH),1060,1226,U=.62,sem=3,olhar=rc([(1012,(.8,.2,1.4)),(1030,None)],sH))
    b=Ator2('leo',[(1060,(.98,.22))],rm(Kb,mH),[(1060,'feliz')],1060,1226,U=.62,sem=8,olhar=rc([(1012,(-.3,.2,1.4)),(1040,None)],sH))
    return l,b
def fogos(Q,q,q0,P,cor,n=14,dur=40):
    a=q-q0
    if not 0<=a<dur: return
    p,z,f=proj(q,P); R=f/z*(.25+1.25*(1-math.exp(-a*.12))); al=max(0,1-a/dur)
    Q.brilho(float(p[0]),float(p[1]),R*1.2,cor,.45*al)
    Q.pinta(lambda c:[c.drawLine(float(p[0])+math.cos(i*6.283/n)*R*.55,float(p[1])+math.sin(i*6.283/n)*R*.55+a*.6,float(p[0])+math.cos(i*6.283/n)*R,float(p[1])+math.sin(i*6.283/n)*R+a*.9,S(7,cor,al)) for i in range(n)])
FOGOS=((1066,(-2.2,4.,5.0),'#FFD23E'),(1088,(2.5,4.,5.1),'#F0629A'),(1110,(.2,4.,5.2),'#7AE0FF'),(1132,(-1.8,4.,5.0),'#FFFFFF'),(1154,(2.2,4.,4.9),'#FFD23E'),(1176,(-.6,4.,5.1),'#B88AE8'),(1198,(1.4,4.,5.0),'#7AE08A'))
def H(Q,q):
    pinta(Q,q,list(_H()))
    for q0,P,cr in FOGOS: fogos(Q,q,q0,P,cr)
    confete(Q,q,1116,(.35,.2,1.5),60,(2.6,1.6),2.0,4,100); fecho(Q,q,1080,('CONVERSA','SEM DONO'),'É CLIENTE SEM RESPOSTA.',1114,1166,t1=84,t2=82)
