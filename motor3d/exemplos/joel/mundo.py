# mundo.py : floricultura do Seu Joel (A, B, C, E, F), sala da Marta (D) e fachada (G)
from kit import *
import plano, pecas3 as PC
from refina import chao4
def rg(s): return np.random.default_rng(s)
MAD=lambda t='#C98A54',k=1.5: mtex('mad'+t,'tabuado9',(.8,.8),alt='tabuado9_alt',fb=.5,rug=.55,esp=.35,tinta=t,cor_mul=k)
# ------------------------------------------------------------ flores: tudo numa malha so, com cor por vertice
class Buque:
    def __init__(s): s.V=[];s.F=[];s.C=[];s.n=0
    def petala(s,o,d,up,L,w,c0,c1,curva=.25,fundo=.06):
        """petala de base o, direcao d, normal up"""
        d=d/np.linalg.norm(d); l=np.cross(up,d); l/=np.linalg.norm(l)+1e-9; u=np.cross(d,l); P=[]; K=[]
        for t,k in ((0,.18),(.35,.85),(.68,.92),(1,.06)):
            for e in (-1,0,1): P.append(o+d*L*t+l*w*k*e*.5+u*(L*(curva*math.sin(t*2.6)-curva*.9*t*t)+(fundo*L if e else 0))); K.append(c0*(1-t)+c1*t if e else (c0*(1-t)+c1*t)*.80)
        s.V+=P; s.C+=K; s.F+=[(s.n+i*3+j,s.n+i*3+j+1,s.n+i*3+j+4,s.n+i*3+j+3) for i in range(3) for j in (0,1)]; s.n+=12
    def bola(s,o,r,c,ach=1.):
        V,F=ico(1); s.V+=list(V*[r,r,r*ach]+o); s.C+=[c*(.75+.35*(v[2]+1)/2) for v in V]; s.F+=[tuple(int(i)+s.n for i in f) for f in F]; s.n+=len(V)
    def flor(s,o,nrm,tipo,cor,tam,r):
        nrm=nrm/np.linalg.norm(nrm); a=np.array([1,0,0.]) if abs(nrm[0])<.8 else np.array([0,1.,0]); x=np.cross(nrm,a); x/=np.linalg.norm(x); y=np.cross(nrm,x); c=np.array(lin(cor)); am=np.array(lin('#FFC93C')); vd=np.array(lin('#3E8A3E')); g=r.uniform(0,6.28); o=np.array(o,float)
        anel=lambda n,el,L,w,c0,c1,f=0,cv=.25,dz=0.: [s.petala(o+nrm*dz,(x*math.cos(t)+y*math.sin(t))*math.cos(el)+nrm*math.sin(el),nrm*math.cos(el)-(x*math.cos(t)+y*math.sin(t))*math.sin(el),L,w,c0,c1,cv) for t in g+f+np.arange(n)*2*math.pi/n]
        if tipo=='bico': anel(5,-.15,tam*1.05,tam*.50,vd*.8,vd*1.25,.3,.2,-tam*.10); anel(6,.12,tam,tam*.46,c*.72,c,0,.25); anel(5,.50,tam*.68,tam*.36,c*.8,c*1.12,.5,.2,tam*.03); [s.bola(o+nrm*tam*.12+x*math.cos(k*2.1)*tam*.07+y*math.sin(k*2.1)*tam*.07,tam*.075,am) for k in range(3)]
        elif tipo=='marga': anel(11,.10,tam*.85,tam*.26,c*.86,c,0,.15); s.bola(o+nrm*tam*.06,tam*.22,am,.7)
        elif tipo=='rosa': anel(5,.35,tam*.72,tam*.72,c*.62,c,0,.5); anel(5,.75,tam*.62,tam*.62,c*.60,c*1.05,.6,.5,tam*.05); anel(4,1.12,tam*.52,tam*.50,c*.55,c*1.1,.2,.4,tam*.09); s.bola(o+nrm*tam*.24,tam*.20,c*.7)
        elif tipo=='tulipa': anel(3,1.15,tam*.95,tam*.75,c*.65,c*1.05,0,.45); anel(3,1.28,tam*.95,tam*.70,c*.6,c,1.05,.4)
    def folhas(s,o,R,n,r,cor='#4E9A46',tam=.16,sobe=.35):
        c=np.array(lin(cor))
        for _ in range(n):
            a=r.uniform(0,6.28); e=r.uniform(-.25,1.3); d=np.array([math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)+sobe*.3]); p=np.array(o)+d*R*r.uniform(.15,.75); k=r.uniform(.65,1.25); s.petala(p,d+r.normal(0,.25,3),np.array([0,0,1.])+r.normal(0,.3,3),tam*r.uniform(.8,1.5),tam*.40,c*k*.7,c*k,.3)
    def ramo(s,o,R,n,tipo,cores,tam,r,ach=.8,folha='#4E9A46'):
        """bola de folhas com flores por cima"""
        s.folhas(o,R*1.05,int(26+n*2.5),r,folha,R*.62)
        for i in range(n):
            z=1-(i+.5)/n*1.05; t=i*2.39996+r.uniform(0,.3); q=math.sqrt(max(0,1-z*z)); d=np.array([q*math.cos(t),q*math.sin(t),z]); s.flor(np.array(o)+d*[R,R,R*ach]*r.uniform(.88,1.12),d+[0,0,.25],tipo,cores[i%len(cores)],tam*r.uniform(.85,1.15),r)
    def fecha(s,nome): return malha(nome,np.array(s.V),s.F,mat('petala',rug=.55,esp=.25,atrib='cor'),liso=True,cor=np.array(s.C))
VM,RS,BR,AM,LR,LL=('#E8202E','#B80F28'),('#F58AB0','#F25C94'),('#FFF8F0','#FFEFE0'),('#FFC62E','#FFAA1E'),('#FF7A2E','#F25A1E'),('#B070E0','#8E4CCB')
def balde(p,r=.17,h=.34,cor='#B9C2CC'):
    m=mat('lata'+cor,cor,rug=.35,met=.45,esp=.6); torno('balde',[(.001,.01),(r*.78,.01),(r*.80,.03),(r*.98,h-.03),(r*1.05,h-.02),(r*1.05,h),(r*.93,h),(r*.90,h-.05),(.001,h-.05)],p,m,n=28)
def vaso(p,r=.11,h=.17,cor='#D0693E'): torno('vaso',[(.001,0),(r*.68,0),(r*.88,h*.74),(r*1.04,h*.76),(r*1.04,h),(r*.9,h),(r*.86,h*.8),(.001,h*.8)],p,mat('vaso'+cor,cor,rug=.75),n=24)
def lampadas(pts,seed=0,n=16,q=.18,forca=5.):
    """fio com lampadas entre os pontos"""
    CO=('#FFD36A','#FF5A4A','#FFD36A','#7AE08A','#FFD36A'); fio=mat('fio','#2A3A2E',rug=.8); G={}
    for a,b in zip(pts[:-1],pts[1:]):
        a,b=np.array(a,float),np.array(b,float); L=[a+(b-a)*t-np.array([0,0,q*4*t*(1-t)]) for t in np.linspace(0,1,n)]; tubo('fio',L,.007,fio,6)
        for i,p in enumerate(L[:-1]): G.setdefault(CO[i%5],[]).append(p-[0,0,.035])
    V0,F0=ico(1)
    for c,P in G.items(): malha('lamp',np.concatenate([V0*[.026,.026,.036]+p for p in P]),np.concatenate([F0+i*len(V0) for i in range(len(P))]),mat('luzinha'+c,c,emi=forca),liso=True)
def guirlanda(a,b,seed=1,n=60,esp=.10):
    r=rg(seed); B=Buque(); a,b=np.array(a,float),np.array(b,float)
    for i in range(n): p=a+(b-a)*i/(n-1); B.folhas(p,esp,7,r,('#2F7A3E','#3E8E48')[i%2],.13,0)
    for i in range(n//9): p=a+(b-a)*(i+.5)/(n//9)+[0,-esp*.8,0]; B.bola(p,.050,np.array(lin(('#E02A34','#FFC23A')[i%2])))
    B.fecha('guirl')
def pinheiro(p,h=2.1,seed=4,luzes=5.):
    r=rg(seed); B=Buque(); p=np.array(p,float); cil('tronco',.07,.4,(p[0],p[1],p[2]+.2),MAD('#7A4A2E')); vaso(tuple(p),.22,.30,'#C8323A'); L=[]
    for k in range(9):
        t=k/8.; z=p[2]+.42+(h-.55)*t; R=(h*.33)*(1-t)+.05; n=int(30*(1-t)+9)
        for i in range(n*2): a=i*math.pi/n+r.uniform(-.1,.1); d=np.array([math.cos(a),math.sin(a),-.42+r.uniform(-.1,.12)]); c=np.array(lin(('#2A7040','#358248','#205C36')[i%3])); B.petala(np.array([p[0],p[1],z+.12])+d*R*.18,d,np.array([0,0,1.]),R*1.02*r.uniform(.85,1.1),.13,c*.7,c*1.15,.12)
        for i in range(max(2,int(7*(1-t)))): a=r.uniform(0,6.28); q=np.array([p[0]+math.cos(a)*R*.92,p[1]+math.sin(a)*R*.92,z-.20*R-.02]); (B.bola(q,.052,np.array(lin(('#E02A34','#FFC23A','#F4F0FF')[i%3]))) if i%2 else L.append(q))
    B.fecha('pinheiro'); V0,F0=ico(1); malha('pl',np.concatenate([V0*.032+q for q in L]),np.concatenate([F0+i*len(V0) for i in range(len(L))]),mat('luzinha#FFD36A','#FFD36A',emi=luzes),liso=True)
    es=[(math.sin(i*math.pi/5)*(.15 if i%2==0 else .065),math.cos(i*math.pi/5)*(.15 if i%2==0 else .065)) for i in range(10)]; V,F=PC.prisma(es,.05,(p[0],p[1],p[2]+h+.08)); malha('estrela',V,F,mat('estrela','#FFD23E',emi=.8 if luzes>5 else .15,rug=.3))
def presente(p,d,cor,fita,rot=0):
    v=vazio('pres',p); v.rotation_euler=(0,0,rot); caixa('pr',d,(0,0,d[2]/2),mat('pres'+cor,cor,rug=.5),pai=v,bis=.012); f=mat('fita'+fita,fita,rug=.35,esp=.6); caixa('f1',(d[0]*.18,d[1]+.012,d[2]+.012),(0,0,d[2]/2),f,pai=v,bis=.003); caixa('f2',(d[0]+.012,d[1]*.18,d[2]+.012),(0,0,d[2]/2),f,pai=v,bis=.003)
    for s in (-1,1): o=torno('laco',[(.012,-.02),(.05,-.018),(.055,.018),(.012,.02)],(s*.055,0,d[2]+.045),f,(math.pi/2,0,0),18,pai=v)
# ------------------------------------------------------------ a loja
def loja(noite=False,balcao=True,pend=True):
    if noite:
        mundo('ceu4_noite',amb='#4458B0',forca=.34,chao='#2A2A5A'); sol((.55,.35,-.62),.55,'#7C94FF')
    else:
        mundo('ceu4_dia',amb='#D0D8FF',forca=1.15,chao='#F0C8A0'); sol(plano.SOL,3.6,'#FFE2B4',2.)
    fl=mtex('piso','parquet',(.42,.42),alt='parquet',fb=.25,rug=.38,esp=.45,tinta='#F2D4B4',cor_mul=1.2); pr=mtex('par','tabuado9',(.55,.55),alt='tabuado9_alt',fb=.5,rug=.8,esp=.12,tinta='#C4E4D4',cor_mul=3.1)
    malha('piso',[(-5,-7,0),(5,-7,0),(5,4,0),(-5,4,0)],[(0,1,2,3)],fl,[(-5,-7),(5,-7),(5,4),(-5,4)])
    caixa('pf',(10,.2,3.9),(0,4.1,1.95),pr,eixo=2,bis=0)
    for s in (-1,1): caixa('pl',(.2,11,3.9),(s*4.3,-1.4,1.95),pr,eixo=2,bis=0)
    rd=MAD('#A8683E'); caixa('rod',(10,.08,.24),(0,3.97,.12),rd,eixo=0,bis=.01)
    te=[caixa('forro',(9,11,.12),(0,-1.4,3.96),mat('forro','#F6E6CC',rug=.9),bis=0)]+[caixa('viga',(9,.20,.24),(0,y,3.78),rd,eixo=0,bis=.02) for y in (-3.4,-1.6,.2,2.0,3.7)]
    for o in te: o.visible_shadow=False; o.visible_diffuse=False
    # placa e guirlanda no fundo
    caixa('placa',(3.0,.08,.66),(0,3.93,3.02),MAD('#8A4E2E'),eixo=0,bis=.03); PC.letreiro('FLORES DO JOEL',(0,3.86,3.02),2.65,'#FFE9A8')
    guirlanda((-1.7,3.84,2.58),(1.7,3.84,2.58),3,40)
    # estantes: tres andares de cada lado
    r=rg(7); B=Buque(); tipos=[('bico',VM),('marga',BR),('rosa',RS),('bico',VM),('tulipa',AM),('rosa',VM),('marga',AM),('rosa',LL),('bico',VM),('rosa',LR)]; k=0
    for s in (-1,1):
        for z in (.72,1.40,2.08): caixa('prat',(2.5,.46,.07),(s*2.75,3.70,z),MAD('#B87A48'),eixo=0,bis=.012)
        for x in (1.52,3.98): caixa('mont',(.07,.44,2.5),(s*x,3.70,1.25),MAD('#A8683E'),eixo=2,bis=.012)
        for z in (.755,1.435,2.115):
            for x in (1.83,2.42,3.02,3.62): t,c=tipos[k%10]; k+=1; vaso((s*x,3.66,z),.115,.18,('#D0693E','#F0E4D0','#4E8E8A')[k%3]); B.ramo((s*x,3.66,z+.24),.165,9,t,c,.105,r)
        guirlanda((s*1.5,3.46,2.05),(s*4.0,3.46,2.05),8+s,26,.07)
    # baldes em degraus nas laterais e no chao
    for s in (-1,1):
        caixa('deg',(1.0,3.6,.34),(s*3.66,1.5,.17),MAD('#A8683E'),eixo=1,bis=.02)
        for i,y in enumerate((.1,.85,1.6,2.35,3.05)):
            t,c=tipos[(i*3+(s>0)*2)%10]; balde((s*3.62,y,.34),.19,.36); B.ramo((s*3.62,y,.86),.29,14,t,c,.145,r)
            t,c=tipos[(i*3+4+(s>0))%10]; balde((s*2.86,y-.25,0),.18,.34,'#8FA6B8'); B.ramo((s*2.86,y-.25,.50),.27,13,t,c,.14,r)
    B.fecha('flores')
    f=1.6 if noite else 4.
    lampadas([(-4.1,-2.6,3.5),(-1.4,-2.2,3.6),(1.4,-2.2,3.6),(4.1,-2.6,3.5)],forca=f); lampadas([(-4.1,.9,3.5),(-1.4,1.2,3.6),(1.4,1.2,3.6),(4.1,.9,3.5)],forca=f); lampadas([(-4.1,3.8,3.55),(-1.6,3.8,3.5)],forca=f); lampadas([(1.6,3.8,3.5),(4.1,3.8,3.55)],forca=f)
    pinheiro((-2.05,2.75,0),2.05,4,2.5 if noite else 4.)
    if balcao:
        x0,x1,y=-1.55,1.65,1.22; w=x1-x0; c=(x0+x1)/2; caixa('bc',(w-.12,.62,.86),(c,y,.43),MAD('#C08050',1.6),eixo=0,bis=.01); caixa('bt',(w,.80,.08),(c,y,.90),MAD('#E0A468',1.6),eixo=0,bis=.02); caixa('br',(w-.06,.68,.12),(c,y,.06),rd,eixo=0,bis=.015)
        for i in range(4): caixa('alm',(w/4*.76,.04,.52),(x0+w*(i+.5)/4,y-.32,.47),MAD('#A8683E'),eixo=2,bis=.018)
        guirlanda((x0+.05,y-.42,.88),(x1-.05,y-.42,.88),21,34,.065)
        if pend: tubo('fp',[(0,1.3,3.9),(0,1.3,2.72)],.012,mat('fio','#2A3A2E',rug=.8),8); torno('cup',[(.03,.20),(.05,.18),(.09,.10),(.24,-.02),(.25,-.04),(.22,-.03)],(0,1.3,2.58),mat('cupula','#D8392E',rug=.35,esp=.6),n=40); torno('lam',[(.001,-.06),(.05,-.045),(.06,0),(.03,.05)],(0,1.3,2.56),mat('bulbo','#FFE2A0',emi=9.),n=20); luz((0,1.25,2.42),62 if noite else 26,'#FFB860',.10,True)
def arranjo(p,R=.30,seed=5,n=22):
    r=rg(seed); B=Buque(); balde((p[0],p[1],p[2]),.15,.24,'#E8D8B8'); B.ramo((p[0],p[1],p[2]+.40),R,n,'bico',VM,.17,r); [B.flor(np.array(p)+[math.cos(a)*R*.8,math.sin(a)*R*.8,.42+.16*(i%2)],np.array([math.cos(a),math.sin(a),.8]),'marga',BR[0],.12,r) for i,a in enumerate(np.linspace(0,6.28,8)[:-1])]; B.fecha('arranjo')
def perto(L,seed=9):
    """flores rentes a lente: (x,y,z,raio,tipo,cores)"""
    r=rg(seed); B=Buque()
    for x,y,z,R,t,c in L: B.ramo((x,y,z),R,13,t,c,R*.62,r)
    B.fecha('perto')
def tesoura_fitas():
    m=mat('fitaV','#D8242E',rug=.35,esp=.6)
    for x,y,c in ((.15,1.05,'#D8242E'),(.32,1.30,'#FFC23A')): torno('carretel',[(.02,0),(.085,0),(.085,.012),(.06,.015),(.06,.075),(.085,.078),(.085,.09),(.02,.09)],(x,y,.94),mat('fita'+c,c,rug=.35,esp=.6),n=30)
    tubo('fitasolta',[(.15,1.0,.955),(.02,.92,.95),(-.10,.98,.96),(-.22,.86,.95),(-.2,.80,.90),(-.21,.79,.70)],.010,m,6)
def A():
    loja(); perto([(-1.15,-1.05,.98,.20,'bico',VM),(1.25,-.75,.62,.26,'rosa',RS),(-1.35,-.55,.55,.26,'marga',BR)]); [balde((x,y,z-.36),.16,.32) for x,y,z in ((1.25,-.75,.62),(-1.35,-.55,.55))]; caixa('cx',(.44,.44,.66),(-1.15,-1.05,.30),MAD('#B87A48'),bis=.015); vaso((-1.15,-1.05,.63),.13,.2)
    presente((.95,1.1,.94),(.30,.26,.20),'#E8E0F4','#D8242E',.3); arranjo((-1.05,1.2,.94),.24,3,16)
def B():
    loja(pend=False); arranjo((-.12,1.16,.94),.21,5,15); tesoura_fitas(); presente((-1.25,1.25,.94),(.32,.28,.22),'#D8242E','#FFD23E',.2); perto([(-1.75,-.25,1.02,.19,'rosa',RS),(1.9,.05,.70,.24,'bico',VM)]); caixa('cx',(.4,.4,.72),(-1.75,-.25,.36),MAD('#B87A48'),bis=.015); balde((1.9,.05,.28),.16,.34)
def C():
    loja(pend=False); arranjo((-.95,1.2,.94),.26,5,18); presente((.95,1.15,.94),(.34,.30,.24),'#D8242E','#FFD23E',.25); presente((1.0,1.18,1.18),(.24,.22,.16),'#FFF4E0','#3E9A4E',-.2); presente((1.35,1.3,.94),(.22,.22,.30),'#FFC23A','#D8242E',.1)
def E():
    loja(True); arranjo((-.95,1.2,.94),.26,5,18); perto([(1.35,-1.35,.62,.24,'bico',VM),(-1.7,-.9,.60,.24,'marga',BR)]); balde((1.35,-1.35,.22),.16,.34); balde((-1.7,-.9,.20),.16,.34); caixa('banq',(.62,.40,.10),(.15,.42,.50),MAD('#C08050'),bis=.02); [caixa('bp',(.07,.07,.46),(.15+sx*.24,.42+sy*.13,.23),MAD('#A8683E'),bis=.01) for sx in (-1,1) for sy in (-1,1)]
def F():
    loja(pend=False); arranjo((-1.12,1.22,.94),.25,5,18); perto([(-1.62,-.55,.92,.19,'marga',BR),(1.55,-.35,.70,.25,'bico',VM)],4); caixa('cx',(.42,.42,.62),(-1.62,-.55,.33),MAD('#B87A48'),bis=.015); balde((1.55,-.35,.28),.16,.34)
    v=vazio('note',(.42,1.16,.94)); v.rotation_euler=(0,0,math.pi-.32); al=mat('alum','#C4CCDA',rug=.3,met=.6,esp=.6); caixa('nb',(.50,.34,.022),(0,0,.012),al,pai=v,bis=.006); t=vazio('nt',(0,.17,.022),v); t.rotation_euler=(-.28,0,0); caixa('ntl',(.50,.018,.33),(0,0,.165),al,pai=t,bis=.006); caixa('ntt',(.46,.004,.29),(0,-.011,.165),mat('telaN','#9CC4FF',emi=1.4),pai=t,bis=0)
    torno('can',[(.001,.0),(.045,0),(.05,.01),(.05,.11),(.044,.11),(.043,.02),(.001,.02)],(.98,1.02,.94),mat('caneca','#FFC23A',rug=.35),n=28)
# ------------------------------------------------------------ a sala da Marta
def D():
    mundo('ceu4_noite',amb='#6670D0',forca=.80,chao='#6A4A78'); sol((.45,-.55,-.60),.9,'#8FA4FF',2.)
    pr=mtex('par','damasco_no',(.5,.5),alt='damasco_no',fb=.3,rug=.8,esp=.12,cor_mul=1.5); fl=mtex('piso','parquet',(.42,.42),alt='parquet',fb=.25,rug=.35,esp=.45,tinta='#D8B098'); br=mat('caix','#EADCC8',rug=.7)
    malha('piso',[(-5,-5,0),(5,-5,0),(5,3,0),(-5,3,0)],[(0,1,2,3)],fl,[(-5,-5),(5,-5),(5,3),(-5,3)]); j0,j1,z0,z1=.55,2.35,1.05,2.75
    for a,b,c,d in ((-5,j0,0,3.5),(j1,5,0,3.5),(j0,j1,0,z0),(j0,j1,z1,3.5)): caixa('pf',(b-a,.2,d-c),((a+b)/2,3.1,(c+d)/2),pr,eixo=0,bis=0)
    caixa('pl',(.2,8,3.8),(-3.6,-.9,1.9),pr,eixo=1,bis=0); caixa('rod',(10,.08,.22),(0,2.97,.11),br,eixo=0,bis=.01)
    for x in (j0,(j0+j1)/2,j1): caixa('cx',(.09,.14,z1-z0+.1),(x,2.98,(z0+z1)/2),br,bis=.012)
    for z in (z0,(z0+z1)/2,z1): caixa('cx',(j1-j0+.1,.14,.09),((j0+j1)/2,2.98,z),br,bis=.012)
    te=caixa('forro',(9,9,.12),(0,-1.2,3.50),mat('forroD','#8C86C8',rug=.9),bis=0); te.visible_shadow=False; te.visible_diffuse=False; caixa('sanca',(10,.12,.16),(0,2.95,3.38),br,eixo=0,bis=.02)
    co=mtex('cort','seda',(1.,1.),rug=.8,tinta='#E0A04A',cor_mul=1.4)
    for x0 in (j0-.42,j1+.0):
        n=40; X=np.linspace(0,.44,n); P=np.r_[np.c_[x0+X,2.86+.045*np.sin(X*70),np.full(n,.3)],np.c_[x0+X,2.86+.045*np.sin(X*70),np.full(n,2.98)]]; F_=np.array([(i,i+1,n+i+1,n+i) for i in range(n-1)]); malha('cortina',P,F_,co,[(q[0]*2,q[2]*.5) for f in F_ for q in P[f]],True)
    cil('varao',.025,3.0,((j0+j1)/2,2.84,3.02),mat('ouro_m','#E0A83E',rug=.32,met=.55,esp=.8),(0,math.pi/2,0))
    pinheiro((-1.55,1.95,0),2.3,6,7.); luz((-1.45,1.0,1.3),60,'#FFB050',.25,False); presente((-1.15,1.15,0),(.42,.36,.30),'#D8242E','#FFD23E',.3); presente((-1.85,1.05,0),(.34,.34,.24),'#3E9A4E','#FFF4E0',-.2); presente((-.80,1.42,0),(.26,.26,.36),'#F4E8FF','#D8242E',.1)
    s=mtex('sofa','lona',(2.,2.),alt='lona',fb=.2,rug=.9,tinta='#3E8E88',cor_mul=1.5); s2=mtex('sofa2','lona',(2.,2.),alt='lona',fb=.2,rug=.9,tinta='#4CA8A0',cor_mul=1.5)
    X=.85; Y=1.35; caixa('sb',(2.0,.80,.30),(X,Y,.24),s,bis=.06); [caixa('sa',(.92,.72,.18),(X+k*.46,Y-.04,.45),s2,bis=.06) for k in (-1,1)]; caixa('se',(2.0,.26,.80),(X,Y+.42,.62),s,(-.10,0,0),bis=.09); [caixa('sbr',(.24,.86,.62),(X+k*1.06,Y,.36),s,bis=.09) for k in (-1,1)]; caixa('almo',(.42,.16,.40),(X+.70,Y+.20,.74),mat('almo','#FFC23A',rug=.9),(-.25,.2,-.2),bis=.07)
    tp=mtex('tapete','lona',(1.,1.),rug=.95,tinta='#C85A5A',cor_mul=1.4); torno('tap',[(.001,.02),(1.45,.02),(1.5,.005)],(.55,.2,0),tp,n=60)
    X=2.35; Y=1.75; torno('abj',[(.16,0),(.16,.03),(.03,.05),(.025,1.45),(.001,1.45)],(X,Y,0),mat('ouro_m','#E0A83E',rug=.32,met=.55,esp=.8),n=30); torno('abc',[(.26,1.32),(.16,1.68)],(X,Y,0),mat('abaj','#FFDFA0',emi=1.6,rug=.9),n=40); luz((X-.25,Y-.45,1.45),60,'#FFB868',.15,True)
    perto([(-1.35,-1.35,.80,.22,'bico',VM)]); caixa('mes',(.5,.5,.05),(-1.35,-1.35,.42),MAD('#A8683E'),bis=.02); caixa('mp',(.08,.08,.40),(-1.35,-1.35,.2),MAD('#A8683E'),bis=.01); vaso((-1.35,-1.35,.445),.13,.2)
# ------------------------------------------------------------ a fachada
def G():
    mundo('ceu4_dia',amb='#A8BCFF',forca=.72,rot=70,chao='#E8B08A'); sol(plano.SOL,4.4,'#FFE4B8',1.)
    tj=mtex('tij','tijolo',(.7,.7),alt='tijolo',fb=.6,rug=.85,tinta='#F0B090',cor_mul=1.35); ca=mtex('calc','paver',(.5,.5),alt='paver',fb=.5,rug=.85,tinta='#F0DCC8',cor_mul=1.2); br=mat('caix','#F6EAD6',rug=.7); vm=MAD('#C8323A',1.7)
    malha('calcada',[(-12,-9,0),(12,-9,0),(12,2,0),(-12,2,0)],[(0,1,2,3)],ca,[(-12,-9),(12,-9),(12,2),(-12,2)])
    H=3.7
    for a,b,c,d in ((-3.4,-2.6,0,2.55),(-.7,-.35,0,2.55),(1.05,1.35,0,2.55),(3.0,3.8,0,2.55),(-2.6,-.7,0,.75),(1.35,3.0,0,.75),(-3.4,3.8,2.55,H)): caixa('fc',(b-a,.3,d-c),((a+b)/2,2.0,(c+d)/2),tj,eixo=0,bis=0)
    caixa('cornija',(7.6,.6,.24),(.2,1.95,H+.10),br,eixo=0,bis=.04); caixa('interior',(7.0,.1,2.6),(.2,3.3,1.3),mat('dentro','#F8DCA0',emi=.55,rug=.9),bis=0)
    for a,b in ((-2.6,-.7),(1.35,3.0)):
        for x in (a,b,(a+b)/2): caixa('jq',(.09,.16,1.85),(x,1.88,1.65),br,bis=.012)
        for z in (.75,2.55): caixa('jq',(b-a+.2,.22,.10),((a+b)/2,1.86,z),br,bis=.015)
    caixa('pt',(1.30,.10,2.45),(.35,2.02,1.22),MAD('#2F8A74',1.7),eixo=2,bis=.02); caixa('ptv',(.84,.12,1.2),(.35,2.0,1.55),mat('vidp','#FFE9B8',emi=.6,rug=.2),bis=.01); torno('mac',[(.001,-.04),(.045,-.03),(.05,0),(.001,.04)],(.86,1.92,1.05),mat('ouro_m','#E0A83E',rug=.32,met=.55,esp=.8),(math.pi/2,0,0),20)
    # toldo listrado
    n=18; w=7.0/n
    for i in range(n): x=-3.3+i*w; malha('toldo',[(x,1.8,2.98),(x+w,1.8,2.98),(x+w,.78,2.56),(x,.78,2.56),(x+w,.76,2.36),(x+w/2,.755,2.31),(x,.76,2.36)],[(0,3,2,1),(3,6,5,4,2)],mat('told%d'%(i%2),('#E8323A','#FFF6E8')[i%2],rug=.8))
    caixa('placa',(3.9,.12,.66),(.2,1.80,3.30),MAD('#8A4E2E'),eixo=0,bis=.03); PC.letreiro('FLORES DO JOEL',(.2,1.70,3.30),3.5,'#FFE9A8')
    r=rg(12); Q=Buque(); T=[('bico',VM),('marga',BR),('rosa',RS),('tulipa',AM),('bico',VM),('rosa',LL),('rosa',LR)]
    for i,x in enumerate((-3.0,-2.45,-1.9,-1.35,-.80,1.55,2.1,2.65,3.2)): t,c=T[i%7]; balde((x,1.35,0),.19,.36,('#B9C2CC','#8FA6B8')[i%2]); Q.ramo((x,1.35,.54),.29,14,t,c,.145,r)
    for i,x in enumerate((-2.7,-2.1,-1.5,2.0,2.7)): t,c=T[(i+3)%7]; balde((x,.80,0),.17,.30); Q.ramo((x,.80,.44),.25,12,t,c,.13,r)
    for i,x in enumerate((-2.2,-1.65,-1.1,1.75,2.2,2.65)): t,c=T[(i*2)%7]; vaso((x,2.0,.80),.13,.2,'#F0E4D0'); Q.ramo((x,2.0,1.12),.20,10,t,c,.12,r)
    Q.fecha('flores'); lampadas([(-3.3,.74,2.60),(-1.6,.74,2.60),(.2,.74,2.60),(2.0,.74,2.60),(3.7,.74,2.60)],n=9,q=.10,forca=3.); guirlanda((-3.3,1.70,2.92),(3.7,1.70,2.92),5,64,.09)
    for x,hh,tx in ((-7.6,5.2,'#F0D090'),(8.0,5.6,'#A8C8D8')): caixa('viz',(7.6,3,hh),(x,3.6,hh/2),mtex('viz'+tx,'fachada',(.25,.25),rug=.85,tinta=tx,cor_mul=1.3),bis=.02); caixa('vc',(7.9,3.2,.22),(x,3.6,hh+.1),br,bis=.03)
    perto([(-1.55,-2.2,.55,.24,'bico',VM),(1.75,-1.7,.52,.24,'rosa',RS)],6); balde((-1.55,-2.2,.16),.16,.34); balde((1.75,-1.7,.13),.16,.34)
