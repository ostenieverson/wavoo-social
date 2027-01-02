# mundo.py : "O quarto da Fernanda" (pousada na praia). Cenários escritos do zero para esta história
# A, J fachada da pousada na praia (amanhecer / dia) · B quarto com vista do mar · C, I piscina da pousada com deck
# D, F, H recepção (manhã / tarde / noite) com quadro de chaves · E varanda do apartamento da Fernanda na cidade · G outra pousada, casa amarela
from wavoo3d import *
import plano
CORES=('#2563EB','#E8322E','#2E9E6E','#F08A24','#8450C8','#E8B83A')
AQUA,AREIA,MAR,LAR='#9ADCD6','#F2DDB0','#1E8CC8','#F08A24'
liso=lambda n,c,rug=.5,esp=.4,**k: mat(n,c,rug=rug,esp=esp,**k)
def cromo(): return mat('cromo','#C8D0DA',rug=.22,met=.85,esp=.9)
def ret_(nome,x0,x1,y0,y1,z,m): return malha(nome,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
def tri_(nome,pts,cor): return malha(nome,pts,[(0,1,2)],liso(nome+cor,cor,.6,.2))
def teto(z=3.7,cor='#FFFFFF'):
    te=caixa('forro',(9,11,.12),(0,-1.4,z),liso('forro'+cor,cor,.9),bis=0); te.visible_shadow=False; te.visible_diffuse=False
def coqueiro(x,y,h=4.0,inc=.6,seed=1):
    tubo('coqT',[(x,y,0),(x+.12*inc,y,h*.35),(x+.45*inc,y,h*.7),(x+.9*inc,y,h)],.12,MAD('#A87A4A'),10); B=Buque(); o=np.array([x+.9*inc,y,h])
    for i in range(12): a=i*.5236+seed; d=np.array([math.cos(a),math.sin(a),.30]); B.petala(o,d,np.array([0,0,1.]),1.6,.40,np.array(lin('#2A7A34')),np.array(lin('#62B44A')),.6)
    B.fecha('coqF%d'%seed); V0,F0=ico(2)
    for i in range(3): malha('coco',V0*.11+o+np.array([.12*math.cos(i*2.1),.12*math.sin(i*2.1),-.12]),F0,liso('coco','#6A4A22',.6),liso=True)
def mar(y0=6,cor=MAR):
    """mar até o horizonte, com faixa de espuma"""
    ret_('mar',-80,80,y0,140,-.06,liso('marA',cor,.12,.8)); ret_('espuma',-80,80,y0-.6,y0+.2,-.05,liso('espuma','#F4FBFF',.6))
def cachorro(x,y,rot=0,s=1.):
    """vira-lata caramelo sentado"""
    v=vazio('cao',(x,y,0)); v.rotation_euler=(0,0,rot); c=liso('caoC','#D89A52',.8,.1); b=liso('caoB','#F4E2C4',.8,.1); n=liso('caoN','#2A1A12',.4,.5); V0,F0=ico(2)
    malha('cc',V0*[.16*s,.22*s,.20*s]+[0,.05*s,.22*s],F0,c,liso=True,pai=v); malha('cp',V0*[.11*s,.08*s,.13*s]+[0,-.13*s,.30*s],F0,b,liso=True,pai=v)
    malha('cb',V0*[.12*s,.12*s,.11*s]+[0,-.12*s,.50*s],F0,c,liso=True,pai=v); malha('cf',V0*[.06*s,.08*s,.05*s]+[0,-.23*s,.47*s],F0,b,liso=True,pai=v); malha('cn',V0*.025*s+[0,-.31*s,.49*s],F0,n,liso=True,pai=v)
    for sx in (-1,1):
        malha('co',V0*[.03*s,.05*s,.08*s]+[sx*.09*s,-.10*s,.56*s],F0,liso('caoO','#A86A32',.8),liso=True,pai=v); malha('ol',V0*.018*s+[sx*.05*s,-.22*s,.54*s],F0,n,liso=True,pai=v)
        cil('pt',.035*s,.22*s,(sx*.07*s,-.12*s,.11*s),c,n=10,pai=v); malha('pa',V0*[.05*s,.08*s,.04*s]+[sx*.12*s,.10*s,.04*s],F0,c,liso=True,pai=v)
    tubo('rabo',[(0,.25*s,.10*s),(.08*s,.38*s,.18*s),(.12*s,.40*s,.32*s)],.025*s,c,8,pai=v)
def mala(x,y,cor='#E8322E',aberta=False,rot=0):
    v=vazio('mala',(x,y,0)); v.rotation_euler=(0,0,rot); m=liso('mala'+cor,cor,.4,.5)
    if aberta:
        caixa('mb',(.70,.48,.18),(0,0,.09),m,pai=v,bis=.03); caixa('mt',(.70,.04,.48),(0,.26,.34),m,(-.25,0,0),pai=v,bis=.03)
        for i,cc in enumerate(('#FFFFFF','#F0629A','#5CB2E8','#F2B632')): caixa('rp',(.28,.20,.05),(-.17+(i%2)*.33,-.10+(i//2)*.20,.19+.02*i),liso('rp'+cc,cc,.9,.05),(0,0,.1*i),pai=v,bis=.02)
    else:
        caixa('mb',(.46,.26,.66),(0,0,.40),m,pai=v,bis=.05); cil('rod',.04,.04,(-.16,0,.04),liso('roda','#1B2230'),(0,math.pi/2,0),n=12,pai=v); cil('rod',.04,.04,(.16,0,.04),liso('roda','#1B2230'),(0,math.pi/2,0),n=12,pai=v)
        tubo('al',[(-.12,0,.73),(-.12,0,1.02),(.12,0,1.02),(.12,0,.73)],.014,cromo(),6,pai=v)
def janela_mar(x,y,z,w,h,eixo_x=True,noite=False):
    """janela com vista do mar: céu claro em cima, mar azul embaixo"""
    d=(.05,w,h) if eixo_x else (w,.05,h)
    ce='#1C2860' if noite else '#CDEBFF'; ma='#0E2A5A' if noite else '#2A9AD8'
    caixa('jc',(d[0],d[1],h*.55) if eixo_x else (w,.05,h*.55),(x,y,z+h*.225),mat('jceu'+str(noite),ce,emi=1.8 if not noite else .5),bis=0)
    caixa('jm',(d[0],d[1],h*.45) if eixo_x else (w,.05,h*.45),(x,y,z-h*.275),mat('jmar'+str(noite),ma,emi=1.2 if not noite else .3),bis=0)
    if noite: V0,F0=ico(2); malha('lua',V0*.12+np.array([x+(.02 if eixo_x else .3),y+(.3 if eixo_x else -.03),z+h*.3]),F0,mat('lua','#FFF6D8',emi=4.),liso=True)
    fr=liso('jfr','#FFFFFF',.5)
    for s in (-1,1):
        if eixo_x: caixa('jfv',(.09,.07,h+.1),(x+.03,y+s*w/2,z),fr,bis=.01); caixa('jfh',(.09,w+.1,.07),(x+.03,y,z+s*h/2),fr,bis=.01)
        else: caixa('jfv',(.07,.09,h+.1),(x+s*w/2,y-.03,z),fr,bis=.01); caixa('jfh',(w+.1,.09,.07),(x,y-.03,z+s*h/2),fr,bis=.01)
# ------------------------------------------------------------ A, J : fachada da pousada na praia
def fachada(manha=True):
    if manha: mundo('ceu4_por',amb='#F0B890',forca=.95,chao='#F2C89A'); sol((.70,.50,-.35),2.6,'#FFC890',1.4)
    else: mundo('ceu4_dia',amb='#C8E4FF',forca=1.2,chao='#F2E4C8'); sol((.40,.55,-.70),3.8,'#FFF2D8',1.5)
    ar=mtex('areiaP','areia',(.6,.6),alt='areia',fb=.3,rug=.95,esp=.05,tinta='#F6E2B8',cor_mul=1.1)
    ret_('areia',-30,30,-16,6,0,ar); mar(14)
    pa=liso('faP',AQUA,.85,.1); br=liso('faB','#FFFFFF',.5); W0,W1,H_=-3.6,3.6,5.6
    caixa('casa',(W1-W0,3.4,H_),(0,4.0,H_/2),pa,bis=.02); caixa('cimo',(W1-W0+.3,3.6,.18),(0,4.0,H_+.05),br,bis=.03)
    # varanda de madeira com guarda-corpo e telhadinho
    caixa('deck',(W1-W0+.6,2.0,.22),(0,1.45,.11),MAD('#B07A48',1.4),bis=.02); [caixa('deg',(1.6,.34,.11*(i+1)),(0,.30-.34*i+.2,.055*(i+1)),MAD('#A8703E',1.4),bis=.01) for i in range(2)]
    caixa('tvar',(W1-W0+.8,2.3,.12),(0,1.35,2.85),liso('tvar','#E8733A',.6),(-.06,0,0),bis=.03)
    for x in (-3.8,-1.9,1.9,3.8): cil('pil',.07,2.65,(x,.55,1.5),br,n=14)
    for a,b in ((-3.8,-.8),(.8,3.8)):
        caixa('gcs',(b-a,.06,.06),((a+b)/2,.55,1.15),br,bis=.01); [caixa('gcv',(.04,.04,.9),(xx,.55,.7),br,bis=.004) for xx in np.linspace(a+.15,b-.15,9)]
    # porta e janelas com venezianas azuis
    caixa('port',(1.2,.06,2.2),(0,2.28,1.32),MAD('#2F78B8',1.2),bis=.02); caixa('portV',(.9,.02,.9),(0,2.24,1.75),mtex('vidP','vidraca',(1,1),fb=.1,rug=.08,esp=.9,tinta='#FFE2B0' if manha else '#A8D4F0'),bis=.01)
    for x in (-2.5,2.5):
        caixa('jan',(1.1,.06,1.2),(x,2.27,1.6),mat('janP'+str(manha),'#FFE6B8' if manha else '#BFE2F4',emi=1.2 if manha else .2),bis=.01)
        for s in (-1,1): caixa('ven',(.55,.05,1.3),(x+s*.84,2.24,1.6),liso('venA','#2F78B8',.6),bis=.02); [caixa('venR',(.5,.02,.02),(x+s*.84,2.20,1.0+k*.13),liso('venR','#24609A',.6),bis=0) for k in range(10)]
    for x in (-2.4,0,2.4):
        caixa('janS',(1.0,.06,1.0),(x,2.27,4.1),mat('janS'+str(manha),'#FFE6B8' if manha else '#BFE2F4',emi=1.4 if manha else .2),bis=.01)
        for s in (-1,1): caixa('venS',(.5,.05,1.1),(x+s*.76,2.24,4.1),liso('venA','#2F78B8',.6),bis=.02)
    caixa('plac',(4.8,.16,.62),(0,2.18,5.0),liso('placP','#FFFFFF',.5),bis=.05); PC.letreiro('POUSADA MARÉ MANSA',(0,2.08,5.0),4.4,'#1E6FA8')
    # placa LOTADO pendurada ao lado da porta
    caixa('lot',(.95,.05,.42),(1.25,.50,2.15),liso('lotV','#E8322E',.5),bis=.03); PC.letreiro('LOTADO',(1.25,.46,2.15),.8,'#FFFFFF'); [tubo('lotF',[(1.25+s*.35,.50,2.36),(1.25+s*.20,.55,2.80)],.008,liso('fio','#2A3442'),4) for s in (-1,1)]
    # rede na varanda, prancha de surfe, coqueiros e vasos
    tubo('rede',[(-3.7,.9,2.0)]+[(-3.7+.62*i,.9,2.0-.55*math.sin(math.pi*i/4)) for i in range(1,4)]+[(-1.2,.9,2.0)],.16,liso('redeL','#F2B632',.9,.05),10)
    v=vazio('prancha',(3.3,1.6,.22)); v.rotation_euler=(-.2,0,.2); V0,F0=ico(2); malha('pr',V0*[.28,.05,1.0]+[0,0,1.0],F0,liso('prA','#F0629A',.3,.6),liso=True,pai=v)
    for x,h,i,s in ((-5.2,4.6,.7,1),(5.4,5.0,-.7,2),(-7.6,4.0,.5,3),(8.0,4.4,-.5,4)): coqueiro(x,1.5+s*.6,h,i,s)
    for x in (-4.3,4.3): vaso((x,-.1,0),.28,.50,'#E8733A'); BB=Buque(); BB.ramo((x,-.1,.95),.48,14,'marga',('#FFFFFF','#F0629A'),.09,rg(int(x+20))); BB.fecha('flP%d'%int(x+9))
    # caminho de tábuas na areia
    for i in range(7): caixa('tab',(1.3,.32,.05),(0,-.6-.55*i,.025),MAD('#B88A58',1.3),bis=.01)
def A(): fachada(True)
def J(): fachada(False)
# ------------------------------------------------------------ B : quarto da pousada com vista do mar
def B():
    mundo('ceu4_dia',amb='#E0EEFF',forca=1.15,chao='#F0E8D8'); sol((-.50,.50,-.65),3.0,'#FFF4DC',2.)
    ret_('piso',-5,5,-7,4,0,mtex('pisoQ','pranchas16',(.8,.8),fb=.1,rug=.6,esp=.3,tinta='#E8D4B4',cor_mul=1.2))
    br=liso('qB','#FBF8F2',.85,.1); aq=liso('qA','#7CCFC8',.85,.1)
    caixa('pf',(10,.2,3.7),(0,4.1,1.85),aq,bis=0); [caixa('pl',(.2,11,3.7),(s*4.4,-1.4,1.85),br,bis=0) for s in (-1,1)]; teto()
    janela_mar(-4.28,1.2,1.9,2.2,1.5,True); luz((-3.3,1.2,2.2),110,'#EAF6FF',1.2)
    for s in (-1,1): caixa('cort',(.10,.5,2.2),(-4.2,1.2+s*1.35,2.0),liso('cortQ','#FFFFFF',.9,.05),bis=.04)
    # ventilador de teto
    cil('vh',.02,.4,(0,1.2,3.45),liso('vh','#FFFFFF'),n=8); cil('vm',.14,.12,(0,1.2,3.22),liso('vm','#FFFFFF',.4),n=20)
    for i in range(4): a=i*math.pi/2+.4; caixa('vp',(.95,.18,.02),(.55*math.cos(a),1.2+.55*math.sin(a),3.2),MAD('#C8925A',1.5),(0,0,a),bis=.01)
    # cama de casal com toalhas e flor
    caixa('cab',(2.2,.10,1.15),(.3,3.95,.58),MAD('#C8925A',1.5),bis=.03); caixa('cbase',(2.0,2.1,.35),(.3,2.85,.20),MAD('#A8703E'),bis=.02)
    caixa('colch',(1.95,2.05,.26),(.3,2.85,.50),liso('colch','#FFFFFF',.9,.05),bis=.08); caixa('manta',(1.98,.75,.05),(.3,2.15,.64),liso('manta','#F08A24',.9,.05),bis=.02)
    for x in (-.15,.75): caixa('trav',(.75,.38,.18),(x,3.65,.72),liso('trav','#FFFFFF',.95),bis=.08)
    V0,F0=ico(2)
    for x in (.05,.55): malha('toa',V0*[.18,.24,.09]+[x,2.75,.70],F0,liso('toaB','#FFFFFF',.95),liso=True); tubo('pesc',[(x,2.62,.74),(x,2.58,.92),(x+.04*(1 if x<.3 else -1),2.66,.98)],.035,liso('toaB','#FFFFFF',.95),8)
    BB=Buque(); BB.flor((.3,2.55,.76),np.array([0,-.3,1.]),'bico','#F0629A',.10,rg(3)); BB.fecha('florQ')
    for x in (-1.15,1.75): caixa('crd',(.50,.42,.55),(x,3.7,.28),MAD('#C8925A',1.5),bis=.02); cil('abj',.10,.30,(x,3.7,.70),liso('abjB','#FFF2D8',.8,emi=.6),n=18); cil('abjP',.02,.15,(x,3.7,.60),cromo(),n=8)
    # chapéu de palha e quadro de concha na parede
    cil('chap',.32,.03,(2.9,4.0,2.2),liso('palha','#E8C880',.9),(math.pi/2,0,0),n=30); cil('chapC',.16,.12,(2.9,3.95,2.2),liso('palha','#E8C880',.9),(math.pi/2,0,0),n=24); caixa('fita',(.34,.02,.04),(2.9,3.9,2.15),liso('fitaV','#E8322E'),bis=0)
    caixa('qd',(.9,.04,.65),(-2.5,3.97,2.1),liso('qdB','#F6E8D0',.7),bis=.02); caixa('qdm',(.98,.03,.73),(-2.5,3.99,2.1),MAD('#A8703E'),bis=.01); tri_('onda',[(-2.85,3.94,1.9),(-2.15,3.94,1.9),(-2.5,3.94,2.3)],'#2A9AD8')
    mala(3.1,1.9,'#2E9E6E',False,.3); caixa('tap',(1.6,1.0,.01),(.3,1.2,.005),liso('tapQ','#F2DDB0',.95),bis=0)
# ------------------------------------------------------------ C, I : piscina da pousada com deck de madeira
def piscina_(x0,x1,y0,y1):
    az=liso('azP','#5CC8E8',.4,.5); ret_('fundoP',x0,x1,y0,y1,-1.0,az)
    for a,b,c,d in ((x0,x1,y0-.05,y0),(x0,x1,y1,y1+.05),(x0-.05,x0,y0,y1),(x1,x1+.05,y0,y1)): caixa('parP',(b-a,d-c,1.),((a+b)/2,(c+d)/2,-.5),az,bis=0)
    for a,b,c,d in ((x0-.3,x1+.3,y0-.3,y0),(x0-.3,x1+.3,y1,y1+.3),(x0-.3,x0,y0,y1),(x1,x1+.3,y0,y1)): caixa('bordP',(b-a,d-c,.08),((a+b)/2,(c+d)/2,.04),liso('bordP','#FFFFFF',.7),bis=.02)
    nx,ny=80,50; X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny)); Z=-.09+.012*np.sin(X*4.3+Y*2.9)+.010*np.sin(X*2.1-Y*5.3)+.006*np.sin(X*9+Y*12); k=(np.sin(X*2.6+np.sin(Y*3.1)*1.2)*np.sin(Y*3.3+np.sin(X*1.9)*1.5)+1)/2
    c0,c1=np.array(lin('#0E90D0')),np.array(lin('#86EAF8')); C_=c0*(1-k[...,None]**2)+c1*k[...,None]**2; F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
    malha('aguaP',np.stack([X,Y,Z],-1).reshape(-1,3),F,mat('aguaP',rug=.08,esp=.7,atrib='cor'),liso=True,cor=C_.reshape(-1,3))
def espreg(x,y,cor,rot=0):
    v=vazio('espr',(x,y,0)); v.rotation_euler=(0,0,rot); m=MAD('#C8925A',1.5); c=liso('almo'+cor,cor,.9,.1)
    caixa('eb',(.66,1.3,.10),(0,-.2,.30),m,pai=v,bis=.02); caixa('eA',(.60,1.2,.07),(0,-.2,.39),c,pai=v,bis=.03); caixa('ec',(.66,.72,.10),(0,.72,.58),m,(.75,0,0),pai=v,bis=.02); caixa('eC',(.60,.66,.07),(0,.68,.63),c,(.75,0,0),pai=v,bis=.03)
    for sx in (-1,1):
        for yy in (-.75,.35): caixa('ep',(.06,.06,.28),(sx*.28,yy,.14),m,pai=v,bis=.01)
def guardasol_(x,y,c1,c2='#FFFFFF',h=2.4):
    cil('gsP',.03,h,(x,y,h/2),MAD('#C8925A'),n=12); n=24; R=1.3; V=[(0,0,.45)]+[(R*math.cos(a),R*math.sin(a),0) for a in np.linspace(0,2*math.pi,n,endpoint=False)]
    o=malha('gsL',V,[(0,1+i,1+(i+1)%n) for i in range(n)],None,None,False,[(i//3)%2 for i in range(n)],mats=[liso('gsl'+c1,c1,.8,.1),liso('gsl'+c2,c2,.8,.1)]); o.location=(x,y,h-.3)
def area_piscina():
    mundo('ceu4_dia',amb='#C8E4FF',forca=1.2,chao='#E8D8C0'); sol((.45,.55,-.68),3.8,'#FFF2D8',1.4)
    x0,x1,y0,y1=-2.4,2.4,1.6,5.0; dk=mtex('deckP','tabuas',(.7,.7),fb=.2,rug=.7,esp=.2,tinta='#C89A68',cor_mul=1.25)
    for i,(a,b,c,d) in enumerate(((-9,9,-7,y0-.3),(-9,9,y1+.3,8),(-9,x0-.3,y0-.3,y1+.3),(x1+.3,9,y0-.3,y1+.3))): ret_('dk%d'%i,a,b,c,d,0,dk)
    piscina_(x0,x1,y0,y1)
    # fundos da pousada: parede água-marinha com janelas e varal de toalhas
    caixa('fundos',(16,.3,4.6),(0,8.4,2.3),liso('fundP',AQUA,.85,.1),bis=.02); caixa('fundT',(16.3,.5,.16),(0,8.3,4.65),liso('fundB','#FFFFFF',.5),bis=.02)
    for x in (-4.5,-1.5,1.5,4.5): caixa('fj',(1.0,.06,1.1),(x,8.22,2.6),liso('fjV','#BFE2F4',.15,.8),bis=.01); [caixa('fv',(.5,.05,1.2),(x+s*.76,8.2,2.6),liso('venA','#2F78B8',.6),bis=.02) for s in (-1,1)]
    tubo('varal',[(-6.5,7.6,2.0),(-3.5,7.6,1.85),(-.5,7.6,2.0)],.006,liso('fio','#2A3442'),6)
    for i,c in enumerate(('#F0629A','#FFFFFF','#2A9AD8','#F2B632','#FFFFFF')): caixa('tv',(.42,.02,.62),(-6.0+i*1.15,7.6,1.62),liso('tv'+c,c,.9,.05),bis=.01)
    espreg(-3.6,1.0,'#2A9AD8',.2); espreg(-3.6,3.0,'#F08A24',.2); espreg(3.7,1.6,'#2A9AD8',-.2); guardasol_(-4.5,2.0,'#E8733A'); guardasol_(4.7,3.2,'#2A9AD8')
    for x,y,h,i,s in ((-6.8,6.0,4.6,.6,5),(6.6,6.4,5.0,-.6,6),(-8.5,3.0,4.2,.4,7)): coqueiro(x,y,h,i,s)
    V0,F0=ico(2); malha('boia',V0*[.40,.40,.10]+[.9,3.6,-.07],F0,liso('boiaR','#F0629A',.3,.6),liso=True)
    for s in (0,.42): tubo('escP',[(x1-.9+s,y0-.32,.02),(x1-.9+s,y0-.32,.62),(x1-.9+s,y0-.16,.74),(x1-.9+s,y0+.02,.62),(x1-.9+s,y0+.04,-.5)],.025,cromo(),10)
    caixa('mesinha',(.5,.5,.45),(-2.9,-.2,.23),MAD('#C8925A',1.5),bis=.02); cil('suco',.05,.16,(-2.9,-.2,.53),liso('suco','#F2A81E',.2,.6),n=16)
def C(): area_piscina()
def I(): area_piscina()
# ------------------------------------------------------------ D, F, H : recepção da pousada
def recepcao(hora='manha'):
    noite=hora=='noite'
    if noite: mundo('ceu4_noite',amb='#3A4CA8',forca=.35,chao='#1E2450'); sol((.5,.3,-.7),.18,'#7C94FF')
    elif hora=='tarde': mundo('ceu4_por',amb='#F4C8A0',forca=1.0,chao='#F0C890'); sol((-.75,.45,-.32),3.4,'#FFC880',1.2)
    else: mundo('ceu4_dia',amb='#DCEEFF',forca=1.2,chao='#F0E8D8'); sol((-.50,.55,-.62),3.0,'#FFF4DC',1.6)
    ret_('piso',-5,5,-7,4,0,mtex('pisoR','paver',(.5,.5),alt='paver',fb=.2,rug=.6,esp=.3,tinta='#F4E6D0',cor_mul=1.15))
    ar=liso('rA','#F6E8CC',.85,.1); br=liso('rB','#FFFFFF',.85,.1)
    caixa('pfb',(10,.2,1.2),(0,4.1,.6),liso('rR','#7CCFC8',.8,.1),bis=0); caixa('pfa',(10,.2,2.5),(0,4.1,2.45),ar,bis=0); caixa('fx',(10,.06,.08),(0,3.98,1.22),br,bis=0)
    [caixa('pl',(.2,11,3.7),(s*4.4,-1.4,1.85),br,bis=0) for s in (-1,1)]; teto()
    janela_mar(-4.28,.9,1.9,1.9,1.4,True,noite); luz((-3.3,.9,2.2),30 if noite else 90,'#8AA0FF' if noite else '#FFF0DA',1.2)
    # pendentes de palha: só acesos à noite
    for x in (-1.0,1.0):
        tubo('pfio',[(x,1.3,3.7),(x,1.3,2.75)],.006,liso('fio','#2A3442'),4); torno('pend',[(.001,.35),(.18,.30),(.28,.08),(.30,0),(.001,0)],(x,1.3,2.40),liso('palhaP','#E8C880',.9,emi=.0),n=24)
        if noite: luz((x,1.3,2.35),45,'#FFC070',.08,True)
    # letreiro e mapa da praia na parede do fundo
    PC.letreiro('RECEPÇÃO',(0,3.92,3.05),2.6,'#1E6FA8')
    caixa('mapa',(1.3,.04,.9),(-2.6,3.97,2.2),liso('mapaB',AREIA,.7),bis=.02); caixa('mapaM',(1.3,.045,.35),(-2.6,3.965,2.48),liso('mapaM','#5CB2E8',.7),bis=.02); caixa('mapaF',(1.40,.03,1.0),(-2.6,3.99,2.2),MAD('#A8703E'),bis=.01)
    for x,z in ((-2.9,2.0),(-2.4,1.95),(-2.2,2.15)): cil('pino',.04,.03,(x,3.94,z),liso('pinoV','#E8322E'),(math.pi/2,0,0),n=10)
    # quadro de chaves com chaveiros numerados
    caixa('qch',(1.4,.05,.8),(2.5,3.96,2.2),MAD('#C8925A',1.5),bis=.02)
    for i in range(8):
        x=2.0+(i%4)*.33; z=2.45-(i//4)*.38; cil('gch',.012,.06,(x,3.92,z),cromo(),(math.pi/2,0,0),n=8); caixa('chv',(.03,.01,.12),(x,3.90,z-.09),ouro(),bis=.003); caixa('chT',(.09,.015,.11),(x,3.89,z-.19),liso('cht'+str(i%3),('#E8322E','#2A9AD8','#F2B632')[i%3],.6),bis=.01)
    # balcão de bambu com tampo de madeira, campainha e livro de hóspedes
    for x in np.linspace(-1.4,1.4,22): cil('bam',.065,.90,(x,1.0,.45),liso('bambu','#D8B870',.6,.3),n=12)
    caixa('bct',(3.1,.75,.07),(0,1.15,.93),MAD('#A8703E',1.3),bis=.03); caixa('bcf',(3.0,.55,.88),(0,1.30,.44),liso('bcfun','#B89858',.8),bis=.02)
    torno('camp',[(.001,0),(.07,0),(.07,.01),(.05,.05),(.001,.075)],(1.15,1.05,.965),ouro(),n=20); cil('campB',.08,.01,(1.15,1.05,.965),liso('campP','#1B2230'),n=20)
    caixa('livro',(.42,.30,.04),(.55,1.10,.985),liso('livA','#2E9E6E',.6),(0,0,.2),bis=.01); caixa('livP',(.40,.28,.02),(.55,1.10,1.01),liso('livP','#FFFBF0',.8),(0,0,.2),bis=.005)
    # prancha encostada, vaso de costela-de-adão e conchas
    v=vazio('pran',(-3.9,2.9,0)); v.rotation_euler=(-.15,0,.0); V0,F0=ico(2); malha('pr',V0*[.26,.05,1.0]+[0,0,1.0],F0,liso('prY','#F2B632',.3,.6),liso=True,pai=v); caixa('prf',(.04,.055,1.8),(0,-.01,1.0),liso('prF','#2A9AD8'),pai=v,bis=0)
    vaso((3.7,.6,0),.26,.48,'#E8733A'); BB=Buque(); BB.folhas((3.7,.6,.85),.55,40,rg(13),'#2F8A3E',.34,.8); BB.fecha('plR')
    if not noite and hora!='tarde': cil('vdec',.12,.25,(-1.0,1.15,1.09),liso('vdA','#2A9AD8',.2,.6),n=18); BB=Buque(); BB.ramo((-1.0,1.15,1.30),.18,7,'marga',('#F0629A','#FFFFFF'),.06,rg(8)); BB.fecha('flR')
def cel_balcao(cor='#8AF0B8',forca=2.4):
    v=vazio('cel',(-.25,1.05,.965)); v.rotation_euler=(0,0,.25); caixa('cel',(.16,.30,.02),(0,0,0),liso('celP','#10141E',.3),pai=v,bis=.02); caixa('celT',(.14,.27,.01),(0,0,.012),mat('celT'+cor,cor,emi=forca),pai=v,bis=.004); luz((-.25,1.0,1.2),10,cor,.08,True)
def D(): recepcao('manha'); cel_balcao()
def F(): recepcao('tarde'); cel_balcao('#D8FFE8',1.6)
def H(): recepcao('noite')
# ------------------------------------------------------------ E : varanda do apartamento da Fernanda, na cidade
def E():
    mundo('ceu4_dia',amb='#D0E0FF',forca=1.15,chao='#C8D0DC'); sol((.40,.55,-.70),3.4,'#FFF2DA',1.6)
    ret_('piso',-4,4,-6,2.6,0,mtex('pisoV','xadrez',(.45,.45),fb=.05,rug=.4,esp=.45,tinta='#E8E2DA',cor_mul=1.1))
    caixa('laje',(8,8.6,.3),(0,-1.7,-.15),liso('laje','#F4F0EA',.8),bis=.02)
    # parede do apartamento à esquerda com porta de vidro
    caixa('pap',(.2,8.6,3.2),(-3.0,-1.7,1.6),liso('papV','#F6D8C8',.85,.1),bis=0); caixa('pvid',(.05,1.6,2.2),(-2.88,.2,1.1),mtex('vidV','vidraca',(1,1),fb=.1,rug=.08,esp=.9,tinta='#B8D8F0'),bis=.01)
    caixa('tetoV',(8,8.6,.2),(0,-1.7,3.3),liso('tetoV','#FFFFFF',.9),bis=0)
    # guarda-corpo de vidro com corrimão
    caixa('gvid',(8,.04,1.05),(0,2.55,.55),mat('gvid','#CFE8F4',rug=.05,esp=.9),bis=0); caixa('gcor',(8,.10,.06),(0,2.55,1.10),cromo(),bis=.01)
    # prédios da cidade ao fundo
    r=rg(21)
    for i in range(12):
        x=-14+i*2.6+r.uniform(-.4,.4); h=r.uniform(5,14); y=r.uniform(9,16); c=('#C8D4E4','#E4D2C4','#D8E0CC','#F0E4D0','#BCC8DC')[i%5]
        caixa('pred',(2.2,2.2,h),(x,y,h/2-6),liso('pred'+c,c,.85),bis=.02)
        for k in range(int(h/1.1)):
            for j in (-.5,.5): caixa('pj',(.5,.02,.5),(x+j,y-1.11,-5.2+k*1.1),liso('pjan','#6AA8D8',.2,.7),bis=0)
    # mesinha redonda, cadeira, vaso, mala aberta e o cachorro
    cil('mvt',.38,.03,(1.6,1.0,.70),liso('mvt','#FFFFFF',.3,.6),n=30); cil('mvp',.03,.68,(1.6,1.0,.35),cromo(),n=10); cil('caf',.05,.09,(1.5,.95,.76),liso('xic','#FFFFFF',.3,.6),n=14)
    v=vazio('cad',(2.3,1.3,0)); v.rotation_euler=(0,0,-.6); m=liso('cadV','#2A9AD8',.5,.3); caixa('as',(.44,.44,.04),(0,0,.45),m,pai=v,bis=.02); caixa('ec',(.44,.04,.45),(0,.21,.70),m,pai=v,bis=.02); [cil('cp',.015,.45,(sx*.19,sy*.19,.22),cromo(),n=8,pai=v) for sx in (-1,1) for sy in (-1,1)]
    vaso((-2.4,2.1,0),.26,.55,'#E8733A'); BB=Buque(); BB.folhas((-2.4,2.1,.95),.45,60,rg(5),'#3E9A48',.28,.9); BB.fecha('plV')
    mala(-1.5,.9,'#E8322E',True,.2); cachorro(-.55,.55,.5,1.0)
# ------------------------------------------------------------ G : outra pousada, casa amarela de telhado vermelho
def G():
    mundo('ceu4_dia',amb='#C8E4FF',forca=1.2,chao='#F2E4C8'); sol((-.45,.50,-.72),3.8,'#FFF2D8',1.5)
    ret_('areiaG',-30,30,-16,12,0,mtex('areiaG','areia',(.6,.6),alt='areia',fb=.3,rug=.95,esp=.05,tinta='#F2DCB0',cor_mul=1.1)); mar(16,'#2A9AD8')
    am=liso('amG','#F6CF5A',.85,.1); br=liso('brG','#FFFFFF',.5); W=9.0; Hc=3.0
    caixa('casaG',(W,3.2,Hc),(0,4.4,Hc/2),am,bis=.02)
    tl=liso('telha','#C8502E',.7,.2); caixa('telh',(W+.8,4.2,.12),(0,4.4,Hc+.55),tl,bis=.02)
    malha('tri',[(-W/2-.4,2.3,Hc),(W/2+.4,2.3,Hc),(0,2.3,Hc+1.3)],[(0,1,2)],tl)
    caixa('portG',(1.1,.06,2.1),(0,2.78,1.05),MAD('#2E8A5A',1.2),bis=.02)
    for x in (-3.0,-1.6,1.6,3.0): caixa('jG',(.9,.06,1.0),(x,2.78,1.7),liso('jGv','#BFE2F4',.15,.8),bis=.01); caixa('jGm',(1.02,.10,.08),(x,2.75,1.16),br,bis=.02)
    caixa('placG',(3.4,.14,.55),(0,2.70,3.40),liso('placG','#2E8A5A',.5),bis=.05); PC.letreiro('POUSADA SOL',(0,2.62,3.40),3.0,'#FFFFFF')
    # muro baixo e portão de madeira aberto
    mb=liso('muroG','#FFFFFF',.85,.1)
    for a,b in ((-8,-1.0),(1.0,8)): caixa('muro',(b-a,.25,.9),((a+b)/2,1.2,.45),mb,bis=.02)
    for s in (-1,1):
        caixa('col',(.32,.32,1.5),(s*1.15,1.2,.75),mb,bis=.02); v=vazio('fol',(s*1.0,1.2,0)); v.rotation_euler=(0,0,-s*1.3)
        for k in range(7): caixa('ripa',(.12,.04,1.1),(-s*(.08+k*.14),0,.6),MAD('#B07A48',1.3),pai=v,bis=.01)
    for x,y,h,i,s in ((-5.8,.2,4.6,.6,8),(6.0,.4,5.0,-.5,9),(-9.5,6.0,4.0,.5,10)): coqueiro(x,y,h,i,s)
    for x in (-3.5,3.5): vaso((x,.7,0),.26,.46,'#2E8A5A'); BB=Buque(); BB.ramo((x,.7,.85),.42,12,'marga',('#F2B632','#FFFFFF'),.09,rg(int(x+30))); BB.fecha('flG%d'%int(x+9))
    mala(-.45,-1.35,'#E8322E',False,.2); cachorro(.70,-1.15,-.3,1.0)
