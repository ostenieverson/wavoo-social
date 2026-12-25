# mundo.py : Boutique da Rose por dentro (B a G) e fachada (A de noite, H de dia)
from wavoo3d import *
COR=('#E8324A','#F58AB0','#FFC62E','#2E8FD8','#3E9E6A','#8E4CCB','#FF7A2E','#F6EFE4')
def pano(cor): return mtex('pano'+cor,'seda',(1.2,1.2),rug=.8,tinta=cor,cor_mul=1.35)
def peca(p,tipo,cor,s=1.,vira=0.):
    """roupa no cabide, de frente: vestido, blusa ou calca. p = gancho do cabide"""
    PF=dict(vestido=[(0,.13),(.05,.15),(.17,.135),(.36,.115),(.60,.21),(.92,.30)],blusa=[(0,.15),(.05,.19),(.18,.17),(.42,.175),(.54,.18)],calca=[(0,.14),(.12,.165),(.5,.15),(.95,.14)])[tipo]
    n,m=17,14; T=np.linspace(0,PF[-1][0],m); W=np.interp(T,*zip(*PF)); V=[];uv=[];F=[]
    for f in (-1,1):
        for t,w in zip(T,W):
            for u in np.linspace(-1,1,n):
                k=t/PF[-1][0]; d=.055*(1-u*u)**.5+.022*math.sin(u*9+vira)*k; x,y=u*w*s,f*d*s
                V.append((p[0]+x*math.cos(vira)-y*math.sin(vira),p[1]+x*math.sin(vira)+y*math.cos(vira),p[2]-(.10+t)*s)); uv.append((u*.5,t))
    for f in (0,1):
        o=f*n*m
        for i in range(m-1):
            for j in range(n-1): a=(o+i*n+j,o+i*n+j+1,o+(i+1)*n+j+1,o+(i+1)*n+j); F.append(a if f==0 else a[::-1])
    malha('roupa',V,F,pano(cor),[uv[i] for q in F for i in q],True)
    mt=mat('cabide','#D8B48A',rug=.5); tubo('cab',[(p[0]-.14*s*math.cos(vira),p[1]-.14*s*math.sin(vira),p[2]-.115*s),(p[0],p[1],p[2]-.055*s),(p[0]+.14*s*math.cos(vira),p[1]+.14*s*math.sin(vira),p[2]-.115*s)],.010,mt,6); tubo('gan',[(p[0],p[1],p[2]-.055*s),(p[0],p[1],p[2]+.01)],.006,ouro(),6)
    if tipo=='blusa':
        for sg in (-1,1): a=np.array([p[0]+sg*.16*s*math.cos(vira),p[1]+sg*.16*s*math.sin(vira),p[2]-.15*s]); tubo('manga',[a,a+[sg*.07*s,0,-.10*s],a+[sg*.10*s,0,-.24*s]],.048*s,pano(cor),10)
def arara(x0,x1,y,z=1.72,L=None,seed=1,pes=True):
    r=rg(seed); cil('var',.018,x1-x0,((x0+x1)/2,y,z),ouro(),(0,math.pi/2,0))
    if pes:
        for x in (x0+.03,x1-.03): cil('pe',.018,z,(x,y,z/2),ouro()); cil('bs',.02,.5,(x,y,.02),ouro(),(math.pi/2,0,0))
    n=int((x1-x0)/.36)
    for i in range(n): t,c=(L[i%len(L)] if L else (('vestido','blusa','calca')[int(r.integers(3))],COR[int(r.integers(7))])); peca((x0+(i+.5)*(x1-x0)/n,y,z),t,c,1.,r.uniform(-.35,.35))
def manequim(p,cor='#E8324A',s=1.,cinto='#FFC62E'):
    """busto com vestido rodado"""
    x,y,z=p; pele=mat('maneq','#F2E2D0',rug=.45,esp=.5); cil('mb',.17*s,.03,(x,y,z+.015),MAD('#8A4E2E')); cil('mh',.018*s,.62*s,(x,y,z+.32*s),ouro())
    torno('busto',[(.001,1.42*s),(.045*s,1.42*s),(.05*s,1.34*s),(.13*s,1.28*s),(.155*s,1.20*s),(.15*s,1.10*s),(.001,1.08*s)],p,pele,n=36)
    n=72; Z=[(1.24,.150),(1.12,.165),(.98,.125),(.92,.130),(.74,.24),(.56,.32),(.46,.345)]; V=[];F=[];U=[]
    for i,(h,r) in enumerate(Z):
        k=max(0,(.92-h)/.46)
        for j in range(n): a=j*2*math.pi/n; R=(r+.028*k*math.sin(a*11))*s; V.append((x+R*math.cos(a),y+R*math.sin(a)*.86,z+h*s))
    for i in range(len(Z)-1):
        for j in range(n): F.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n)); U+=[(j/n*4,i*.2),(j/n*4,i*.2+.2),((j+1)/n*4,i*.2+.2),((j+1)/n*4,i*.2)]
    malha('vest',V,F,pano(cor),U,True); torno('cinto',[(.128*s,.92*s),(.140*s,.93*s),(.140*s,.97*s),(.126*s,.98*s)],p,mat('fita'+cinto,cinto,rug=.35,esp=.6),n=36)
def bolsa(p,cor,s=1.):
    x,y,z=p; caixa('bolsa',(.30*s,.13*s,.21*s),(x,y,z+.105*s),mat('couro'+cor,cor,rug=.4,esp=.5),bis=.03); caixa('fecho',(.05*s,.02*s,.04*s),(x,y-.07*s,z+.13*s),ouro(),bis=.006); tubo('alca',[(x+.10*s*math.cos(a),y,z+.20*s+.13*s*math.sin(a)) for a in np.linspace(0,math.pi,11)],.012*s,mat('couro'+cor,cor,rug=.4,esp=.5),8)
def chapeu(p,cor,fita): torno('chap',[(.001,.13),(.07,.13),(.09,.10),(.095,.02),(.19,.012),(.195,0),(.001,0)],p,mat('palha'+cor,cor,rug=.9),n=36); torno('cfit',[(.094,.018),(.100,.022),(.098,.05),(.092,.052)],p,mat('fita'+fita,fita,rug=.35),n=36)
def pilha(p,cores,w=.30,d=.26):
    for i,c in enumerate(cores): caixa('dobra',(w,d,.052),(p[0]+(i%2)*.008,p[1],p[2]+.027+i*.055),pano(c),bis=.02)
def perfume(p,cor='#F58AB0',s=1.):
    x,y,z=p; caixa('frasco',(.13*s,.07*s,.15*s),(x,y,z+.075*s),mat('vidro'+cor,cor,rug=.08,esp=.9,emi=.12),bis=.022*s); caixa('rot',(.085*s,.004,.055*s),(x,y-.036*s,z+.075*s),mat('rotulo','#FFF6E8',rug=.6),bis=.002); cil('gol',.024*s,.025*s,(x,y,z+.16*s),ouro()); cil('tam',.036*s,.055*s,(x,y,z+.197*s),mat('tampa','#2A2438',rug=.25,esp=.7),bis=.006)
def sacola(p,cor,s=1.,rot=0,fita='#FFE9A8'):
    v=vazio('sac',p); v.rotation_euler=(0,0,rot); m=mat('sacola'+cor,cor,rug=.7); caixa('sc',(.26*s,.13*s,.32*s),(0,0,.16*s),m,pai=v,bis=.006); caixa('sl',(.13*s,.006,.13*s),(0,-.067*s,.16*s),mat('fita'+fita,fita,rug=.35),pai=v,bis=.004)
    for y in (-.05,.05): tubo('sa',[(.07*s*math.cos(a),y*s,.32*s+.09*s*math.sin(a)) for a in np.linspace(0,math.pi,9)],.006,mat('cordao','#8A4E2E'),6,pai=v)
def estante(x,y=3.70,w=1.7,seed=1):
    r=rg(seed)
    for z in (.45,1.02,1.60,2.18): caixa('prat',(w,.44,.06),(x,y,z),MAD('#D8A070'),eixo=0,bis=.012)
    for sx in (-1,1): caixa('mont',(.07,.44,2.4),(x+sx*w/2,y,1.2),MAD('#C08050'),eixo=2,bis=.012)
    for i,z in enumerate((.48,1.05,1.63,2.21)):
        for j in range(3):
            X=x+(j-1)*w*.30; k=(i+j*2+seed)%4; c=COR[(i*3+j+seed)%7]
            if k==0: pilha((X,y-.02,z),[COR[(j+q+seed)%8] for q in range(4)])
            elif k==1: bolsa((X,y-.05,z),c,1.05)
            elif k==2: chapeu((X,y-.04,z),'#F0D8A0',c)
            else: caixa('sap',(.32,.24,.13),(X,y,z+.065),mat('cxs'+c,c,rug=.7),bis=.008); caixa('sap',(.33,.25,.04),(X,y,z+.14),mat('tampa_s','#FFF6E8',rug=.7),bis=.008)
def loja(balc=True,pend=True):
    sala3('#A8DDD2',1.5,'#F2D4B4',tex='lona'); placa('BOUTIQUE DA ROSE',(0,3.93,3.02),3.3,'#A03A50')
    guirlanda((-1.8,3.84,2.58),(1.8,3.84,2.58),3,40); estante(-3.0,seed=1); estante(3.0,seed=2); arara(-1.75,1.75,3.55,1.95,seed=5,pes=False); [cil('ap',.015,.4,(x,3.75,1.95),ouro(),(math.pi/2,0,0)) for x in (-1.7,1.7)]
    for s in (-1,1): lampadas([(-4.1,s*1.7-.4,3.5),(-1.4,s*1.7,3.6),(1.4,s*1.7,3.6),(4.1,s*1.7-.4,3.5)],forca=4.)
    # provador com cortina na direita, tapete, espelho na esquerda
    n=40; X=np.linspace(0,1.2,n); P=np.r_[np.c_[np.full(n,3.55)+.06*np.sin(X*34),.4+X,np.full(n,.12)],np.c_[np.full(n,3.55)+.06*np.sin(X*34),.4+X,np.full(n,2.25)]]; Fc=[(i,n+i,n+i+1,i+1) for i in range(n-1)]; malha('cortina',P,Fc,pano('#C8324A'),[(P[i][1]*2,P[i][2]*.5) for f in Fc for i in f],True); cil('vc',.022,1.35,(3.55,1.0,2.28),ouro(),(math.pi/2,0,0))
    caixa('esp',(.05,.8,1.9),(-3.9,.9,1.15),mat('espelho','#CFE4F4',rug=.05,met=.6,esp=1.),bis=.01); [caixa('em',(.09,.86,.07),(-3.9,.9,z),ouro(),bis=.01) for z in (.18,2.12)]; [caixa('em',(.09,.07,1.98),(-3.9,y,1.15),ouro(),bis=.01) for y in (.48,1.32)]
    torno('tap',[(.001,.02),(1.25,.02),(1.3,.005)],(.1,-.2,0),mtex('tapete','lona',(1.,1.),rug=.95,tinta='#E8B0A0',cor_mul=1.4),n=60)
    manequim((-2.45,1.9,0),'#3E9E6A',1.12); manequim((2.45,2.1,0),'#8E4CCB',1.12); pinheiro((-3.25,2.55,0),1.7,4,4.)
    if balc: balcao(cor='#E8C0A8',tampo='#F0B88A',almofada='#C87A6A'); guirlanda((-1.5,.80,.88),(1.6,.80,.88),21,34,.06)
    if pend and balc: pendente((0,1.3,2.62),'#E8324A',55)
def caixa_():
    """maquininha e pote de canetas no balcao"""
    caixa('maq',(.16,.24,.06),(1.30,1.15,.97),mat('maq','#2A3450',rug=.4,esp=.5),bis=.02); caixa('mt',(.11,.09,.01),(1.30,1.20,1.003),mat('telaM','#9CE4C4',emi=1.),bis=.003)
def B(): loja(); caixa_(); sacola((-1.20,1.2,.94),'#E8324A',.9,.2); pilha((.98,1.28,.94),('#FFC62E','#2E8FD8','#F58AB0')); perto_rosa()
def perto_rosa(): bolsa((-1.55,-.35,.72),'#FFC62E',1.1); caixa('ped',(.5,.5,.72),(-1.55,-.35,.36),MAD('#D8A070'),bis=.02)
def C():
    loja(balc=False); arara(-1.55,1.65,2.15,1.80,seed=11); manequim((-.92,.95,0),'#E8202E',1.18); arara(1.35,2.65,.55,1.55,seed=3); caixa('ped',(.55,.45,.55),(-1.75,-.35,.275),MAD('#D8A070'),bis=.02); chapeu((-1.75,-.35,.55),'#F0D8A0','#E8324A')
def D():
    loja(); caixa_(); presente((-.95,1.15,.94),(.34,.30,.24),'#3E9E6A','#FFD23E',.25); presente((-.92,1.18,1.18),(.24,.22,.15),'#FFF4E0','#D8242E',-.2); sacola((.88,1.2,.94),'#F58AB0',1.05,-.15); caixa('ped',(.45,.45,.80),(1.75,-.25,.40),MAD('#D8A070'),bis=.02); bolsa((1.75,-.25,.80),'#2E8FD8',1.1)
def E():
    loja(balc=False); caixa('vit',(1.9,.50,.92),(.35,-.05,.46),MAD('#E8C0A8',1.6),eixo=0,bis=.02); caixa('vt',(2.0,.58,.06),(.35,-.05,.95),MAD('#F0B88A',1.6),eixo=0,bis=.02)
    for i,(x,c,s) in enumerate(((-.50,'#8E4CCB',1.0),(-.26,'#2E8FD8',.85),(.66,'#FFC62E',.95),(.92,'#3E9E6A',.85))): perfume((x,-.05,.98),c,s)
    torno('bandeja',[(.001,.0),(.17,.0),(.19,.02),(.18,.025),(.16,.01),(.001,.01)],(.20,-.08,.98),ouro(),n=40); perfume((.20,-.08,.99),'#F2628E',1.45); arara(-1.8,-.7,2.2,1.80,seed=13); arara(.8,2.0,2.3,1.80,seed=14)
def F(): loja(); caixa_(); sacola((-1.15,1.2,.94),'#FFC62E',.9,.2); arara(-3.1,-1.9,-.4,1.5,seed=17); manequim((2.35,.1,0),'#FF7A2E',1.1)
def G(): loja(pend=False); caixa_(); sacola((-1.15,1.2,.94),'#E8324A',.95,.2); bolsa((-1.72,-.35,.70),'#F58AB0',1.05); caixa('ped',(.5,.5,.70),(-1.72,-.35,.35),MAD('#D8A070'),bis=.02)
# ------------------------------------------------------------ fachada
def fachada(noite,aberto):
    if noite: mundo('ceu4_noite',amb='#5668D0',forca=.55,chao='#3A2A5A'); sol((.45,.45,-.7),.8,'#8FA4FF',2.)
    else: mundo('ceu4_dia',amb='#A8BCFF',forca=.72,rot=70,chao='#E8B08A'); sol(plano.SOL,4.4,'#FFE4B8',1.)
    pr=mtex('fach','lona',(.8,.8),alt='lona',fb=.2,rug=.8,tinta='#F6A8BA',cor_mul=1.5); ca=mtex('calc','paver',(.5,.5),alt='paver',fb=.5,rug=.85,tinta='#F0DCC8',cor_mul=1.2); br=mat('caix','#F8EEDC',rug=.7); H=3.7
    malha('calcada',[(-12,-9,0),(12,-9,0),(12,2,0),(-12,2,0)],[(0,1,2,3)],ca,[(-12,-9),(12,-9),(12,2),(-12,2)])
    for a,b,c,d in ((-3.4,-2.6,0,2.55),(-.7,-.35,0,2.55),(1.05,1.35,0,2.55),(3.0,3.8,0,2.55),(-2.6,-.7,0,.75),(1.35,3.0,0,.75),(-3.4,3.8,2.55,H)): caixa('fc',(b-a,.3,d-c),((a+b)/2,2.0,(c+d)/2),pr,eixo=2,bis=0)
    caixa('cornija',(7.6,.6,.24),(.2,1.95,H+.10),br,eixo=0,bis=.04); caixa('interior',(7.0,.1,2.6),(.2,3.3,1.3),mat('dentro','#F8D0C0' if not noite else '#6A4A78',emi=.55 if not noite else .10,rug=.9),bis=0); caixa('vp',(7.0,1.2,.05),(.2,2.7,.73),MAD('#D8A070'),eixo=0,bis=0)
    for a,b in ((-2.6,-.7),(1.35,3.0)):
        for x in (a,b): caixa('jq',(.09,.16,1.85),(x,1.88,1.65),br,bis=.012)
        for z in (.75,2.55): caixa('jq',(b-a+.2,.22,.10),((a+b)/2,1.86,z),br,bis=.015)
    if aberto: caixa('pt',(.10,1.20,2.42),(-.28,1.35,1.21),MAD('#A03A50',1.7),eixo=2,bis=.02); caixa('vao',(1.30,.05,2.45),(.35,2.35,1.22),mat('vao','#FFE0C0',emi=.75,rug=.9),bis=0)
    else: caixa('pt',(1.30,.10,2.45),(.35,2.02,1.22),MAD('#A03A50',1.7),eixo=2,bis=.02); caixa('ptv',(.90,.12,1.35),(.35,2.0,1.50),mat('vidp','#8A6A98' if noite else '#FFE9B8',emi=.12 if noite else .6,rug=.2),bis=.01); torno('mac',[(.001,-.04),(.045,-.03),(.05,0),(.001,.04)],(.86,1.92,1.05),ouro(),(math.pi/2,0,0),20)
    # placa FECHADO / ABERTO
    X,Y=(.35,1.86) if not aberto else (1.20,1.78); caixa('avi',(.62 if not aberto else .56,.04,.24),(X,Y,1.62),mat('avi'+str(aberto),'#D8242E' if not aberto else '#2E9E5E',rug=.5),bis=.02); PC.letreiro('FECHADO' if not aberto else 'ABERTO',(X,Y-.035,1.62),.50 if not aberto else .42,'#FFFFFF'); tubo('avc',[(X-.2,Y,1.74),(X,Y,1.90),(X+.2,Y,1.74)],.008,ouro(),6)
    n=18; w=7.0/n
    for i in range(n): x=-3.3+i*w; malha('toldo',[(x,1.8,2.98),(x+w,1.8,2.98),(x+w,.98,2.62),(x,.98,2.62),(x+w,.96,2.44),(x+w/2,.955,2.39),(x,.96,2.44)],[(0,3,2,1),(3,6,5,4,2)],mat('told%d'%(i%2),('#E8324A','#FFF6E8')[i%2],rug=.8))
    placa('BOUTIQUE DA ROSE',(.2,1.80,3.32),4.4,'#A03A50'); manequim((-2.15,2.35,.75),'#E8202E',1.0); manequim((1.80,2.35,.75),'#2E8FD8',1.0); manequim((2.55,2.45,.75),'#FFC62E',1.0,'#E8324A'); bolsa((-1.02,2.25,.76),'#8E4CCB',1.); presente((-1.62,2.55,.76),(.30,.26,.22),'#3E9E6A','#FFD23E',.2)
    for x,c in ((-2.95,VM),(3.35,RS)): r=rg(int(x*10)+50); Q=Buque(); vaso((x,1.35,0),.24,.42,'#F0E4D0'); Q.ramo((x,1.35,.68),.36,18,'rosa',c,.16,r); Q.fecha('flv')
    f=6. if noite else 3.; lampadas([(-3.3,.94,2.66),(-1.6,.94,2.66),(.2,.94,2.66),(2.0,.94,2.66),(3.7,.94,2.66)],n=9,q=.10,forca=f); guirlanda((-3.3,1.70,2.92),(3.7,1.70,2.92),5,64,.09)
    for x,hh,tx in ((-7.6,5.2,'#F0D090'),(8.0,5.6,'#A8C8D8')): caixa('viz',(7.6,3,hh),(x,3.6,hh/2),mtex('viz'+tx,'fachada',(.25,.25),rug=.85,tinta=tx,cor_mul=1.3),bis=.02); caixa('vc',(7.9,3.2,.22),(x,3.6,hh+.1),br,bis=.03)
    if noite:
        luz((-1.6,1.2,2.2),45,'#FFC070',.15,True); luz((1.9,1.2,2.2),35,'#FFC070',.15,True); luz((.35,.9,2.3),25,'#FFC070',.15,True); cil('post',.05,4.2,(-3.9,.2,2.1),mat('poste','#2A3450',rug=.5),bis=0); torno('lum',[(.001,.22),(.16,.05),(.17,0),(.001,0)],(-3.9,.2,4.1),mat('lumi','#FFD890',emi=6.),n=24); luz((-3.7,-.1,3.9),110,'#FFC878',.2,True)
        # celular da loja esquecido na vitrine, aceso
        v=vazio('cel',(-1.42,2.02,.80)); v.rotation_euler=(-.25,0,.05); caixa('cc',(.20,.022,.38),(0,0,.19),mat('celc','#1B2440',rug=.3,esp=.6),pai=v,bis=.02); caixa('ct',(.175,.006,.34),(0,-.012,.19),mat('celt','#9CF0C0',emi=3.2),pai=v,bis=.008); luz((-1.42,1.75,1.05),9,'#8CF0B8',.08,False)
def A(): fachada(True,False)
def H(): fachada(False,True); sacola((-1.25,-.3,0),'#FFC62E',1.2,.3)
