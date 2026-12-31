# cena2d.py : "A matrícula do Pedro" (escola de inglês). Personagens ilustrativos
from wavoo2d import *
import plano
EL['sonia']=pessoa('#7A3A1E','#4A200E',VERM,h=.97,saia=1,coque=1,w=(.22,.33))
EL['patricia']=pessoa('#2A1A12','#140C08',VERD,h=.96,saia=1,coque=0,w=(.215,.32))
EL['pedro']=pessoa('#4A2A14','#2A160A',AZ,h=.86,saia=0,coque=0,w=(.24,.34))
# ------------------------------------------------------------ peças de tela (relógio, conversa, selo, cartão)
def hora2(Q,q,q0,q1,s_,w=190):
    if not q0<=q<q1: return
    k=salta(q-q0,.9,.42,.5); a=min(1,(q1-q)/4)
    Q.pinta(lambda c:(c.save(),c.translate(540,165),c.scale(k,k),c.drawPath(ret(-w,-52,w,52,52),S(12)),c.drawPath(ret(-w,-52,w,52,52),FF('#FFFFFF')),c.drawPath(el(-w+46,0,14,14),FF('#E8322E',1 if (q//15)%2 else .35)),letra(c,s_,22,0,62,'#1B2333',esp=0,larg=2*w-110),c.restore()),alfa=a)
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
def cartao(c,y,k,ini,cor,rotulo,texto):
    c.save(); c.translate(540,y+70); c.scale(k,k); c.translate(-540,-(y+70)); r=ret(90,y,990,y+140,44); c.drawPath(ret(95,y+12,995,y+154,44),bonecos.SOMB(.40,9)); c.drawPath(r,S(11)); c.drawPath(r,FF('#FFFFFF'))
    c.drawPath(el(170,y+70,46,46),FF(cor)); txt(c,ini,170,y+88,50,'#FFFFFF','Bold',.5); txt(c,rotulo,240,y+58,34,'#6A7486','SemiBold'); txt(c,texto,240,y+112,48,'#1B2333','Bold'); c.restore()
# ------------------------------------------------------------ quadro Kanban do WavooAI (recurso real: card com etapa, valor e responsável)
COLS=(('Novo contato','#8A94A6'),('Decidindo','#F2A81E'),('Matriculado','#22B866'))
def _card(c,x,y,w,nome,s,cor,a=1.,chips=(),brilho=0.):
    h=196 if chips else 112; r=ret(x,y,x+w,y+h,20); c.drawPath(ret(x+3,y+8,x+w+3,y+h+9,20),bonecos.SOMB(.25*a,6)); c.drawPath(r,FF('#FFFFFF',a))
    if brilho: c.drawPath(r,S(6,'#2563EB',a*brilho))
    else: c.drawPath(r,S(2,'#D8DEE8',a))
    c.drawPath(el(x+40,y+40,22,22),FF(cor,a)); txt(c,nome[0],x+40,y+49,24,'#FFFFFF','Bold',.5,a); txt(c,nome,x+72,y+50,28,'#1B2333','Bold',a=a); txt(c,s,x+20,y+92,22,'#5E6A7E','Medium',a=a)
    xx=x+18; yy=y+126
    for i,(t,cf,ct,k) in enumerate(chips):
        if i==1: xx=x+18; yy=y+168
        if k<=0: continue
        ww=larg(t,22,'Bold')+26; c.save(); c.translate(xx+ww/2,yy); c.scale(k,k); c.drawPath(ret(-ww/2,-18,ww/2,18,18),FF(cf,a)); txt(c,t,0,8,22,ct,'Bold',.5,a); c.restore(); xx+=ww+8
def kanban(Q,q,q0,q1,y=130):
    if not q0<=q<q1: return
    k=salta(q-q0,1.,.36,.46); W=960; x=60; A=600
    def fn(c):
        c.save(); c.translate(540,y+A/2); c.scale(k,k); c.translate(-540,-(y+A/2)); g=ret(x,y,x+W,y+A,36); c.drawPath(ret(x+6,y+16,x+W+6,y+A+18,36),bonecos.SOMB(.42,10)); c.drawPath(g,S(13)); c.drawPath(g,FF('#F5F7FC')); c.save(); c.clipPath(g,doAntiAlias=True)
        c.drawPath(ret(x,y,x+W,y+104),FF('#14203F')); logo(c,'wavoo-logo-branco.png',x+36,y+30,170); txt(c,'Kanban · Matrículas 2027',x+W-36,y+66,32,'#DCE6FF','SemiBold',1.)
        cw=(W-60)/3
        for i,(nm,cr) in enumerate(COLS):
            cx=x+20+i*(cw+10); destaque=(i==1 and 1057<=q) or (q>=882 and q<905 and i==1)
            c.drawPath(ret(cx,y+124,cx+cw,y+A-20,22),FF('#FFF6DA' if destaque else '#E9EEF8')); c.drawPath(ret(cx,y+124,cx+cw,y+132,4),FF(cr)); txt(c,nm,cx+18,y+178,28,'#1B2333','Bold')
            if destaque: c.drawPath(ret(cx,y+124,cx+cw,y+A-20,22),S(5,'#F2A81E'))
        # outros cards ilustrativos
        for qe,col,lin,nome,s,cor in ((806,0,1,'Marcos','Turma adulto, noite','#2563EB'),(820,2,0,'Júlia','Turma teens, manhã','#C8286A'),(834,2,1,'Rafael','Turma kids, tarde','#F08A24')):
            a=float(np.clip((q-qe)/8.,0,1))
            if a>0: _card(c,x+30+col*(cw+10),y+200+lin*215+(1-a)*30,cw-20,nome,s,cor,a)
        # o card da Patrícia: nasce em Novo contato e vai para Decidindo
        a=float(np.clip((q-829)/8.,0,1))
        if a>0:
            m=float(np.clip((q-1002)/14.,0,1)); m=m*m*(3-2*m); col=m; lin=0
            ch=[('Etapa: '+('Decidindo' if m>.5 else 'Novo contato'),'#FFE8A8','#7A5200',salta(q-882,1.,.4,.6) if q>=882 else 0),('Valor','#DFF5E6','#137A42',salta(q-905,1.,.4,.6) if q>=905 else 0),('Resp.: Sônia','#DCE6FF','#2546A8',salta(q-925,1.,.4,.6) if q>=925 else 0)]
            br=.6+.4*math.sin(q*.25) if q>=1057 else (.8 if q<870 else 0)
            _card(c,x+30+col*(cw+10),y+200+lin*215+(1-a)*30,cw-20,'Patrícia','Matrícula do Pedro',
                  '#2E9E6E',a,ch,br)
            if q>=1064:   # Sônia vê quem espera retorno
                kk=salta(q-1064,1.,.4,.6); px=x+30+(cw+10)+(cw-20)/2; c.save(); c.translate(px,y+430); c.scale(kk,kk); c.drawPath(ret(-150,-26,150,26,26),FF('#F2A81E')); txt(c,'Espera retorno',0,10,28,'#FFFFFF','Bold',.5); c.restore()
        c.restore(); c.restore()
    Q.pinta(fn,alfa=min(1,(q1-q)/5))
# ------------------------------------------------------------ poses
REPOUSO=dict(E=(-.42,.9),D=(.42,.9)); FONE=dict(D=(.16,.48,-.32),E=(-.18,.46,-.34),fr=6,cab=5)
fD=fone(mao='D',ang=-8)
def cel(q0,q1=9999): return lambda c,s,q: fD(c,s,q) if q0<=q<q1 else None
# A : janeiro, fachada com a faixa de matrículas; a Sônia espera na porta
@uma
def _A():
    K={0:dict(REPOUSO,r=10),30:dict(E=(-.62,.25,.30),D=(.62,.25,.30),cab=6),70:dict(REPOUSO,cab=-4),92:dict(D=(.70,.15,.50),cab=-6,ramp=4),126:dict(FONE,cab=6)}
    return Ator2('sonia',[(0,(.25,.55)),(162,(.25,.55))],K,[(0,'calmo'),(28,'duvida'),(90,'esperto'),(124,'triste')],0,162,U=.62,sem=4,frente=cel(124),olhar=[(0,(-1.8,-4.4,1.2)),(124,None)])
def A(Q,q):
    pinta(Q,q,[_A()])
    if q<150:
        k=salta(q-4,.9,.42,.55); a=min(1,(150-q)/5)
        def g(c):
            if q>=12: selo(c,420,330,-5,salta(q-12,1.,.45,.6),'JANEIRO: MATRÍCULAS','#2563EB',380,56)
            if q>=86:
                c.save(); c.translate(540,520); c.scale(salta(q-86,.9,.42,.55),salta(q-86,.9,.42,.55)); c.translate(-540,-520); r=ret(90,440,990,600,40); c.drawPath(ret(95,452,995,614,40),bonecos.SOMB(.40,9)); c.drawPath(r,S(11)); c.drawPath(r,FF('#FFFFFF')); zap(c,178,520,44); txt(c,'Patrícia',248,505,42,p='Bold'); txt(c,'Quanto é a matrícula do Pedro?',248,560,34,'#5E6A7E','Medium'); txt(c,'12/12',960,502,30,'#8A94A6','Bold',1.); c.restore()
            if q>=118: selo(c,690,720,5,salta(q-118,1.,.45,.6),'DEZEMBRO','#E8322E',230,58)
        Q.pinta(g,alfa=a)
# B : sala de aula, a Sônia na lousa
@uma
def _B():
    K={142:dict(D=(.72,.35,.40),E=(-.42,.9),r=-20,cab=-4),172:dict(D=(.70,.45,.30),cab=6,r=-10),196:dict(E=(-.62,.25,.30),D=(.62,.25,.30),r=0,cab=-6),220:dict(REPOUSO,cab=4)}
    return Ator2('sonia',[(142,(.95,3.05)),(238,(.95,3.05))],K,[(142,'feliz'),(184,'sorri'),(206,'orgulho')],142,238,U=.62,sem=5)
def B(Q,q):
    pinta(Q,q,[_B()]); hora2(Q,q,150,232,'12/12 · 15:40')
    if 178<=q<232: Q.pinta(lambda c:selo(c,540,380,-4,salta(q-178,1.,.45,.6),'ESCOLA DE INGLÊS','#2563EB',330,58),alfa=min(1,(232-q)/4))
# C : cozinha da Patrícia; o Pedro desenha na mesa
@uma
def _C():
    K={218:dict(FONE,r=-14),262:dict(FONE,cab=-4),300:dict(E=(-.60,.22,.36),cab=6,ramp=4),318:dict(FONE,cab=4)}
    return Ator2('patricia',[(218,(.35,1.75)),(338,(.35,1.75))],K,[(218,'calmo'),(262,'duvida'),(300,'sorri')],218,338,U=.60,sem=6,frente=cel(218))
@uma
def _C2():
    K={218:dict(E=(-.42,.9),D=(.55,.35,.10),r=40,cab=10,fr=6),270:dict(D=(.62,.20,.40),cab=-6,ramp=4),300:dict(E=(-.42,.9),D=(.55,.35,.10),cab=10,fr=6)}
    return Ator2('pedro',[(218,(-1.55,.55)),(338,(-1.55,.55))],K,[(218,'feliz'),(268,'sorri')],218,338,U=.44,sem=7)
def C(Q,q):
    pinta(Q,q,[_C(),_C2()]); hora2(Q,q,232,322,'12/12 · 19:20'); wa(Q,q,[(279,'Oi! Quanto é a matrícula do Pedro pra 2027?','19:20',True)],'Inglês da Sônia',268,323)
# D : recepção em dezembro: a Sônia responde e a Patrícia vai ver com o marido
@uma
def _D():
    K={318:dict(FONE,r=8),352:dict(FONE,cab=-4),393:dict(E=(-.42,.9),D=(.16,.48,-.32),cab=6),420:dict(D=(.70,.15,.50),E=(-.42,.9),cab=-5,ramp=4)}
    return Ator2('sonia',[(318,(-.05,1.86)),(450,(-.05,1.86))],K,[(318,'feliz'),(360,'sorri'),(400,'calmo'),(420,'feliz')],318,450,U=.62,sem=8,frente=cel(318))
def D(Q,q):
    pinta(Q,q,[_D()]); hora2(Q,q,326,436,'12/12 · 19:24')
    wa(Q,q,[(330,'Oi! Quanto é a matrícula do Pedro pra 2027?','19:20',False),(352,'Oi, Patrícia! Te mandei os valores e os horários da turma kids.','19:24',True),(400,'Vou ver com meu marido.','19:31',False)],'Patrícia',330,437)
# E : noite de Natal, escola fechada. Chegam mensagens e a da Patrícia desce na lista
BASE=[('Patrícia','Vou ver com meu marido.','#2E9E6E','12/12',0),('Marcos','Obrigado!','#2563EB','11/12',0),('Júlia','Combinado então','#C8286A','10/12',0),('Rafael','Até amanhã!','#F08A24','09/12',0),('Carol','Boa tarde!','#8450C8','08/12',0)]
CHEGA=[(463,'Lúcia','Feliz Natal, profe!','#E8322E','24/12'),(478,'Grupo Kids','Boas festas!','#2E9E6E','24/12'),(492,'André','Vocês voltam quando?','#2563EB','26/12'),(506,'Bia','Feliz Natal!','#C8286A','25/12'),(516,'Teens Manhã','Fotos da festa','#F08A24','27/12'),(526,'Fornecedor','Boleto de janeiro','#8450C8','29/12'),(536,'Dona Célia','Feliz Ano-Novo!','#E8B83A','31/12'),(543,'Turma Adulto','Feliz 2027!','#2563EB','31/12'),(550,'Pais 3º ano','Que horas abre?','#2E9E6E','31/12'),(556,'Léo','Oi!','#E8322E','31/12')]
def E(Q,q):
    lista(Q,q,442,(.30,.20,.15),BASE,CHEGA,'Conversas',0,571,destaque=0,esc=1.25)
    hora2(Q,q,446,500,'24/12 · 22:00'); hora2(Q,q,500,566,'31/12 · 23:59')
# F : sala vazia nas férias, ninguém perguntou de novo
@uma
def _F():
    K={552:dict(FONE,r=-20,cab=6),590:dict(FONE,cab=10,fr=8),612:dict(E=(-.42,.9),D=(.16,.48,-.32),cab=12,fr=10)}
    return Ator2('sonia',[(552,(.95,2.25)),(630,(.95,2.25))],K,[(552,'duvida'),(586,'triste')],552,630,U=.62,sem=9,frente=cel(552))
def F(Q,q):
    pinta(Q,q,[_F()]); hora2(Q,q,560,622,'20/01 · 10:00')
    if q>=566: Q.pinta(lambda c:cartao(c,260,salta(q-566,1.,.38,.5),'P','#2E9E6E','Patrícia · última mensagem, 12/12','Vou ver com meu marido.'),alfa=min(1,(623-q)/4) if q<623 else 0)
# G : outra escola, em fevereiro: o Pedro entra pelo portão; a mãe acena
@uma
def _G():
    K={610:dict(REPOUSO,r=170),640:dict(E=(-.42,.9),D=(.70,.15,.50),r=150,ramp=4),700:dict(REPOUSO,r=180)}
    return Ator2('pedro',[(610,(.20,-.70)),(700,(.25,1.10)),(762,(.25,1.80))],K,[(610,'feliz')],610,762,U=.44,sem=3)
@uma
def _G2():
    K={610:dict(REPOUSO,r=20),650:dict(D=(.72,.15,.50),r=10,ramp=4),666:dict(D=(.52,.05,.60),ramp=4),680:dict(D=(.74,.05,.55),ramp=4),700:dict(D=(.52,.05,.60),ramp=4),720:dict(REPOUSO,r=-10,cab=-4)}
    return Ator2('patricia',[(610,(-.75,-.85)),(762,(-.75,-.85))],K,[(610,'feliz'),(660,'sorri')],610,762,U=.60,sem=2)
def G(Q,q):
    pinta(Q,q,[_G2(),_G()]); hora2(Q,q,624,750,'03/02 · 07:30')
    if 712<=q<752: Q.pinta(lambda c:selo(c,540,400,-4,salta(q-712,1.,.45,.6),'EM OUTRA ESCOLA','#E8322E',330,60),alfa=min(1,(752-q)/4))
# H : a virada, na recepção, com o Kanban do WavooAI
@uma
def _H():
    K={742:dict(REPOUSO,r=-6),772:dict(D=(.72,.15,.48),cab=-6,ramp=4),840:dict(D=(.40,.50,-.05),cab=5),930:dict(D=(.70,.15,.50),cab=-5,ramp=4),1002:dict(E=(-.62,.2,.32),D=(.62,.2,.32),cab=4),1064:dict(FONE,cab=6),1095:dict(REPOUSO,cab=-4)}
    return Ator2('sonia',[(742,(-.05,1.86)),(1118,(-.05,1.86))],K,[(742,'calmo'),(772,'esperto'),(840,'sorri'),(1002,'feliz'),(1060,'esperto')],742,1118,U=.62,sem=9,frente=cel(1064),olhar=[(742,None),(776,(.2,-.6,2.3)),(1060,None)])
def H(Q,q): pinta(Q,q,[_H()]); kanban(Q,q,770,1104)
# I : fachada, a Sônia acena; fecho
@uma
def _I():
    K={1098:dict(E=(-.42,.9),D=(.60,.30,.05),r=10),1120:dict(D=(.74,.05,.55),r=4,cab=-6,ramp=5),1136:dict(D=(.52,.05,.60),ramp=5),1152:dict(D=(.74,.05,.55),ramp=5),1172:dict(D=(.70,.10,.45),E=(-.70,.10,.45),pula=.10,ramp=4),1184:dict(pula=0),1200:dict(D=(.74,.05,.55),E=(-.42,.9),cab=-5,ramp=5),1218:dict(D=(.52,.05,.60),ramp=5)}
    return Ator2('sonia',[(1098,(-1.15,.45)),(1238,(-1.15,.45))],K,[(1098,'sorri'),(1120,'feliz'),(1172,'orgulho'),(1200,'feliz')],1098,1238,U=.62,sem=3)
def I(Q,q):
    pinta(Q,q,[_I()]); confete(Q,q,1172,(.35,.2,1.5),60,(2.6,1.6),2.0,4,100); fecho(Q,q,1115,('NINGUÉM SOME','DO QUADRO.'),'NEM EM DEZEMBRO.',1141,1175,t1=88,t2=80)
