# mundo.py : Piscinas do Renato por dentro (A, C, E, F, G), sala da Carla (B e D, de dia) e fachada de dia (H)
# Mesma planta da academia (31/12), da ótica (29/12), do pet shop, da confeitaria e do salão: balcão, fundo em y=4, mesmas câmeras.
from wavoo3d import *
def cromo(): return mat('cromo','#C8D0DC',rug=.18,met=.85,esp=.9)
def borracha(): return mat('borracha','#22232A',rug=.85,esp=.25)
def bolinhas(P,r,cor,emi=0.):
    V0,F0=ico(1); malha('bol'+cor,np.concatenate([V0*r+np.array(p) for p in P]),np.concatenate([F0+i*len(V0) for i in range(len(P))]),mat('bola'+cor,cor,rug=.25,met=.5 if not emi else 0,esp=.8,emi=emi),liso=True)
CORES=('#E8322E','#2563EB','#F08A24','#2E9E6E','#E8B83A','#8450C8')
def galao(x,y,z,cor,h=.36,r=.13):
    """galão de cloro: corpo branco, faixa colorida, tampa e alça"""
    b=mat('galB','#F4F6FA',rug=.35,esp=.6); torno('gal',[(.001,0),(r*.95,0),(r,.02),(r,h*.82),(r*.55,h*.96),(r*.30,h),(.001,h)],(x,y,z),b,n=28)
    cil('galF',r*1.01,h*.30,(x,y,z+h*.45),mat('galF'+cor,cor,rug=.45,esp=.5),n=28); cil('galT',r*.30,.05,(x,y,z+h+.02),mat('galT'+cor,cor,rug=.4))
    tubo('galA',[(x-r*.2,y,z+h*.86),(x-r*.1,y,z+h*1.05),(x+r*.45,y,z+h*1.0),(x+r*.6,y,z+h*.78)],.016,b,8)
def boia(x,y,z,r,cor,rot=(math.pi/2,0,0)):
    """boia redonda (rot padrão: em pé, de frente para a câmera; (0,0,0) = deitada)"""
    rr=r*.32; T=np.linspace(0,2*math.pi,19); torno('boia',[(r+rr*math.cos(t),rr*math.sin(t)+rr) for t in T],(x,y,z),mat('boia'+cor,cor,rug=.3,esp=.8),rot,n=40)
def estante(x,y=3.55,w=1.5):
    """estante de galões de cloro e baldes; na parede, boias penduradas e escovas de piscina"""
    f=mat('estF','#2A5A70',rug=.5,met=.3)
    for s in (-1,1): caixa('ep',(.06,.46,1.45),(x+s*w/2,y,.72),f,bis=.01)
    for z in (.02,.52,1.02): caixa('epr',(w,.44,.04),(x,y,z+.02),f,bis=.008)
    n=int(w/.30)
    for k in range(n):
        xx=x-w/2+.2+k*(w-.4)/max(1,n-1); galao(xx,y-.05,.06,CORES[k%6]); galao(xx,y-.05,.56,CORES[(k+2)%6],.30,.11)
        cil('bald',.12,.22,(xx,y-.05,1.17),mat('bald'+CORES[(k+4)%6],CORES[(k+4)%6],rug=.35,esp=.6),r2=.10)
    for i,(xx,zz,r) in enumerate(((x-w/3,1.95,.30),(x+w/3,1.95,.27),(x,2.55,.24))): boia(xx,3.86,zz,r,CORES[(i*2+1)%6])
    for k in range(2): cil('esc',.018,1.7,(x+w/2+.20+k*.13,3.80,1.05),mat('escP','#C8D0DC',rug=.2,met=.8),(0,.06,0)); caixa('escC',(.40,.08,.10),(x+w/2+.25+k*.13,3.78,1.92),mat('escC'+CORES[k+1],CORES[k+1],rug=.6),bis=.02)
    luz((x,y-.6,2.6),18,'#FFF0D8',.3,True)
def garrafa(x,y,z,cor):
    cil('garr',.035,.20,(x,y,z+.10),mat('gar'+cor,cor,rug=.25,esp=.8)); cil('garT',.025,.04,(x,y,z+.22),mat('garT','#1B2333',rug=.5))
def planta(p,h=.9,seed=3):
    r=rg(seed); vaso(p,.17,.30,'#F0E4D0'); B=Buque(); B.folhas((p[0],p[1],p[2]+.30+h*.35),h*.45,46,r,'#3E8E48',.22,.8); B.fecha('planta')
def mesa(x,y):
    """mesinha da espera com cafezinho"""
    torno('mt',[(.001,.70),(.34,.70),(.35,.74),(.001,.74)],(x,y,0),MAD('#F6F0E8',1.2),n=40); cil('mp',.035,.70,(x,y,.35),cromo()); torno('mpe',[(.001,0),(.20,0),(.18,.03),(.001,.03)],(x,y,0),cromo(),n=30)
    torno('xic',[(.001,0),(.04,0),(.05,.08),(.045,.08),(.001,.01)],(x+.12,y-.06,.745),mat('xicara','#F6F0FA',rug=.3),n=24); torno('pr',[(.001,0),(.10,0),(.11,.012),(.001,.012)],(x-.10,y-.05,.745),mat('pratinho','#F6F0FA',rug=.3),n=24)
def festa(noite=False):
    """luzinhas douradas e bolas de Ano-Novo"""
    for s in (-1,1): lampadas([(-4.1,s*1.7-.4,3.5),(-1.4,s*1.7,3.6),(1.4,s*1.7,3.6),(4.1,s*1.7-.4,3.5)],forca=5. if noite else 3.5)
    P=[(x,3.80,2.70-.12*(i%3)) for i,x in enumerate(np.linspace(-1.6,1.6,9))]; bolinhas(P[::2],.07,'#E0A83E'); bolinhas(P[1::2],.06,'#E4E4F0')
    for x,z in zip(np.linspace(-1.6,1.6,9),[2.70-.12*(i%3) for i in range(9)]): tubo('fio',[(x,3.82,3.4),(x,3.82,z+.07)],.004,mat('fioD','#C8A040',rug=.4,met=.5),4)
LAR='#1AA3B8'
def loja(balc=True,noite=False,pend=True,mesas=True):
    sala3('#F4E2B8',1.30,'#E2D8C8',noite=noite,tex='lona'); placa('PISCINAS DO RENATO',(0,3.93,3.02),3.8,LAR,'#FFFFFF')
    estante(-2.35); estante(2.35); festa(noite)
    if mesas: mesa(-2.15,3.0); mesa(2.15,3.0)
    boia(-3.40,2.2,0,.34,'#E8322E',(0,0,0)); boia(-3.40,2.2,.22,.30,'#E8B83A',(0,0,0)); boia(3.40,2.3,0,.34,'#2563EB',(0,0,0)); planta((-3.55,.6,0),1.0,5); planta((3.6,.9,0),.9,7)
    galao(-3.1,1.2,0,'#2563EB'); galao(-3.35,1.55,0,'#2E9E6E'); galao(3.2,1.5,0,'#E8322E'); boia(3.05,2.95,0,.28,'#8450C8',(0,0,0))
    caixa('tap',(2.6,1.7,.02),(.1,-.2,.01),mat('tapB','#2A6A78',rug=.95,esp=.1),bis=.004)
    if balc:
        balcao(cor=LAR,tampo='#F6F0E8',almofada='#2A3450')
        caixa('toalhas',(.40,.24,.12),(-.95,1.18,1.0),mat('toal','#F6F0FA',rug=.95),bis=.04); caixa('toalhas2',(.40,.24,.10),(-.95,1.18,1.11),mat('toal2','#F08A24',rug=.95),bis=.04)
        for i,x in enumerate((-.45,-.32)): garrafa(x,1.15,.94,('#2563EB','#E8B83A')[i])
        caixa('prancheta',(.26,.34,.015),(1.05,1.15,.95),MAD('#A8683E'),(0,0,.2),bis=.004); caixa('folha',(.22,.28,.004),(1.05,1.15,.962),mat('papel','#FFFFFF',rug=.9),(0,0,.2),bis=0)
    if pend: pendente((0,1.3,2.62) if balc else (0,1.0,2.7),LAR,70 if noite else 55)
def A(): loja()
def C(): loja(balc=False); mesa(-.57,1.55); mesa(.63,1.55)
def E(): loja(); caixa('banq',(.62,.40,.10),(.15,.42,.50),MAD('#C08050'),bis=.02); [caixa('bp',(.07,.07,.46),(.15+sx*.24,.42+sy*.13,.23),MAD('#A8683E'),bis=.01) for sx in (-1,1) for sy in (-1,1)]
def F(): loja()
def G(): loja(pend=False)
# ------------------------------------------------------------ a sala da Carla
def sala_julia(compra=False):
    mundo('ceu4_dia',amb='#D0D8FF',forca=1.1,chao='#F0C8A0'); sol((.45,-.55,-.60),3.4,'#FFE6C0',1.8)
    pr=mtex('parB','damasco_cl',(.5,.5),alt='damasco_cl',fb=.3,rug=.8,esp=.12,tinta='#F4D8C4',cor_mul=1.25); fl=mtex('piso','parquet',(.42,.42),alt='parquet',fb=.25,rug=.35,esp=.45,tinta='#D8B098'); br=mat('caix','#F4ECE0',rug=.7)
    malha('piso',[(-5,-5,0),(5,-5,0),(5,3,0),(-5,3,0)],[(0,1,2,3)],fl,[(-5,-5),(5,-5),(5,3),(-5,3)]); j0,j1,z0,z1=.55,2.35,1.05,2.75
    for a,b,c,d in ((-5,j0,0,3.5),(j1,5,0,3.5),(j0,j1,0,z0),(j0,j1,z1,3.5)): caixa('pf',(b-a,.2,d-c),((a+b)/2,3.1,(c+d)/2),pr,eixo=0,bis=0)
    caixa('pl',(.2,8,3.8),(-3.6,-.9,1.9),pr,eixo=1,bis=0); caixa('rod',(10,.08,.22),(0,2.97,.11),br,eixo=0,bis=.01)
    for x in (j0,(j0+j1)/2,j1): caixa('cx',(.09,.14,z1-z0+.1),(x,2.98,(z0+z1)/2),br,bis=.012)
    for z in (z0,(z0+z1)/2,z1): caixa('cx',(j1-j0+.1,.14,.09),((j0+j1)/2,2.98,z),br,bis=.012)
    te=caixa('forro',(9,9,.12),(0,-1.2,3.50),mat('forroB','#F4ECE0',rug=.9),bis=0); te.visible_shadow=False; te.visible_diffuse=False; caixa('sanca',(10,.12,.16),(0,2.95,3.38),br,eixo=0,bis=.02)
    co=mtex('cortB','seda',(1.,1.),rug=.8,tinta='#A8E0C8',cor_mul=1.4)
    for x0 in (j0-.42,j1+.0):
        n=40; X=np.linspace(0,.44,n); P=np.r_[np.c_[x0+X,2.86+.045*np.sin(X*70),np.full(n,.3)],np.c_[x0+X,2.86+.045*np.sin(X*70),np.full(n,2.98)]]; F_=np.array([(i,i+1,n+i+1,n+i) for i in range(n-1)]); malha('cortina',P,F_,co,[(q[0]*2,q[2]*.5) for f in F_ for q in P[f]],True)
    cil('varao',.025,3.0,((j0+j1)/2,2.84,3.02),ouro(),(0,math.pi/2,0))
    pinheiro((-1.55,1.95,0),2.1,6,4.)
    s=mtex('sofa','lona',(2.,2.),alt='lona',fb=.2,rug=.9,tinta='#D86A4A',cor_mul=1.5); s2=mtex('sofa2','lona',(2.,2.),alt='lona',fb=.2,rug=.9,tinta='#E87C5A',cor_mul=1.5)
    X=.85; Y=1.35; caixa('sb',(2.0,.80,.30),(X,Y,.24),s,bis=.06); [caixa('sa',(.92,.72,.18),(X+k*.46,Y-.04,.45),s2,bis=.06) for k in (-1,1)]; caixa('se',(2.0,.26,.80),(X,Y+.42,.62),s,(-.10,0,0),bis=.09); [caixa('sbr',(.24,.86,.62),(X+k*1.06,Y,.36),s,bis=.09) for k in (-1,1)]; caixa('almo',(.42,.16,.40),(X-.80,Y+.20,.74),mat('almoM','#F2A81E',rug=.9),(-.25,-.2,.2),bis=.07)
    if compra: boia(X+.62,Y-.02,.54,.20,'#2563EB',(0,0,0)); caixa('toalhaJ',(.30,.18,.05),(X+.05,Y-.02,.56),mat('toalJ','#F0629A',rug=.95),(0,0,.3),bis=.02)
    else: caixa('almo2',(.40,.16,.38),(X+.80,Y+.20,.73),mat('almoR','#E8708A',rug=.9),(-.25,.2,-.2),bis=.07)
    tp=mtex('tapeteB','lona',(1.,1.),rug=.95,tinta='#E8C890',cor_mul=1.4); torno('tap',[(.001,.02),(1.45,.02),(1.5,.005)],(.55,.2,0),tp,n=60)
    X=2.35; Y=1.75; torno('abj',[(.16,0),(.16,.03),(.03,.05),(.025,1.45),(.001,1.45)],(X,Y,0),ouro(),n=30); torno('abc',[(.26,1.32),(.16,1.68)],(X,Y,0),mat('abaj','#FFDFA0',emi=.6,rug=.9),n=40); luz((X-.25,Y-.45,1.45),25,'#FFB868',.15,True)
    caixa('mes',(.5,.5,.05),(-1.35,-1.35,.42),MAD('#A8683E'),bis=.02); caixa('mp',(.08,.08,.40),(-1.35,-1.35,.2),MAD('#A8683E'),bis=.01); torno('xic',[(.001,0),(.04,0),(.05,.08),(.045,.08),(.001,.01)],(-1.30,-1.32,.445),mat('xicara','#F6F0FA',rug=.3),n=24)
    planta((-1.75,-1.0,0),.8,11)
def B(): sala_julia()
def D(): sala_julia(True)
# ------------------------------------------------------------ fachada de dia (02/01), loja aberta
def H():
    mundo('ceu4_dia',amb='#D0D8FF',forca=1.1,chao='#F0C8A0'); sol((.45,-.55,-.60),3.4,'#FFE6C0',1.8)
    pr=mtex('fach','lona',(.8,.8),alt='lona',fb=.2,rug=.8,tinta='#BFE6EA',cor_mul=1.35); ca=mtex('calc','paver',(.5,.5),alt='paver',fb=.5,rug=.85,tinta='#E0D4C8',cor_mul=1.2); br=mat('caix','#F8EEDC',rug=.7); Hh=3.7
    malha('calcada',[(-12,-9,0),(12,-9,0),(12,2,0),(-12,2,0)],[(0,1,2,3)],ca,[(-12,-9),(12,-9),(12,2),(-12,2)])
    for a,b,c,d in ((-3.4,-2.6,0,2.55),(-.7,-.35,0,2.55),(1.05,1.35,0,2.55),(3.0,3.8,0,2.55),(-2.6,-.7,0,.75),(1.35,3.0,0,.75),(-3.4,3.8,2.55,Hh)): caixa('fc',(b-a,.3,d-c),((a+b)/2,2.0,(c+d)/2),pr,eixo=2,bis=0)
    caixa('cornija',(7.6,.6,.24),(.2,1.95,Hh+.10),br,eixo=0,bis=.04); caixa('interior',(7.0,.1,2.6),(.2,3.3,1.3),mat('dentro','#FFF0D0',emi=.35,rug=.9),bis=0); caixa('vp',(7.0,1.2,.05),(.2,2.7,.73),MAD('#F6F0E8'),eixo=0,bis=0)
    for a,b in ((-2.6,-.7),(1.35,3.0)):
        for x in (a,b): caixa('jq',(.09,.16,1.85),(x,1.88,1.65),br,bis=.012)
        for z in (.75,2.55): caixa('jq',(b-a+.2,.22,.10),((a+b)/2,1.86,z),br,bis=.015)
    caixa('pt',(.10,1.20,2.42),(-.28,1.35,1.21),mat('portao','#3A4A6A',rug=.5,met=.3),eixo=2,bis=.02); caixa('vao',(1.30,.05,2.45),(.35,2.35,1.22),mat('vao','#FFE0C0',emi=.75,rug=.9),bis=0)
    caixa('avi',(.56,.04,.24),(1.20,1.78,1.62),mat('aviA','#2E9E5E',rug=.5),bis=.02); PC.letreiro('ABERTO',(1.20,1.745,1.62),.42,'#FFFFFF'); tubo('avc',[(1.0,1.78,1.74),(1.2,1.78,1.90),(1.4,1.78,1.74)],.008,ouro(),6)
    n=18; w=7.0/n
    for i in range(n): x=-3.3+i*w; malha('toldo',[(x,1.8,2.98),(x+w,1.8,2.98),(x+w,.98,2.62),(x,.98,2.62),(x+w,.96,2.44),(x+w/2,.955,2.39),(x,.96,2.44)],[(0,3,2,1),(3,6,5,4,2)],mat('told%d'%(i%2),(LAR,'#FFF6E8')[i%2],rug=.8))
    placa('PISCINAS DO RENATO',(.2,1.80,3.32),4.8,LAR,'#FFFFFF')
    for x in (-1.65,2.2):   # vitrines com galões e boia
        caixa('vtb',(1.4,.5,.10),(x,2.5,.80),MAD('#F6F0E8',1.2),eixo=0,bis=.01)
        for k in range(3): galao(x-.45+k*.28,2.5,.85,('#E8322E','#2563EB','#2E9E6E')[k],.30,.11)
        boia(x+.42,2.55,.85,.22,'#E8B83A')
    boia(-2.95,1.35,0,.32,'#E8322E',(0,0,0)); boia(-2.95,1.35,.21,.28,'#2563EB',(0,0,0)); galao(3.2,1.2,0,'#2E9E6E'); galao(2.9,1.0,0,'#E8B83A')
    lampadas([(-3.3,.94,2.66),(-1.6,.94,2.66),(.2,.94,2.66),(2.0,.94,2.66),(3.7,.94,2.66)],n=9,q=.10,forca=3.)
    for x,hh,tx in ((-7.6,5.2,'#F0D090'),(8.0,5.6,'#A8C8D8')): caixa('viz',(7.6,3,hh),(x,3.6,hh/2),mtex('viz'+tx,'fachada',(.25,.25),rug=.85,tinta=tx,cor_mul=1.3),bis=.02); caixa('vc',(7.9,3.2,.22),(x,3.6,hh+.1),br,bis=.03)
    cil('post',.05,4.2,(-3.9,.2,2.1),mat('poste','#2A3450',rug=.5),bis=0); torno('lum',[(.001,.22),(.16,.05),(.17,0),(.001,0)],(-3.9,.2,4.1),mat('lumi','#FFF4E0',rug=.4),n=24)
