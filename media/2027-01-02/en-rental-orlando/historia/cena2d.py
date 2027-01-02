# cena2d.py : "The Empty Minivan" (car rental, Orlando). Personagens ilustrativos
from en2d import *
import plano
GORRO=('#E8322E','#A81E22')
EL['sofia']=pessoa('#3A2216','#22120A',TEAL,h=.97,saia=0,coque=1,w=(.21,.32))
EL['mike']=pessoa('#C89A4A','#96702E',TEAL,h=.95,saia=0,coque=0,w=(.25,.34))
EL['jay']=pessoa('#1E1410','#0E0806',TEAL,h=.95,saia=0,coque=0,w=(.24,.33))
EL['dad']=pessoa('#5A3A22','#3A2414',VERM,h=.97,saia=0,coque=0,w=(.26,.35))
EL['mom']=pessoa('#E0B050','#B08430',ROXO,h=.96,saia=0,coque=1,w=(.21,.32))
EL['kid1']=pessoa('#8A5A30','#5E3C1E',LARA,h=.72,saia=0,coque=0,w=(.21,.28))
EL['kid2']=pessoa('#E0B050','#B08430',ROSA,h=.70,saia=1,coque=1,w=(.19,.28))
EL['kid3']=pessoa('#5A3A22','#3A2414',VERD,h=.66,saia=0,coque=0,w=(.19,.26))
EL['cl2']=pessoa('#2A1A12','#160C08',AMAR,h=.96,saia=0,coque=1,w=(.21,.32))
EL['cli']=pessoa('#A8A2AA','#7E7882',AZUL,h=.96,saia=0,coque=0,w=(.25,.34))
QM='Hi! Do you have a minivan for Friday? And a car seat?'
ACENO=lambda q0,q1,e='D',r=0: {k:dict({e:(.74,.05,.55) if i%2==0 else (.52,.05,.60)},ramp=5,**({'r':r} if i==0 else {})) for i,k in enumerate(range(q0,q1,12))}
def familia(q0,q1,x,y,caras,sem=1,fn=None,pos=None,z=0.):
    """pai, mãe e três filhos lado a lado. fn(nome,i) -> chaves K"""
    P=pos or ((-.62,.1,.62),(.02,.18,.60),(-.30,-.38,.46),(.36,-.34,.44),(.72,-.10,.40)); N=('dad','mom','kid1','kid2','kid3')
    return [Ator2(n,[(q0,(x+a,y+b,z)),(q1,(x+a,y+b,z))],fn(n,i) if fn else {q0:dict(REPOUSO,r=0)},[(a_+i*2 if a_>q0 else a_,c) for a_,c in caras],q0,q1,U=u,sem=sem+i) for i,(n,(a,b,u)) in enumerate(zip(N,P))]
# A : a van parada
def A(Q,q): hora2(Q,q,8,68,'FRI · 9:00 AM',255); selos(Q,q,[(36,540,330,-4,'EMPTY','#E8322E',190,74)],68)
# B : a família na neve
@uma
def _B():
    def f(n,i): return {58:dict(E=(-.14,.46,-.34),D=(.14,.52,-.34),r=(10,-6,8,-6,-14)[i],cab=4),90+i*3:dict(E=(-.14,.42,-.34),D=(.14,.48,-.34),cab=-4)} if n!='mom' else {58:dict(FONE,cab=6),96:dict(FONE,cab=-2)}
    F=familia(58,134,.1,1.0,[(58,'cansado'),(92,'sorri')],3,f); F[1].frente=cel(); return F
def B(Q,q): pinta(Q,q,_B()); petalas(Q,q,(-4,4,-2,3,0,4.5),34,5,('#FFFFFF','#F4F8FF','#E8F0FF')); selos(Q,q,[(78,540,300,-3,'FAMILY OF 5','#2563EB',290,66)],128)
# C : fachada
@uma
def _C(): return Ator2('sofia',[(116,(-1.55,1.1,.14)),(218,(-1.55,1.1,.14))],{116:dict(REPOUSO,r=10),**ACENO(134,200,'D',8)},[(116,'sorri'),(140,'feliz')],116,218,U=.62,sem=2)
def C(Q,q): pinta(Q,q,[_C()]); selos(Q,q,[(178,540,250,-3,'ORLANDO, FL','#14928A',290,66)],211)
# D : balcão cheio
@uma
def _D1(): return Ator2('sofia',[(200,(.0,1.75)),(254,(.0,1.75))],{200:dict(D=(.34,.48,-.30),E=(-.30,.48,-.30),r=-10,cab=4),222:dict(D=(.40,.34,-.20),cab=-4),236:dict(D=(.34,.48,-.30),cab=6)},[(200,'sorri'),(226,'fala')],200,254,U=.62,sem=3)
@uma
def _D2(): return [Ator2('cli',[(200,(.62,.05)),(254,(.62,.05))],{200:dict(E=(-.42,.9),D=(.30,.50,-.30),r=-155)},[(200,'sorri')],200,254,U=.62,sem=4),Ator2('cl2',[(200,(1.45,-.25)),(254,(1.45,-.25))],{200:dict(REPOUSO,r=-140)},[(200,'sorri')],200,254,U=.60,sem=5)]
def D(Q,q): pinta(Q,q,[_D1()]+_D2()); selos(Q,q,[(224,540,300,-3,'CHECK-IN RUSH','#E88A1E',330,64)],248)
# E : lavagem
def esguicho(c,s,q):
    x,y=(float(v) for v in s.J['D']); c.drawLine(x,y,x+.20,y-.04,S(.085)); c.drawLine(x,y,x+.20,y-.04,S(.055,'#FFC62E'))
    for i in range(14): t=((q*.11+i/14.)%1); c.drawPath(el(x+.24+t*1.05,y-.05+(.05*i%.13-.06)*t*2+.30*t*t,.045*(1+t),.045*(1+t)),FF('#8AD4FF',.95*(1-t*.5)))
@uma
def _E(): return [Ator2('jay',[(236,(-1.55,.55)),(294,(-1.55,.55))],{236:dict(D=(.52,.50,-.25),E=(.20,.56,-.25),r=40,cab=4),258:dict(D=(.52,.42,-.25),cab=2),276:dict(D=(.52,.52,-.25),cab=5)},[(236,'foco'),(262,'feliz')],236,294,U=.62,sem=6,frente=esguicho),
    Ator2('mike',[(236,(1.45,.75)),(294,(1.45,.75))],{236:dict(E=(-.50,.35,-.30),D=(.42,.9),r=150),248:dict(E=(-.35,.25,-.30)),260:dict(E=(-.55,.40,-.30)),272:dict(E=(-.35,.25,-.30)),284:dict(E=(-.55,.40,-.30))},[(236,'foco')],236,294,U=.62,sem=7)]
def E(Q,q): pinta(Q,q,_E())
# F : o celular sozinho no balcão, as mensagens empilham
@uma
def _F(): return Ator2('sofia',[(276,(.55,2.05)),(430,(.55,2.05))],{276:dict(E=(-.42,.9),D=(.42,.9),r=40,cab=4),330:dict(r=52,cab=-4),380:dict(r=40,cab=6)},[(276,'esperto'),(350,'cansado')],276,430,U=.62,sem=8)
def F(Q,q):
    pinta(Q,q,[_F()]); pisca(Q,q,(-.62,.92,1.06),290,424,'#25B864')
    avisos(Q,q,[(300,'Carter Family','Do you have a minivan for Friday?','2:14 PM','WhatsApp'),(353,'Lucas','Airport pickup at 6 AM?','2:15 PM','WhatsApp'),(376,'emily.travels','How much for a week?','2:16 PM','Instagram'),(404,'Dan','Any SUVs this weekend?','2:17 PM','Messenger')],424,y=250)
# G : a família pergunta
@uma
def _G():
    def f(n,i):
        if n=='mom': return {412:dict(FONE,cab=6,r=-10),524:dict(FONE,cab=2),573:dict(FONE,cab=-4)}
        K={412:dict(REPOUSO,r=(12,0,8,-8,-14)[i],cab=(4,0,-4,4,-4)[i])}
        for k,q in enumerate((459+i*3,491+i*3)): K[q]=dict(E=(-.66,.10,.45),D=(.66,.10,.45),pula=.10+.04*(i>1),ramp=4); K[q+9]=dict(pula=0,ramp=4); K[q+18]=dict(REPOUSO)
        return K
    F=familia(412,614,.35,.9,[(412,'sorri'),(456,'feliz'),(520,'sorri'),(573,'feliz')],11,f); F[1].frente=cel(); return F
def G(Q,q):
    pinta(Q,q,_G()); petalas(Q,q,(-4,4,-2,3,0,4.5),30,5,('#FFFFFF','#F4F8FF','#E8F0FF')); hora2(Q,q,426,607,'TUE · 2:14 PM',255)
    if q<514: selos(Q,q,[(447,540,330,-3,'LANDING FRIDAY','#2563EB',350,66)],514)
    chat(Q,q,[(537,QM,'2:14 PM',True)],'Sofia Car Rental',516,607)
# H : todos viram, ninguém respondeu
@uma
def _H():
    def k(r,q): return {596:dict(REPOUSO,r=r),q:dict(FONE,cab=6),664:dict(FONE,cab=2),690:dict(E=(-.42,.9),D=(.16,.48,-.32),cab=-5),725:dict(D=(.42,.9),E=(-.42,.9),cab=0),740:dict(r=r*-1.2,cab=6)}
    return [Ator2('mike',[(596,(-1.02,.75)),(762,(-1.02,.75))],k(14,606),[(596,'calmo'),(642,'duvida'),(690,'sorri'),(730,'susto')],596,762,U=.62,sem=1,frente=cel(604,722)),
        Ator2('sofia',[(596,(.02,1.95)),(762,(.02,1.95))],k(0.1,610),[(596,'calmo'),(646,'duvida'),(692,'sorri'),(734,'susto')],596,762,U=.62,sem=2,frente=cel(608,722)),
        Ator2('jay',[(596,(1.02,.75)),(762,(1.02,.75))],k(-14,614),[(596,'calmo'),(650,'duvida'),(694,'sorri'),(732,'susto')],596,762,U=.62,sem=3,frente=cel(612,722))]
def H(Q,q):
    pinta(Q,q,_H())
    chat(Q,q,[(612,QM,'2:14 PM',False)],'Carter Family',606,664)
    if 666<=q<724:
        def g(c):
            for i,(qe,P,t_) in enumerate(((668,(-1.02,.75,1.95),'Sofia has it'),(678,(.02,1.95,2.02),'Mike has it'),(688,(1.02,.75,1.95),'Mike has it'))):
                if q>=qe: p,z,f=proj(q,P); nuvem(c,float(np.clip(p[0],235,870)),(620,420,620)[i],salta(q-qe,1.,.42,.55),t_,42,150)
        Q.pinta(g,alfa=min(1,(724-q)/4))
    selos(Q,q,[(728,540,360,-4,'NOBODY REPLIED','#E8322E',400,70)],756)
# I : a família fecha com outra
@uma
def _I():
    def f(n,i): return {744:dict(REPOUSO,r=(20,10,10,0,-6)[i]),768+i*2:dict(E=(-.42,.9),D=(.70,.10,.45),ramp=4,cab=-4),784+i*2:dict(REPOUSO)}
    return familia(744,820,-1.15,.2,[(744,'feliz')],21,f,z=0.)
def I(Q,q): pinta(Q,q,_I()); hora2(Q,q,760,814,'FRI · 11:20 AM',265); selos(Q,q,[(780,540,330,-4,'BOOKED ELSEWHERE','#E8322E',420,62)],814)
# J : o fim de semana inteiro parada
def J(Q,q):
    relogio(Q,q,[(818,'FRI · 6:00 PM'),(842,'SAT · 6:00 PM'),(862,'SUN · 6:00 PM')],900,255); selos(Q,q,[(850,540,330,-4,'$0 THIS WEEKEND','#E8322E',400,64)],900)
# K : a virada no balcão
@uma
def _K():
    a=Ator2('sofia',[(888,(-.35,.30)),(1118,(-.35,.30))],{888:dict(REPOUSO,r=12),939:dict(E=(-.42,.9),D=(.60,.20,.35),cab=-4,ramp=5),985:dict(REPOUSO),1008:dict(D=(.66,.38,.20),r=36,cab=-3,ramp=5),1036:dict(REPOUSO,r=10),1062:dict(E=(-.50,.36,.20),D=(.50,.36,.20),cab=6),1090:dict(REPOUSO,cab=-4)},[(888,'sorri'),(939,'feliz'),(1008,'esperto'),(1058,'orgulho'),(1092,'feliz')],888,1118,U=.62,sem=5)
    b=Ator2('mike',[(888,(.60,.35)),(1118,(.60,.35))],{888:dict(REPOUSO,r=-12),1006:dict(r=-24,cab=4),1020:dict(FONE,r=-6,cab=5),1052:dict(FONE,cab=-3),1092:dict(E=(-.42,.9),D=(.66,.08,.45),cab=-5,ramp=4)},[(888,'sorri'),(1020,'esperto'),(1040,'feliz')],888,1118,U=.62,sem=6,frente=cel(1018,1088)); return [a,b]
def K(Q,q):
    pinta(Q,q,_K())
    painel(Q,q,905,1111,'One inbox',[(939,'Carter Family','Minivan + car seat, Friday','#C8286A','WhatsApp','Inbox'),(955,'emily.travels','How much for a week?','#F08A24','Instagram','Inbox'),(973,'Dan','Any SUVs this weekend?','#6A3CE8','Messenger','Inbox'),(1006,'Carter Family','Replied in the same chat','#C8286A','In charge','Mike')],None,y=110)
# L : a família pega a van; fecho
@uma
def _L():
    def f(n,i):
        K={1100:dict(REPOUSO,r=(12,6,6,-4,-10)[i])}
        for k,q in enumerate((1168+i*2,1204+i*3)): K[q]=dict(E=(-.70,.10,.45),D=(.70,.10,.45),pula=.10+.05*(i>1),ramp=4); K[q+10]=dict(pula=0,ramp=4); K[q+22]=dict(REPOUSO)
        return K
    F=familia(1100,1267,.95,-.5,[(1100,'feliz')],31,f)
    F.append(Ator2('sofia',[(1100,(-1.05,-.6)),(1267,(-1.05,-.6))],{1100:dict(REPOUSO,r=14),**ACENO(1116,1160),1168:dict(REPOUSO),**ACENO(1210,1260)},[(1100,'sorri'),(1116,'feliz'),(1170,'orgulho'),(1210,'feliz')],1100,1267,U=.62,sem=9)); return F
def L(Q,q): pinta(Q,q,_L()); confete(Q,q,1204,(.2,-.6,1.5),60,(2.6,1.6),2.0,4,100); fecho(Q,q,1114,("PARKED CARS","DON'T MAKE MONEY."),'FAST REPLIES DO.',1164,1204,t1=88,t2=88,segue='Follow @wavoo.ai')
