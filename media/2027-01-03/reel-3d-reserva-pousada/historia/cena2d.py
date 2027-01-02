# cena2d.py : "O quarto da Fernanda" (pousada na praia). Personagens ilustrativos
from wavoo2d import *
import plano
EL['graca']=pessoa('#C8C4C0','#8A8682',LARA,h=.95,saia=1,coque=1,w=(.23,.34))
EL['fernanda']=pessoa('#1E1410','#0E0806',ROSA,h=.97,saia=0,coque=0,w=(.21,.32))
# ------------------------------------------------------------ peças de tela (relógio, conversa, selo, avisos)
def hora2(Q,q,q0,q1,s_,w=170):
    if not q0<=q<q1: return
    k=salta(q-q0,.9,.42,.5); a=min(1,(q1-q)/4)
    Q.pinta(lambda c:(c.save(),c.translate(540,165),c.scale(k,k),c.drawPath(ret(-w,-52,w,52,52),S(12)),c.drawPath(ret(-w,-52,w,52,52),FF('#FFFFFF')),c.drawPath(el(-w+46,0,14,14),FF('#E8322E',1 if (q//15)%2 else .35)),letra(c,s_,22,0,62,'#1B2333',esp=0,larg=2*w-110),c.restore()),alfa=a)
def relogio(Q,q,L,q1):
    """relógio que troca de hora: L=[(quadro,texto)]"""
    for i,(qe,s_) in enumerate(L):
        fim=L[i+1][0] if i+1<len(L) else q1
        if qe<=q<fim: hora2(Q,q,qe,fim+4 if i+1<len(L) else fim,s_)
def zap(c,x,y,r,a=1.): c.drawPath(el(x,y,r,r),FF('#25B864',a)); c.drawPath(el(x,y,r*.55,r*.55),S(r*.13,'#FFFFFF',a)); c.drawPath(pol([(x-r*.45,y+r*.30),(x-r*.62,y+r*.66),(x-r*.22,y+r*.52)]),FF('#FFFFFF',a))
def wa(Q,q,L,quem,q0,fim,y=245):
    """conversa do WhatsApp com cabeçalho. L=[(q,texto,hora,eu)]"""
    if not q0<=q<fim: return
    def fn(c):
        k=salta(q-q0,.9,.42,.5); c.save(); c.translate(540,y+40); c.scale(k,k); c.translate(-540,-(y+40)); g=ret(70,y,1010,y+80,40); c.drawPath(g,S(10)); c.drawPath(g,FF('#128C66')); zap(c,122,y+40,26); txt(c,quem,166,y+54,38,'#FFFFFF','Bold'); txt(c,'WhatsApp',990,y+54,30,'#D8FFE8','Bold',1.); c.restore()
        yy=y+114
        for qe,s,h,eu in L:
            if q<qe: continue
            W=690; X=1080-70-W if eu else 70; yy+=balao(c,X,yy,W,s,h,eu,max(.02,salta(q-qe,1.,.42,.55)))+34
    Q.pinta(fn,alfa=min(1,(fim-q)/5))
def selo(c,x,y,ang,k,s,cor,w,t=62):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(k,k); c.drawPath(ret(-w,-54,w,54,22),S(12)); c.drawPath(ret(-w,-54,w,54,22),FF(cor)); letra(c,s,0,0,t,'#FFFFFF',larg=2*w-40); c.restore()
def aviso(c,y,k,nome,texto,hora_,a=1.):
    """notificação de WhatsApp na tela"""
    c.save(); c.translate(540,y+60); c.scale(k,k); c.translate(-540,-(y+60)); r=ret(100,y,980,y+120,36); c.drawPath(ret(105,y+10,985,y+132,36),bonecos.SOMB(.38*a,9)); c.drawPath(r,S(10)); c.drawPath(r,FF('#FFFFFF',a))
    zap(c,170,y+60,36,a); txt(c,nome,226,y+50,36,'#1B2333','Bold',a=a); txt(c,texto,226,y+96,30,'#5E6A7E','Medium',a=a); txt(c,hora_,950,y+50,28,'#8A94A6','Bold',1.,a); c.restore()
def pisca(Q,q,P,q0,q1,cor='#25B864'):
    """ondinhas de vibração em volta de um ponto do mundo (celular sozinho)"""
    if not q0<=q<q1: return
    p,z,f=proj(q,P)
    if z<=.3: return
    e=f/z*.09; x,y=float(p[0]),float(p[1]); t=(q-q0)%14/14.
    Q.pinta(lambda c:[c.drawPath(el(x,y,e*(1+1.4*((t+i/3)%1)),e*(1+1.4*((t+i/3)%1))*.55),S(e*.10,cor,(1-(t+i/3)%1)*.9)) for i in range(3)],alfa=min(1,(q1-q)/5,(q-q0)/4))
# ------------------------------------------------------------ peneira de piscina na mão (recurso 2D preso à mão)
def peneira(mao='D'):
    def f(c,s,q):
        x,y=s.J[mao]; x,y=float(x),float(y); bx,by=x-.55,y+.62+.03*math.sin(q*.35)
        c.drawLine(x+.10,y-.12,bx,by,S(.060)); c.drawLine(x+.10,y-.12,bx,by,S(.036,'#D8DEE6'))
        r=el(bx-.06,by+.05,.17,.09); c.drawPath(r,FF('#5CC8E8',.55)); c.drawPath(r,S(.030)); c.drawPath(r,S(.018,'#2A9AD8'))
    return f
# ------------------------------------------------------------ poses
REPOUSO=dict(E=(-.42,.9),D=(.42,.9)); FONE=dict(D=(.16,.48,-.32),E=(-.18,.46,-.34),fr=6,cab=5)
fD=fone(mao='D',ang=-8)
def cel(q0,q1=9999): return lambda c,s,q: fD(c,s,q) if q0<=q<q1 else None
# A : amanhecer na fachada; a Graça sai com as toalhas e o celular não para
@uma
def _A():
    K={0:dict(E=(-.50,.30,.25),D=(.50,.30,.25),r=-10),40:dict(E=(-.50,.32,.22),D=(.50,.32,.22),cab=4),86:dict(E=(-.62,.25,.30),D=(.62,.25,.30),cab=-5),118:dict(FONE,cab=6),140:dict(FONE,cab=10,fr=8)}
    return Ator2('graca',[(0,(-1.1,-.9)),(80,(-.7,-.6)),(170,(-.6,-.5))],K,[(0,'feliz'),(60,'sorri'),(86,'orgulho'),(124,'duvida'),(146,'esperto')],0,170,U=.62,sem=4,frente=cel(118),olhar=[(0,(2.4,-5.6,1.0)),(118,None)])
NOT=[(124,'Carlos','Tem vaga pro fim de semana?','07:02'),(132,'Bia','Qual o valor do casal?','07:03'),(140,'Rafael','Vocês têm estacionamento?','07:05'),(148,'Lúcia','Café da manhã incluso?','07:06')]
def A(Q,q):
    pinta(Q,q,[_A()]); hora2(Q,q,0,160,'DOM · 07:00',w=200)
    if q<162:
        a=min(1,(162-q)/5)
        def g(c):
            if q>=86: selo(c,760,300,6,salta(q-86,1.,.45,.6),'LOTADA','#E8322E',170,62)
            for i,(qe,n,s,h) in enumerate(NOT):
                if q>=qe: aviso(c,390+i*132,salta(q-qe,1.,.42,.55),n,s,h)
        Q.pinta(g,alfa=a)
# B : quarto, a Graça estica o lençol
@uma
def _B():
    K={150:dict(D=(.70,.40,.10),E=(-.40,.55,.05),r=-60,cab=8,fr=6),172:dict(D=(.75,.20,.35),E=(-.30,.40,.25),cab=4),186:dict(D=(.70,.45,.05),E=(-.40,.55,.05),cab=10,fr=8),200:dict(D=(.75,.20,.35),E=(-.30,.40,.25),cab=4)}
    return Ator2('graca',[(150,(-1.05,2.2)),(212,(-.95,2.3))],K,[(150,'esperto'),(180,'calmo')],150,212,U=.62,sem=5)
def B(Q,q): pinta(Q,q,[_B()]); hora2(Q,q,160,206,'DOM · 08:30',w=200)
# C : piscina, a Graça passa a peneira na água
@uma
def _C():
    K={192:dict(D=(.55,.40,.10),E=(.20,.50,.05),r=-50,cab=10,fr=6),210:dict(D=(.45,.55,-.05),E=(.10,.60,-.05),cab=12,fr=8),228:dict(D=(.55,.40,.10),E=(.20,.50,.05),cab=10,fr=6)}
    return Ator2('graca',[(192,(2.95,2.6)),(245,(2.95,2.75))],K,[(192,'calmo'),(214,'esperto')],192,245,U=.62,sem=6,frente=peneira())
def C(Q,q): pinta(Q,q,[_C()]); hora2(Q,q,200,240,'DOM · 09:10',w=200)
# D : recepção vazia, o celular vibra sozinho no balcão
def D(Q,q):
    pisca(Q,q,(-.25,1.05,1.0),240,300); hora2(Q,q,232,296,'DOM · 09:12',w=200)
    if 252<=q<296: Q.pinta(lambda c:selo(c,540,420,-4,salta(q-252,1.,.45,.6),'NINGUÉM NA RECEPÇÃO','#1E6FA8',360,54),alfa=min(1,(296-q)/4))
# E : varanda do apartamento, a Fernanda planeja as férias e pergunta
@uma
def _E():
    K={282:dict(FONE,r=-12),320:dict(FONE,cab=-4),360:dict(FONE,cab=6),381:dict(E=(-.60,.22,.36),cab=-6,ramp=4),396:dict(FONE,cab=4)}
    return Ator2('fernanda',[(282,(.45,1.35)),(420,(.45,1.35))],K,[(282,'feliz'),(314,'sorri'),(343,'duvida'),(390,'feliz')],282,420,U=.60,sem=7,frente=cel(282))
def E(Q,q):
    pinta(Q,q,[_E()]); hora2(Q,q,292,414,'DOM · 09:12',w=200)
    wa(Q,q,[(343,'Oi! Tem quarto no sábado? Aceita cachorro?','09:12',True)],'Pousada Maré Mansa',324,415)
# F : recepção à tarde, a luz andou e a pergunta segue sem resposta
def F(Q,q):
    relogio(Q,q,[(412,'DOM · 09:12'),(422,'DOM · 10:00'),(460,'DOM · 12:00'),(498,'DOM · 15:00')],578)
    pisca(Q,q,(-.25,1.05,1.0),412,470,'#8AD8A8')
    wa(Q,q,[(420,'Oi! Tem quarto no sábado? Aceita cachorro?','09:12',True)],'Pousada Maré Mansa',414,578,y=300)
    if 539<=q<578: Q.pinta(lambda c:selo(c,540,720,-4,salta(q-539,1.,.45,.6),'SEM RESPOSTA','#E8322E',280,62),alfa=min(1,(578-q)/4))
# G : outra pousada, a Fernanda chega com a mala e o cachorro
@uma
def _G():
    K={564:dict(E=(-.42,.9),D=(.42,.70),r=10),597:dict(D=(.72,.15,.50),E=(-.42,.9),cab=-6,ramp=4),620:dict(E=(-.42,.9),D=(.42,.70),cab=4)}
    return Ator2('fernanda',[(564,(-.05,-1.05)),(650,(-.05,-1.0))],K,[(564,'feliz'),(597,'sorri'),(620,'orgulho')],564,650,U=.60,sem=8)
def G(Q,q):
    pinta(Q,q,[_G()]); hora2(Q,q,574,646,'DOM · 15:20',w=200)
    def g(c):
        if q>=597: selo(c,540,360,-4,salta(q-597,1.,.45,.6),'RESERVA FECHADA','#2E9E6E',320,60)
        if q>=613: selo(c,560,500,4,salta(q-613,1.,.45,.6),'EM OUTRA POUSADA','#E8322E',340,56)
    if 597<=q<646: Q.pinta(g,alfa=min(1,(646-q)/4))
# H : recepção à noite, a Graça finalmente responde
@uma
def _H():
    K={632:dict(FONE,r=-6),700:dict(FONE,cab=-4),717:dict(E=(-.42,.9),D=(.16,.48,-.32),cab=6),744:dict(FONE,cab=12,fr=10),764:dict(E=(-.42,.9),D=(.16,.48,-.32),cab=14,fr=12)}
    return Ator2('graca',[(632,(.0,1.78)),(778,(.0,1.78))],K,[(632,'calmo'),(700,'feliz'),(744,'duvida'),(756,'triste')],632,778,U=.62,sem=9,frente=cel(632))
def H(Q,q):
    pinta(Q,q,[_H()]); hora2(Q,q,642,772,'DOM · 21:40',w=200)
    wa(Q,q,[(650,'Oi! Tem quarto no sábado? Aceita cachorro?','09:12',False),(709,'Temos sim! Aceitamos pet.','21:40',True),(744,'Ah, já fechei em outra. Obrigada!','21:52',False)],'Fernanda',650,772)
# I : a virada, na beira da piscina, com a Nexus IA do WavooAI (Scale e Elite)
@uma
def _I():
    K={760:dict(D=(.55,.40,.10),E=(.20,.50,.05),r=-20,cab=8,fr=6),800:dict(D=(.45,.55,-.05),E=(.10,.60,-.05),cab=10,fr=8),860:dict(D=(.55,.40,.10),E=(.20,.50,.05),cab=8,fr=6),1032:dict(REPOUSO,cab=-4),1049:dict(FONE,cab=6),1070:dict(FONE,cab=2)}
    return Ator2('graca',[(760,(2.0,1.05)),(1090,(2.0,1.05))],K,[(760,'calmo'),(1032,'esperto'),(1049,'feliz'),(1060,'sorri')],760,1090,U=.62,sem=9,
                 frente=lambda c,s,q: (peneira()(c,s,q) if q<1032 else fD(c,s,q) if q>=1049 else None),olhar=[(760,None),(1049,(3.6,-1.6,1.6))])
def I(Q,q):
    pinta(Q,q,[_I()])
    painel(Q,q,790,1082,'Nexus IA',[(844,'Regras da pousada','Pet, café, horário de entrada','#8450C8','Aprendido','OK'),(914,'Fernanda','Aceita cachorro? Sim, aceitamos!','#C8286A','Nexus IA','Na hora'),(1032,'Fernanda','Quer fechar a reserva','#C8286A','Chamou','Graça')],'Nexus IA: planos Scale e Elite',y=140)
# J : fachada de dia, a Graça acena; fecho
@uma
def _J():
    K={1068:dict(E=(-.42,.9),D=(.60,.30,.05),r=10),1090:dict(D=(.74,.05,.55),r=4,cab=-6,ramp=5),1106:dict(D=(.52,.05,.60),ramp=5),1122:dict(D=(.74,.05,.55),ramp=5),1146:dict(D=(.70,.10,.45),E=(-.70,.10,.45),pula=.10,ramp=4),1158:dict(pula=0),1174:dict(D=(.74,.05,.55),E=(-.42,.9),cab=-5,ramp=5),1192:dict(D=(.52,.05,.60),ramp=5)}
    return Ator2('graca',[(1068,(-1.0,-.5)),(1208,(-1.0,-.5))],K,[(1068,'sorri'),(1090,'feliz'),(1146,'orgulho'),(1174,'feliz')],1068,1208,U=.62,sem=3)
def J(Q,q):
    pinta(Q,q,[_J()]); confete(Q,q,1146,(.35,.2,1.5),60,(2.6,1.6),2.0,4,100); fecho(Q,q,1084,('CLIENTE DE FÉRIAS','NÃO ESPERA.'),'NEM NO DOMINGO.',1114,1146,t1=84,t2=80)
