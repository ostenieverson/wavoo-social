# en2d.py : peças de tela para reels em inglês (relógio AM/PM, conversa por canal, avisos, selos, cabeça na janela do carro)
from wavoo2d import *
CANAL=dict(WhatsApp='#128C66',Messenger='#6A3CE8',Instagram='#C8286A',Text='#2563EB')
AZUL=('#8CB8F0','#3E74C8','#2C5AA4','#183866'); TEAL=('#7ADCD0','#1E9C94','#14766E','#0A4844'); CINZA=('#C8D0DC','#8A96A8','#6A7688','#3E4858'); BRANCO=('#FFFFFF','#E4EAF2','#BCC8D8','#7A8698')
def hora2(Q,q,q0,q1,s_,w=240):
    if not q0<=q<q1: return
    k=salta(q-q0,.9,.42,.5); a=min(1,(q1-q)/4)
    Q.pinta(lambda c:(c.save(),c.translate(540,165),c.scale(k,k),c.drawPath(ret(-w,-52,w,52,52),S(12)),c.drawPath(ret(-w,-52,w,52,52),FF('#FFFFFF')),c.drawPath(el(-w+46,0,14,14),FF('#E8322E',1 if (q//15)%2 else .35)),letra(c,s_,24,0,58,'#1B2333',esp=0,larg=2*w-120),c.restore()),alfa=a)
def relogio(Q,q,L,q1,w=240):
    for i,(qe,s_) in enumerate(L):
        fim=L[i+1][0] if i+1<len(L) else q1
        if qe<=q<fim: hora2(Q,q,qe,fim+4 if i+1<len(L) else fim,s_,w)
def icone(c,x,y,r,canal='WhatsApp',a=1.):
    """balão de conversa na cor do canal (desenho genérico)"""
    c.drawPath(el(x,y,r,r),FF('#25B864' if canal=='WhatsApp' else CANAL[canal],a)); b=ret(x-r*.52,y-r*.44,x+r*.52,y+r*.30,r*.26); c.drawPath(b,FF('#FFFFFF',a)); c.drawPath(pol([(x-r*.28,y+r*.2),(x-r*.30,y+r*.60),(x+r*.08,y+r*.26)]),FF('#FFFFFF',a))
def chat(Q,q,L,quem,q0,fim,y=245,canal='WhatsApp'):
    """L=[(q,texto,hora,eu)]"""
    if not q0<=q<fim: return
    def fn(c):
        k=salta(q-q0,.9,.42,.5); c.save(); c.translate(540,y+40); c.scale(k,k); c.translate(-540,-(y+40)); g=ret(70,y,1010,y+80,40); c.drawPath(g,S(10)); c.drawPath(g,FF(CANAL[canal])); icone(c,122,y+40,27,canal); txt(c,quem,166,y+54,38,'#FFFFFF','Bold'); txt(c,canal,985,y+53,29,'#F0F4FF','Bold',1.); c.restore()
        yy=y+114
        for qe,s,h,eu in L:
            if q<qe: continue
            W=700; X=1080-70-W if eu else 70; yy+=balao(c,X,yy,W,s,h,eu,max(.02,salta(q-qe,1.,.42,.55)))+34
    Q.pinta(fn,alfa=min(1,(fim-q)/5))
def selo(c,x,y,ang,k,s,cor,w,t=62):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(k,k); c.drawPath(ret(-w,-54,w,54,22),S(12)); c.drawPath(ret(-w,-54,w,54,22),FF(cor)); letra(c,s,0,0,t,'#FFFFFF',larg=2*w-40); c.restore()
def selos(Q,q,L,fim):
    """L=[(q,x,y,ang,texto,cor,meia largura,tamanho)]"""
    if q<L[0][0] or q>=fim: return
    Q.pinta(lambda c:[selo(c,x,y,a,salta(q-qe,1.,.45,.6),s,cr,w,t) for qe,x,y,a,s,cr,w,t in L if q>=qe],alfa=min(1,(fim-q)/4))
def aviso(c,y,k,nome,texto,hora_,canal='WhatsApp',a=1.):
    c.save(); c.translate(540,y+60); c.scale(k,k); c.translate(-540,-(y+60)); r=ret(100,y,980,y+120,36); c.drawPath(ret(105,y+10,985,y+132,36),bonecos.SOMB(.38*a,9)); c.drawPath(r,S(10)); c.drawPath(r,FF('#FFFFFF',a))
    icone(c,170,y+60,38,canal,a); txt(c,nome,226,y+50,36,'#1B2333','Bold',a=a); txt(c,texto,226,y+96,30,'#5E6A7E','Medium',a=a); txt(c,hora_,950,y+50,26,'#8A94A6','Bold',1.,a); c.restore()
def avisos(Q,q,L,fim,y=290):
    if q<L[0][0] or q>=fim: return
    Q.pinta(lambda c:[aviso(c,y+i*134,salta(q-t[0],1.,.42,.55),*t[1:]) for i,t in enumerate(L) if q>=t[0]],alfa=min(1,(fim-q)/5))
def pisca(Q,q,P,q0,q1,cor='#4A8CFF'):
    if not q0<=q<q1: return
    p,z,f=proj(q,P)
    if z<=.3: return
    e=f/z*.09; x,y=float(p[0]),float(p[1]); t=(q-q0)%14/14.
    Q.pinta(lambda c:[c.drawPath(el(x,y,e*(1+1.4*((t+i/3)%1)),e*(1+1.4*((t+i/3)%1))*.55),S(e*.10,cor,(1-(t+i/3)%1)*.9)) for i in range(3)],alfa=min(1,(q1-q)/5,(q-q0)/4))
def cabeca(Q,q,A,P,U=.62,ang=0.,janela=None,dirx=(1,0,0)):
    """só a cabeça do ator A, centrada em P: deitada (ang) no travesseiro ou dentro da janela do carro (janela = contorno local em metros, em volta de P)"""
    m,p,Hc=A.desenho(q)
    def fn(c):
        c.save()
        if janela: c.clipPath(pol([(x/U,-z/U) for x,z in janela]),doAntiAlias=True)
        c.rotate(ang); c.translate(-float(Hc[0]),-float(Hc[1]))
        if not janela: c.clipPath(el(float(Hc[0]),float(Hc[1])-.06,.66,.70),doAntiAlias=True)
        A._pinta(c,p,Hc); c.restore()
    parede(Q,q,P,U,fn,(-1.3,1.3,-1.3,1.3),dirx=dirx)
def nuvem(c,x,y,k,s,t=46,w=250):
    """balão de pensamento"""
    c.save(); c.translate(x,y); c.scale(k,k); g=ret(-w,-58,w,58,58); [ (c.drawPath(z,S(11)),c.drawPath(z,FF('#FFFFFF'))) for z in (el(0,112,11,11),el(-6,84,18,18),g)]; c.drawPath(g,FF('#FFFFFF')); txt(c,s,0,t*.34,t,'#1B2333','Bold',.5); c.restore()
REPOUSO=dict(E=(-.42,.9),D=(.42,.9)); FONE=dict(D=(.16,.48,-.32),E=(-.18,.46,-.34),fr=6,cab=5)
fD=fone(mao='D',ang=-8)
def cel(q0=-999,q1=9999): return lambda c,s,q: fD(c,s,q) if q0<=q<q1 else None
