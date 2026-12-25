# cena2d.py : "As 3 mensagens da Rose". Personagens ilustrativos
from wavoo2d import *
def _rose(c,w,h,t,k):
    vestido(c,w,h,t,k,cor=VERM); x=t*.6   # fita metrica no pescoco
    if not k:
        for s in (-1,1): p=cur([(x+s*.10,-.05),(x+s*.13,.14*h),(x+s*.10,.44*h)]); c.drawPath(p,S(.062)); c.drawPath(p,S(.038,'#FFD23E')); [c.drawLine(x+s*.13-.012,y*h,x+s*.13+.012,y*h,S(.010,'#7A4A1E')) for y in (.12,.20,.28)]
EL['rose']=pessoa('#4A2A1E','#2A1610',_rose,h=.98,saia=1,w=(.225,.33)); EL['camila']=pessoa('#D89A4A','#9A6420',AZ,h=.96,saia=1,w=(.215,.32)); EL['cli2']=pessoa('#241C22','#120E12',VERD,h=1.0)
def xic(mao='E'):
    def f(c,s,q):
        x,y=[float(v) for v in s.J[mao]]; g=ret(x-.13,y-.20,x+.11,y+.06,.05); c.drawPath(el(x-.15,y-.07,.07,.075),S(.045)); c.drawPath(el(x-.15,y-.07,.07,.075),S(.020,'#FFF6E8')); c.drawPath(g,S(.045)); c.drawPath(g,FF('#FFC62E',1,gl((x-.13,0),(x+.11,0),['#FFE27A','#FFC62E','#C88A14'],None)))
        for i in (0,1): t=((q*.02+i*.5)%1); c.drawPath(cur([(x-.05+i*.08,y-.24-.18*t),(x-.02+i*.08+.03*math.sin(q*.2),y-.32-.18*t),(x-.05+i*.08,y-.40-.18*t)]),S(.026,'#FFFFFF',.75*(1-t)))
    return f
junta=lambda *F:(lambda c,s,q:[f(c,s,q) for f in F] and None)
AZUL='#2E9BF0'
def notificacoes(Q,q,L,fim,conta=None,y0=268):
    """cartoes de aviso que chegam por cima e empurram os outros. L=[(q0,nome,texto,cor)]"""
    if q>=fim: return
    V=[l for l in L if q>=l[0]]
    def fn(c):
        n=len(V)
        for i,(qe,nome,s,cr) in enumerate(V):
            pos=sum(float(np.clip((q-v[0])/6.,0,1))**.6 for v in V[i+1:]); y=y0+pos*158; a=float(np.clip(3.0-pos,0,1))
            if a<=0: continue
            k=salta(q-qe,.8,.42,.55)*(1-.03*min(pos,3)); c.save(); c.translate(540,y+66); c.scale(k,k); c.translate(-540,-(y+66)); g=ret(110,y,970,y+136,34); c.drawPath(ret(114,y+10,974,y+148,34),bonecos.SOMB(.38*a,9)); c.drawPath(g,S(10,a=a)); c.drawPath(g,FF('#FFFFFF',a)); c.drawPath(el(182,y+68,44,44),FF(cr,a)); txt(c,nome[0],182,y+85,48,'#FFFFFF','Bold',.5,a); txt(c,nome,248,y+58,40,p='Bold',a=a); txt(c,s,248,y+106,36,'#5E6A7E','Medium',a=a); txt(c,'agora',940,y+54,27,'#8A94A4','Medium',1.,a); c.restore()
    Q.pinta(fn,alfa=min(1,(fim-q)/5))
    if conta and q>=conta[0]:
        n=int(round(np.interp(q,[conta[0],conta[1]],[len(L),conta[2]]))); k=salta(q-conta[0],1.,.32,.45)*(1+.10*max(0,1-abs(q-conta[1])/6.))
        def g(c): c.save(); c.translate(540,840); c.scale(k,k); r=ret(-330,-74,330,74,74); c.drawPath(r,S(14)); c.drawPath(r,FF('#E8322E')); letra(c,f'{n} NÃO LIDAS',0,0,76,'#FFFFFF',larg=590); c.restore()
        Q.pinta(g,alfa=min(1,(fim-q)/5))
# ------------------------------------------------------------ A : noite de Natal, loja fechada
def A(Q,q):
    p,z,f=proj(q,(-1.42,2.0,1.0)); t=(q%24); Q.brilho(float(p[0]),float(p[1]),150+40*math.exp(-t*.2),'#8CF0B8',.38+.25*math.exp(-t*.2)); petalas(Q,q,(-2.6,2.6,-1.2,1.2,.2,3.6),34,3,('#FFFFFF','#E8F0FF'))
    hora(Q,q,4,146,'21:00')
    notificacoes(Q,q,[(10,'Camila','Ainda tem o vestido vermelho?','#2563EB'),(30,'Nina','Posso trocar o presente?','#2E9E6E'),(48,'Rafael','Qual o valor do perfume?','#F08A24'),(66,'Tati','Vocês abrem amanhã?','#8450C8'),(76,'Léo','Oi, tem alguém aí?','#C84040')],147,(84,112,23))
# ------------------------------------------------------------ B : sete e meia, antes da porta
@uma
def _B():
    return Ator2('rose',[(142,(-.95,1.84)),(168,(-.95,1.84)),(206,(-.42,1.84)),(332,(-.42,1.84))],{142:dict(E=(-.24,.46,-.20),D=(.42,.9),r=24,cab=4),176:dict(cab=-5),206:dict(E=(-.22,.44,-.02),r=8,cab=8),222:dict(E=(-.24,.46,-.26),cab=0),238:dict(D=(.40,.40,-.10),ramp=5),252:dict(D=(.62,.30,.12),r=20,cab=-5,fr=4),276:dict(D=(.58,.34,-.05)),284:dict(D=(.64,.30,.16),cab=5),300:dict(D=(.36,.45,-.20),cab=-4,ag=.03),320:dict(cab=4)},
        [(142,'cansado'),(206,'calmo'),(228,'neutro'),(258,'susto'),(288,'duvida'),(308,'esperto')],142,332,U=.62,sem=4,frente=xic('E'),olhar=[(142,(1.0,.6,1.4)),(214,None),(246,(.62,1.2,1.6)),(312,None)])
def B(Q,q):
    pinta(Q,q,[_B()]); hora(Q,q,168,318,'07:30')
    lista(Q,q,238,(.62,1.34,.945),[('Camila','Ainda tem o vestido...','#2563EB','ontem',3),('Nina','Posso trocar o presente?','#2E9E6E','ontem',1),('Rafael','Qual o valor do perfume?','#F08A24','23/12',2),('Tati','Vocês abrem amanhã?','#8450C8','ontem',1),('Léo','Oi, tem alguém aí?','#C84040','ontem',2),('Cida','Tem no tamanho G?','#C8286A','ontem',1),('Bia','Aceita Pix?','#2E8FD8','ontem',1),('Edu','Entrega em casa?','#A07038','ontem',1)],nao_lidas=23,destaque=0)
# ------------------------------------------------------------ C : primeira, a Camila
def _selo(Q,q,q0,q1,n,s):
    """1, 2, 3 : contagem das mensagens"""
    if not q0<=q<q1: return
    k=salta(q-q0,1.,.36,.5); Q.pinta(lambda c:(c.save(),c.translate(150,165),c.scale(k,k),c.drawPath(el(0,0,66,66),S(14)),c.drawPath(el(0,0,66,66),FF('#FFC62E')),letra(c,s,0,0,84,'#1B2333',esp=0),c.restore()),alfa=min(1,(q1-q)/4))
def _escreve(q0,envia,nome,x,fim,sem,extra=None,ol=None):
    K={q0:dict(E=(-.18,.46,-.34),D=(.16,.48,-.32),fr=6,r=x*-14,ag=0),q0+34:dict(cab=6),q0+62:dict(cab=-5),envia-34:dict(fr=9,cab=3)}
    for i in range(3): K[envia-26+i*8]=dict(D=(.16,.48,-.26 if i%2 else -.34),ramp=3)
    K[envia]=dict(D=(.70,.12,.40),E=(-.26,.44,-.30),fr=-4,cab=-7,ramp=4); K[envia+22]=dict(D=(.58,.20,.30),cab=5); K[envia+44]=dict(D=(.44,.55,-.05),cab=-3); K.update(extra or {})
    return K
@uma
def _C():
    return Ator2('rose',[(315,(.22,.98))],_escreve(315,416,'c',.1,509,5,{352:dict(E=(-.70,.25,.10),cab=-6,r=-10),376:dict(E=(-.18,.46,-.34),cab=4,r=0),452:dict(E=(-.78,.20,.12),D=(.42,.40,-.1),r=-14,cab=6,ramp=5),486:dict(cab=-4)}),
        [(315,'neutro'),(340,'triste'),(384,'esperto'),(414,'feliz'),(452,'orgulho'),(484,'sorri')],315,509,U=.62,sem=5,frente=fone(mao='E',ang=-8),olhar=[(315,(.1,.4,1.0)),(350,(-.92,.9,1.4)),(378,(.1,.4,1.0)),(412,None),(450,(-.92,.9,1.4)),(478,None)])
def C(Q,q):
    pinta(Q,q,[_C()]); _selo(Q,q,331,494,1,'1'); hora(Q,q,336,494,'07:34')
    if q>=452: a,b,f=proj(q,(-.92,.70,1.45)); [Q.brilho(float(a[0])+90*math.cos(i*2.1+q*.05),float(a[1])+170*math.sin(i*1.7+q*.04),30,'#FFE890',.6*(.5+.5*math.sin(q*.3+i*2))) for i in range(6)]
    conversa(Q,q,[(346,'Oi! Ainda tem o vestido vermelho M?','ontem',False),(416,'Desculpa a demora! Separei seu vestido','07:34',True,lambda q:AZUL if q>=462 else None)],245,496)
# ------------------------------------------------------------ D : segunda, a troca
@uma
def _D():
    return Ator2('rose',[(491,(.0,1.84))],_escreve(491,592,'d',.0,649,6,{530:dict(D=(-.10,.40,-.02),cab=7),548:dict(D=(.16,.48,-.32),cab=0),618:dict(E=(-.62,.30,-.05),D=(.62,.30,-.05),cab=-5),638:dict(cab=5)}),
        [(491,'sorri'),(520,'duvida'),(552,'esperto'),(590,'feliz'),(622,'sorri')],491,649,U=.62,sem=6,frente=fone(mao='E',ang=-8),olhar=[(491,(-.1,1.2,1.0)),(590,None),(618,(.88,1.2,1.2)),(636,None)])
def D(Q,q):
    pinta(Q,q,[_D()]); _selo(Q,q,512,634,2,'2'); hora(Q,q,517,634,'07:38')
    conversa(Q,q,[(522,'Posso trocar o tamanho do presente?','ontem',False),(592,'Pode vir hoje, já separei seu número','07:38',True,lambda q:AZUL if q>=622 else None)],245,636)
# ------------------------------------------------------------ E : terceira, o perfume do Rafael
@uma
def _E():
    return Ator2('rose',[(631,(-.02,1.0))],_escreve(631,738,'e',.0,811,7,{668:dict(D=(.62,.40,-.12),cab=-6,r=12),698:dict(D=(.16,.48,-.32),cab=3,r=0),772:dict(D=(.62,.42,-.10),r=12,cab=6),794:dict(cab=-4)}),
        [(631,'esperto'),(666,'uau'),(698,'duvida'),(736,'feliz'),(772,'orgulho')],631,811,U=.62,sem=8,frente=fone(mao='E',ang=-8),olhar=[(631,(.20,0,1.1)),(700,(0,.4,1.0)),(734,None),(770,(.20,0,1.1)),(792,None)])
def E(Q,q):
    pinta(Q,q,[_E()]); a,b,f=proj(q,(.20,-.15,1.12)); [Q.brilho(float(a[0])+110*math.cos(i*1.26+q*.03),float(a[1])+120*math.sin(i*1.26+q*.03),26,'#FFC8E0',.55*(.5+.5*math.sin(q*.25+i*1.9))) for i in range(5)]
    _selo(Q,q,650,795,3,'3'); hora(Q,q,655,795,'07:41')
    conversa(Q,q,[(672,'Qual o valor do perfume?','23/12',False),(738,'Ainda quer o perfume? Chegou mais um','07:41',True,lambda q:AZUL if q>=776 else None)],245,797)
# ------------------------------------------------------------ F : oito e meia, porta aberta
@uma
def _F():
    r=Ator2('rose',[(793,(-.35,1.84)),(929,(-.35,1.84))],{793:dict(E=(-.42,.9),D=(.42,.9),r=-10),830:dict(D=(.74,.10,.42),cab=6,ramp=4),842:dict(D=(.56,.10,.50),ramp=4),852:dict(D=(.74,.10,.42),ramp=4),866:dict(D=(.44,.45,-.10),E=(-.44,.45,-.10),cab=-5,r=14),890:dict(E=(-.10,.52,-.12),D=(.12,.54,-.12),pula=.05),904:dict(pula=0,cab=5)},[(793,'neutro'),(826,'feliz'),(868,'uau'),(892,'feliz')],793,929,U=.62,sem=4,olhar=[(793,(1.4,-.8,1.4)),(866,(.5,.4,1.4)),(912,None)])
    c=Ator2('camila',[(793,(2.4,-1.7)),(812,(2.2,-1.5)),(872,(.62,.42)),(929,(.62,.42))],{793:dict(E=(-.42,.9),D=(.42,.9),r=-30),872:dict(r=-120,cab=4),882:dict(E=(-.70,.20,.42),ramp=4,r=-30),896:dict(E=(-.52,.18,.50),ramp=4),908:dict(E=(-.70,.20,.42),cab=-5,ramp=4)},[(793,'sorri'),(872,'feliz')],793,929,U=.60,sem=9,olhar=[(793,(-.35,1.8,1.4)),(884,None)])
    return r,c
def F(Q,q):
    pinta(Q,q,list(_F())); hora(Q,q,812,914,'08:30'); confete(Q,q,846,(0,1.2,2.6),46,(2.4,1.4),1.2,5,80)
    if 838<=q<914:
        k=salta(q-838,1.,.34,.46); Q.pinta(lambda c:(c.save(),c.translate(540,400),c.rotate(5*math.sin(q*.22)*math.exp(-(q-838)*.04)),c.scale(k,k),c.drawLine(-110,-70,0,-128,S(9,'#E0A83E')),c.drawLine(110,-70,0,-128,S(9,'#E0A83E')),c.drawPath(ret(-250,-78,250,78,30),S(14)),c.drawPath(ret(-250,-78,250,78,30),FF('#22A85E')),letra(c,'ABERTO',0,0,104,'#FFFFFF',larg=440),c.restore()),alfa=min(1,(914-q)/4))
# ------------------------------------------------------------ G : follow-up com dono
@uma
def _G():
    return Ator2('rose',[(911,(-.10,1.86)),(1053,(-.10,1.86))],{911:dict(E=(-.42,.9),D=(.42,.9),r=8),930:dict(D=(.72,.15,.48),fr=-3,cab=-6,ramp=4),960:dict(D=(.40,.50,-.05),cab=5),988:dict(D=(.70,.15,.50),cab=-5,ramp=4),1010:dict(E=(-.62,.2,.32),D=(.62,.2,.32),cab=4),1036:dict(cab=-4)},[(911,'calmo'),(930,'esperto'),(962,'sorri'),(1008,'feliz')],911,1053,U=.62,sem=9,olhar=[(911,None),(934,(.2,-.6,2.3)),(1006,None)])
def G(Q,q):
    pinta(Q,q,[_G()]); painel(Q,q,930,1040,'Follow-up de hoje',[(956,'Camila','Vestido separado','#2563EB','Responsável','Rose'),(976,'Nina','Troca do presente','#2E9E6E','Responsável','Rose'),(996,'Rafael','Perfume chegou','#F08A24','Responsável','Rose')],y=140)
# ------------------------------------------------------------ H : volta quando voce chama
def sac(mao='E',cor='#FFC62E'):
    def f(c,s,q): x,y=[float(v) for v in s.J[mao]]; [c.drawPath(cur([(x-.10,y+.16),(x,y-.04),(x+.10,y+.16)]),S(w,k)) for w,k in ((.050,'#1A1420'),(.024,'#8A4E2E'))]; g=ret(x-.19,y+.14,x+.19,y+.60,.03); c.drawPath(g,S(.045)); c.drawPath(g,FF(cor)); c.drawPath(el(x,y+.36,.09,.09),FF('#E8324A'))
    return f
@uma
def _H():
    r=Ator2('rose',[(1035,(-.42,.25))],{1035:dict(E=(-.42,.9),D=(.60,.30,.05),r=20),1060:dict(D=(.74,.05,.55),r=6,cab=-6,ramp=5),1072:dict(D=(.52,.05,.60),ramp=5),1084:dict(D=(.74,.05,.55),ramp=5),1096:dict(D=(.42,.55,-.05),cab=5),1118:dict(D=(.70,.10,.45),E=(-.70,.10,.45),pula=.10,ramp=4),1128:dict(pula=0),1146:dict(D=(.74,.05,.55),E=(-.42,.9),cab=-5,ramp=5),1160:dict(D=(.52,.05,.60),ramp=5),1174:dict(D=(.74,.05,.55),ramp=5),1188:dict(D=(.52,.05,.60),ramp=5)},[(1035,'sorri'),(1060,'feliz'),(1096,'orgulho'),(1118,'feliz')],1035,1216,U=.62,sem=3,olhar=[(1035,(.8,.2,1.4)),(1054,None)])
    c=Ator2('camila',[(1035,(.98,.22))],{1035:dict(E=(-.34,.95),D=(.42,.9),r=-24),1062:dict(cab=6,r=-6),1100:dict(D=(.70,.08,.50),cab=-6,ramp=5),1118:dict(pula=.14,ramp=3),1128:dict(pula=0),1150:dict(D=(.54,.08,.58),ramp=5),1164:dict(D=(.70,.08,.50),ramp=5),1180:dict(cab=5)},[(1035,'feliz')],1035,1216,U=.60,sem=8,frente=sac('E'),olhar=[(1035,(-.3,.2,1.4)),(1064,None)])
    return r,c
def H(Q,q):
    pinta(Q,q,list(_H())); confete(Q,q,1116,(.35,.2,1.5),60,(2.6,1.6),2.0,4,110); fecho(Q,q,1057,('CLIENTE ESQUECIDO','NÃO VOLTA SOZINHO.'),'VOLTA QUANDO VOCÊ CHAMA.',1115,1157)
