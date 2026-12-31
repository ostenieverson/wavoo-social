# cena2d.py : "A piscina verde da Carla" (loja de piscinas). Personagens ilustrativos
# Poses e câmeras vêm da ótica (29/12). Quadros do pet shop passam por P (plano.PET); quadros da voz da ótica passam por O (plano.OT)
from wavoo2d import *
import plano
M=plano.M; P=plano.PET; O=plano.OT
def PL(L): return [(P(q),*r) for q,*r in L]
def PD(K): return {P(q):v for q,v in K.items()}
NAVY=('#6CE0E8','#1AA3B8','#127A8C','#0A4A56')
EL['valdir']=pessoa('#E8E4DE','#C4BEB6',NAVY,h=1.0,saia=0,coque=0,w=(.225,.33),bigode=('#E0DCD4',.95,'escova'))
EL['paulo']=pessoa('#7A3A1E','#4A200E',ROXO,h=.96,saia=1,coque=1,w=(.215,.32))
EL['cli1']=pessoa('#D89A4A','#9A6420',AZ,h=.96,saia=1,coque=0,w=(.215,.32)); EL['cli2']=pessoa('#5A3A2A','#3A2418',ROXO,h=1.0,saia=0,coque=0,w=(.215,.32))
def hora2(Q,q,q0,q1,s_):
    """relógio do topo com pílula larga (para '+3 DIAS')"""
    if not q0<=q<q1: return
    k=salta(q-q0,.9,.42,.5); a=min(1,(q1-q)/4); w=190
    Q.pinta(lambda c:(c.save(),c.translate(540,165),c.scale(k,k),c.drawPath(ret(-w,-52,w,52,52),S(12)),c.drawPath(ret(-w,-52,w,52,52),FF('#FFFFFF')),c.drawPath(el(-w+46,0,14,14),FF('#E8322E',1 if (q//15)%2 else .35)),letra(c,s_,22,0,62,'#1B2333',esp=0,larg=2*w-110),c.restore()),alfa=a)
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
# ------------------------------------------------------------ poses
REPOUSO=dict(E=(-.42,.9),D=(.42,.9)); FONE=dict(D=(.16,.48,-.32),E=(-.18,.46,-.34),fr=6,cab=5)
fD=fone(mao='D',ang=-8)
def cel(q0,q1=9999): return lambda c,s,q: fD(c,s,q) if q0<=q<q1 else None
# A : 31/12, 18:00. O Renato baixa a porta de aço da loja
@uma
def _A():
    K={0:dict(REPOUSO,r=14),40:dict(cab=-5),66:dict(E=(-.62,.25,.30),D=(.62,.25,.30),cab=6),104:dict(REPOUSO,cab=0),150:dict(E=(-.30,.25,.70),D=(.30,.25,.70),cab=-8,ramp=6),172:dict(E=(-.34,.35,.55),D=(.34,.35,.55)),214:dict(E=(-.36,.62,-.10),D=(.36,.62,-.10),fr=10,cab=4,ramp=5),232:dict(REPOUSO,fr=0,cab=-4)}
    return Ator2('valdir',[(0,(-.55,.70)),(110,(-.55,.70)),(148,(.30,1.25)),(250,(.30,1.25))],K,[(0,'feliz'),(62,'duvida'),(110,'calmo'),(150,'esperto'),(216,'feliz')],0,250,U=.62,sem=4,olhar=[(0,None),(150,(.4,1.9,2.2)),(224,None)])
def A(Q,q):
    pinta(Q,q,[_A()])
    if q<112:
        k=salta(q-4,.9,.42,.55); a=min(1,(112-q)/5)
        def g(c):
            c.save(); c.translate(540,330); c.scale(k,k); c.translate(-540,-330); r=ret(90,250,990,410,40); c.drawPath(ret(95,262,995,424,40),bonecos.SOMB(.40,9)); c.drawPath(r,S(11)); c.drawPath(r,FF('#FFFFFF')); zap(c,178,330,44); txt(c,'Carla',248,315,42,p='Bold'); txt(c,'Minha piscina ficou verde! Vocês abrem?',248,370,34,'#5E6A7E','Medium'); txt(c,'10:02',960,312,30,'#8A94A6','Bold',1.); c.restore()
            if q>=26: selo(c,400,505,-5,salta(q-26,1.,.45,.6),'LOJA FECHADA NO FERIADO','#2563EB',360,52)
            if q>=78: selo(c,700,640,5,salta(q-78,1.,.45,.6),'E O WHATSAPP?','#E8322E',280,58)
        Q.pinta(g,alfa=a)
    hora2(Q,q,120,236,'31/12 · 18:00')
# B : 01/01. A Carla, na beira da piscina verde
@uma
def _B():
    K={230:dict(E=(-.62,.20,.42),D=(.62,.20,.42),r=-8,cab=8),290:dict(FONE,cab=6),330:dict(E=(-.70,.25,.10),cab=-6,ramp=4),356:dict(FONE,cab=5)}
    return Ator2('paulo',[(230,(.55,.95)),(398,(.55,.95))],K,[(230,'susto'),(286,'duvida'),(326,'susto'),(356,'duvida')],230,398,U=.60,sem=6,frente=cel(288),olhar=[(230,(.0,3.4,-.1)),(288,None),(326,(.0,3.4,-.1)),(352,None)])
def B(Q,q):
    pinta(Q,q,[_B()]); hora2(Q,q,246,384,'01/01 · 10:02'); wa(Q,q,[(306,'Oi! Minha piscina ficou verde depois da festa! Vocês abrem amanhã?','10:02',True)],'Piscinas do Renato',296,385)
# C : loja fechada e escura; o celular toca sozinho no balcão
def C(Q,q):
    p,z,f=proj(q,(.10,1.02,1.0)); Q.brilho(float(p[0]),float(p[1]),230,'#8AF0B8',.34 if (q-378)%26<14 else .12); hora2(Q,q,390,450,'01/01 · 10:03')
    if q>=396: Q.pinta(lambda c:cartao(c,250,salta(q-396,1.,.38,.5),'C','#8450C8','Carla, no WhatsApp da loja:','Sem resposta, sem aviso.'),alfa=min(1,(451-q)/4) if q<451 else 0)
# D : dia 2, loja aberta. Só agora o Renato vê
@uma
def _D():
    K={444:dict(REPOUSO,r=8),470:dict(FONE,ramp=5),500:dict(cab=-6),511:dict(E=(-.66,.20,.40),cab=-7,ramp=4),536:dict(FONE,cab=6),560:dict(cab=10,fr=10)}
    return Ator2('valdir',[(444,(-.05,1.86)),(592,(-.05,1.86))],K,[(444,'calmo'),(472,'susto'),(508,'feliz'),(544,'duvida'),(566,'triste')],444,592,U=.62,sem=8,frente=cel(466))
def D(Q,q):
    pinta(Q,q,[_D()]); hora2(Q,q,460,576,'02/01 · 08:10')
    wa(Q,q,[(464,'Minha piscina ficou verde! Vocês abrem amanhã?','ontem',False),(511,'Abrimos sim! Pode vir.','08:10',True)],'Carla',464,578)
    if 548<=q<578: Q.pinta(lambda c:selo(c,540,822,-4,salta(q-548,1.,.45,.6),'SEM RESPOSTA','#E8322E',300,60),alfa=min(1,(578-q)/4))
# E : volta ao dia 1º: a outra loja respondeu na hora
@uma
def _E():
    K={572:dict(FONE,r=10,cab=6),622:dict(E=(-.60,.22,.36),cab=-6,ramp=4),650:dict(FONE,cab=4),680:dict(E=(-.66,.12,.50),cab=-6,ramp=4)}
    return Ator2('paulo',[(572,(.55,.95)),(706,(.55,.95))],K,[(572,'duvida'),(606,'calmo'),(622,'feliz')],572,706,U=.60,sem=7,frente=cel(572))
def E(Q,q):
    pinta(Q,q,[_E()]); hora2(Q,q,590,692,'01/01 · 10:02'); wa(Q,q,[(622,'Oi, Carla! Hoje estamos fechados. Amanhã às 8h seu pedido sai primeiro.','10:02',False),(664,'Separa pra mim!','10:04',True)],'Loja do Outro Bairro',606,693)
# F : piscina azul de novo, com o cloro da outra loja
@uma
def _F():
    K={686:dict(E=(-.70,.10,.50),D=(.70,.10,.50),r=-6,cab=-6),712:dict(pula=.10,ramp=4),722:dict(pula=0),738:dict(E=(-.62,.2,.36),cab=5)}
    return Ator2('paulo',[(686,(.45,.95)),(752,(.45,.95))],K,[(686,'feliz')],686,752,U=.60,sem=5)
def F(Q,q):
    pinta(Q,q,[_F()]); hora2(Q,q,698,740,'03/01 · 09:30'); wa(Q,q,[(699,'Já comprei em outra loja, obrigada.','02/01',True)],'Piscinas do Renato',697,740)
# G : depósito cheio. Não faltou cloro
@uma
def _G():
    K={732:dict(E=(-.70,.10,.30),D=(.70,.10,.30),r=0,cab=-6),781:dict(REPOUSO,cab=10,fr=8,ramp=6)}
    return Ator2('valdir',[(732,(0,1.2)),(818,(0,1.2))],K,[(732,'duvida'),(776,'triste')],732,818,U=.62,sem=9)
def G(Q,q):
    pinta(Q,q,[_G()]); frase(Q,q,744,'NÃO FALTOU CLORO.',300,84,'#FFFFFF',806); frase(Q,q,778,'FALTOU RESPONDER.',410,86,'#FFD23E',806)
# H : a virada, na loja, com a caixa de entrada do WavooAI
@uma
def _H():
    K={798:dict(REPOUSO,r=-6),826:dict(D=(.72,.15,.48),cab=-6,ramp=4),880:dict(D=(.40,.50,-.05),cab=5),912:dict(D=(.70,.15,.50),cab=-5,ramp=4),955:dict(E=(-.62,.2,.32),D=(.62,.2,.32),cab=4),990:dict(cab=-4)}
    return Ator2('valdir',[(798,(-.05,1.86)),(1018,(-.05,1.86))],K,[(798,'calmo'),(826,'esperto'),(880,'sorri'),(940,'feliz')],798,1018,U=.62,sem=9,olhar=[(798,None),(830,(.2,-.6,2.3)),(960,None)])
def H(Q,q):
    pinta(Q,q,[_H()]); painel(Q,q,824,1002,'Caixa de entrada',[(832,'Carla','WhatsApp · 01/01, 10:02','#8450C8','Fora do horário','Respondida'),(946,'Equipe','Continua no dia 2, às 8h','#2E9E6E','Responsável','Renato')],'Fluxo automático no feriado',y=140)
# I : feriado, porta de aço fechada; o Renato tranquilo
@uma
def _I():
    K={998:dict(E=(-.42,.9),D=(.60,.30,.05),r=10),1024:dict(D=(.74,.05,.55),r=4,cab=-6,ramp=5),1040:dict(D=(.52,.05,.60),ramp=5),1054:dict(D=(.74,.05,.55),ramp=5),1072:dict(D=(.70,.10,.45),E=(-.70,.10,.45),pula=.10,ramp=4),1084:dict(pula=0),1108:dict(D=(.74,.05,.55),E=(-.42,.9),cab=-5,ramp=5),1124:dict(D=(.52,.05,.60),ramp=5),1140:dict(D=(.74,.05,.55),ramp=5),1158:dict(D=(.52,.05,.60),ramp=5)}
    return Ator2('valdir',[(998,(-1.25,.55)),(1177,(-1.25,.55))],K,[(998,'sorri'),(1030,'feliz'),(1069,'orgulho'),(1100,'feliz')],998,1177,U=.62,sem=3)
def I(Q,q):
    pinta(Q,q,[_I()]); confete(Q,q,1072,(.35,.2,1.5),60,(2.6,1.6),2.0,4,100); fecho(Q,q,1012,('FERIADO:','A LOJA FECHA.'),'A CONVERSA, NÃO.',1069,1105,t1=84,t2=88)
