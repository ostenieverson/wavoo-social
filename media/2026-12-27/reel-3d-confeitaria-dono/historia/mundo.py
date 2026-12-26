# mundo.py : Doces da Cida por dentro (A, C, E, F, G), sala da Marta (B de manhã, D à tarde) e fachada de noite (H)
# Mesma planta do Studio da Lu (26/12): balcão, fundo em y=4, câmeras do salão.
from wavoo3d import *
def cromo(): return mat('cromo','#C8D0DC',rug=.18,met=.85,esp=.9)
def bolinhas(P,r,cor,emi=0.):
    V0,F0=ico(1); malha('bol'+cor,np.concatenate([V0*r+np.array(p) for p in P]),np.concatenate([F0+i*len(V0) for i in range(len(P))]),mat('bola'+cor,cor,rug=.25,met=.5 if not emi else 0,esp=.8,emi=emi),liso=True)
CREME=('#FFF4E8','#F8C8D8','#F2E2C0','#FFE6F0','#D8F0E0'); RECH=('#E8507A','#8A4A2A','#F2A81E','#C8286A','#2E9E6E')
def bolo(p,r=.16,h=.16,i=0,andares=1,suporte=True):
    """bolo confeitado num prato com pé: cobertura, faixa de recheio e cerejas"""
    x,y,z=p
    if suporte: torno('sup',[(.001,0),(r*.45,0),(r*.18,.02),(r*.12,.09),(r*1.25,.10),(r*1.28,.12),(.001,.12)],(x,y,z),mat('prato','#F6F0FA',rug=.25,esp=.7),n=32); z+=.12
    c=CREME[i%5]; rc=RECH[i%5]
    for k in range(andares):
        rr=r*(1-.28*k); torno('bolo',[(.001,0),(rr,0),(rr*1.02,h*.5),(rr,h),(rr*.9,h*1.06),(.001,h*1.06)],(x,y,z),mat('cob'+c,c,rug=.45,esp=.5),n=36)
        torno('faixa',[(rr*1.03,h*.42),(rr*1.05,h*.5),(rr*1.03,h*.58)],(x,y,z),mat('rec'+rc,rc,rug=.4,esp=.6),n=36); z+=h*1.02
    bolinhas([(x+math.cos(a)*r*.45*(1-.28*(andares-1)),y+math.sin(a)*r*.45*(1-.28*(andares-1)),z+.025) for a in np.linspace(0,6.28,6)[:-1]],.022,'#D01830')
def pote(x,y,z,cor='#F2A81E',h=.18):
    torno('pote',[(.001,0),(.06,0),(.065,.02),(.065,h*.85),(.05,h*.92),(.05,h),(.001,h)],(x,y,z),mat('vpote','#E8F0F4',rug=.08,esp=1.,met=.1),n=22); torno('doce',[(.001,0),(.055,0),(.055,h*.6),(.001,h*.6)],(x,y,z+.01),mat('doce'+cor,cor,rug=.5),n=20); cil('tpo',.055,.03,(x,y,z+h+.015),mat('tpote','#E8507A',rug=.4))
def prateleira(x,y=3.78,w=1.3,seed=1):
    for i,z in enumerate((.95,1.45,1.95)):
        caixa('prat',(w,.30,.05),(x,y,z),MAD('#F6F0FA',1.2),eixo=0,bis=.01)
        if i==1: [pote(x+(k-1.5)*.26,y,z+.025,('#F2A81E','#C8286A','#8A4A2A','#2E9E6E')[(k+seed)%4]) for k in range(4)]
        else: [bolo((x+s*.30,y,z+.025),.12,.12,seed+i*2+(s>0),1,False) for s in (-1,1)]
def planta(p,h=.9,seed=3):
    r=rg(seed); vaso(p,.17,.30,'#F0E4D0'); B=Buque(); B.folhas((p[0],p[1],p[2]+.30+h*.35),h*.45,46,r,'#3E8E48',.22,.8); B.fecha('planta')
def forno(x,y,noite=False):
    """forno de lastro de inox com a janela acesa"""
    cr=mat('inox','#B8C0CC',rug=.3,met=.8,esp=.8)
    caixa('fb',(.95,.75,.80),(x,y,.40),cr,bis=.02)
    for z in (1.05,1.62): caixa('fo',(.95,.75,.52),(x,y,z),cr,bis=.03); caixa('fj',(.62,.04,.26),(x,y-.38,z),mat('fjan','#FF9A3A',emi=4. if noite else 2.6,rug=.4),bis=.01); tubo('fpu',[(x-.33,y-.43,z+.20),(x+.33,y-.43,z+.20)],.015,cromo(),8)
    luz((x,y-.9,1.3),30 if noite else 18,'#FF9A48',.3,True)
def mesa(x,y,cli=True):
    """mesinha redonda de café com xícara e fatia de bolo"""
    torno('mt',[(.001,.70),(.34,.70),(.35,.74),(.001,.74)],(x,y,0),MAD('#F6F0FA',1.2),n=40); cil('mp',.035,.70,(x,y,.35),cromo()); torno('mpe',[(.001,0),(.20,0),(.18,.03),(.001,.03)],(x,y,0),cromo(),n=30)
    torno('xic',[(.001,0),(.04,0),(.05,.08),(.045,.08),(.001,.01)],(x+.12,y-.06,.745),mat('xicara','#F6F0FA',rug=.3),n=24); torno('pr',[(.001,0),(.10,0),(.11,.012),(.001,.012)],(x-.10,y-.05,.745),mat('pratinho','#F6F0FA',rug=.3),n=24)
    caixa('fat',(.08,.10,.07),(x-.10,y-.05,.79),mat('cobfat','#F8C8D8',rug=.5),(0,0,.4),bis=.01)
def festa(noite=False):
    """luzinhas douradas e bolas de Ano-Novo"""
    for s in (-1,1): lampadas([(-4.1,s*1.7-.4,3.5),(-1.4,s*1.7,3.6),(1.4,s*1.7,3.6),(4.1,s*1.7-.4,3.5)],forca=5. if noite else 3.5)
    P=[(x,3.80,2.70-.12*(i%3)) for i,x in enumerate(np.linspace(-1.6,1.6,9))]; bolinhas(P[::2],.07,'#E0A83E'); bolinhas(P[1::2],.06,'#E4E4F0')
    for x,z in zip(np.linspace(-1.6,1.6,9),[2.70-.12*(i%3) for i in range(9)]): tubo('fio',[(x,3.82,3.4),(x,3.82,z+.07)],.004,mat('fioD','#C8A040',rug=.4,met=.5),4)
def quadro_bolo(x):
    """quadro na parede com um bolo de 3 andares desenhado em relevo"""
    caixa('qm',(1.05,.06,1.25),(x,3.92,1.85),MAD('#F6F0FA',1.2),bis=.02); caixa('qf',(.92,.03,1.12),(x,3.88,1.85),mat('qfundo','#FFE6F0',rug=.8),bis=.005)
    for k,(w,h,z) in enumerate(((.62,.18,1.45),(.46,.16,1.66),(.30,.14,1.85))): caixa('qb',(w,.04,h),(x,3.85,z),mat('qbolo'+str(k),('#F8C8D8','#FFF4E8','#F8C8D8')[k],rug=.6),bis=.02)
    bolinhas([(x,3.83,2.0)],.04,'#D01830')
def loja(balc=True,noite=False,pend=True,mesas=True):
    sala3('#BFE6D4',1.45,'#F2E4D8',noite=noite,tex='lona'); placa('DOCES DA CIDA',(0,3.93,3.02),3.3,'#C8286A','#FFF4E8')
    quadro_bolo(-2.15); quadro_bolo(2.15); festa(noite)
    if mesas: mesa(-2.15,3.0); mesa(2.15,3.0)
    forno(-3.55,2.2,noite); prateleira(3.55,3.78,1.1,2); planta((-3.55,.6,0),1.0,5); planta((3.6,.9,0),.9,7)
    caixa('carr',(.45,.38,.70),(3.55,2.4,.35),MAD('#2A2438',1.2),bis=.02); bolo((3.55,2.4,.70),.14,.14,3,2,False)
    torno('tap',[(.001,.02),(1.25,.02),(1.3,.005)],(.1,-.2,0),mtex('tapete','lona',(1.,1.),rug=.95,tinta='#F0B0C0',cor_mul=1.4),n=60)
    if balc:
        balcao(cor='#F8E0EA',tampo='#F6F0FA',almofada='#E8A0B8')
        for i,x in enumerate((-1.32,-.86,1.02)): bolo((x,1.18,.94),.15 if i<2 else .12,.14,i,1+(i==0))
        caixa('cxb',(.30,.30,.16),(1.35,1.15,1.02),mat('caixab','#FFF4E8',rug=.6),(0,0,.15),bis=.01); caixa('fita',(.31,.05,.17),(1.35,1.15,1.025),mat('fitab','#C8286A',rug=.4),(0,0,.15),bis=.005)
    if pend: pendente((0,1.3,2.62) if balc else (0,1.0,2.7),'#C8286A',70 if noite else 55)
def A(): loja()
def C():
    loja(balc=False); mesa(-.57,1.55); mesa(.63,1.55)
    caixa('car2',(.45,.38,.70),(-1.6,2.45,.35),MAD('#2A2438',1.2),bis=.02); bolo((-1.6,2.45,.70),.15,.14,1,2,False)
def E(): loja(noite=True); caixa('banq',(.62,.40,.10),(.15,.42,.50),MAD('#C08050'),bis=.02); [caixa('bp',(.07,.07,.46),(.15+sx*.24,.42+sy*.13,.23),MAD('#A8683E'),bis=.01) for sx in (-1,1) for sy in (-1,1)]
def F(): loja(noite=True)
def G(): loja(pend=False)
# ------------------------------------------------------------ a sala da Marta (manhã e tarde)
def sala_marta(tarde=False):
    if tarde: mundo('ceu4_dia',amb='#FFC8A8',forca=.95,rot=40,chao='#E8A880'); sol((.65,-.35,-.45),3.0,'#FFB878',1.6)
    else: mundo('ceu4_dia',amb='#D0D8FF',forca=1.1,chao='#F0C8A0'); sol((.45,-.55,-.60),3.4,'#FFE6C0',1.8)
    pr=mtex('parB','damasco_cl',(.5,.5),alt='damasco_cl',fb=.3,rug=.8,esp=.12,tinta='#F2D0B8',cor_mul=1.25); fl=mtex('piso','parquet',(.42,.42),alt='parquet',fb=.25,rug=.35,esp=.45,tinta='#D8B098'); br=mat('caix','#F4ECE0',rug=.7)
    malha('piso',[(-5,-5,0),(5,-5,0),(5,3,0),(-5,3,0)],[(0,1,2,3)],fl,[(-5,-5),(5,-5),(5,3),(-5,3)]); j0,j1,z0,z1=.55,2.35,1.05,2.75
    for a,b,c,d in ((-5,j0,0,3.5),(j1,5,0,3.5),(j0,j1,0,z0),(j0,j1,z1,3.5)): caixa('pf',(b-a,.2,d-c),((a+b)/2,3.1,(c+d)/2),pr,eixo=0,bis=0)
    caixa('pl',(.2,8,3.8),(-3.6,-.9,1.9),pr,eixo=1,bis=0); caixa('rod',(10,.08,.22),(0,2.97,.11),br,eixo=0,bis=.01)
    for x in (j0,(j0+j1)/2,j1): caixa('cx',(.09,.14,z1-z0+.1),(x,2.98,(z0+z1)/2),br,bis=.012)
    for z in (z0,(z0+z1)/2,z1): caixa('cx',(j1-j0+.1,.14,.09),((j0+j1)/2,2.98,z),br,bis=.012)
    te=caixa('forro',(9,9,.12),(0,-1.2,3.50),mat('forroB','#F4ECE0',rug=.9),bis=0); te.visible_shadow=False; te.visible_diffuse=False; caixa('sanca',(10,.12,.16),(0,2.95,3.38),br,eixo=0,bis=.02)
    co=mtex('cortB','seda',(1.,1.),rug=.8,tinta='#8FC8E8',cor_mul=1.4)
    for x0 in (j0-.42,j1+.0):
        n=40; X=np.linspace(0,.44,n); P=np.r_[np.c_[x0+X,2.86+.045*np.sin(X*70),np.full(n,.3)],np.c_[x0+X,2.86+.045*np.sin(X*70),np.full(n,2.98)]]; F_=np.array([(i,i+1,n+i+1,n+i) for i in range(n-1)]); malha('cortina',P,F_,co,[(q[0]*2,q[2]*.5) for f in F_ for q in P[f]],True)
    cil('varao',.025,3.0,((j0+j1)/2,2.84,3.02),ouro(),(0,math.pi/2,0))
    pinheiro((-1.55,1.95,0),2.1,6,4.)
    s=mtex('sofa','lona',(2.,2.),alt='lona',fb=.2,rug=.9,tinta='#5A6AC8',cor_mul=1.5); s2=mtex('sofa2','lona',(2.,2.),alt='lona',fb=.2,rug=.9,tinta='#6E80D8',cor_mul=1.5)
    X=.85; Y=1.35; caixa('sb',(2.0,.80,.30),(X,Y,.24),s,bis=.06); [caixa('sa',(.92,.72,.18),(X+k*.46,Y-.04,.45),s2,bis=.06) for k in (-1,1)]; caixa('se',(2.0,.26,.80),(X,Y+.42,.62),s,(-.10,0,0),bis=.09); [caixa('sbr',(.24,.86,.62),(X+k*1.06,Y,.36),s,bis=.09) for k in (-1,1)]; caixa('almo',(.42,.16,.40),(X+.70,Y+.20,.74),mat('almoM','#F2A81E',rug=.9),(-.25,.2,-.2),bis=.07)
    tp=mtex('tapeteB','lona',(1.,1.),rug=.95,tinta='#E8C890',cor_mul=1.4); torno('tap',[(.001,.02),(1.45,.02),(1.5,.005)],(.55,.2,0),tp,n=60)
    X=2.35; Y=1.75; torno('abj',[(.16,0),(.16,.03),(.03,.05),(.025,1.45),(.001,1.45)],(X,Y,0),ouro(),n=30); torno('abc',[(.26,1.32),(.16,1.68)],(X,Y,0),mat('abaj','#FFDFA0',emi=1.2 if tarde else .6,rug=.9),n=40); luz((X-.25,Y-.45,1.45),45 if tarde else 25,'#FFB868',.15,True)
    caixa('mes',(.5,.5,.05),(-1.35,-1.35,.42),MAD('#A8683E'),bis=.02); caixa('mp',(.08,.08,.40),(-1.35,-1.35,.2),MAD('#A8683E'),bis=.01); torno('xic',[(.001,0),(.04,0),(.05,.08),(.045,.08),(.001,.01)],(-1.30,-1.32,.445),mat('xicara','#F6F0FA',rug=.3),n=24)
    planta((-1.75,-1.0,0),.8,11)
    if tarde: luz((1.45,2.6,2.0),120,'#FFB070',.6,False)
def B(): sala_marta()
def D(): sala_marta(True)
# ------------------------------------------------------------ fachada de noite, confeitaria aberta
def H():
    mundo('ceu4_noite',amb='#5668D0',forca=.55,chao='#3A2A5A'); sol((.45,.45,-.7),.8,'#8FA4FF',2.)
    pr=mtex('fach','lona',(.8,.8),alt='lona',fb=.2,rug=.8,tinta='#B8E8D4',cor_mul=1.5); ca=mtex('calc','paver',(.5,.5),alt='paver',fb=.5,rug=.85,tinta='#F0DCC8',cor_mul=1.2); br=mat('caix','#F8EEDC',rug=.7); Hh=3.7
    malha('calcada',[(-12,-9,0),(12,-9,0),(12,2,0),(-12,2,0)],[(0,1,2,3)],ca,[(-12,-9),(12,-9),(12,2),(-12,2)])
    for a,b,c,d in ((-3.4,-2.6,0,2.55),(-.7,-.35,0,2.55),(1.05,1.35,0,2.55),(3.0,3.8,0,2.55),(-2.6,-.7,0,.75),(1.35,3.0,0,.75),(-3.4,3.8,2.55,Hh)): caixa('fc',(b-a,.3,d-c),((a+b)/2,2.0,(c+d)/2),pr,eixo=2,bis=0)
    caixa('cornija',(7.6,.6,.24),(.2,1.95,Hh+.10),br,eixo=0,bis=.04); caixa('interior',(7.0,.1,2.6),(.2,3.3,1.3),mat('dentro','#FFE4EC',emi=.55,rug=.9),bis=0); caixa('vp',(7.0,1.2,.05),(.2,2.7,.73),MAD('#F6F0FA'),eixo=0,bis=0)
    for a,b in ((-2.6,-.7),(1.35,3.0)):
        for x in (a,b): caixa('jq',(.09,.16,1.85),(x,1.88,1.65),br,bis=.012)
        for z in (.75,2.55): caixa('jq',(b-a+.2,.22,.10),((a+b)/2,1.86,z),br,bis=.015)
    caixa('pt',(.10,1.20,2.42),(-.28,1.35,1.21),MAD('#C8286A',1.7),eixo=2,bis=.02); caixa('vao',(1.30,.05,2.45),(.35,2.35,1.22),mat('vao','#FFE0C0',emi=.75,rug=.9),bis=0)
    caixa('avi',(.56,.04,.24),(1.20,1.78,1.62),mat('aviA','#2E9E5E',rug=.5),bis=.02); PC.letreiro('ABERTO',(1.20,1.745,1.62),.42,'#FFFFFF'); tubo('avc',[(1.0,1.78,1.74),(1.2,1.78,1.90),(1.4,1.78,1.74)],.008,ouro(),6)
    n=18; w=7.0/n
    for i in range(n): x=-3.3+i*w; malha('toldo',[(x,1.8,2.98),(x+w,1.8,2.98),(x+w,.98,2.62),(x,.98,2.62),(x+w,.96,2.44),(x+w/2,.955,2.39),(x,.96,2.44)],[(0,3,2,1),(3,6,5,4,2)],mat('told%d'%(i%2),('#E8507A','#FFF6E8')[i%2],rug=.8))
    placa('DOCES DA CIDA',(.2,1.80,3.32),4.4,'#C8286A','#FFF4E8')
    for x in (-1.65,2.2):   # vitrines com bolos
        caixa('vtb',(1.4,.5,.10),(x,2.5,.80),MAD('#F6F0FA',1.2),eixo=0,bis=.01)
        for k,s in enumerate((-.45,0,.45)): bolo((x+s,2.5,.85),.14,.13,k+int(x>0)*2,1+(s==0))
    for x,c in ((-2.95,LL),(3.35,RS)): r=rg(int(x*10)+50); Q=Buque(); vaso((x,1.35,0),.24,.42,'#F0E4D0'); Q.ramo((x,1.35,.68),.36,18,'rosa',c,.16,r); Q.fecha('flv')
    lampadas([(-3.3,.94,2.66),(-1.6,.94,2.66),(.2,.94,2.66),(2.0,.94,2.66),(3.7,.94,2.66)],n=9,q=.10,forca=6.)
    for x,hh,tx in ((-7.6,5.2,'#F0D090'),(8.0,5.6,'#A8C8D8')): caixa('viz',(7.6,3,hh),(x,3.6,hh/2),mtex('viz'+tx,'fachada',(.25,.25),rug=.85,tinta=tx,cor_mul=1.3),bis=.02); caixa('vc',(7.9,3.2,.22),(x,3.6,hh+.1),br,bis=.03)
    luz((-1.6,1.2,2.2),45,'#FFC070',.15,True); luz((1.9,1.2,2.2),35,'#FFC070',.15,True); luz((.35,.9,2.3),30,'#FFC070',.15,True); cil('post',.05,4.2,(-3.9,.2,2.1),mat('poste','#2A3450',rug=.5),bis=0); torno('lum',[(.001,.22),(.16,.05),(.17,0),(.001,0)],(-3.9,.2,4.1),mat('lumi','#FFD890',emi=6.),n=24); luz((-3.7,-.1,3.9),110,'#FFC878',.15,True)
