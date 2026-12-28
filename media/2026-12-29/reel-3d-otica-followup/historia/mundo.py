# mundo.py : Ótica da Marlene por dentro (A, C, E, F, G), sala da Renata (B e D, de dia) e fachada de dia (H)
# Mesma planta do pet shop (28/12), da confeitaria (27/12) e do salão (26/12): balcão, fundo em y=4, mesmas câmeras.
from wavoo3d import *
def cromo(): return mat('cromo','#C8D0DC',rug=.18,met=.85,esp=.9)
def vidro(): return mat('vidroO','#E8F4F8',rug=.05,esp=1.,met=.1)
def bolinhas(P,r,cor,emi=0.):
    V0,F0=ico(1); malha('bol'+cor,np.concatenate([V0*r+np.array(p) for p in P]),np.concatenate([F0+i*len(V0) for i in range(len(P))]),mat('bola'+cor,cor,rug=.25,met=.5 if not emi else 0,esp=.8,emi=emi),liso=True)
def elip(nome,c,r,cor,rug=.7):
    V0,F0=ico(2); malha(nome,V0*np.array(r)+np.array(c),F0,mat(nome+cor,cor,rug=rug,esp=.4),liso=True)
def oculos(x,y,z,cor='#1A1418',s=1.,rot=0.):
    """armação de óculos de frente (olha para -y): dois aros, ponte e hastes para trás"""
    m=mat('arm'+cor,cor,rug=.3,esp=.8); r=.034*s; e=.040*s; ca,sa=math.cos(rot),math.sin(rot)
    P=lambda dx,dy,dz:(x+dx*ca-dy*sa,y+dx*sa+dy*ca,z+dz)
    for k in (-1,1):
        tubo('aro',[P(k*e+r*math.cos(t),0,r*.82*math.sin(t)) for t in np.linspace(0,2*math.pi,25)],.0055*s,m,6)
        tubo('has',[P(k*(e+r),0,r*.3),P(k*(e+r),.11*s,r*.3),P(k*(e+r)*.95,.13*s,-r*.3)],.004*s,m,5)
    tubo('pon',[P(-e+r,0,r*.35),P(0,0,r*.55),P(e-r,0,r*.35)],.005*s,m,5)
CORES_ARM=('#1A1418','#8A3A2A','#2563EB','#C8286A','#B88A20','#2E9E6E','#6A3A8A','#E0A83E')
def expositor(x,y=3.86,w=1.5,seed=0,linhas=(1.15,1.50,1.85,2.20)):
    """painel claro na parede com prateleiras de vidro e armações em fila"""
    caixa('exf',(w+.12,.05,1.55),(x,y+.04,1.68),MAD('#F6F0FA',1.2),eixo=0,bis=.02); luz((x,y-.6,2.6),18,'#FFF0D8',.3,True)
    for i,z in enumerate(linhas):
        caixa('exp',(w,.20,.018),(x,y-.08,z),vidro(),eixo=0,bis=.004); n=int(w/.24)
        for k in range(n): oculos(x-w/2+.16+k*(w-.32)/max(1,n-1),y-.12,z+.04,CORES_ARM[(k+i*3+seed)%8],.95)
def torre(x,y,seed=2):
    """expositor de chão giratório com armações"""
    cil('tp',.035,1.75,(x,y,.875),cromo()); torno('tb',[(.001,0),(.26,0),(.24,.04),(.001,.04)],(x,y,0),cromo(),n=30)
    for i,z in enumerate((.85,1.15,1.45,1.75)):
        torno('td',[(.001,0),(.24,0),(.24,.015),(.001,.015)],(x,y,z),vidro(),n=30)
        for k in range(4): a=k*math.pi/2+.4+i*.3; oculos(x+.17*math.cos(a),y+.17*math.sin(a),z+.045,CORES_ARM[(k+i+seed)%8],.9,a+math.pi/2)
def espelho(x,y,z,h=.42):
    """espelho oval de balcão com pé"""
    torno('epe',[(.001,0),(.09,0),(.08,.02),(.015,.04),(.015,.10),(.001,.10)],(x,y,z),cromo(),n=24)
    V0,F0=ico(2); malha('esp',V0*np.array((h*.36,.012,h*.5))+np.array((x,y,z+.12+h*.5)),F0,mat('espelho','#D8E8F0',rug=.02,met=.95,esp=1.),liso=True)
    tubo('eaz',[(x+h*.36*math.cos(t),y+.002,z+.12+h*.5+h*.5*math.sin(t)) for t in np.linspace(0,2*math.pi,33)],.012,mat('armE','#2E9E8E',rug=.4),6)
def estojo(x,y,z,cor='#2E9E8E'):
    elip('est',(x,y,z+.035),(.09,.035,.035),cor,.4)
def planta(p,h=.9,seed=3):
    r=rg(seed); vaso(p,.17,.30,'#F0E4D0'); B=Buque(); B.folhas((p[0],p[1],p[2]+.30+h*.35),h*.45,46,r,'#3E8E48',.22,.8); B.fecha('planta')
def mesa(x,y):
    """mesinha redonda da espera com cafezinho e um estojo de óculos"""
    torno('mt',[(.001,.70),(.34,.70),(.35,.74),(.001,.74)],(x,y,0),MAD('#F6F0FA',1.2),n=40); cil('mp',.035,.70,(x,y,.35),cromo()); torno('mpe',[(.001,0),(.20,0),(.18,.03),(.001,.03)],(x,y,0),cromo(),n=30)
    torno('xic',[(.001,0),(.04,0),(.05,.08),(.045,.08),(.001,.01)],(x+.12,y-.06,.745),mat('xicara','#F6F0FA',rug=.3),n=24); torno('pr',[(.001,0),(.10,0),(.11,.012),(.001,.012)],(x-.10,y-.05,.745),mat('pratinho','#F6F0FA',rug=.3),n=24)
    estojo(x-.10,y+.08,.74,'#C8286A')
def festa(noite=False):
    """luzinhas douradas e bolas de Ano-Novo"""
    for s in (-1,1): lampadas([(-4.1,s*1.7-.4,3.5),(-1.4,s*1.7,3.6),(1.4,s*1.7,3.6),(4.1,s*1.7-.4,3.5)],forca=5. if noite else 3.5)
    P=[(x,3.80,2.70-.12*(i%3)) for i,x in enumerate(np.linspace(-1.6,1.6,9))]; bolinhas(P[::2],.07,'#E0A83E'); bolinhas(P[1::2],.06,'#E4E4F0')
    for x,z in zip(np.linspace(-1.6,1.6,9),[2.70-.12*(i%3) for i in range(9)]): tubo('fio',[(x,3.82,3.4),(x,3.82,z+.07)],.004,mat('fioD','#C8A040',rug=.4,met=.5),4)
def loja(balc=True,noite=False,pend=True,mesas=True):
    sala3('#E2D0F4',1.35,'#E8EEF4',noite=noite,tex='lona'); placa('ÓTICA DA MARLENE',(0,3.93,3.02),3.6,'#2E9E8E','#FFF4E8')
    expositor(-2.35,seed=0); expositor(2.35,seed=3); festa(noite)
    if mesas: mesa(-2.15,3.0); mesa(2.15,3.0)
    torre(-3.45,2.2,1); torre(3.45,2.3,5); planta((-3.55,.6,0),1.0,5); planta((3.6,.9,0),.9,7)
    torno('tap',[(.001,.02),(1.25,.02),(1.3,.005)],(.1,-.2,0),mtex('tapete','lona',(1.,1.),rug=.95,tinta='#B8E4DC',cor_mul=1.4),n=60)
    if balc:
        balcao(cor='#6CC8B8',tampo='#F6F0FA',almofada='#2E9E8E')
        espelho(-1.15,1.22,.94); [oculos(x,1.12,.975,CORES_ARM[i],1.,0.) for i,x in enumerate((-.62,-.38))]
        caixa('bandeja',(.42,.26,.02),(-.50,1.15,.95),mat('bandeja','#14203F',rug=.6),bis=.005)
        estojo(1.0,1.15,.94,'#2563EB'); estojo(1.30,1.20,.94,'#E0A83E')
    if pend: pendente((0,1.3,2.62) if balc else (0,1.0,2.7),'#2E9E8E',70 if noite else 55)
def A(): loja()
def C(): loja(balc=False); mesa(-.57,1.55); mesa(.63,1.55)
def E(): loja(); caixa('banq',(.62,.40,.10),(.15,.42,.50),MAD('#C08050'),bis=.02); [caixa('bp',(.07,.07,.46),(.15+sx*.24,.42+sy*.13,.23),MAD('#A8683E'),bis=.01) for sx in (-1,1) for sy in (-1,1)]
def F(): loja()
def G(): loja(pend=False)
# ------------------------------------------------------------ a sala da Renata
def sacola(x,y,z,cor='#E0A83E',rot=0.):
    caixa('sac',(.34,.14,.40),(x,y,z+.20),mat('sac'+cor,cor,rug=.7),(0,0,rot),bis=.01)
    tubo('alca',[(x-.08,y,z+.40),(x-.06,y,z+.52),(x+.06,y,z+.52),(x+.08,y,z+.40)],.008,mat('alca','#2A2A3A',rug=.6),6)
def sala_renata(compra=False):
    mundo('ceu4_dia',amb='#D0D8FF',forca=1.1,chao='#F0C8A0'); sol((.45,-.55,-.60),3.4,'#FFE6C0',1.8)
    pr=mtex('parB','damasco_cl',(.5,.5),alt='damasco_cl',fb=.3,rug=.8,esp=.12,tinta='#F4D8C4',cor_mul=1.25); fl=mtex('piso','parquet',(.42,.42),alt='parquet',fb=.25,rug=.35,esp=.45,tinta='#D8B098'); br=mat('caix','#F4ECE0',rug=.7)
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
    s=mtex('sofa','lona',(2.,2.),alt='lona',fb=.2,rug=.9,tinta='#4A7AC8',cor_mul=1.5); s2=mtex('sofa2','lona',(2.,2.),alt='lona',fb=.2,rug=.9,tinta='#5C8CD8',cor_mul=1.5)
    X=.85; Y=1.35; caixa('sb',(2.0,.80,.30),(X,Y,.24),s,bis=.06); [caixa('sa',(.92,.72,.18),(X+k*.46,Y-.04,.45),s2,bis=.06) for k in (-1,1)]; caixa('se',(2.0,.26,.80),(X,Y+.42,.62),s,(-.10,0,0),bis=.09); [caixa('sbr',(.24,.86,.62),(X+k*1.06,Y,.36),s,bis=.09) for k in (-1,1)]; caixa('almo',(.42,.16,.40),(X-.80,Y+.20,.74),mat('almoM','#F2A81E',rug=.9),(-.25,-.2,.2),bis=.07)
    if compra: sacola(X+.68,Y-.05,.54,'#E8322E',.2)
    else: caixa('almo2',(.40,.16,.38),(X+.80,Y+.20,.73),mat('almoR','#E8708A',rug=.9),(-.25,.2,-.2),bis=.07)
    tp=mtex('tapeteB','lona',(1.,1.),rug=.95,tinta='#E8C890',cor_mul=1.4); torno('tap',[(.001,.02),(1.45,.02),(1.5,.005)],(.55,.2,0),tp,n=60)
    X=2.35; Y=1.75; torno('abj',[(.16,0),(.16,.03),(.03,.05),(.025,1.45),(.001,1.45)],(X,Y,0),ouro(),n=30); torno('abc',[(.26,1.32),(.16,1.68)],(X,Y,0),mat('abaj','#FFDFA0',emi=.6,rug=.9),n=40); luz((X-.25,Y-.45,1.45),25,'#FFB868',.15,True)
    caixa('mes',(.5,.5,.05),(-1.35,-1.35,.42),MAD('#A8683E'),bis=.02); caixa('mp',(.08,.08,.40),(-1.35,-1.35,.2),MAD('#A8683E'),bis=.01); torno('xic',[(.001,0),(.04,0),(.05,.08),(.045,.08),(.001,.01)],(-1.30,-1.32,.445),mat('xicara','#F6F0FA',rug=.3),n=24)
    planta((-1.75,-1.0,0),.8,11)
def B(): sala_renata()
def D(): sala_renata(True)
# ------------------------------------------------------------ fachada de dia, ótica aberta
def H():
    mundo('ceu4_dia',amb='#D0D8FF',forca=1.1,chao='#F0C8A0'); sol((.45,-.55,-.60),3.4,'#FFE6C0',1.8)
    pr=mtex('fach','lona',(.8,.8),alt='lona',fb=.2,rug=.8,tinta='#E8DCF4',cor_mul=1.4); ca=mtex('calc','paver',(.5,.5),alt='paver',fb=.5,rug=.85,tinta='#F0DCC8',cor_mul=1.2); br=mat('caix','#F8EEDC',rug=.7); Hh=3.7
    malha('calcada',[(-12,-9,0),(12,-9,0),(12,2,0),(-12,2,0)],[(0,1,2,3)],ca,[(-12,-9),(12,-9),(12,2),(-12,2)])
    for a,b,c,d in ((-3.4,-2.6,0,2.55),(-.7,-.35,0,2.55),(1.05,1.35,0,2.55),(3.0,3.8,0,2.55),(-2.6,-.7,0,.75),(1.35,3.0,0,.75),(-3.4,3.8,2.55,Hh)): caixa('fc',(b-a,.3,d-c),((a+b)/2,2.0,(c+d)/2),pr,eixo=2,bis=0)
    caixa('cornija',(7.6,.6,.24),(.2,1.95,Hh+.10),br,eixo=0,bis=.04); caixa('interior',(7.0,.1,2.6),(.2,3.3,1.3),mat('dentro','#FFF0D0',emi=.35,rug=.9),bis=0); caixa('vp',(7.0,1.2,.05),(.2,2.7,.73),MAD('#F6F0FA'),eixo=0,bis=0)
    for a,b in ((-2.6,-.7),(1.35,3.0)):
        for x in (a,b): caixa('jq',(.09,.16,1.85),(x,1.88,1.65),br,bis=.012)
        for z in (.75,2.55): caixa('jq',(b-a+.2,.22,.10),((a+b)/2,1.86,z),br,bis=.015)
    caixa('pt',(.10,1.20,2.42),(-.28,1.35,1.21),MAD('#2E9E8E',1.7),eixo=2,bis=.02); caixa('vao',(1.30,.05,2.45),(.35,2.35,1.22),mat('vao','#FFE0C0',emi=.75,rug=.9),bis=0)
    caixa('avi',(.56,.04,.24),(1.20,1.78,1.62),mat('aviA','#2E9E5E',rug=.5),bis=.02); PC.letreiro('ABERTO',(1.20,1.745,1.62),.42,'#FFFFFF'); tubo('avc',[(1.0,1.78,1.74),(1.2,1.78,1.90),(1.4,1.78,1.74)],.008,ouro(),6)
    n=18; w=7.0/n
    for i in range(n): x=-3.3+i*w; malha('toldo',[(x,1.8,2.98),(x+w,1.8,2.98),(x+w,.98,2.62),(x,.98,2.62),(x+w,.96,2.44),(x+w/2,.955,2.39),(x,.96,2.44)],[(0,3,2,1),(3,6,5,4,2)],mat('told%d'%(i%2),('#2E9E8E','#FFF6E8')[i%2],rug=.8))
    placa('ÓTICA DA MARLENE',(.2,1.80,3.32),4.6,'#2E9E8E','#FFF4E8')
    for x in (-1.65,2.2):   # vitrines com armações em suportes
        caixa('vtb',(1.4,.5,.10),(x,2.5,.80),MAD('#F6F0FA',1.2),eixo=0,bis=.01)
        for k,s in enumerate((-.45,0,.45)):
            cil('sup',.012,.22,(x+s,2.5,.96),cromo()); torno('sb',[(.001,0),(.07,0),(.06,.015),(.001,.015)],(x+s,2.5,.85),cromo(),n=20)
            oculos(x+s,2.46,1.08,CORES_ARM[(k+(x>0)*3)%8],1.6)
    for x,c in ((-2.95,LL),(3.35,RS)): r=rg(int(x*10)+50); Q=Buque(); vaso((x,1.35,0),.24,.42,'#F0E4D0'); Q.ramo((x,1.35,.68),.36,18,'rosa',c,.16,r); Q.fecha('flv')
    lampadas([(-3.3,.94,2.66),(-1.6,.94,2.66),(.2,.94,2.66),(2.0,.94,2.66),(3.7,.94,2.66)],n=9,q=.10,forca=3.)
    for x,hh,tx in ((-7.6,5.2,'#F0D090'),(8.0,5.6,'#A8C8D8')): caixa('viz',(7.6,3,hh),(x,3.6,hh/2),mtex('viz'+tx,'fachada',(.25,.25),rug=.85,tinta=tx,cor_mul=1.3),bis=.02); caixa('vc',(7.9,3.2,.22),(x,3.6,hh+.1),br,bis=.03)
    cil('post',.05,4.2,(-3.9,.2,2.1),mat('poste','#2A3450',rug=.5),bis=0); torno('lum',[(.001,.22),(.16,.05),(.17,0),(.001,0)],(-3.9,.2,4.1),mat('lumi','#FFF4E0',rug=.4),n=24)
