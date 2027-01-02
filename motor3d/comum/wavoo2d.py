# wavoo2d.py : pecas 2D prontas do padrao @wavoo.ai (personagens, conversa, relogio, celular, cartao do WavooAI, fecho)
# Use na cena2d.py de cada historia:  from wavoo2d import *
from ajuda import *; from ator25 import Ator2, parede, turma; import bonecos, elenco, plano, os
from bonecos import EL, D, terno, simples, vestido, HAT, YH
FF=bonecos.F
H_=os.path.dirname(os.path.abspath(__file__))
# ------------------------------------------------------------ elenco: cores (clara, media, escura, traco)
AZ=('#5C9CFF','#2563EB','#1B4CC0','#102E80'); VERM=('#FF7A72','#E03A3E','#AE2430','#64101C'); VERD=('#6CD0A0','#2E9E6E','#207A54','#104A30'); ROSA=('#F0629A','#C8286A','#A01C54','#640E34'); ROXO=('#B88AE8','#8450C8','#643AA0','#3A1E66'); LARA=('#FFC060','#F08A24','#C86A14','#7A3A08'); AMAR=('#F8E08A','#E8B83A','#B88A20','#6E4E0C'); PRET=('#5A5A72','#34344A','#24243A','#12121E')
def avental(cor=AZ,camisa='#F4E8D2'):
    """roupa de quem trabalha no balcao: camisa clara e avental colorido"""
    AZ_=cor
    def f(c,w,h,t,k):
        a,b=w; c.drawPath(ret(-b*1.2,-.35,b*1.2,h*1.2),FF(camisa,1,gl((-b,0),(b,0),['#FFFFFF',camisa,'#C8B49C'],None)))
        x=t*.6
        if k:
            for s in (-1,1): c.drawLine(s*.13,-.1,-s*.10,.62*h,S(.060)); c.drawLine(s*.13,-.1,-s*.10,.62*h,S(.036,AZ_[1]))
            q=pol([(-b*1.2,.60*h),(b*1.2,.60*h),(b*1.2,h*1.2),(-b*1.2,h*1.2)])
        else:
            for s in (-1,1): c.drawLine(x+s*.13,.16*h,x+s*.15,-.1,S(.062)); c.drawLine(x+s*.13,.16*h,x+s*.15,-.1,S(.038,AZ_[2]))
            q=pol([(x-.17,.13*h),(x+.17,.13*h),(x+.19,.40*h),(b*1.2,.52*h),(b*1.2,h*1.2),(-b*1.2,h*1.2),(-b*1.2,.52*h),(x-.19,.40*h)])
        c.drawPath(q,FF(AZ_[1],1,gl((-b,0),(b,0),list(AZ_),[0,.25,.65,1]))); c.drawPath(q,S(.022))
        if not k: g=ret(x-.12,.60*h,x+.12,.80*h,.02); c.drawPath(g,S(.016,AZ_[3])); c.drawLine(x-.12,.65*h,x+.12,.65*h,S(.012,AZ_[3])); [c.drawPath(el(x+s*.13,.18*h,.020,.020),FF('#FFD23E')) for s in (-1,1)]
    return f
HAT['coque']=lambda c,p: bonecos.coque(c,p,p.ccoque or '#6A3A22')
def pessoa(cab,cab2,roupa,h=.95,saia=0,coque=None,w=(.25,.34),topo=-.285,**k):
    """personagem novo: EL['nome']=pessoa(cabelo, sombra do cabelo, cores da roupa OU funcao avental(...)). saia=1 vestido, coque=1 cabelo preso"""
    r=roupa if callable(roupa) else (lambda *a:vestido(*a,cor=roupa)) if saia else (lambda *a:simples(*a,cor=roupa,bolso=False))
    if (saia if coque is None else coque): HAT['coque_'+cab]=lambda c,p: bonecos.coque(c,p,cab)
    n='coque' if (saia if coque is None else coque) else None
    return D(cab=cab,cab2=cab2,chapeu=n,roupa=r,w=w,h=h,perna=.11,topo=topo,sino=saia,ccoque=cab,**k)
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
# ------------------------------------------------------------ celular grande com a lista de conversas
def lista(Q,q,q0,P,base,chega=(),titulo_='Conversas',nao_lidas=0,q1=9999,destaque=0,esc=1.):
    """celular de pe no ponto P do mundo. base=[(nome,texto,cor,hora,nao lidas)], chega=[(quadro,nome,texto,cor,hora)] entra por cima e empurra. destaque = indice da linha amarela (None = nenhuma)"""
    if not q0<=q<q1: return
    def cel(c):
        W,A=.92,1.66; mol=ret(-W/2-.045,-A-.045,W/2+.045,.045,.13); c.drawPath(mol,S(.05)); c.drawPath(mol,FF('#1B2440',1,gl((-W/2,-A),(W/2,0),['#46588C','#1B2440','#10162A'],None))); g=ret(-W/2,-A,W/2,0,.09); c.save(); c.clipPath(g,doAntiAlias=True); c.drawPath(g,FF('#FFFFFF')); hh=.185; y0=-A+.27
        n=sum(float(np.clip((q-t[0])/7.,0,1))**.6 for t in chega if q>=t[0]); L=[(i+n,*b,i==destaque) for i,b in enumerate(base)]+[(n-1-k,*t[1:],1,False) for k,t in enumerate(chega) if q>=t[0]]
        for i,nome,s,cr,hr,nl,de in sorted(L,key=lambda l:l[6]):
            y=y0+i*hh
            if y>0 or y<-A-.2: continue
            if de: c.drawPath(ret(-W/2,y,W/2,y+hh),FF('#FFE88A')); c.drawPath(ret(-W/2,y,-W/2+.022,y+hh),FF('#F2A81E'))
            c.drawLine(-W/2+.17,y+hh,W/2,y+hh,S(.004,'#D8DEE8')); c.drawPath(el(-W/2+.105,y+hh/2,.060,.060),FF(cr)); txt(c,nome[0],-W/2+.105,y+hh/2+.024,.066,'#FFFFFF','Bold',.5); txt(c,nome,-W/2+.195,y+.080,.062,'#1B2333','Bold'); txt(c,s,-W/2+.195,y+.145,.044,'#6A7486','Medium'); txt(c,hr,W/2-.03,y+.070,.036,'#25A05A' if nl else '#8A94A4','SemiBold',1.)
            if nl: c.drawPath(el(W/2-.065,y+.125,.032,.032),FF('#25B864')); txt(c,str(nl),W/2-.065,y+.142,.044,'#FFFFFF','Bold',.5)
        c.drawPath(ret(-W/2,-A,W/2,-A+.27),FF('#128C66',1,gl((0,-A),(0,-A+.27),['#1BA87C','#128C66'],None))); txt(c,titulo_,-W/2+.07,-A+.195,.098,'#FFFFFF','Bold'); k=int(nao_lidas+sum(q>=t[0] for t in chega))
        if k: c.drawPath(ret(W/2-.23,-A+.11,W/2-.06,-A+.215,.05),FF('#FFFFFF')); txt(c,str(k),W/2-.145,-A+.188,.072,'#128C66','Bold',.5)
        c.restore(); c.drawPath(g,S(.018)); c.drawPath(pol([(-W/2+.05,-A+.02),(-W/2+.30,-A+.02),(-W/2+.02,-A*.45),(-W/2+.02,-A+.12)]),FF('#FFFFFF',.14))
    k=max(.02,salta(q-q0,1.,.30,.42))*esc; parede(Q,q,P,1.,lambda c:(c.save(),c.scale(k,k),cel(c),c.restore()),(-.62*esc,.62*esc,-2.*esc,.12),dirx=(1,.10,0))
    for i,t in enumerate(chega):   # "+1" que salta do celular
        a=q-t[0]
        if 0<=a<16: sg=1 if i%2 else -1; p,z,f=proj(q,(P[0]+sg*(.5+.012*a),P[1]-.04,P[2]+1.5*esc+.016*a+.10*(i%3))); e=f/z*.12*salta(a,1,.5,.6); Q.pinta(lambda c,p=p,e=e:(c.drawPath(el(float(p[0]),float(p[1]),e,e),S(e*.28)),c.drawPath(el(float(p[0]),float(p[1]),e,e),FF('#25B864')),txt(c,'+1',float(p[0]),float(p[1])+e*.36,e,'#FFFFFF','Bold',.5)),alfa=min(1,(16-a)/6))
# ------------------------------------------------------------ marca
_LG={}
def logo(c,nome,x,y,w):
    if nome not in _LG: _LG[nome]=skia.Image.open(H_+'/marca/'+nome)
    im=_LG[nome]; h=w*im.height()/im.width(); c.drawImageRect(im,skia.Rect.MakeXYWH(x,y,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()),skia.Paint(AntiAlias=True)); return h
def painel(Q,q,q0,q1,titulo_,linhas,rodape=None,y=205):
    """cartao branco do WavooAI (so recurso real). linhas=[(quadro em que entra, nome, texto, cor do circulo, etiqueta, valor)]: ex. (900,'Camila','Vestido separado','#C8286A','Responsável','Rose')"""
    if not q0<=q<q1: return
    k=salta(q-q0,1.,.36,.46); A=150+len(linhas)*150+(70 if rodape else 10); W=940; x=70
    def fn(c):
        c.save(); c.translate(540,y+A/2); c.scale(k,k); c.translate(-540,-(y+A/2)); g=ret(x,y,x+W,y+A,40); c.drawPath(ret(x+6,y+16,x+W+6,y+A+18,40),bonecos.SOMB(.42,10)); c.drawPath(g,S(13)); c.drawPath(g,FF('#FFFFFF')); c.save(); c.clipPath(g,doAntiAlias=True); c.drawPath(ret(x,y,x+W,y+118),FF('#14203F')); logo(c,'wavoo-logo-branco.png',x+40,y+34,190); txt(c,titulo_,x+W-40,y+73,40,'#DCE6FF','SemiBold',1.); c.restore()
        for i,(qe,nome,s,cr,et,va) in enumerate(linhas):
            a=float(np.clip((q-qe)/8.,0,1))
            if a<=0: continue
            d=(1-a)**2*70; f=.35+.65*max(0,1-(q-qe)/22.); yy=y+138+i*150; r=ret(x+26+d,yy,x+W-26+d,yy+132,24); c.drawPath(r,FF('#EEF3FF',a)); c.drawPath(r,S(4,'#2563EB',a*f)); c.drawPath(el(x+92+d,yy+66,42,42),FF(cr,a)); txt(c,nome[0],x+92+d,yy+82,46,'#FFFFFF','Bold',.5,a); txt(c,nome,x+156+d,yy+58,42,p='Bold',a=a); txt(c,s,x+156+d,yy+102,31,'#5E6A7E','Medium',a=a)
            w=larg(va,34,'Bold'); X=x+W-50+d; c.drawPath(ret(X-w-84,yy+48,X,yy+108,30),FF('#22B866',a)); c.drawPath(pol([(X-w-60,yy+78),(X-w-51,yy+88),(X-w-35,yy+67)],False),S(6,'#FFFFFF',a)); txt(c,va,X-22,yy+90,34,'#FFFFFF','Bold',1.,a); txt(c,et,X-10,yy+36,24,'#3E5488','SemiBold',1.,a)
        rodape and txt(c,rodape,540,y+A-32,34,'#3E5488','SemiBold',.5); c.restore()
    Q.pinta(fn,alfa=min(1,(q1-q)/5))
def fecho(Q,q,q0,l1,l2,q2=None,qs=None,t1=84,t2=92,segue='Segue o @wavoo.ai'):
    """cena final: frase-tese em duas linhas e o cartao com a logo e Segue o @wavoo.ai. q0, q2 = quadros das linhas; qs = quadro do cartao"""
    q2=q2 or q0+8; qs=qs or q0+30
    if q<q0: return
    def fn(c):
        for s,qe,y,t,cr in ((l1[0],q0,215,t1,'#FFFFFF'),(l1[1],q0+4,310,t1,'#FFFFFF'),(l2,q2,425,t2,'#FFD23E')):
            if s and q>=qe: k=salta(q-qe,.9,.36,.48); c.save(); c.translate(540,y); c.scale(k,k); letra(c,s,0,0,t,cr,larg=980); c.restore()
        if q>=qs: k=salta(q-qs,1.,.36,.46); c.save(); c.translate(540,605); c.scale(k,k); g=ret(-300,-92,300,92,46); c.drawPath(ret(-294,-78,306,108,46),bonecos.SOMB(.35,9)); c.drawPath(g,S(12)); c.drawPath(g,FF('#FFFFFF')); logo(c,'wavoo-logo-marinho.png',-125,-64,250); txt(c,segue,0,62,42,'#14203F','Bold',.5); c.restore()
    Q.pinta(fn)
