# carros3d.py : carros (suv, van, seda), palmeiras, patio e peças de rua. Uso: from carros3d import *
from wavoo3d import *
liso=lambda n,c,rug=.5,esp=.4,**k: mat(n+c,c,rug=rug,esp=esp,**k)
def cromo(): return mat('cromo','#C8D0DA',rug=.22,met=.85,esp=.9)
def ret_(nome,x0,x1,y0,y1,z,m): return malha(nome,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
# tipo: corpo (x,z), linha dos vidros (xb0,xb1,zb,hb), teto (xt0,xt1,zt,ht), largura, eixos, divisões das janelas
CARROS=dict(
 suv=dict(c=[(-2.12,.34),(-2.28,.46),(-2.30,.95),(-2.20,1.10),(1.02,1.10),(1.95,1.02),(2.22,.90),(2.30,.70),(2.28,.44),(2.14,.34)],b=(-2.16,1.02,1.08,.86),t=(-1.92,.20,1.72,.70),w=1.86,e=(-1.38,1.42),j=(0,.24,.60,1)),
 van=dict(c=[(-2.42,.30),(-2.54,.42),(-2.54,1.00),(-2.46,1.12),(1.42,1.12),(2.15,.98),(2.44,.80),(2.50,.58),(2.46,.38),(2.32,.30)],b=(-2.44,1.52,1.10,.90),t=(-2.28,.42,1.84,.74),w=1.94,e=(-1.55,1.62),j=(0,.28,.62,1)),
 seda=dict(c=[(-2.12,.30),(-2.32,.44),(-2.34,.80),(-2.22,.96),(.95,.96),(1.95,.84),(2.26,.72),(2.34,.56),(2.30,.38),(2.16,.30)],b=(-1.62,.98,.94,.84),t=(-.95,.20,1.46,.66),w=1.80,e=(-1.40,1.42),j=(0,.52,1)))
def ponto(T,u,t,s,fora=.008):
    """ponto do vidro: u 0=traseira 1=frente, t 0=base 1=teto, s lado (-1,1) ou meio-termo"""
    (a,b,z0,h0),(c,d,z1,h1)=T['b'],T['t']; l=lambda p,q:p+(q-p)*t; x0,x1=l(a,c),l(b,d); return (x0+(x1-x0)*u,s*(l(h0,h1)+fora),l(z0,z1))
def carro(x,y,rot=0,tipo='suv',cor='#F4F6FA',preco=None,farol=False,placa_='',mov=None,z=0):
    """carro de frente para +x girado por rot. mov=[(q,(x,y,z))] anima. Devolve o vazio (pai)"""
    T=CARROS[tipo]; v=vazio('carro',(x,y,z)); v.rotation_euler=(0,0,rot); pt=liso('pint',cor,.28,.75); vd=liso('vid','#1E3350',.08,1.); pr=liso('pret','#1A1D26',.7,.3); cr=cromo(); W=T['w']
    V,F=PC.prisma(T['c'],W); o=malha('corpo',V,F,pt,pai=v); bisel(o,.07,3,30)
    G=[ponto(T,u,t,s,0) for t in (0,1) for u,s in ((0,-1),(1,-1),(1,1),(0,1))]; o=malha('cab',G,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],pt,pai=v); bisel(o,.05,3,30)
    for s in (-1,1):
        J=T['j']
        for a,b in zip(J[:-1],J[1:]): a_,b_=a+.022+(.02 if a==0 else 0),b-.022-(.02 if b==1 else 0); q=[ponto(T,a_,.12,s),ponto(T,b_,.12,s),ponto(T,b_,.86,s),ponto(T,a_,.86,s)]; malha('jan',q,[(0,1,2,3) if s<0 else (3,2,1,0)],vd,pai=v)
        for ex in T['e']:
            cil('arco',.45,.02,(ex,s*(W/2+.002),.37),pr,(math.pi/2,0,0),n=36,pai=v); cil('pneu',.36,.24,(ex,s*(W/2-.06),.36),liso('borr','#202229',.9,.2),(math.pi/2,0,0),n=36,pai=v,bis=.03); cil('roda',.22,.26,(ex,s*(W/2-.06),.36),cr,(math.pi/2,0,0),n=24,pai=v); cil('cubo',.07,.28,(ex,s*(W/2-.06),.36),pr,(math.pi/2,0,0),n=12,pai=v)
            for k in range(5): a=k*2*math.pi/5; cil('furo',.045,.265,(ex+.14*math.cos(a),s*(W/2-.06),.36+.14*math.sin(a)),pr,(math.pi/2,0,0),n=8,pai=v)
        zb=T['b'][2]; xs=[T['b'][0]+(T['b'][1]-T['b'][0])*u for u in J[1:-1]]
        for xx in xs+[T['b'][1]-.12]: tubo('porta',[(xx,s*(W/2+.003),zb-.04),(xx,s*(W/2+.003),.50)],.007,pr,6,pai=v)
        for xx in xs: caixa('maca',(.20,.03,.04),(xx+.18,s*(W/2+.012),zb-.18),cr,pai=v,bis=.01)
        caixa('saia',(T['e'][1]-T['e'][0]-.9,.05,.10),((T['e'][0]+T['e'][1])/2,s*(W/2),.36),pr,pai=v,bis=.02)
        caixa('retro',(.14,.20,.14),(T['b'][1]-.30,s*(T['b'][3]+.16),zb+.12),pt,pai=v,bis=.04)
        fx=max(p[0] for p in T['c']); tx=min(p[0] for p in T['c'])
        caixa('farol',(.10,.42,.15),(fx-.06,s*(W/2-.27),zb-.34),mat('far'+str(farol),'#FFF6D8',emi=6. if farol else .9),pai=v,bis=.04); caixa('lant',(.08,.20,.34),(tx+.02,s*(W/2-.14),zb-.20),mat('lan'+str(farol),'#E8242A',emi=2.5 if farol else .35),pai=v,bis=.03)
    f=lambda u,e:[(p[0]+e,p[1],p[2]) for p in (ponto(T,u,.10,-.88,0),ponto(T,u,.10,.88,0),ponto(T,u,.88,.88,0),ponto(T,u,.88,-.88,0))]
    malha('pb',[(a+.015,b,c+.012) for a,b,c in f(1,0)],[(0,1,2,3)],vd,pai=v); malha('vt',f(0,-.012),[(3,2,1,0)],vd,pai=v)
    caixa('grade',(.06,.85,.17),(fx-.005,0,zb-.38),pr,pai=v,bis=.03); [caixa('gr',(.07,.80,.018),(fx+.002,0,zb-.43+.05*k),cr,pai=v,bis=.004) for k in range(3)]
    for xx in (fx-.02,tx+.02): caixa('para',(.16,W-.10,.16),(xx,0,.46),pr,pai=v,bis=.05)
    for xx,sg in ((fx+.065,1),(tx-.065,-1)): caixa('chapa',(.015,.36,.18),(xx,0,.50),liso('chapa','#FFFFFF',.5),pai=v,bis=.01); PC.letreiro(placa_ or 'FL 407',(xx+sg*.012,0,.50),.28,'#2E8A4A',(math.pi/2,0,sg*math.pi/2),pai=v,esp=.006,px=1.,gordo=.004)
    if tipo!='seda': [tubo('rack',[(T['t'][0]+.15,s*(T['t'][3]-.08),T['t'][2]+.05),(T['t'][1]-.15,s*(T['t'][3]-.08),T['t'][2]+.05)],.02,cr,8,pai=v) for s in (-1,1)]
    if preco:   # preço no para-brisa, como nas lojas de usados
        (_,b,z0,_),(_,d,z1,_)=T['b'],T['t']; an=math.atan2(z1-z0,b-d); PC.letreiro(preco,((b+d)/2+.05,0,(z0+z1)/2+.06),1.25,'#FFD23E',(an,0,math.pi/2),pai=v,esp=.012,px=2.5)
    if mov: chaves(v,'location',mov)
    return v
def palmeira(x,y,h=5.,inc=.5,seed=1,noite=False):
    tubo('pT',[(x,y,0),(x+.10*inc,y,h*.35),(x+.40*inc,y,h*.7),(x+.8*inc,y,h)],.13,MAD('#9A7A5A'),10); B=Buque(); o=np.array([x+.8*inc,y,h])
    for i in range(14): a=i*.449+seed; d=np.array([math.cos(a),math.sin(a),.32-.25*(i%3)]); B.petala(o,d,np.array([0,0,1.]),1.7,.42,np.array(lin('#22682E')),np.array(lin('#5AA848')),.6)
    B.fecha('pF%d'%(seed*100+int(x*7)))
def bandeirinhas(a,b,n=18,q=.5,cores=('#E8322E','#FFFFFF','#2563EB','#FFD23E')):
    a,b=np.array(a,float),np.array(b,float); P=[a+(b-a)*t-np.array([0,0,q*4*t*(1-t)]) for t in np.linspace(0,1,n+1)]; tubo('bf',P,.012,liso('fio','#2A3442'),5)
    for i in range(n): m=(P[i]+P[i+1])/2; d=(P[i+1]-P[i])*.40; c=cores[i%len(cores)]; malha('bd',[m-d,m+d,m+[0,0,-.34]],[(0,1,2)],liso('bd',c,.8,.1))
def poste(x,y,h=5.2,aceso=False,dx=0,dy=-.9):
    cz=liso('poste','#5A6478',.5,.5); cil('ps',.07,h,(x,y,h/2),cz,n=14); tubo('pb',[(x,y,h-.05),(x+dx,y+dy,h+.05)],.05,cz,8); caixa('pl',(.55,.30,.10) if dy==0 else (.30,.55,.10),(x+dx,y+dy,h+.02),cz,bis=.03); caixa('pz',(.44,.22,.03) if dy==0 else (.22,.44,.03),(x+dx,y+dy,h-.045),mat('lp'+str(aceso),'#FFE8B0' if aceso else '#E8ECF2',emi=9. if aceso else .1),bis=0)
    if aceso: luz((x+dx,y+dy,h-.35),260,'#FFD08A',.15,True)
def vagas(x0,n,passo,y0,y1,z=.012,cor='#F4F4EC'): [ret_('vaga%d'%i,x0+i*passo-.05,x0+i*passo+.05,y0,y1,z,liso('faixa',cor,.9,.05)) for i in range(n+1)]
def asfalto(x0=-40,x1=40,y0=-30,y1=40,cor='#5E6674'): ret_('asf',x0,x1,y0,y1,0,liso('asf',cor,.95,.08))
def celular3(p,rot=.25,cor='#8AB4FF',forca=3.,luzinha=26,pai=None):
    v=vazio('cel',p); v.rotation_euler=(0,0,rot); caixa('cel',(.26,.48,.028),(0,0,0),liso('celP','#10141E',.3),pai=v,bis=.03); caixa('celT',(.22,.43,.01),(0,0,.018),mat('celT'+cor,cor,emi=forca),pai=v,bis=.004); luz((p[0],p[1],p[2]+.3),luzinha,cor,.08,True)
