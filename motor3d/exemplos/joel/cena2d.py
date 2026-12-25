# cena2d.py : personagens, conversas e efeitos do "te confirmo depois"
from ajuda import *; from ator25 import Ator2, parede, turma; import bonecos, elenco, plano, os
from bonecos import EL, D, terno, simples, vestido, HAT, YH
import plano, bonecos; FF=bonecos.F
H_=os.path.dirname(os.path.abspath(__file__))+'/../../comum'
# ------------------------------------------------------------ elenco
AZ=('#5C9CFF','#2563EB','#1B4CC0','#102E80')
def avental_azul(c,w,h,t,k):
    a,b=w; c.drawPath(ret(-b*1.2,-.35,b*1.2,h*1.2),FF('#F4E8D2',1,gl((-b,0),(b,0),['#FFFFFF','#F4E8D2','#C8B49C'],None)))
    x=t*.6
    if k:
        for s in (-1,1): c.drawLine(s*.13,-.1,-s*.10,.62*h,S(.060)); c.drawLine(s*.13,-.1,-s*.10,.62*h,S(.036,AZ[1]))
        q=pol([(-b*1.2,.60*h),(b*1.2,.60*h),(b*1.2,h*1.2),(-b*1.2,h*1.2)])
    else:
        for s in (-1,1): c.drawLine(x+s*.13,.16*h,x+s*.15,-.1,S(.062)); c.drawLine(x+s*.13,.16*h,x+s*.15,-.1,S(.038,AZ[2]))
        q=pol([(x-.17,.13*h),(x+.17,.13*h),(x+.19,.40*h),(b*1.2,.52*h),(b*1.2,h*1.2),(-b*1.2,h*1.2),(-b*1.2,.52*h),(x-.19,.40*h)])
    c.drawPath(q,FF(AZ[1],1,gl((-b,0),(b,0),list(AZ),[0,.25,.65,1]))); c.drawPath(q,S(.022))
    if not k: g=ret(x-.12,.60*h,x+.12,.80*h,.02); c.drawPath(g,S(.016,AZ[3])); c.drawLine(x-.12,.65*h,x+.12,.65*h,S(.012,AZ[3])); [c.drawPath(el(x+s*.13,.18*h,.020,.020),FF('#FFD23E')) for s in (-1,1)]
EL['joel']=D(cab='#9A949C',cab2='#5E5862',chapeu=None,roupa=avental_azul,w=(.275,.365),h=.96,perna=.12,bigode=('#8C868E',1.12,'morsa'),topo=-.300)
def _coqm(cor):
    return lambda c,p: bonecos.coque(c,p,cor)
HAT['coque']=lambda c,p: bonecos.coque(c,p,p.ccoque or '#6A3A22')
VI=('#F0629A','#C8286A','#A01C54','#640E34')
EL['marta']=D(cab='#6A3A22',cab2='#3E2014',chapeu='coque',roupa=lambda *a:vestido(*a,cor=VI),w=(.225,.335),h=1.0,perna=.10,sino=1,topo=-.285)
def cli(cab,cab2,cor,h=.95,saia=0,topo=-.285,**k): return D(cab=cab,cab2=cab2,chapeu='coque' if saia else None,roupa=(lambda *a:vestido(*a,cor=cor)) if saia else (lambda *a:simples(*a,cor=cor,bolso=False)),w=(.25,.34),h=h,perna=.11,topo=topo,sino=saia,**k)
EL['c1']=cli('#3A2620','#1E1410',('#FFC060','#F08A24','#C86A14','#7A3A08')); EL['c2']=cli('#C88A3A','#8A5A1E',('#B88AE8','#8450C8','#643AA0','#3A1E66'),1.0,1); EL['c3']=cli('#241C22','#120E12',('#6CD0A0','#2E9E6E','#207A54','#104A30'),1.02); EL['c4']=cli('#B8B2BA','#7E7880',('#F8E08A','#E8B83A','#B88A20','#6E4E0C'),.9,1); EL['c5']=cli('#8A4A26','#552A12',('#FF8A7A','#E04A3A','#B0342A','#6A1814'))
# ------------------------------------------------------------ texto e conversa
_TF={}
def tf(p):
    if p not in _TF: _TF[p]=skia.Typeface.MakeFromFile(H_+f'/fontes/Inter-{p}.otf')
    return _TF[p]
def larg(s,t,p='SemiBold'): return skia.Font(tf(p),t).measureText(s)
def txt(c,s,x,y,t,cor='#1B2333',p='SemiBold',anc=0.,a=1.):
    if t<8: c.save(); c.translate(x,y); c.scale(t/100,t/100); txt(c,s,0,0,100,cor,p,anc,a); c.restore(); return
    f=skia.Font(tf(p),t); f.setSubpixel(True); c.drawString(s,x-f.measureText(s)*anc,y,f,FF(cor,a))
def quebra(s,t,L,p='SemiBold'):
    R=['']
    for w in s.split(): n=(R[-1]+' '+w).strip(); R[-1:]=[n] if larg(n,t,p)<=L else [R[-1],w]
    return R
def visto(c,x,y,k,cor):
    for d in (0,.42): c.drawPath(pol([(x+(d+0)*k,y),(x+(d+.28)*k,y+.28*k),(x+(d+.85)*k,y-.42*k)],False),S(.13*k,cor))
def balao(c,x,y,L,texto,hora,eu,k=1.,t=41,vis=None):
    """balao de conversa. x,y = canto de cima; eu = verde, do lado direito"""
    ls=quebra(texto,t,L-64); h=len(ls)*t*1.28+84; ox=x+L if eu else x; c.save(); c.translate(ox,y); c.scale(k,k); c.translate(-ox,-y)
    r=ret(x,y,x+L,y+h,34); b=pol([(x+L-50,y+h-6),(x+L+22,y+h+22),(x+L-8,y+h-50)]) if eu else pol([(x+50,y+h-6),(x-22,y+h+22),(x+8,y+h-50)]); cr='#D6F8C4' if eu else '#FFFFFF'
    c.drawPath(ret(x+5,y+12,x+L+5,y+h+14,34),bonecos.SOMB(.40,9)); [c.drawPath(z,S(11)) for z in (r,b)]; c.drawPath(b,FF(cr)); c.drawPath(r,FF(cr))
    for i,s in enumerate(ls): txt(c,s,x+32,y+30+t*.86+i*t*1.28,t)
    xr=x+L-30-(52 if eu else 0); txt(c,hora,xr,y+h-22,25,'#6A7486','Medium',1.); eu and visto(c,x+L-74,y+h-30,44/1.27,vis or '#8A94A4'); c.restore(); return h
def conversa(Q,q,L,y=250,fim=9999):
    """L=[(q0,texto,hora,eu,cor do visto ou funcao)]"""
    if q>=fim: return
    def fn(c):
        yy=y
        for q0,s,h,eu,*v in L:
            if q<q0: continue
            W=690; X=1080-70-W if eu else 70; k=max(0.02,salta(q-q0,1.,.42,.55)); vv=v[0](q) if v else None; yy+=balao(c,X,yy,W,s,h,eu,k,vis=vv)+34
    Q.pinta(fn,alfa=min(1,(fim-q)/5))
def hora(Q,q,q0,q1,s):
    if not q0<=q<q1: return
    k=salta(q-q0,.9,.42,.5); a=min(1,(q1-q)/4)
    Q.pinta(lambda c:(c.save(),c.translate(540,165),c.scale(k,k),c.drawPath(ret(-150,-52,150,52,52),S(12)),c.drawPath(ret(-150,-52,150,52,52),FF('#FFFFFF')),c.drawPath(el(-104,0,14,14),FF('#E8322E',1 if (q//15)%2 else .35)),letra(c,s,20,0,66,'#1B2333',esp=0),c.restore()),alfa=a)
def fone(mao='D',tela=False,k=1.,ang=0,brilho=0):
    """celular na mao: tela=True mostra a frente"""
    def f(c,s,q):
        x,y=s.J[mao]; c.save(); c.translate(float(x),float(y)-.10*k); c.rotate(ang); c.scale(k,k); r=ret(-.135,-.25,.135,.25,.045)
        c.drawPath(r,S(.050)); c.drawPath(r,FF('#26324E',1,gl((-.13,-.25),(.13,.25),['#4A5C88','#26324E','#161E34'],None)))
        if tela: g=ret(-.110,-.215,.110,.215,.02); c.drawPath(g,FF('#E9FBE4')); [c.drawPath(ret(a,b,a+.13,b+.055,.015),FF(cr)) for a,b,cr in ((-.09,-.17,'#FFFFFF'),(-.04,-.09,'#B8EE9C'),(-.09,-.01,'#FFFFFF'))]
        else: c.drawPath(ret(-.105,-.215,-.015,-.115,.025),FF('#121829')); [c.drawPath(el(-.078+i*.036,-.165,.013,.013),FF('#8CB4FF')) for i in (0,1)]
        c.restore(); hx,hy=float(x),float(y)
        for d in (-.05,.03,.11): c.drawLine(hx-.135*k,hy-.02+d*.8,hx-.075*k,hy-.03+d*.8,S(.075)); c.drawLine(hx-.135*k,hy-.02+d*.8,hx-.075*k,hy-.03+d*.8,S(.045,'#FBF4F2'))
    return f
def petalas(Q,q,area,n=16,seed=3,cores=('#E8323A','#F58AB0','#FFF4EA')):
    """petalas soltas no ar: alguma coisa sempre viva"""
    r=random.Random(seed); x0,x1,y0,y1,z0,z1=area; L=[]
    for i in range(n):
        px,py,pz,v,f,cr=r.uniform(x0,x1),r.uniform(y0,y1),r.uniform(0,1),r.uniform(.0022,.005),r.uniform(0,6),r.choice(cores); u=(pz+q*v)%1; w=(px+.22*math.sin(q*.045+f),py,z1-(z1-z0)*u); p,z,fo=proj(q,w)
        if z>.5: L.append((float(p[0]),float(p[1]),fo/z*.028,q*3.1+f*50,abs(math.cos(q*.07+f)),cr,min(1,u*8,(1-u)*8)))
    Q.pinta(lambda c:[(c.save(),c.translate(x,y),c.rotate(a),c.scale(1,.35+.65*e),c.drawPath(el(0,0,k,k*.6),FF(cr,al)),c.restore()) for x,y,k,a,e,cr,al in L])
# ------------------------------------------------------------ A : "Consigo!"
@uma
def _A():
    return Ator2('joel',[(0,(0,.28))],{0:dict(E=(-.42,.9),D=(.16,.50,-.34),r=6,fr=3),14:dict(cab=5),34:dict(E=(-.20,.46,-.40),cab=-4,r=0),56:dict(fr=6,inc=2),68:dict(fr=0,cab=5),80:dict(E=(.30,.30,-.30),fr=5,ag=.08),86:dict(E=(.72,.10,.42),D=(.42,.42,-.16),ag=0,fr=-4,inc=-4,cab=-7,ramp=4),104:dict(E=(.62,.10,.20),cab=4,r=14)},
        [(0,'calmo'),(20,'uau'),(40,'neutro'),(68,'esperto'),(84,'feliz')],0,121,U=.62,sem=2,frente=fone(ang=-8),olhar=[(0,(.12,-.4,1.0)),(70,None)])
def A(Q,q):
    pinta(Q,q,[_A()]); petalas(Q,q,(-1.6,1.6,-.6,2.6,.4,3.2)); hora(Q,q,3,106,'09:04')
    conversa(Q,q,[(24,'Bom dia! Consegue entregar um arranjo dia 24 de manhã?','09:02',False),(82,'Consigo! Te confirmo o valor mais tarde','09:04',True)],245,109)
# ------------------------------------------------------------ B : a conversa desce a lista
GENTE=[('Ana Paula','Tem orquídea branca?','#E8508A'),('Carlos','Qual o valor da cesta?','#2E9E6E'),('Dona Lu','Entrega hoje?','#8450C8'),('Edu','Faz coroa de porta?','#F08A24'),('Bia','Oi! Tem girassol?','#2E8FD8'),('Rafa','Aceita Pix?','#C84040'),('Tati','Ainda dá pra hoje?','#1FA383'),('Gabi','Manda o catálogo?','#D8A020'),('Léo','Quanto fica a entrega?','#6A7ADA'),('Cida','Tem poinsétia?','#C8286A'),('Hugo','Bom dia! Tá aberto?','#4E8E3E'),('Nanda','Me liga?','#B8603A')]
CHEGA=[240,254,264,273,281,288,294,299,303,307,310,313]
def celular(c,q):
    W,A=.92,1.66; c.drawPath(ret(-W/2-.045,-A-.045,W/2+.045,.045,.13),S(.05)); c.drawPath(ret(-W/2-.045,-A-.045,W/2+.045,.045,.13),FF('#1B2440',1,gl((-W/2,-A),(W/2,0),['#46588C','#1B2440','#10162A'],None)))
    g=ret(-W/2,-A,W/2,0,.09); c.save(); c.clipPath(g,doAntiAlias=True); c.drawPath(g,FF('#FFFFFF')); hh=.185; y0=-A+.27; n=sum(suav(np.clip((q-t)/7.,0,1)) if False else float(np.clip((q-t)/7.,0,1))**.6 for t in CHEGA if q>=t)
    base=[('Marta','Consegue entregar um arranjo...','#C8286A',1),('Fornecedor','Rosas chegam às 14h','#7A8494',0),('Vera','Obrigada!!','#3E9A8E',0),('Paulo','Combinado então','#A07038',0),('Sônia','Ficou lindo!','#D06A9A',0),('Mãe','Almoça hoje?','#5A7AC8',0),('Jú','Valeu!','#8A5AC0',0),('Banco','Seu boleto vence...','#606A7A',0)]
    linhas=[(i-0+n,*b) for i,b in enumerate(base)]+[(n-1-k,*GENTE[k],2) for k,t in enumerate(CHEGA) if q>=t]
    for i,nome,s,cr,tp in sorted(linhas,key=lambda l:l[4]==1):
        y=y0+i*hh
        if y>0 or y<-A-.2: continue
        if tp==1: c.drawPath(ret(-W/2,y,W/2,y+hh),FF('#FFE88A')); c.drawPath(ret(-W/2,y,-W/2+.022,y+hh),FF('#F2A81E'))
        c.drawLine(-W/2+.17,y+hh,W/2,y+hh,S(.004,'#D8DEE8')); c.drawPath(el(-W/2+.105,y+hh/2,.060,.060),FF(cr)); txt(c,nome[0],-W/2+.105,y+hh/2+.024,.066,'#FFFFFF','Bold',.5); txt(c,nome,-W/2+.195,y+.080,.062,'#1B2333','Bold'); txt(c,s,-W/2+.195,y+.145,.044,'#6A7486','Medium')
        if tp==2: c.drawPath(el(W/2-.07,y+.105,.034,.034),FF('#25B864')); txt(c,'1',W/2-.07,y+.122,.046,'#FFFFFF','Bold',.5)
        if tp==1: txt(c,'09:04',W/2-.03,y+.075,.038,'#8A6A10','SemiBold',1.)
    c.drawPath(ret(-W/2,-A,W/2,-A+.27),FF('#128C66',1,gl((0,-A),(0,-A+.27),['#1BA87C','#128C66'],None))); txt(c,'Conversas',-W/2+.07,-A+.195,.098,'#FFFFFF','Bold'); k=int(6+n); c.drawPath(ret(W/2-.23,-A+.11,W/2-.06,-A+.215,.05),FF('#FFFFFF')); txt(c,str(k),W/2-.145,-A+.188,.072,'#128C66','Bold',.5)
    c.restore(); c.drawPath(g,S(.018)); c.drawPath(pol([(-W/2+.05,-A+.02),(-W/2+.30,-A+.02),(-W/2+.02,-A*.45),(-W/2+.02,-A+.12)]),FF('#FFFFFF',.14))
@uma
def _B():
    fl=lambda x,z,f,a:(lambda q:(-.14+x+.05*math.sin(q*.23+f),1.22,1.34+z+a*abs(math.sin(q*.115+f))))
    return Ator2('joel',[(103,(-.66,1.80)),(226,(-.66,1.80)),(322,(-.72,1.80))],{103:dict(E=(-.1,.5,-.35),D=(.3,.5,-.25),wD=1,wE=.0,r=22,fr=8),128:dict(cab=6),150:dict(cab=-6,inc=4),170:dict(cab=5,inc=-3),187:dict(E=(.55,.25,.35),ramp=5),197:dict(E=(-.1,.5,-.35),ramp=5),210:dict(E=(.55,.25,.35),ramp=5),219:dict(E=(-.1,.5,-.35),cab=-5,ramp=5),236:dict(wD=1,cab=4),262:dict(cab=-4),290:dict(cab=5)},
        [(103,'calmo'),(140,'sorri'),(168,'calmo'),(200,'orgulho'),(228,'neutro'),(262,'cansado'),(290,'neutro')],103,322,U=.62,sem=4,liD=fl(-.12,.06,0,.12),olhar=[(103,(-.12,1.1,1.5))])
def B(Q,q):
    pinta(Q,q,[_B()]); petalas(Q,q,(-1.4,1.0,.4,2.4,.8,3.0),18,5); P=(.80,1.34,.945)
    if q>=216:
        t=q-216; k=salta(t,1.,.30,.42); parede(Q,q,P,1.,lambda c:(c.save(),c.scale(max(.02,k),max(.02,k)),celular(c,q),c.restore()),(-.62,.62,-2.0,.12),dirx=(1,.10,0))
        for i,t0 in enumerate(CHEGA):   # aviso que salta do celular
            if t0<=q<t0+16: a=q-t0; p,z,f=proj(q,(P[0]+(.55 if i%2 else -.5)+.012*a*(1 if i%2 else -1),1.3,2.45+.016*a+.10*(i%3))); e=f/z*.12*salta(a,1,.5,.6); Q.pinta(lambda c,p=p,e=e:(c.drawPath(el(float(p[0]),float(p[1]),e,e),S(e*.28)),c.drawPath(el(float(p[0]),float(p[1]),e,e),FF('#25B864')),txt(c,'+1',float(p[0]),float(p[1])+e*.36,e*1.0,'#FFFFFF','Bold',.5)),alfa=min(1,(16-a)/6))
    hora(Q,q,119,306,'11:30')
# ------------------------------------------------------------ C : fila no balcao, telefone tocando
def ferro_fone(c,s,q):
    x,y=[float(v) for v in s.J['E']]; c.save(); c.translate(x,y); c.rotate(-72+(6*math.sin(q*2.4) if (q%26)<13 else 0)); p=cur([(-.24,.02),(-.20,-.13),(0,-.10),(.20,-.13),(.24,.02)]); c.drawPath(p,S(.17)); c.drawPath(p,S(.115,'#E8322E')); [ (c.drawPath(ret(a-.075,-.03,a+.075,.10,.03),S(.045)),c.drawPath(ret(a-.075,-.03,a+.075,.10,.03),FF('#C8221E'))) for a in (-.22,.22)]; c.restore()
@uma
def _C():
    j=Ator2('joel',[(304,(.0,1.88))],{304:dict(E=(.40,.30,-.1),D=(.42,.4,-.2),r=0),322:dict(D=(.72,.2,.35),inc=-4),340:dict(D=(.5,.4,-.2),inc=5,cab=6),358:dict(D=(.78,.2,.45),inc=-5,cab=-6),376:dict(D=(.42,.45,-.25),inc=3),391:dict(E=(.40,.16,.36),inc=9,cab=9,ramp=4),408:dict(D=(.82,.2,.50),inc=-3),420:dict(D=(.5,.4,.1)),428:dict(D=(.72,.1,-.05),inc=6,cab=-8,ag=.05),452:dict(D=(.40,.30,.45),fr=8,cab=8),472:dict(cab=-6)},
        [(304,'neutro'),(330,'ordem'),(360,'confuso'),(391,'susto'),(410,'grita'),(428,'medo'),(452,'cansado')],304,489,U=.62,sem=3,treme=.12,frente=lambda c,s,q: ferro_fone(c,s,q) if q>=389 else None,olhar=[(304,(-.6,-.3,1.5)),(340,(.8,-.2,1.5)),(366,(-.9,-.2,1.4)),(391,(-1.5,1.2,1.7)),(414,(.9,-.4,1.4)),(430,None)])
    f=[]
    for i,(n_,x,y) in enumerate((('c1',-1.22,.22),('c2',1.42,.42),('c3',-1.72,-.35),('c4',2.05,-.15),('c5',.30,-1.05))):
        K={304:dict(r=180+(-x)*14,E=(-.42,.9),D=(.42,.9))}
        for k in range(7):
            q0=312+i*7+k*25; K[q0]=dict(**{'D' if (k+i)%2 else 'E':(.62 if (k+i)%2 else -.62,.1,.35+.12*(k%2))},cab=(5,-5)[k%2],pula=0); K[q0+13]=dict(D=(.42,.9),E=(-.42,.9),cab=(-4,4)[k%2])
        f.append(Ator2(n_,[(304,(x,y))] if n_!='c5' else [(304,(.42,-1.3)),(345,(1.45,-1.0)),(489,(1.9,-.9))],K,[(304,'bravo'),(400,'grita')],304,489,U=.60,sem=10+i*3,olhar=[(304,(0,1.9,1.5))]))
    return j,f
def C(Q,q):
    j,f=_C(); pinta(Q,q,[j]+f); petalas(Q,q,(-1.6,1.6,.2,2.6,.6,3.2),14,8); hora(Q,q,330,474,'15:20')
    for i,(q0,x,z) in enumerate(((391,-.62,2.25),(404,.60,2.40),(417,-.55,2.45))): titulo(Q,q,q0,q0+15,'TRIM!',P=(x,1.7,z),t=112,cor=('#FFD23E','#FFFFFF')[i%2])
    if q>=410:
        t=((q-410)/20.)%1; [(lambda p,z,fo:Q.pinta(lambda c:(c.save(),c.translate(float(p[0]),float(p[1])),c.scale(fo/z*.62,fo/z*.62),gota(c,0,0,1.25,min(1,(1-t)*2.5)),c.restore())))(*proj(q,(s*(.38+.14*t),1.8,1.78+.12*math.sin(t*3)-.32*t*t))) for s in (-1,1)]
    if q>=428: titulo(Q,q,430,476,'R$ ?',P=(0,1.85,2.32),t=120)
# ------------------------------------------------------------ D : Marta espera e fica no visto
@uma
def _D():
    return Ator2('marta',[(471,(.55,1.02,.0))],{471:dict(E=(-.20,.45,-.36),D=(.14,.48,-.30),ag=.22,r=-6,fr=4),500:dict(cab=5),514:dict(fr=9,cab=-4),526:dict(E=(-.10,.50,-.30),cab=4),540:dict(fr=2,E=(.62,.25,.10),cab=-7),556:dict(E=(-.20,.45,-.36),fr=7),566:dict(E=(.46,.30,-.45),fr=12,cab=9,s=-.05),584:dict(cab=5)},
        [(471,'neutro'),(498,'duvida'),(516,'neutro'),(538,'sorri'),(554,'duvida'),(568,'triste')],471,598,U=.60,sem=6,pes='sentado',frente=fone(ang=-6),sombra=0,olhar=[(471,(.66,.4,.9)),(538,None),(550,(.66,.4,.9))])
def D(Q,q):
    m=_D(); p,z,f=proj(q,(.66,.62,1.12)); pinta(Q,q,[m],frente=.75); Q.brilho(float(p[0]),float(p[1])-60,170,'#8FD0FF',.30)
    for i in range(12): a,b,_=proj(q,(-1.55+.6*math.sin(i*2.4)*(1-i/14),1.45,.5+i*.17)); Q.brilho(float(a[0]),float(a[1]),26,'#FFD880',.55*(.5+.5*math.sin(q*.16+i*1.9)))
    hora(Q,q,488,582,'19:10'); conversa(Q,q,[(486,'Consigo! Te confirmo o valor mais tarde','09:04',True,lambda q:'#2E9BF0'),(516,'E aí, consegue mesmo? Preciso fechar hoje','19:10',False)],245,585)
    if 562<=q<585:
        k=salta(q-562,1.,.35,.5); Q.pinta(lambda c:(c.save(),c.translate(540,775),c.scale(k,k),c.drawPath(ret(-190,-46,190,46,46),S(11)),c.drawPath(ret(-190,-46,190,46,46),FF('#1B2440')),visto(c,-155,6,46,'#4AB4FF'),txt(c,'Visualizada',-86,15,42,'#FFFFFF','Bold'),c.restore()),alfa=min(1,(585-q)/4) if q>581 else 1)
# ------------------------------------------------------------ E : onze da noite
@uma
def _E():
    return Ator2('joel',[(580,(.15,.28,.0))],{580:dict(E=(.36,.34,-.62),D=(.30,.34,-.62),ag=.20,fr=16,r=8,s=-.06,cab=5),622:dict(D=(.14,.50,-.30),fr=8,s=0,cab=-3),646:dict(E=(-.16,.48,-.36)),676:dict(fr=12,cab=4),692:dict(E=(.60,.20,.22),D=(.34,.44,-.12),fr=-9,cab=0,ramp=3),708:dict(fr=-4,cab=-6),724:dict(E=(.38,.30,-.60),D=(.24,.42,-.55),fr=20,cab=11,s=-.07,ramp=9)},
        [(580,'cansado'),(626,'neutro'),(650,'sorri'),(676,'duvida'),(692,'susto'),(710,'medo'),(724,'triste')],580,756,U=.62,sem=7,pes='sentado',frente=lambda c,s,q:(fone(ang=-6)(c,s,q),lagrimas(c,s,q,726,760)),sombra=0,olhar=[(580,(.2,-.9,.2)),(624,(.28,-.6,.95)),(694,None),(726,(.1,-.8,.1))])
def E(Q,q):
    p,z,f=proj(q,(.26,-.34,1.05)); pinta(Q,q,[_E()],frente=.75); (Q.brilho(float(p[0]),float(p[1])-50,150,'#8FD0FF',.30*min(1,(q-622)/8)) if q>622 else None)
    a,b,_=proj(q,(0,1.25,2.5)); Q.brilho(float(a[0]),float(a[1]),190,'#FFC060',.34+.03*math.sin(q*.5))
    hora(Q,q,596,744,'23:00'); conversa(Q,q,[(640,'Oi, Marta! Posso confirmar seu arranjo?','23:00',True,lambda q:'#2E9BF0' if q>=676 else None),(691,'Ah, já resolvi em outro lugar. Feliz Natal!','23:01',False)],245,745)
# ------------------------------------------------------------ F : cada conversa com dono e historico
_LG={}
def logo(c,nome,x,y,w):
    if nome not in _LG: _LG[nome]=skia.Image.open(H_+'/marca/'+nome)
    im=_LG[nome]; h=w*im.height()/im.width(); c.drawImageRect(im,skia.Rect.MakeXYWH(x,y,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()),skia.Paint(AntiAlias=True)); return h
def cartao(Q,q,q0):
    if q<q0 or q>=953: return
    k=salta(q-q0,1.,.36,.46); ent=lambda a:float(np.clip((q-a)/8.,0,1))
    def fn(c):
        x,y,W,A=80,205,920,590; c.save(); c.translate(540,y+A/2); c.scale(k,k); c.translate(-540,-(y+A/2)); g=ret(x,y,x+W,y+A,40); c.drawPath(ret(x+6,y+16,x+W+6,y+A+18,40),bonecos.SOMB(.42,10)); c.drawPath(g,S(13)); c.drawPath(g,FF('#FFFFFF')); c.save(); c.clipPath(g,doAntiAlias=True); c.drawPath(ret(x,y,x+W,y+118),FF('#14203F')); logo(c,'wavoo-logo-branco.png',x+40,y+34,190); txt(c,'Conversa da Marta',x+W-40,y+73,38,'#DCE6FF','SemiBold',1.); c.restore()
        c.drawPath(el(x+98,y+206,54,54),FF('#C8286A')); txt(c,'M',x+98,y+226,56,'#FFFFFF','Bold',.5); txt(c,'Marta',x+178,y+198,46,p='Bold'); txt(c,'Arranjo para o dia 24, de manhã',x+178,y+246,34,'#5E6A7E','Medium')
        a=ent(908); y1=y+296
        if a>0: d=(1-a)**2*70; f=.5+.5*max(0,1-(q-908)/22.); c.drawPath(ret(x+34+d,y1,x+W-34+d,y1+104,24),FF('#DCE9FF',a)); c.drawPath(ret(x+34+d,y1,x+W-34+d,y1+104,24),S(5,'#2563EB',a*f)); txt(c,'Responsável',x+64+d,y1+65,38,'#3E5488','SemiBold',a=a); txt(c,'Seu Joel',x+W-140+d,y1+66,42,'#14203F','Bold',1.,a=a); c.drawPath(el(x+W-92+d,y1+52,27,27),FF('#22B866',a)); c.drawPath(pol([(x+W-105+d,y1+52),(x+W-95+d,y1+63),(x+W-78+d,y1+41)],False),S(7,'#FFFFFF',a))
        y2=y1+142
        for i,(q_,h,s) in enumerate(((928,'09:02','Marta pediu o arranjo'),(936,'09:04','Joel ficou de confirmar o valor'))):
            b=ent(q_)
            if b>0: yy=y2+i*62+(1-b)*24; c.drawPath(el(x+62,yy+14,11,11),FF('#2563EB',b)); (c.drawLine(x+62,yy+32,x+62,yy+58,S(5,'#B8CCF4',b)) if i==0 else None); txt(c,h,x+92,yy+28,34,'#5E6A7E','SemiBold',a=b); txt(c,s,x+206,yy+28,36,'#1B2333','SemiBold',a=b)
        c.restore()
    Q.pinta(fn,alfa=min(1,(953-q)/5) if q>947 else 1)
@uma
def _F():
    return Ator2('joel',[(738,(-.45,1.84)),(776,(-.45,1.84)),(818,(.05,1.86)),(968,(.05,1.86))],{738:dict(E=(.6,.3,.0),D=(.6,.3,.0),r=10,ag=0),752:dict(E=(.80,.2,.20),D=(.80,.2,.20),cab=6),772:dict(E=(-.42,.9),D=(.42,.9),cab=0),826:dict(D=(.36,.24,.50),r=0,cab=8),846:dict(D=(.30,.24,.46),cab=-5),862:dict(E=(-.24,.55,-.42),D=(.34,.55,-.42),fr=7,cab=3),876:dict(D=(.34,.55,-.34),ramp=3),882:dict(D=(.34,.55,-.42),E=(-.24,.55,-.34),ramp=3),888:dict(E=(-.24,.55,-.42),cab=-3),908:dict(D=(.74,.15,.52),fr=-3,cab=-6,ramp=4),930:dict(E=(.62,.2,.30),D=(.62,.2,.30),cab=5),948:dict(cab=-4)},
        [(738,'duvida'),(766,'triste'),(790,'neutro'),(826,'duvida'),(862,'esperto'),(890,'uau'),(908,'feliz')],738,968,U=.62,sem=9,olhar=[(738,(-2.6,.6,1.0)),(778,None),(828,(.7,-.4,2.6)),(862,(.38,1.1,1.05)),(904,(.2,-.6,2.3)),(934,None)])
def F(Q,q):
    pinta(Q,q,[_F()]); petalas(Q,q,(-1.6,1.4,.4,2.6,.6,3.2),16,12)
    exclama(Q,q,(.12,1.85,2.14),828,'#FFD23E','?',1.1,30); cartao(Q,q,862)

# ------------------------------------------------------------ G : promessa tambem e pedido
def buque(c,s,q):
    x,y=[float(v) for v in s.J['D']]; c.save(); c.translate(x,y-.05); c.scale(1.0,1.0); p=pol([(-.05,.24),(.05,.24),(.24,-.16),(-.24,-.16)]); c.drawPath(p,FF('#F6E4C4')); c.drawPath(p,S(.032)); c.drawLine(0,.2,.06,-.14,S(.014,'#C8A878'))
    for a,b,r,cr in ((-.17,-.24,.12,'#E8323A'),(.17,-.24,.12,'#F58AB0'),(0,-.34,.13,'#FFC62E'),(-.02,-.18,.12,'#FFFFFF'),(.12,-.12,.09,'#E8323A'),(-.13,-.12,.09,'#F58AB0')):
        for k in range(6): g=el(a+math.cos(k*1.047)*r*.62,b+math.sin(k*1.047)*r*.62,r*.48,r*.48); c.drawPath(g,S(.026))
        for k in range(6): c.drawPath(el(a+math.cos(k*1.047)*r*.62,b+math.sin(k*1.047)*r*.62,r*.48,r*.48),FF(cr))
        c.drawPath(el(a,b,r*.36,r*.36),FF('#F2A81E' if cr!='#FFC62E' else '#A8641A'))
    c.drawPath(el(0,.10,.075,.045),FF('#D8242E')); c.drawPath(el(0,.10,.075,.045),S(.02)); c.restore()
G0=1008
@uma
def _G():
    j=Ator2('joel',[(950,(-.42,.25))],{950:dict(E=(-.42,.9),D=(.52,.42,-.05),r=26),966:dict(D=(.66,.46,.05),fr=6),982:dict(D=(.72,.42,.08),fr=3,cab=5),G0+2:dict(D=(.50,.10,.40),E=(-.42,.9),fr=0,r=8,cab=-6),G0+22:dict(D=(.74,.05,.55),ramp=5),G0+32:dict(D=(.52,.05,.60),ramp=5),G0+42:dict(D=(.74,.05,.55),ramp=5),G0+52:dict(D=(.52,.05,.60),ramp=5),G0+62:dict(D=(.70,.05,.55))},[(950,'sorri'),(982,'feliz'),(G0+18,'orgulho'),(G0+50,'feliz')],950,1137,U=.62,sem=3,frente=lambda c,s,q: buque(c,s,q) if q<984 else None,olhar=[(950,(.8,.2,1.4)),(G0,None)])
    m=Ator2('marta',[(950,(.98,.22))],{950:dict(E=(-.42,.9),D=(.42,.9),r=-26),968:dict(E=(.5,.4,.05),D=(.45,.4,.0),pula=.0),982:dict(D=(.16,.48,-.52),E=(-.06,.46,-.58),ramp=5),990:dict(pula=.16,ramp=3),998:dict(pula=0,cab=7),G0+8:dict(r=-8,cab=-6),G0+40:dict(cab=6),G0+70:dict(cab=-5)},[(950,'uau'),(984,'feliz')],950,1137,U=.60,sem=8,frente=lambda c,s,q: buque(c,s,q) if q>=984 else None,olhar=[(950,(-.3,.2,1.4)),(G0+4,None)])
    return j,m
def G(Q,q):
    pinta(Q,q,list(_G())); confete(Q,q,986,(.35,.2,1.5),60,(2.6,1.6),2.0,4,120)
    if 968<=q<999:
        k=salta(q-968,.9,.36,.48); Q.pinta(lambda c:(c.save(),c.translate(540,300),c.scale(k,k),letra(c,'NA PRÓXIMA VEZ...',0,0,100,'#FFFFFF',larg=960),c.restore()),alfa=min(1,(999-q)/4))
    if q>=1000:
        def fn(c):
            for i,(s,q0,t) in enumerate((('"TE CONFIRMO DEPOIS"',1000,82),('TAMBÉM É PEDIDO.',1006,96))):
                if q>=q0: k=salta(q-q0,.9,.36,.48); c.save(); c.translate(540,(248,362)[i]); c.scale(k,k); letra(c,s,0,0,t,('#FFFFFF','#FFD23E')[i],larg=960); c.restore()
            if q>=1026:
                k=salta(q-1026,1.,.36,.46); c.save(); c.translate(540,560); c.scale(k,k); g=ret(-300,-92,300,92,46); c.drawPath(ret(-294,-78,306,108,46),bonecos.SOMB(.35,9)); c.drawPath(g,S(12)); c.drawPath(g,FF('#FFFFFF')); h=logo(c,'wavoo-logo-marinho.png',-125,-64,250); txt(c,'Segue o @wavoo.ai',0,62,42,'#14203F','Bold',.5); c.restore()
        Q.pinta(fn)
