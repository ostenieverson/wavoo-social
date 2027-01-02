# cena2d.py : "Saturday Night" (used car dealer, Orlando). Personagens ilustrativos
from en2d import *
import plano
EL['ray']=pessoa('#6A4A2E','#46301C',AZUL,h=.95,saia=0,coque=0,w=(.26,.35)); EL['ray'].bigode=('#46301C',1.,'bigode')
EL['ashley']=pessoa('#C8702E','#98501C',VERD,h=.97,saia=0,coque=1,w=(.21,.32))
EL['vend']=pessoa('#1E1410','#0E0806',VERM,h=.96,saia=0,coque=0,w=(.25,.34))
Q1='Hi! Is the white SUV still available?'
# A : o Ray dorme; o celular acende no criado-mudo
@uma
def _A(): return Ator2('ray',[(0,(-1.25,.9))],{0:dict(REPOUSO)},[(0,dict(o='dorme',b='o',s=(-.01,-2)))],0,101,U=.60,sem=1)
def A(Q,q):
    cabeca(Q,q,_A(),(-1.26,.80,1.00),.60,-76); pisca(Q,q,(-1.33,-.10,.66),2,92); hora2(Q,q,0,92,'SAT · 10:04 PM',265)
    avisos(Q,q,[(18,'Ashley',Q1,'10:04 PM','Messenger')],92,y=290)
    if 66<=q<94:
        p,z,f=proj(q,(-1.05,.8,1.35)); Q.pinta(lambda c:[letra(c,'Z',float(p[0])+60+i*62,float(p[1])-40-i*66-((q-66)*1.2),(44,62,84)[i],'#DCE6FF') for i in range(3) if q>=66+i*6],alfa=min(1,(94-q)/5))
# B : pátio fechado
def B(Q,q): hora2(Q,q,98,196,'SAT · 10:04 PM',265)
# C : ponto de ônibus
@uma
def _C():
    K={186:dict(REPOUSO,r=-14),210:dict(E=(-.50,.35,.20),D=(.42,.9),cab=8),232:dict(FONE,cab=6),286:dict(FONE,cab=2),318:dict(E=(-.42,.9),D=(.16,.48,-.32),cab=-4)}
    return Ator2('ashley',[(186,(.15,1.2,.14)),(346,(.15,1.2,.14))],K,[(186,'cansado'),(228,'esperto'),(284,'sorri'),(330,'duvida')],186,346,U=.62,sem=4,frente=cel(232))
def C(Q,q):
    pinta(Q,q,[_C()]); hora2(Q,q,200,339,'SAT · 10:04 PM',265)
    if 204<=q<252: selos(Q,q,[(229,540,330,-3,'NEEDS IT BY MONDAY','#1E5AC8',400,60)],252)
    chat(Q,q,[(286,Q1,'10:04 PM',True)],"Ray's Used Cars",256,340,canal='Messenger')
# D : escritório vazio
def D(Q,q): pisca(Q,q,(-.55,.85,.88),332,384); hora2(Q,q,340,382,'SAT · 10:31 PM',265); selos(Q,q,[(350,540,330,-4,'NO REPLY','#E8322E',250,70)],382)
# E : a outra loja responde
@uma
def _E():
    K={370:dict(FONE,r=12),423:dict(FONE,cab=-4),446:dict(E=(-.72,.10,.45),D=(.16,.48,-.32),cab=-5,ramp=4),464:dict(FONE,cab=2)}
    return Ator2('vend',[(370,(.1,2.1)),(482,(.1,2.1))],K,[(370,'esperto'),(420,'feliz')],370,482,U=.62,sem=6,frente=cel())
def E(Q,q):
    pinta(Q,q,[_E()]); hora2(Q,q,384,474,'SAT · 10:40 PM',265)
    chat(Q,q,[(396,Q1.replace('the white SUV','the yellow SUV'),'10:40 PM',False),(446,'It is! Want to drive it tomorrow?','10:41 PM',True)],'Ashley',390,474,canal='Messenger')
# F : segunda de manhã, tarde demais
@uma
def _F():
    K={464:dict(D=(.42,.9),E=(-.42,.9),r=-22),486:dict(FONE,cab=6),538:dict(FONE,cab=-4),560:dict(E=(-.62,.15,.45),D=(.16,.48,-.32),cab=-6,ramp=4),583:dict(FONE,cab=12,fr=10),592:dict(E=(-.42,.9),D=(.16,.48,-.32),cab=14,fr=12)}
    return Ator2('ray',[(464,(-1.45,-.3)),(612,(-1.45,-.3))],K,[(464,'sorri'),(538,'feliz'),(583,'susto'),(596,'triste')],464,612,U=.62,sem=3,frente=cel(486))
def F(Q,q):
    pinta(Q,q,[_F()]); hora2(Q,q,480,605,'MON · 9:02 AM',265)
    chat(Q,q,[(488,Q1,'Sat 10:04 PM',False),(538,'Yes! Come on by!','9:02 AM',True),(580,'Thanks, already bought one.','9:03 AM',False)],'Ashley',486,605,canal='Messenger')
# G : a Ashley passa dirigindo o SUV da outra loja; o Ray olha da calçada
@uma
def _G():
    K={594:dict(REPOUSO,r=6),640:dict(E=(-.42,.9),D=(.30,.02,.20),cab=-6),664:dict(REPOUSO,cab=10,fr=8)}
    return Ator2('ray',[(594,(1.0,.85,.14)),(704,(1.0,.85,.14))],K,[(594,'duvida'),(636,'susto'),(660,'triste')],594,704,U=.62,sem=5,olhar=[(594,lambda q:(*plano.pista(q)[:2],1.3))])
@uma
def _G2(): return Ator2('ashley',[(594,(0,-2.8))],{594:dict(REPOUSO,r=-8)},[(594,'feliz')],594,704,U=.50,sem=8)
JAN=[(-.84,-.23),(.33,-.23),(.60,.23),(-.25,.23)]   # janela do motorista
def G(Q,q):
    pinta(Q,q,[_G()]); x,y,z=plano.pista(q); cabeca(Q,q,_G2(),(x-.05,y-.93,1.40),.50,0,JAN)
    hora2(Q,q,608,697,'MON · 9:15 AM',265); selos(Q,q,[(651,540,330,-4,"ANOTHER DEALER'S SUV",'#E8322E',440,58)],697)
# H : preço certo, resposta atrasada
@uma
def _H():
    K={686:dict(REPOUSO,r=24),712:dict(D=(.66,.30,.25),E=(-.42,.9),cab=-5,ramp=5),748:dict(E=(-.16,.02,.42),D=(.42,.9),cab=12,fr=8),772:dict(E=(-.10,.00,.44),cab=15,fr=8)}
    return Ator2('ray',[(686,(1.30,.25)),(796,(1.30,.25))],K,[(686,'duvida'),(712,'esperto'),(748,'triste'),(772,'cansado')],686,796,U=.62,sem=7)
def H(Q,q): pinta(Q,q,[_H()]); selos(Q,q,[(713,540,285,-3,'PRICE: GREAT','#2E9E6E',330,66),(759,540,455,3,'RESPONSE: 35 HOURS','#E8322E',440,64)],789)
# I : sábado à noite de novo, agora com a Nexus AI
def espatula(c,s,q):
    x,y=s.J['D']; x,y=float(x),float(y); dx,dy=.34,.16+.05*math.sin(q*.3); c.drawLine(x,y,x+dx,y+dy,S(.060)); c.drawLine(x,y,x+dx,y+dy,S(.034,'#C8D0DC')); g=pol([(x+dx-.02,y+dy-.06),(x+dx+.20,y+dy+.02),(x+dx+.17,y+dy+.12),(x+dx-.04,y+dy+.05)]); c.drawPath(g,S(.034)); c.drawPath(g,FF('#C8D0DC'))
@uma
def _I():
    K={778:dict(D=(.50,.66,.05),E=(-.42,.9),r=14,cab=6),820:dict(D=(.54,.56,.05),cab=3),850:dict(D=(.50,.66,.05),cab=7),890:dict(D=(.54,.56,.05),cab=3),930:dict(D=(.50,.66,.05),cab=5),948:dict(FONE,cab=6),972:dict(FONE,cab=-3)}
    return Ator2('ray',[(778,(.30,.55,.1)),(994,(.30,.55,.1))],K,[(778,'sorri'),(850,'feliz'),(948,'esperto'),(962,'feliz')],778,994,U=.62,sem=9,frente=lambda c,s,q:espatula(c,s,q) if q<946 else fD(c,s,q))
def I(Q,q):
    pinta(Q,q,[_I()])
    painel(Q,q,796,987,'SAT · 10:04 PM',[(806,'Ashley','Is the white SUV available?','#2E9E6E','Messenger','New'),(851,'Nexus AI','Hi! Want to come see it?','#6A3CE8','Replied','Right away'),(940,'Ashley','Wants to see the SUV','#2E9E6E','Handed to','Ray')],'Nexus AI: Scale and Elite plans',y=130)
# J : segunda com aperto de mão
def _mao(l,r0,r1): return {976:dict(REPOUSO,r=r0),1008:dict({l:(.02,.46,-.66)},r=r1,cab=-3,ramp=6),1039:dict({l:(.02,.40,-.66)},ramp=4),1047:dict({l:(.02,.52,-.66)},ramp=3),1055:dict({l:(.02,.40,-.66)},ramp=3),1063:dict({l:(.02,.52,-.66)},ramp=3),1073:dict({l:(.02,.46,-.66)},ramp=3)}
@uma
def _J1(): return Ator2('ray',[(976,(-.40,-.2)),(1100,(-.40,-.2))],_mao('D',40,58),[(976,'sorri'),(1032,'feliz')],976,1100,U=.62,sem=2)
@uma
def _J2(): return Ator2('ashley',[(976,(.40,-.2)),(1100,(.40,-.2))],_mao('E',-40,-58),[(976,'sorri'),(1032,'feliz')],976,1100,U=.60,sem=3)
def J(Q,q): pinta(Q,q,[_J1(),_J2()]); hora2(Q,q,992,1093,'MON · 9:02 AM',265); selos(Q,q,[(1042,540,330,-4,'DEAL TIME','#2E9E6E',260,70)],1093)
# K : fecho
@uma
def _K():
    K={1082:dict(REPOUSO,r=8),1095:dict(D=(.74,.05,.55),cab=-6,ramp=5),1108:dict(D=(.52,.05,.60),ramp=5),1120:dict(D=(.74,.05,.55),ramp=5),1139:dict(D=(.70,.10,.45),E=(-.70,.10,.45),pula=.10,ramp=4),1151:dict(pula=0),1166:dict(D=(.74,.05,.55),E=(-.42,.9),cab=-5,ramp=5),1184:dict(D=(.52,.05,.60),ramp=5)}
    return Ator2('ray',[(1082,(-1.15,-1.2)),(1199,(-1.15,-1.2))],K,[(1082,'sorri'),(1095,'feliz'),(1139,'orgulho'),(1166,'feliz')],1082,1199,U=.62,sem=3)
def K(Q,q): pinta(Q,q,[_K()]); confete(Q,q,1139,(.2,-.6,1.5),60,(2.6,1.6),2.0,4,100); fecho(Q,q,1095,('SPEED','SELLS CARS.'),'EVEN ON SATURDAY NIGHT.',1117,1139,t1=104,t2=76,segue='Follow @wavoo.ai')
