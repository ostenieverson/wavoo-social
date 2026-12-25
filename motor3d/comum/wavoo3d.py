# wavoo3d.py : pecas 3D prontas (madeira, flores, luzinhas, guirlanda, pinheiro, presentes, balcao, sala simples)
# Use na mundo.py de cada historia:  from wavoo3d import *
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
def ouro(): return mat('ouro_m','#E0A83E',rug=.32,met=.55,esp=.8)
def sala3(par='#C4E4D4',mul=3.1,piso='#F2D4B4',noite=False,madeira='#A8683E',forro='#F6E6CC',tex='tabuado9'):
    """caixa da loja por dentro: fundo em y=4, laterais em x=+-4.3, camera em y negativo. Luz de dia ou de noite"""
    if noite: mundo('ceu4_noite',amb='#4458B0',forca=.34,chao='#2A2A5A'); sol((.55,.35,-.62),.55,'#7C94FF')
    else: mundo('ceu4_dia',amb='#D0D8FF',forca=1.15,chao='#F0C8A0'); sol(plano.SOL,3.6,'#FFE2B4',2.)
    fl=mtex('piso','parquet',(.42,.42),alt='parquet',fb=.25,rug=.38,esp=.45,tinta=piso,cor_mul=1.2); pr=mtex('par',tex,(.55,.55),alt=tex+('_alt' if tex=='tabuado9' else ''),fb=.5 if tex=='tabuado9' else .2,rug=.8,esp=.12,tinta=par,cor_mul=mul)
    malha('piso',[(-5,-7,0),(5,-7,0),(5,4,0),(-5,4,0)],[(0,1,2,3)],fl,[(-5,-7),(5,-7),(5,4),(-5,4)]); caixa('pf',(10,.2,3.9),(0,4.1,1.95),pr,eixo=2,bis=0)
    for s in (-1,1): caixa('pl',(.2,11,3.9),(s*4.3,-1.4,1.95),pr,eixo=2,bis=0)
    rd=MAD(madeira); caixa('rod',(10,.08,.24),(0,3.97,.12),rd,eixo=0,bis=.01); te=[caixa('forro',(9,11,.12),(0,-1.4,3.96),mat('forro',forro,rug=.9),bis=0)]+[caixa('viga',(9,.20,.24),(0,y,3.78),rd,eixo=0,bis=.02) for y in (-3.4,-1.6,.2,2.0,3.7)]
    for o in te: o.visible_shadow=False; o.visible_diffuse=False
def placa(t,p=(0,3.93,3.02),larg=3.0,cor='#8A4E2E',letra_='#FFE9A8'):
    caixa('placa',(larg,.08,.66),p,MAD(cor),eixo=0,bis=.03); PC.letreiro(t,(p[0],p[1]-.08,p[2]),larg*.88,letra_)
def balcao(x0=-1.55,x1=1.65,y=1.22,cor='#C08050',tampo='#E0A468',almofada='#A8683E'):
    """tampo em z=.94"""
    w=x1-x0; c=(x0+x1)/2; caixa('bc',(w-.12,.62,.86),(c,y,.43),MAD(cor,1.6),eixo=0,bis=.01); caixa('bt',(w,.80,.08),(c,y,.90),MAD(tampo,1.6),eixo=0,bis=.02); caixa('br',(w-.06,.68,.12),(c,y,.06),MAD(almofada),eixo=0,bis=.015)
    for i in range(4): caixa('alm',(w/4*.76,.04,.52),(x0+w*(i+.5)/4,y-.32,.47),MAD(almofada),eixo=2,bis=.018)
def pendente(p,cor='#D8392E',forca=62,teto=3.9):
    x,y,z=p; tubo('fp',[(x,y,teto),(x,y,z+.14)],.012,mat('fio','#2A3A2E',rug=.8),8); torno('cup',[(.03,.20),(.05,.18),(.09,.10),(.24,-.02),(.25,-.04),(.22,-.03)],p,mat('cupula'+cor,cor,rug=.35,esp=.6),n=40); torno('lam',[(.001,-.06),(.05,-.045),(.06,0),(.03,.05)],(x,y,z-.02),mat('bulbo','#FFE2A0',emi=9.),n=20); luz((x,y-.05,z-.16),forca,'#FFB860',.10,True)
