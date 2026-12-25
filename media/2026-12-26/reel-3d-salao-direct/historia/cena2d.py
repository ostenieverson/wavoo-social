# cena2d.py : "O Direct da Bia" (salão de beleza). Personagens ilustrativos
from wavoo2d import *
import plano
EL['lu']=pessoa('#9A3AA8','#5A1E66',avental(PRET,'#F4E8D2'),h=.95,saia=1,coque=0,w=(.225,.33))
EL['bia']=pessoa('#3A2216','#1E120A',LARA,h=.96,saia=0,coque=1,w=(.215,.32))
EL['cli1']=pessoa('#D89A4A','#9A6420',VERD,h=.96,saia=1,coque=0,w=(.215,.32)); EL['cli2']=pessoa('#241C22','#120E12',ROXO,h=1.0,saia=1,coque=0,w=(.215,.32))
IG=['#833AB4','#C13584','#E1306C','#F77737']
AZUL='#2E9BF0'
def rm(K,m): return {m(q):v for q,v in K.items()}
def rl(L,m): return [(m(q),*r) for q,*r in L]
def ig(c,x,y,r,a=1.):
    """ícone do Instagram (genérico): quadrado arredondado em degradê, círculo e ponto"""
    g=ret(x-r,y-r,x+r,y+r,r*.45); c.drawPath(g,FF(IG[1],a,gl((x-r,y+r),(x+r,y-r),IG,None))); c.drawPath(ret(x-r*.62,y-r*.62,x+r*.62,y+r*.62,r*.30),S(r*.14,'#FFFFFF',a)); c.drawPath(el(x,y,r*.27,r*.27),S(r*.14,'#FFFFFF',a)); c.drawPath(el(x+r*.36,y-r*.36,r*.08,r*.08),FF('#FFFFFF',a))
def zap(c,x,y,r,a=1.): c.drawPath(el(x,y,r,r),FF('#25B864',a)); c.drawPath(el(x,y,r*.55,r*.55),S(r*.13,'#FFFFFF',a)); c.drawPath(pol([(x-r*.45,y+r*.30),(x-r*.62,y+r*.66),(x-r*.22,y+r*.52)]),FF('#FFFFFF',a))
def bal_dm(c,x,y,L,texto,hora_,eu,k=1.,t=41):
    """balão do Direct: o meu em degradê roxo-rosa (texto branco), o da outra pessoa cinza claro"""
    ls=quebra(texto,t,L-64); h=len(ls)*t*1.28+84; ox=x+L if eu else x; c.save(); c.translate(ox,y); c.scale(k,k); c.translate(-ox,-y)
    r=ret(x,y,x+L,y+h,40); c.drawPath(ret(x+5,y+12,x+L+5,y+h+14,40),bonecos.SOMB(.40,9)); c.drawPath(r,S(11))
    c.drawPath(r,FF(IG[1],1,gl((x,y+h),(x+L,y),IG[:3],None)) if eu else FF('#F1F1F4'))
    for i,s in enumerate(ls): txt(c,s,x+34,y+30+t*.86+i*t*1.28,t,'#FFFFFF' if eu else '#1B2333')
    txt(c,hora_,x+L-30,y+h-22,25,'#F6E6FF' if eu else '#6A7486','Medium',1.); c.restore(); return h
def direct(Q,q,L,quem,q0,fim,y=245):
    """conversa do Instagram Direct com o cabeçalho (ícone + nome). L=[(q,texto,hora,eu)]"""
    if not q0<=q<fim: return
    def fn(c):
        k=salta(q-q0,.9,.42,.5); c.save(); c.translate(540,y+40); c.scale(k,k); c.translate(-540,-(y+40)); g=ret(70,y,1010,y+80,40); c.drawPath(g,S(10)); c.drawPath(g,FF('#FFFFFF')); ig(c,122,y+40,26); txt(c,quem,166,y+54,38,p='Bold'); txt(c,'Direct',990,y+54,32,IG[1],'Bold',1.); c.restore()
        yy=y+114
        for qe,s,h,eu in L:
            if q<qe: continue
            W=690; X=1080-70-W if eu else 70; yy+=bal_dm(c,X,yy,W,s,h,eu,max(.02,salta(q-qe,1.,.42,.55)))+30
    Q.pinta(fn,alfa=min(1,(fim-q)/5))
def pilula(Q,q,q0,q1,y,fn_txt,cor='#1B2440',w=230,cor_t='#FFFFFF'):
    if not q0<=q<q1: return
    k=salta(q-q0,1.,.35,.5); Q.pinta(lambda c:(c.save(),c.translate(540,y),c.scale(k,k),c.drawPath(ret(-w,-48,w,48,48),S(11)),c.drawPath(ret(-w,-48,w,48,48),FF(cor)),txt(c,fn_txt,0,15,44,cor_t,'Bold',.5),c.restore()),alfa=min(1,(q1-q)/4))
def frase(Q,q,q0,s,y,t=88,cor='#FFFFFF',fim=9999):
    if not q0<=q<fim: return
    k=salta(q-q0,.9,.36,.48); Q.pinta(lambda c:(c.save(),c.translate(540,y),c.scale(k,k),letra(c,s,0,0,t,cor,larg=960),c.restore()),alfa=min(1,(fim-q)/4))
# ------------------------------------------------------------ A : 08:40, a Dona Lu abre o salão de olho no WhatsApp
@uma
def _A():
    return Ator2('lu',[(0,(-.95,1.84)),(36,(-.95,1.84)),(100,(-.42,1.84)),(262,(-.42,1.84))],{0:dict(E=(-.42,.9),D=(.42,.9),r=24,cab=4),36:dict(cab=-5),88:dict(E=(-.22,.44,-.02),r=8,cab=8),110:dict(cab=0,E=(-.42,.9)),196:dict(D=(.40,.40,-.10),ramp=5),214:dict(D=(.16,.48,-.32),E=(-.18,.46,-.34),fr=6,cab=5,r=0),246:dict(cab=-3)},
        [(0,'feliz'),(70,'sorri'),(124,'calmo'),(214,'esperto')],0,262,U=.62,sem=4,frente=lambda c,s,q:(fone(mao='D',ang=-8)(c,s,q) if q>=200 else None),olhar=[(0,(1.0,.6,1.4)),(100,None)])
def A(Q,q):
    pinta(Q,q,[_A()])
    if q<118:   # gancho: o Direct que ninguém viu
        k=salta(q-6,.9,.42,.55); a=min(1,(118-q)/5)
        def g(c):
            c.save(); c.translate(540,330); c.scale(k,k); c.translate(-540,-330); r=ret(90,250,990,410,40); c.drawPath(ret(95,262,995,424,40),bonecos.SOMB(.40,9)); c.drawPath(r,S(11)); c.drawPath(r,FF('#FFFFFF')); ig(c,178,330,44); txt(c,'Bia (cliente fiel)',248,315,42,p='Bold'); txt(c,'Tem horário dia 31?',248,370,38,'#5E6A7E','Medium'); txt(c,'Direct',960,312,30,IG[1],'Bold',1.); c.restore()
            if q>=74: e=salta(q-74,1.,.45,.6); c.save(); c.translate(560,500); c.rotate(-7); c.scale(e*1.2-.2 if e>1 else e,e*1.2-.2 if e>1 else e); c.drawPath(ret(-250,-62,250,62,22),S(12)); c.drawPath(ret(-250,-62,250,62,22),FF('#E8322E')); letra(c,'NÃO VISTO',0,0,80,'#FFFFFF',larg=440); c.restore()
        Q.pinta(g,alfa=a)
    hora(Q,q,124,250,'08:40')
    lista(Q,q,232,(.62,1.34,.945),[('Carla','Confirmado amanhã 10h','#2E9E6E','08:31',1),('Dani','Faz luzes na sexta?','#F08A24','08:12',1),('Marcos','Corte hoje à tarde?','#2563EB','ontem',0),('Rita','Obrigada, amei!','#8450C8','ontem',0),('Jô','Qual o valor da escova?','#C84040','ontem',0),('Gil','Tem horário sábado?','#2E8FD8','ontem',0),('Nina','Vou confirmar','#A07038','ontem',0)],titulo_='WhatsApp',nao_lidas=2,destaque=None)
    if q>=238:   # o Instagram com 1 mensagem, num canto, que ela não vê
        p,z,f=proj(q,(.62+.40,1.30,.945+1.78)); e=f/z*.11*salta(q-238,1,.45,.6); a=.55+.45*((q//8)%2)
        Q.pinta(lambda c:(ig(c,float(p[0]),float(p[1]),e),c.drawPath(el(float(p[0])+e*.85,float(p[1])-e*.85,e*.48,e*.48),FF('#E8322E',a)),txt(c,'1',float(p[0])+e*.85,float(p[1])-e*.62,e*.62,'#FFFFFF','Bold',.5,a)))
# ------------------------------------------------------------ B : 08:52, a Bia manda no Instagram
mB=plano.mB
@uma
def _B():
    K={471:dict(E=(-.20,.45,-.36),D=(.14,.48,-.30),ag=.48,r=-6,fr=4),500:dict(cab=5),514:dict(fr=9,cab=-4),526:dict(E=(-.10,.50,-.30),cab=4),540:dict(fr=2,E=(.62,.25,.10),cab=-7),556:dict(E=(-.20,.45,-.36),fr=7),584:dict(cab=5)}
    return Ator2('bia',[(244,(.55,1.12,.0))],rm(K,mB),[(244,'sorri'),(290,'esperto'),(352,'feliz'),(380,'sorri')],244,400,U=.60,sem=6,pes='sentado',frente=fone(ang=-6),sombra=0,olhar=[(244,(.66,.4,.9)),(352,None),(372,(.66,.4,.9))])
def B(Q,q):
    m=_B(); p,z,f=proj(q,(.66,.62,1.12)); pinta(Q,q,[m],frente=.75); Q.brilho(float(p[0]),float(p[1])-60,150,'#F0A0E0',.28)
    hora(Q,q,270,392,'08:52'); direct(Q,q,[(352,'Oi Lu! Tem horário dia 31 de manhã?','08:52',True)],'Studio da Lu',322,393)
# ------------------------------------------------------------ C : meio-dia, salão lotado
@uma
def _C():
    lu=Ator2('lu',[(382,(-1.35,1.0)),(398,(-1.30,1.05)),(432,(.35,1.95)),(462,(1.30,3.05)),(545,(1.30,3.05))],{382:dict(E=(-.42,.9),D=(.42,.9),r=40),432:dict(r=20,cab=-4),462:dict(r=-10,E=(-.62,.22,.30),D=(.30,.40,.05),cab=-6,ramp=4),490:dict(E=(-.70,.18,.36),cab=4),510:dict(E=(-.62,.24,.28),cab=-5),528:dict(E=(-.70,.18,.36),cab=3)},
        [(382,'susto'),(420,'esperto'),(470,'feliz'),(500,'cansado'),(520,'sorri')],382,545,U=.62,sem=8,frente=lambda c,s,q:secador(c,s,q) if q>=462 else None,olhar=[(382,None),(466,(1.05,2.4,1.4))])
    c1=Ator2('cli1',[(382,(-.95,2.38,.0))],{382:dict(E=(-.28,.52,-.25),D=(.28,.52,-.25),ag=.48,r=0),420:dict(cab=5),470:dict(cab=-5)},[(382,'calmo'),(450,'sorri')],382,545,U=.60,sem=3,pes='sentado',sombra=0)
    c2=Ator2('cli2',[(382,(1.05,2.38,.0))],{382:dict(E=(-.28,.52,-.25),D=(.28,.52,-.25),ag=.48,r=0),466:dict(cab=-6),500:dict(cab=4)},[(382,'sorri'),(470,'feliz')],382,545,U=.60,sem=5,pes='sentado',sombra=0)
    return lu,c1,c2
def secador(c,s,q):
    x,y=[float(v) for v in s.J['E']]; c.save(); c.translate(x,y); c.scale(-1,1); c.rotate(-20); g=ret(-.05,-.06,.30,.08,.05); c.drawPath(g,S(.045)); c.drawPath(g,FF('#F0629A')); c.drawPath(ret(-.03,0,.06,.24,.03),S(.045)); c.drawPath(ret(-.03,0,.06,.24,.03),FF('#C8286A')); c.restore()
def C(Q,q):
    pinta(Q,q,list(_C())); hora(Q,q,406,532,'12:00')
    if q>=462:   # vento do secador no cabelo da cliente
        for i in range(4):
            t=((q-462)/14.+i*.25)%1; a,b,f=proj(q,(1.05+.30*(1-t),2.40,1.50+.05*math.sin(i*2+q*.3))); w=f/b*.06
            Q.pinta(lambda c,a=a,w=w,t=t:c.drawPath(cur([(float(a[0])-w*2,float(a[1])),(float(a[0]),float(a[1])-w*.6),(float(a[0])+w*2,float(a[1]))]),S(w*.5,'#FFFFFF',.8*(1-t))))
    titulo(Q,q,446,478,'VUUUM!',P=(1.05,2.3,2.05),t=96)
    if 496<=q<534:   # celular só no WhatsApp
        k=salta(q-496,1.,.36,.5); a=min(1,(534-q)/4); bl=.4+.6*((q//6)%2)
        def g(c):
            c.save(); c.translate(540,370); c.scale(k,k); c.translate(-540,-370); r=ret(150,270,930,470,36); c.drawPath(r,S(11)); c.drawPath(r,FF('#FFFFFF'))
            zap(c,215,320,30); txt(c,'WhatsApp',265,334,40,p='Bold'); txt(c,'aberto',880,334,34,'#25A05A','Bold',1.)
            c.drawLine(180,370,900,370,S(3,'#E2E6EE')); ig(c,215,420,30); txt(c,'Instagram',265,434,40,p='Bold'); c.drawPath(el(870,420,28,28),FF('#E8322E',bl)); txt(c,'1',870,434,36,'#FFFFFF','Bold',.5); txt(c,'esquecido',830,434,30,'#8A94A4','Medium',1.); c.restore()
        Q.pinta(g,alfa=a)
# ------------------------------------------------------------ D : 16:30, a Bia pergunta de novo. Ninguém viu
mD=plano.mD
@uma
def _D():
    K={471:dict(E=(-.20,.45,-.36),D=(.14,.48,-.30),ag=.48,r=-6,fr=4),500:dict(cab=5),514:dict(fr=9,cab=-4),526:dict(E=(-.10,.50,-.30),cab=4),540:dict(fr=2,E=(.62,.25,.10),cab=-7),556:dict(E=(-.20,.45,-.36),fr=7),566:dict(E=(.46,.30,-.45),fr=12,cab=9,s=-.05),584:dict(cab=5)}
    return Ator2('bia',[(527,(.55,1.12,.0))],rm(K,mD),[(527,'duvida'),(560,'neutro'),(590,'duvida'),(628,'triste'),(650,'duvida')],527,665,U=.60,sem=7,pes='sentado',frente=fone(ang=-6),sombra=0,olhar=[(527,(.66,.4,.9)),(600,None),(624,(.66,.4,.9))])
def D(Q,q):
    m=_D(); p,z,f=proj(q,(.66,.62,1.12)); pinta(Q,q,[m],frente=.75); Q.brilho(float(p[0]),float(p[1])-60,150,'#F0A0E0',.26)
    hora(Q,q,554,652,'16:30'); direct(Q,q,[(527,'Oi Lu! Tem horário dia 31 de manhã?','08:52',True),(590,'Lu?? Ainda tem horário?','16:30',True)],'Studio da Lu',527,653)
    if 630<=q<653:
        k=salta(q-630,1.,.35,.5); Q.pinta(lambda c:(c.save(),c.translate(540,820),c.scale(k,k),c.drawPath(ret(-230,-46,230,46,46),S(11)),c.drawPath(ret(-230,-46,230,46,46),FF('#1B2440')),txt(c,'Ninguém viu',0,15,42,'#FFFFFF','Bold',.5),c.restore()),alfa=min(1,(653-q)/4))
# ------------------------------------------------------------ E : 21:00, a Dona Lu abre o Instagram
mE=plano.mE
@uma
def _E():
    K={580:dict(E=(.36,.34,-.62),D=(.30,.34,-.62),ag=.48,fr=16,r=8,s=-.06,cab=5),622:dict(D=(.14,.50,-.30),fr=8,s=0,cab=-3),646:dict(E=(-.16,.48,-.36)),676:dict(fr=12,cab=4),700:dict(E=(.60,.20,.22),D=(.34,.44,-.12),fr=-9,cab=0,ramp=3),716:dict(fr=-4,cab=-6),732:dict(E=(.38,.30,-.60),D=(.24,.42,-.55),fr=20,cab=11,s=-.07,ramp=9)}
    return Ator2('lu',[(647,(.15,.28,.0))],rm(K,mE),[(647,'cansado'),(700,'neutro'),(728,'sorri'),(758,'susto'),(776,'triste')],647,808,U=.62,sem=7,pes='sentado',frente=lambda c,s,q:(fone(ang=-6)(c,s,q),lagrimas(c,s,q,790,812)),sombra=0,olhar=[(647,(.2,-.9,.2)),(690,(.28,-.6,.95)),(758,None),(782,(.1,-.8,.1))])
def E(Q,q):
    p,z,f=proj(q,(.26,-.34,1.05)); pinta(Q,q,[_E()],frente=.75); (Q.brilho(float(p[0]),float(p[1])-50,150,'#F0A0E0',.30*min(1,(q-700)/8)) if q>700 else None)
    a,b,_=proj(q,(0,1.25,2.5)); Q.brilho(float(a[0]),float(a[1]),190,'#FFC060',.30+.03*math.sin(q*.5))
    hora(Q,q,676,800,'21:00'); direct(Q,q,[(714,'Lu?? Ainda tem horário?','16:30',False),(738,'Oi Bia! Tenho às 9h dia 31','21:02',True),(757,'Ah, já marquei em outro salão. Obrigada!','21:03',False)],'Bia',710,801)
# ------------------------------------------------------------ F : não faltou horário. Faltou ver a mensagem
@uma
def _F():
    return Ator2('lu',[(790,(.0,1.84))],{790:dict(E=(-.42,.9),D=(.42,.9),r=0,cab=-6,fr=6),830:dict(cab=4,E=(-.20,.45,-.10),D=(.20,.45,-.10)),859:dict(E=(-.34,.10,.42),D=(.34,.10,.42),cab=-8,ramp=5),884:dict(E=(-.42,.9),D=(.42,.9),cab=2)},
        [(790,'triste'),(830,'duvida'),(859,'triste'),(884,'cansado')],790,905,U=.62,sem=9,olhar=[(790,None)])
def F(Q,q):
    pinta(Q,q,[_F()]); hora(Q,q,800,892,'21:05')
    frase(Q,q,812,'NÃO FALTOU HORÁRIO.',300,82,'#FFFFFF',894); frase(Q,q,859,'FALTOU VER A MENSAGEM.',410,90,'#FFD23E',894)
# ------------------------------------------------------------ G : a virada, WhatsApp e Instagram na mesma caixa
mG=plano.mG
@uma
def _G():
    K={911:dict(E=(-.42,.9),D=(.42,.9),r=8),930:dict(D=(.72,.15,.48),fr=-3,cab=-6,ramp=4),960:dict(D=(.40,.50,-.05),cab=5),988:dict(D=(.70,.15,.50),cab=-5,ramp=4),1010:dict(E=(-.62,.2,.32),D=(.62,.2,.32),cab=4),1036:dict(cab=-4)}
    return Ator2('lu',[(887,(-.10,1.86)),(1030,(-.10,1.86))],rm(K,mG),[(887,'calmo'),(906,'esperto'),(940,'sorri'),(986,'feliz')],887,1030,U=.62,sem=9,olhar=[(887,None),(910,(.2,-.6,2.3)),(984,None)])
def G(Q,q):
    pinta(Q,q,[_G()]); painel(Q,q,909,1022,'Caixa de entrada',[(934,'Bia','Instagram: Tem horário dia 31?','#C13584','Responsável','Lu'),(950,'Carla','WhatsApp: Quero marcar escova','#2E9E6E','Responsável','Lu'),(966,'Dani','Instagram: Faz luzes na sexta?','#F08A24','Responsável','Lu')],'WhatsApp e Instagram na mesma caixa',y=140)
# ------------------------------------------------------------ H : fachada de noite, fogos e a frase-tese
mH=plano.mH
@uma
def _H():
    Kl={1035:dict(E=(-.42,.9),D=(.60,.30,.05),r=20),1060:dict(D=(.74,.05,.55),r=6,cab=-6,ramp=5),1072:dict(D=(.52,.05,.60),ramp=5),1084:dict(D=(.74,.05,.55),ramp=5),1096:dict(D=(.42,.55,-.05),cab=5),1118:dict(D=(.70,.10,.45),E=(-.70,.10,.45),pula=.10,ramp=4),1128:dict(pula=0),1146:dict(D=(.74,.05,.55),E=(-.42,.9),cab=-5,ramp=5),1160:dict(D=(.52,.05,.60),ramp=5),1174:dict(D=(.74,.05,.55),ramp=5),1188:dict(D=(.52,.05,.60),ramp=5)}
    Kb={1035:dict(E=(-.34,.95),D=(.42,.9),r=-24),1062:dict(cab=6,r=-6),1100:dict(D=(.70,.08,.50),cab=-6,ramp=5),1118:dict(pula=.14,ramp=3),1128:dict(pula=0),1150:dict(D=(.54,.08,.58),ramp=5),1164:dict(D=(.70,.08,.50),ramp=5),1180:dict(cab=5)}
    l=Ator2('lu',[(1012,(-.42,.25))],rm(Kl,mH),[(1012,'sorri'),(1036,'feliz'),(1074,'orgulho'),(1095,'feliz')],1012,1204,U=.62,sem=3,olhar=[(1012,(.8,.2,1.4)),(1030,None)])
    b=Ator2('bia',[(1012,(.98,.22))],rm(Kb,mH),[(1012,'feliz')],1012,1204,U=.60,sem=8,olhar=[(1012,(-.3,.2,1.4)),(1040,None)])
    return l,b
def fogos(Q,q,q0,P,cor,n=14,dur=40):
    a=q-q0
    if not 0<=a<dur: return
    p,z,f=proj(q,P); R=f/z*(.25+1.25*(1-math.exp(-a*.12))); al=max(0,1-a/dur)
    Q.brilho(float(p[0]),float(p[1]),R*1.2,cor,.45*al)
    Q.pinta(lambda c:[c.drawLine(float(p[0])+math.cos(i*6.283/n)*R*.55,float(p[1])+math.sin(i*6.283/n)*R*.55+a*.6,float(p[0])+math.cos(i*6.283/n)*R,float(p[1])+math.sin(i*6.283/n)*R+a*.9,S(7,cor,al)) for i in range(n)])
def H(Q,q):
    pinta(Q,q,list(_H()))
    for i,(q0,P,cr) in enumerate(((1020,(-2.2,4.,5.0),'#FFD23E'),(1044,(2.5,4.,5.1),'#F0629A'),(1068,(.2,4.,5.2),'#7AE0FF'),(1098,(-1.8,4.,5.0),'#FFFFFF'),(1124,(2.2,4.,4.9),'#FFD23E'),(1150,(-.6,4.,5.1),'#B88AE8'),(1176,(1.4,4.,5.0),'#7AE08A'))): fogos(Q,q,q0,P,cr)
    confete(Q,q,1095,(.35,.2,1.5),60,(2.6,1.6),2.0,4,110); fecho(Q,q,1029,('CLIENTE NÃO ESCOLHE','O CANAL QUE VOCÊ OLHA.'),'ESCOLHE QUEM RESPONDE.',1095,1142,t1=76,t2=86)
