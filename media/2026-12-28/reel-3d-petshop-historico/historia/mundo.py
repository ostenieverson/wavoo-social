# mundo.py : Pet do Toninho por dentro (A, C, E, F, G), sala da Carla com a Pipoca (B e D, de dia) e fachada de dia (H)
# Mesma planta da confeitaria (27/12) e do salão (26/12): balcão, fundo em y=4, mesmas câmeras.
from wavoo3d import *
def cromo(): return mat('cromo','#C8D0DC',rug=.18,met=.85,esp=.9)
def bolinhas(P,r,cor,emi=0.):
    V0,F0=ico(1); malha('bol'+cor,np.concatenate([V0*r+np.array(p) for p in P]),np.concatenate([F0+i*len(V0) for i in range(len(P))]),mat('bola'+cor,cor,rug=.25,met=.5 if not emi else 0,esp=.8,emi=emi),liso=True)

def elip(nome,c,r,cor,rug=.7):
    V0,F0=ico(2); malha(nome,V0*np.array(r)+np.array(c),F0,mat(nome+cor,cor,rug=rug,esp=.4),liso=True)
def cachorro(p,cor='#E8C890',cor2='#A8743E',deitado=False,s=1.):
    """cachorrinho de pelúcia: corpo, cabeça, focinho, orelhas caídas, patas e rabo (olha para -y)"""
    x,y,z=p; S=lambda v:v*s
    zc=z+S(.13 if deitado else .22)
    elip('cco',(x,y+S(.05),zc),(S(.15),S(.22),S(.12)),cor)
    if not deitado:
        for dx in (-1,1):
            for dy in (-1,1): cil('cpa',S(.04),S(.16),(x+dx*S(.08),y+S(.05)+dy*S(.13),z+S(.08)),mat('cpa'+cor,cor,rug=.7))
    else:
        for dx in (-1,1): elip('cpa',(x+dx*S(.08),y-S(.15),z+S(.05)),(S(.045),S(.09),S(.04)),cor)
    hz=zc+S(.15); hy=y-S(.16)
    elip('ccab',(x,hy,hz),(S(.12),S(.11),S(.11)),cor); elip('cfo',(x,hy-S(.10),hz-S(.03)),(S(.065),S(.06),S(.05)),'#FFF4E4')
    elip('cnar',(x,hy-S(.16),hz-S(.01)),(S(.022),S(.016),S(.018)),'#1A1418',.3)
    for dx in (-1,1):
        elip('colho',(x+dx*S(.045),hy-S(.095),hz+S(.035)),(S(.016),S(.012),S(.018)),'#1A1418',.15)
        elip('corel',(x+dx*S(.12),hy+S(.01),hz-S(.02)),(S(.035),S(.06),S(.10)),cor2)
    tubo('crab',[(x,y+S(.25),zc+S(.02)),(x+S(.03),y+S(.32),zc+S(.10)),(x+S(.06),y+S(.34),zc+S(.18))],S(.025),mat('crab'+cor2,cor2,rug=.7),8)
    caixa('ccol',(S(.20),S(.05),S(.03)),(x,hy+S(.05),hz-S(.10)),mat('coleira','#E03A3E',rug=.4),bis=.005)
def caminha(p,cor='#2563EB',dog=None):
    x,y,z=p; torno('cama',[(.001,.03),(.30,.03),(.36,.06),(.40,.16),(.36,.20),(.30,.14),(.001,.12)],(x,y,z),mtex('cama'+cor,'lona',(1.,1.),rug=.95,tinta=cor,cor_mul=1.4),n=48)
    if dog: cachorro((x,y,z+.10),*dog,deitado=True,s=.9)
def osso(x,y,z,cor='#F6F0E4',rot=0.):
    m=mat('osso'+cor,cor,rug=.6); cil('oss',.025,.20,(x,y,z),m,(0,math.pi/2,rot))
    for s in (-1,1):
        for t in (-1,1): elip('osp',(x+s*.10*math.cos(rot)-t*.025*math.sin(rot),y+s*.10*math.sin(rot)+t*.025*math.cos(rot),z),(.03,.03,.03),cor,.6)
def saco(x,y,z,cor='#E03A3E',w=.22,h=.34):
    caixa('saco',(w,.12,h),(x,y,z+h/2),mat('saco'+cor,cor,rug=.55,esp=.6),bis=.03); caixa('rot',(w*.75,.125,h*.35),(x,y-.002,z+h*.45),mat('rotulo','#FFF8EC',rug=.6),bis=.01)
    elip('pata',(x,y-.066,z+h*.45),(.03,.005,.03),cor,.5)
def pote(x,y,z,cor='#F2A81E',h=.18):
    torno('pote',[(.001,0),(.06,0),(.065,.02),(.065,h*.85),(.05,h*.92),(.05,h),(.001,h)],(x,y,z),mat('vpote','#E8F0F4',rug=.08,esp=1.,met=.1),n=22); torno('doce',[(.001,0),(.055,0),(.055,h*.6),(.001,h*.6)],(x,y,z+.01),mat('doce'+cor,cor,rug=.5),n=20); cil('tpo',.055,.03,(x,y,z+h+.015),mat('tpote','#2563EB',rug=.4))
def prateleira(x,y=3.78,w=1.3,seed=1):
    SC=('#E03A3E','#2E9E6E','#F08A24','#2563EB')
    for i,z in enumerate((.95,1.45,1.95)):
        caixa('prat',(w,.30,.05),(x,y,z),MAD('#F6F0FA',1.2),eixo=0,bis=.01)
        if i==1: [pote(x+(k-1.5)*.26,y,z+.025,('#8A4A2A','#F2A81E','#C8286A','#2E9E6E')[(k+seed)%4]) for k in range(4)]
        elif i==0: [saco(x+(k-1)*.34,y,z+.025,SC[(k+seed)%4]) for k in range(3)]
        else: [elip('bola',(x+(k-1.5)*.24,y,z+.10),(.07,.07,.07),('#E8323A','#F2C21E','#2E9E6E','#2563EB')[k],.4) for k in range(4)]
def planta(p,h=.9,seed=3):
    r=rg(seed); vaso(p,.17,.30,'#F0E4D0'); B=Buque(); B.folhas((p[0],p[1],p[2]+.30+h*.35),h*.45,46,r,'#3E8E48',.22,.8); B.fecha('planta')
def banheira(x,y,noite=False):
    """banheira de banho e tosa em inox, com chuveirinho e toalhas"""
    cr=mat('inox','#B8C0CC',rug=.3,met=.8,esp=.8)
    for dx in (-1,1):
        for dy in (-1,1): cil('bpe',.03,.85,(x+dx*.40,y+dy*.28,.425),cr)
    caixa('bfu',(.95,.70,.05),(x,y,.88),cr,bis=.01)
    for a,b,c_ in (((.95,.04,.40),(x,y-.33,1.08),0),((.95,.04,.40),(x,y+.33,1.08),0),((.04,.70,.40),(x-.46,y,1.08),0),((.04,.70,.40),(x+.46,y,1.08),0)): caixa('bpa',a,b,cr,bis=.01)
    tubo('chu',[(x+.38,y+.30,1.28),(x+.38,y+.30,1.75),(x+.20,y+.20,1.85),(x+.05,y+.05,1.70)],.02,cromo(),8); cil('chc',.05,.06,(x+.05,y+.05,1.66),cromo())
    for k,c_ in enumerate(('#F0629A','#5C9CFF','#FFC060')): caixa('toa',(.30,.22,.08),(x,y+.95,.10+k*.085),mtex('toalha'+c_,'lona',(1.,1.),rug=.95,tinta=c_,cor_mul=1.4),bis=.03)
    luz((x,y-.9,1.6),14,'#FFF0D8',.3,True)
def mesa(x,y,cli=True):
    """mesinha redonda da espera com cafezinho e um osso de brinquedo"""
    torno('mt',[(.001,.70),(.34,.70),(.35,.74),(.001,.74)],(x,y,0),MAD('#F6F0FA',1.2),n=40); cil('mp',.035,.70,(x,y,.35),cromo()); torno('mpe',[(.001,0),(.20,0),(.18,.03),(.001,.03)],(x,y,0),cromo(),n=30)
    torno('xic',[(.001,0),(.04,0),(.05,.08),(.045,.08),(.001,.01)],(x+.12,y-.06,.745),mat('xicara','#F6F0FA',rug=.3),n=24); torno('pr',[(.001,0),(.10,0),(.11,.012),(.001,.012)],(x-.10,y-.05,.745),mat('pratinho','#F6F0FA',rug=.3),n=24)
    osso(x-.10,y-.05,.77,'#F2C21E',.4)
def festa(noite=False):
    """luzinhas douradas e bolas de Ano-Novo"""
    for s in (-1,1): lampadas([(-4.1,s*1.7-.4,3.5),(-1.4,s*1.7,3.6),(1.4,s*1.7,3.6),(4.1,s*1.7-.4,3.5)],forca=5. if noite else 3.5)
    P=[(x,3.80,2.70-.12*(i%3)) for i,x in enumerate(np.linspace(-1.6,1.6,9))]; bolinhas(P[::2],.07,'#E0A83E'); bolinhas(P[1::2],.06,'#E4E4F0')
    for x,z in zip(np.linspace(-1.6,1.6,9),[2.70-.12*(i%3) for i in range(9)]): tubo('fio',[(x,3.82,3.4),(x,3.82,z+.07)],.004,mat('fioD','#C8A040',rug=.4,met=.5),4)
def quadro_pata(x,cor='#2563EB'):
    """quadro na parede com uma pata em relevo"""
    caixa('qm',(1.05,.06,1.25),(x,3.92,1.85),MAD('#F6F0FA',1.2),bis=.02); caixa('qf',(.92,.03,1.12),(x,3.88,1.85),mat('qfundo','#E6F0FF',rug=.8),bis=.005)
    elip('qp',(x,3.85,1.72),(.20,.03,.17),cor,.5)
    for dx,dz in ((-.21,.0),(-.08,.13),(.08,.13),(.21,.0)): elip('qd',(x+dx,3.85,1.95+dz),(.065,.03,.08),cor,.5)
def loja(balc=True,noite=False,pend=True,mesas=True):
    sala3('#FFE2A0',1.35,'#E8EEF4',noite=noite,tex='lona'); placa('PET DO TONINHO',(0,3.93,3.02),3.4,'#2563EB','#FFF4E8')
    quadro_pata(-2.15); quadro_pata(2.15,'#2E9E6E'); festa(noite)
    if mesas: mesa(-2.15,3.0); mesa(2.15,3.0)
    banheira(-3.45,2.2,noite); prateleira(3.55,3.78,1.1,2); planta((-3.55,.6,0),1.0,5); planta((3.6,.9,0),.9,7)
    caminha((3.35,2.3,0),'#C8286A',('#FFFFFF','#E8C890'))
    torno('tap',[(.001,.02),(1.25,.02),(1.3,.005)],(.1,-.2,0),mtex('tapete','lona',(1.,1.),rug=.95,tinta='#A8C8F0',cor_mul=1.4),n=60)
    if balc:
        balcao(cor='#5C9CFF',tampo='#F6F0FA',almofada='#2563EB')
        for i,x in enumerate((-1.32,-1.06,-.80)): pote(x,1.18,.94,('#8A4A2A','#F2A81E','#2E9E6E')[i])
        osso(1.0,1.15,.97,'#F6F0E4',.3); saco(1.38,1.18,.94,'#E03A3E',.20,.30)
    if pend: pendente((0,1.3,2.62) if balc else (0,1.0,2.7),'#2563EB',70 if noite else 55)
def A(): loja()
def C():
    loja(balc=False); mesa(-.57,1.55); mesa(.63,1.55)
    caminha((-1.6,2.45,0),'#F08A24',('#8A5A3A','#4A2E1E'))
def E(): loja(); caixa('banq',(.62,.40,.10),(.15,.42,.50),MAD('#C08050'),bis=.02); [caixa('bp',(.07,.07,.46),(.15+sx*.24,.42+sy*.13,.23),MAD('#A8683E'),bis=.01) for sx in (-1,1) for sy in (-1,1)]
def F(): loja()
def G(): loja(pend=False)
# ------------------------------------------------------------ a sala da Carla, com a Pipoca no sofá
def sala_marta(tarde=False):
    if tarde: mundo('ceu4_dia',amb='#FFC8A8',forca=.95,rot=40,chao='#E8A880'); sol((.65,-.35,-.45),3.0,'#FFB878',1.6)
    else: mundo('ceu4_dia',amb='#D0D8FF',forca=1.1,chao='#F0C8A0'); sol((.45,-.55,-.60),3.4,'#FFE6C0',1.8)
    pr=mtex('parB','damasco_cl',(.5,.5),alt='damasco_cl',fb=.3,rug=.8,esp=.12,tinta='#D4E6C4',cor_mul=1.25); fl=mtex('piso','parquet',(.42,.42),alt='parquet',fb=.25,rug=.35,esp=.45,tinta='#D8B098'); br=mat('caix','#F4ECE0',rug=.7)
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
    s=mtex('sofa','lona',(2.,2.),alt='lona',fb=.2,rug=.9,tinta='#C85A4A',cor_mul=1.5); s2=mtex('sofa2','lona',(2.,2.),alt='lona',fb=.2,rug=.9,tinta='#D87060',cor_mul=1.5)
    X=.85; Y=1.35; caixa('sb',(2.0,.80,.30),(X,Y,.24),s,bis=.06); [caixa('sa',(.92,.72,.18),(X+k*.46,Y-.04,.45),s2,bis=.06) for k in (-1,1)]; caixa('se',(2.0,.26,.80),(X,Y+.42,.62),s,(-.10,0,0),bis=.09); [caixa('sbr',(.24,.86,.62),(X+k*1.06,Y,.36),s,bis=.09) for k in (-1,1)]; caixa('almo',(.42,.16,.40),(X-.80,Y+.20,.74),mat('almoM','#F2A81E',rug=.9),(-.25,-.2,.2),bis=.07); cachorro((X+.62,Y-.02,.52),'#E8C890','#A8743E',True,.95)
    tp=mtex('tapeteB','lona',(1.,1.),rug=.95,tinta='#E8C890',cor_mul=1.4); torno('tap',[(.001,.02),(1.45,.02),(1.5,.005)],(.55,.2,0),tp,n=60)
    X=2.35; Y=1.75; torno('abj',[(.16,0),(.16,.03),(.03,.05),(.025,1.45),(.001,1.45)],(X,Y,0),ouro(),n=30); torno('abc',[(.26,1.32),(.16,1.68)],(X,Y,0),mat('abaj','#FFDFA0',emi=1.2 if tarde else .6,rug=.9),n=40); luz((X-.25,Y-.45,1.45),45 if tarde else 25,'#FFB868',.15,True)
    caixa('mes',(.5,.5,.05),(-1.35,-1.35,.42),MAD('#A8683E'),bis=.02); caixa('mp',(.08,.08,.40),(-1.35,-1.35,.2),MAD('#A8683E'),bis=.01); torno('xic',[(.001,0),(.04,0),(.05,.08),(.045,.08),(.001,.01)],(-1.30,-1.32,.445),mat('xicara','#F6F0FA',rug=.3),n=24)
    planta((-1.75,-1.0,0),.8,11)
    if tarde: luz((1.45,2.6,2.0),120,'#FFB070',.6,False)
def B(): sala_marta()
def D(): sala_marta()
# ------------------------------------------------------------ fachada de dia, pet shop aberto
def H():
    mundo('ceu4_dia',amb='#D0D8FF',forca=1.1,chao='#F0C8A0'); sol((.45,-.55,-.60),3.4,'#FFE6C0',1.8)
    pr=mtex('fach','lona',(.8,.8),alt='lona',fb=.2,rug=.8,tinta='#FFE2A0',cor_mul=1.4); ca=mtex('calc','paver',(.5,.5),alt='paver',fb=.5,rug=.85,tinta='#F0DCC8',cor_mul=1.2); br=mat('caix','#F8EEDC',rug=.7); Hh=3.7
    malha('calcada',[(-12,-9,0),(12,-9,0),(12,2,0),(-12,2,0)],[(0,1,2,3)],ca,[(-12,-9),(12,-9),(12,2),(-12,2)])
    for a,b,c,d in ((-3.4,-2.6,0,2.55),(-.7,-.35,0,2.55),(1.05,1.35,0,2.55),(3.0,3.8,0,2.55),(-2.6,-.7,0,.75),(1.35,3.0,0,.75),(-3.4,3.8,2.55,Hh)): caixa('fc',(b-a,.3,d-c),((a+b)/2,2.0,(c+d)/2),pr,eixo=2,bis=0)
    caixa('cornija',(7.6,.6,.24),(.2,1.95,Hh+.10),br,eixo=0,bis=.04); caixa('interior',(7.0,.1,2.6),(.2,3.3,1.3),mat('dentro','#FFF0D0',emi=.35,rug=.9),bis=0); caixa('vp',(7.0,1.2,.05),(.2,2.7,.73),MAD('#F6F0FA'),eixo=0,bis=0)
    for a,b in ((-2.6,-.7),(1.35,3.0)):
        for x in (a,b): caixa('jq',(.09,.16,1.85),(x,1.88,1.65),br,bis=.012)
        for z in (.75,2.55): caixa('jq',(b-a+.2,.22,.10),((a+b)/2,1.86,z),br,bis=.015)
    caixa('pt',(.10,1.20,2.42),(-.28,1.35,1.21),MAD('#2563EB',1.7),eixo=2,bis=.02); caixa('vao',(1.30,.05,2.45),(.35,2.35,1.22),mat('vao','#FFE0C0',emi=.75,rug=.9),bis=0)
    caixa('avi',(.56,.04,.24),(1.20,1.78,1.62),mat('aviA','#2E9E5E',rug=.5),bis=.02); PC.letreiro('ABERTO',(1.20,1.745,1.62),.42,'#FFFFFF'); tubo('avc',[(1.0,1.78,1.74),(1.2,1.78,1.90),(1.4,1.78,1.74)],.008,ouro(),6)
    n=18; w=7.0/n
    for i in range(n): x=-3.3+i*w; malha('toldo',[(x,1.8,2.98),(x+w,1.8,2.98),(x+w,.98,2.62),(x,.98,2.62),(x+w,.96,2.44),(x+w/2,.955,2.39),(x,.96,2.44)],[(0,3,2,1),(3,6,5,4,2)],mat('told%d'%(i%2),('#2563EB','#FFF6E8')[i%2],rug=.8))
    placa('PET DO TONINHO',(.2,1.80,3.32),4.4,'#2563EB','#FFF4E8')
    for x in (-1.65,2.2):   # vitrines com ração, brinquedos e uma caminha
        caixa('vtb',(1.4,.5,.10),(x,2.5,.80),MAD('#F6F0FA',1.2),eixo=0,bis=.01)
        if x<0: [saco(x+s,2.5,.85,('#E03A3E','#2E9E6E','#F08A24')[k]) for k,s in enumerate((-.45,0,.45))]
        else: caminha((x,2.5,.85),'#2563EB',('#E8C890','#A8743E'))
    for x,c in ((-2.95,LL),(3.35,RS)): r=rg(int(x*10)+50); Q=Buque(); vaso((x,1.35,0),.24,.42,'#F0E4D0'); Q.ramo((x,1.35,.68),.36,18,'rosa',c,.16,r); Q.fecha('flv')
    lampadas([(-3.3,.94,2.66),(-1.6,.94,2.66),(.2,.94,2.66),(2.0,.94,2.66),(3.7,.94,2.66)],n=9,q=.10,forca=3.)
    for x,hh,tx in ((-7.6,5.2,'#F0D090'),(8.0,5.6,'#A8C8D8')): caixa('viz',(7.6,3,hh),(x,3.6,hh/2),mtex('viz'+tx,'fachada',(.25,.25),rug=.85,tinta=tx,cor_mul=1.3),bis=.02); caixa('vc',(7.9,3.2,.22),(x,3.6,hh+.1),br,bis=.03)
    cil('post',.05,4.2,(-3.9,.2,2.1),mat('poste','#2A3450',rug=.5),bis=0); torno('lum',[(.001,.22),(.16,.05),(.17,0),(.001,0)],(-3.9,.2,4.1),mat('lumi','#FFF4E0',rug=.4),n=24); cachorro((1.75,.55,0),'#FFFFFF','#E8C890')
