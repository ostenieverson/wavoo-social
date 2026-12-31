# mundo.py : cada cenário mostra o que a fala diz (nenhum vem de outro reel)
# A fachada, porta de aço descendo (31/12) · B, E quintal com a piscina VERDE · C loja fechada e escura, celular tocando sozinho · D, H loja aberta
# F piscina AZUL, tratada · G depósito cheio de cloro · I fachada fechada no feriado
from wavoo3d import *
import plano
AQ,AQ2,BRC,CZ='#18A8BE','#0E6E86','#E6F1F5','#C6D4DC'
CORES=('#2563EB','#E8322E','#2E9E6E','#F08A24','#8450C8','#E8B83A')
liso=lambda n,c,rug=.5,esp=.4,**k: mat(n,c,rug=rug,esp=esp,**k)
def cromo(): return mat('cromo','#D0D8E2',rug=.18,met=.85,esp=.9)
def ret_(nome,x0,x1,y0,y1,z,m): return malha(nome,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
def galao(x,y,z,cor,h=.36,r=.13):
    """galão de cloro: corpo branco, rótulo colorido, tampa e alça"""
    b=liso('galB','#F6F8FC',.35,.6); torno('gal',[(.001,0),(r*.95,0),(r,.02),(r,h*.78),(r*.60,h*.95),(r*.32,h),(.001,h)],(x,y,z),b,n=22); cil('galF',r*1.015,h*.42,(x,y,z+h*.40),liso('galF'+cor,cor,.45,.5),n=22); cil('galT',r*.32,.06,(x,y,z+h+.02),liso('galT'+cor,cor,.4),n=16)
def pote(x,y,z,cor): cil('pote',.10,.17,(x,y,z+.085),liso('pt'+cor,cor,.35,.6),n=22); cil('potT',.105,.05,(x,y,z+.19),liso('potT','#F6F8FC',.4),n=22)
def boia(x,y,z,r,cor,rot=(math.pi/2,0,0)):
    """boia com gomos brancos e coloridos. rot padrão = em pé, de frente"""
    rr=r*.30; T=np.linspace(0,2*math.pi,15); n=40; F=[]
    ms=[liso('boia'+cor,cor,.3,.8),liso('boiaB','#FFFFFF',.3,.8)]; V=np.array([((r+rr*math.cos(t))*math.cos(a),(r+rr*math.cos(t))*math.sin(a),rr*math.sin(t)+rr) for t in T for a in np.linspace(0,2*math.pi,n,endpoint=False)]); mi=[]
    for j in range(14):
        for i in range(n): F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i)); mi.append((i//5)%2)
    o=malha('boia',V,F,None,None,True,mi,mats=ms); o.location=(x,y,z); o.rotation_euler=rot
def rede(x,y,h=2.1,cor='#2563EB'):
    """peneira de piscina encostada na parede"""
    cil('cabo',.022,h,(x,y,h/2),cromo(),(-.05,0,0),n=12); caixa('aro',(.46,.05,.34),(x,y+.02,h+.15),liso('aro'+cor,cor,.5),bis=.03); caixa('tela',(.38,.06,.26),(x,y+.015,h+.15),liso('telaR','#E8F4F8',.9),bis=.02)
def escova(x,y,h=1.9,cor='#F08A24'): cil('cabo',.020,h,(x,y,h/2),cromo(),(-.05,0,0),n=12); caixa('esc',(.50,.09,.10),(x,y,h+.05),liso('esc'+cor,cor,.5),bis=.03); caixa('cer',(.46,.06,.10),(x,y,h+.14),liso('cerda','#F6F8FC',.95),bis=.01)
def filtro(x,y,z=0,s=1.):
    """filtro de areia com bomba, tubo e manômetro"""
    a=liso('filtA','#E8D8A8',.4,.5); torno('filt',[(.001,0),(.24*s,0),(.30*s,.10*s),(.32*s,.35*s),(.30*s,.60*s),(.18*s,.74*s),(.10*s,.78*s),(.001,.78*s)],(x,y,z),a,n=30); cil('fT',.10*s,.14*s,(x,y,z+.84*s),liso('fT','#1B2A3A',.5),n=20)
    cil('bomba',.12*s,.40*s,(x+.52*s,y,z+.16*s),liso('bomba','#1B2A3A',.45),(0,math.pi/2,0),n=22); tubo('cano',[(x,y-.02,z+.86*s),(x+.36*s,y-.02,z+.86*s),(x+.44*s,y-.02,z+.80*s),(x+.44*s,y-.02,z+.28*s)],.04*s,liso('pvc','#F6F8FC',.4),10)
def prateleiras(x,y,w,zs,itens,cor='#F4FAFC',fundo=.42,h=None):
    m=liso('prat'+cor,cor,.5); H_=h or zs[-1]+.45
    for s in (-1,1): caixa('mont',(.05,fundo,H_),(x+s*w/2,y,H_/2),m,bis=.008)
    for i,z in enumerate(zs):
        caixa('prat',(w,fundo,.04),(x,y,z-.02),m,bis=.006); n=max(2,int(w/.31))
        for k in range(n):
            xx=x-w/2+.18+k*(w-.36)/(n-1); c=CORES[(i*2+k//2)%6]; (galao if itens[i%len(itens)]=='g' else pote)(xx,y-.08,z,c)
def piscina(x0,x1,y0,y1,agua,fundo,sujo):
    """buraco azulejado com borda de pedra e água um palmo abaixo"""
    az=liso('azul',fundo,.4,.5); bo=liso('borda','#F2ECE0',.7); W_=.28
    ret_('fundo',x0,x1,y0,y1,-1.0,az)
    for a,b,c,d in ((x0,x1,y0-.05,y0),(x0,x1,y1,y1+.05),(x0-.05,x0,y0,y1),(x1,x1+.05,y0,y1)): caixa('par',(b-a,d-c,1.),((a+b)/2,(c+d)/2,-.5),az,bis=0)
    for a,b,c,d in ((x0-W_,x1+W_,y0-W_,y0),(x0-W_,x1+W_,y1,y1+W_),(x0-W_,x0,y0,y1),(x1,x1+W_,y0,y1)): caixa('bor',(b-a,d-c,.09),((a+b)/2,(c+d)/2,.045),bo,bis=.02)
    # água com ondinhas
    nx,ny=90,60; X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny)); Z=-.10+.014*np.sin(X*5.1+Y*2.3)+.011*np.sin(X*2.7-Y*6.1)+.007*np.sin(X*11+Y*9); k=(np.sin(X*3.1+np.sin(Y*2.6)*1.4)*np.sin(Y*3.7+np.sin(X*2.2)*1.3)+1)/2
    c0,c1=np.array(lin(agua[0])),np.array(lin(agua[1])); C_=c0*(1-k[...,None]**2)+c1*k[...,None]**2; F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
    malha('agua',np.stack([X,Y,Z],-1).reshape(-1,3),F,mat('agua',rug=.10 if not sujo else .28,esp=.7,atrib='cor'),liso=True,cor=C_.reshape(-1,3))
    for s in (0,.42): tubo('esca',[(x1-.75+s,y0-.30,.02),(x1-.75+s,y0-.30,.62),(x1-.75+s,y0-.16,.74),(x1-.75+s,y0+.02,.62),(x1-.75+s,y0+.04,-.5)],.025,cromo(),10)
    if sujo:   # folhas e manchas de alga boiando
        r=rg(5); B=Buque()
        for _ in range(70): p=np.array([r.uniform(x0+.1,x1-.1),r.uniform(y0+.1,y1-.1),-.07]); a=r.uniform(0,6.28); B.petala(p,np.array([math.cos(a),math.sin(a),0.]),np.array([0,0,1.]),r.uniform(.10,.20),.09,np.array(lin('#7A5A1E')),np.array(lin(('#A8842A','#5E7A22')[int(r.integers(2))])),.05)
        B.fecha('folhinhas')
def espreguica(x,y,cor,rot=0):
    v=vazio('esp',(x,y,0)); v.rotation_euler=(0,0,rot); b=liso('espB','#FFFFFF',.5); c=liso('espC'+cor,cor,.9,.1); caixa('e1',(.62,1.15,.09),(0,-.25,.34),c,pai=v,bis=.03); caixa('e2',(.62,.80,.09),(0,.62,.58),c,(.65,0,0),pai=v,bis=.03)
    for sx in (-1,1):
        caixa('eb',(.05,1.9,.05),(sx*.33,.05,.28),b,pai=v,bis=.01); [caixa('ep',(.05,.05,.28),(sx*.33,yy,.14),b,pai=v,bis=.01) for yy in (-.75,.80)]
def guardasol(x,y,c1,c2='#FFFFFF',h=2.35):
    cil('gs',.03,h,(x,y,h/2),liso('gsP','#FFFFFF',.4),n=14); torno('gsB',[(.001,0),(.28,0),(.26,.10),(.001,.10)],(x,y,0),liso('gsb','#8A949E',.7),n=24); n=32; R=1.25; V=[(0,0,.42)]+[(R*math.cos(a),R*math.sin(a),0) for a in np.linspace(0,2*math.pi,n,endpoint=False)]
    o=malha('gsC',V,[(0,1+i,1+(i+1)%n) for i in range(n)],None,None,False,[(i//4)%2 for i in range(n)],mats=[liso('gs'+c1,c1,.8,.1),liso('gs'+c2,c2,.8,.1)]); o.location=(x,y,h-.30)
def baloes(x,y,z,cs,s=1.):
    V0,F0=ico(2)
    for i,c in enumerate(cs): p=np.array([x+.24*s*math.cos(i*2.2),y+.10*math.sin(i*2.2),z+.20*i*s]); malha('bl',V0*[.17*s,.17*s,.21*s]+p,F0,liso('bl'+c,c,.25,.8),liso=True); tubo('blf',[tuple(p-[0,0,.2*s]),(x,y,.0)],.004,liso('blf','#FFFFFF'),4)
def quintal(verde_):
    mundo('ceu4_dia',amb='#C8DCFF',forca=1.15,chao='#C8D8C0'); sol((.45,.50,-.72),3.8,'#FFF0D0',1.4)
    ret_('grama',-14,14,-9,16,-.02,mtex('gram','terra',(.4,.4),alt='terra',fb=.5,rug=.95,esp=.05,tinta='#6FC04A',cor_mul=1.5)); x0,x1,y0,y1=-2.9,2.9,1.9,5.6
    pd=mtex('pedra','paver',(.45,.45),alt='paver',fb=.4,rug=.85,tinta='#F4E8D4',cor_mul=1.15)
    for i,(a,b,c,d) in enumerate(((-4.6,4.6,-5.5,y0),(-4.6,4.6,y1,7.0),(-4.6,x0,y0,y1),(x1,4.6,y0,y1))): ret_('ped%d'%i,a,b,c,d,.0,pd)
    # a grama não cobre o buraco: recorta com quatro faixas
    bpy.data.objects.remove(bpy.data.objects['grama']); g=bpy.data.materials['gram']
    for i,(a,b,c,d) in enumerate(((-14,14,7.0,16),(-14,-4.6,-9,7.0),(4.6,14,-9,7.0),(-4.6,4.6,-9,-5.5))): ret_('gr%d'%i,a,b,c,d,-.02,g)
    if verde_: piscina(x0,x1,y0,y1,('#4C9A08','#A6D820'),'#6A9A2A',True)
    else: piscina(x0,x1,y0,y1,('#1488D8','#8AE6FA'),'#5CC8E8',False)
    # muro branco e cerca viva
    caixa('muro',(16,.25,2.0),(0,8.6,1.0),liso('muro','#FBF3E4',.85,.1),bis=.02); caixa('murot',(16.2,.40,.12),(0,8.6,2.05),liso('murot','#E88A4A',.8),bis=.03); r=rg(9); B=Buque()
    for x in np.linspace(-6.5,6.5,16): B.folhas((x,8.0,.45),.55,70,r,('#2F8A3E','#44A04A')[int(x*2)%2],.24,.6)
    for x in np.linspace(-6,6,22): B.flor((x+r.uniform(-.2,.2),7.5,.55+r.uniform(-.1,.35)),np.array([0,-1.,.4]),'bico',('#F0629A','#FF7A2E','#FFFFFF')[int(r.integers(3))],.11,r)
    B.fecha('viva'); 
    for x,s_ in ((-4.3,1.),(4.5,1.15)):   # coqueiros
        tubo('tr',[(x,7.6,0),(x+.10*s_,7.6,1.4*s_),(x+.32*s_,7.6,2.8*s_),(x+.60*s_,7.6,3.8*s_)],.11,MAD('#A87A4A'),10); B=Buque(); o=np.array([x+.60*s_,7.6,3.8*s_])
        for i in range(11): a=i*.571; d=np.array([math.cos(a),math.sin(a),.35]); B.petala(o,d,np.array([0,0,1.]),1.7*s_,.42,np.array(lin('#2A7A34')),np.array(lin('#5CB048')),.55)
        B.fecha('coq')
def quintal_verde():
    quintal(True); espreguica(-2.0,.55,'#F08A24',.25); guardasol(-2.9,1.2,'#E8322E'); baloes(2.75,1.2,1.35,('#E8B83A','#E8322E','#C0C8D8')); boia(1.4,3.6,-.12,.42,'#E8322E',(0,0,0)); r=rg(3)
    for i in range(9): cil('copo',.045,.11,(r.uniform(-1.4,2.6),r.uniform(-.9,1.2),.045),liso('copo'+CORES[i%6],CORES[i%6],.4),(math.pi/2,0,r.uniform(0,3)),n=14)   # copos da festa no chão
    V=[];F=[]
    for i in range(130): p=np.array([r.uniform(-3.2,3.4),r.uniform(-1.8,1.5),.012]); a=r.uniform(0,3); u=np.array([math.cos(a),math.sin(a),0])*.035; w=np.array([-u[1],u[0],0])*.6; n=len(V); V+=[p-u-w,p+u-w,p+u+w,p-u+w]; F.append((n,n+1,n+2,n+3))
    malha('conf',np.array(V),F,mat('petala',rug=.6,atrib='cor'),cor=np.repeat(np.array([lin(CORES[i%6]) for i in range(130)]),4,0))
def B(): quintal_verde()
def E(): quintal_verde()
def F():
    quintal(False); espreguica(-2.0,.55,'#18A8BE',.25); guardasol(-2.9,1.2,'#F08A24'); boia(-.9,3.5,-.12,.45,'#F0629A',(0,0,0)); boia(1.6,4.3,-.12,.38,'#E8B83A',(0,0,0))
    galao(1.35,.75,0,'#2E9E6E',.46,.17); galao(1.72,.95,0,'#2563EB',.46,.17); pote(1.62,.50,0,'#F08A24'); rede(2.55,1.2)
# ------------------------------------------------------------ fachada: porta de aço que desce
def fachada(noite=False):
    if noite: mundo('ceu4_por',amb='#8A78D0',forca=.75,chao='#E89A70'); sol((.70,.45,-.38),2.4,'#FFB070',1.6)
    else: mundo('ceu4_dia',amb='#C8DCFF',forca=1.15,chao='#D8DCE0'); sol((.40,.55,-.70),3.6,'#FFF0D4',1.6)
    ret_('calc',-14,14,-3.6,2.,0,mtex('calc','paver',(.4,.4),alt='paver',fb=.4,rug=.85,tinta='#DCE4EA',cor_mul=1.15)); ret_('rua',-14,14,-14,-3.75,-.12,liso('asf','#4A5260',.95,.1)); caixa('guia',(28,.18,.14),(0,-3.68,-.05),liso('guia','#D8DEE4',.8),bis=.02)
    pa=liso('faP',BRC,.8,.15); az=liso('faA',AQ,.45,.5); x0,x1,h=-1.55,2.35,2.60; Ht=4.3
    for a,b,c,d in ((-3.6,x0,0,Ht),(x1,4.2,0,Ht),(x0,x1,h,Ht)): caixa('fp',(b-a,.35,d-c),((a+b)/2,2.05,(c+d)/2),pa,bis=0)
    for xx,w_ in ((-2.58,1.90),(3.28,1.70)):   # barrado de azulejo de piscina
        for i in range(int(w_/.24)):
            for j in range(5): caixa('azj',(.225,.03,.225),(xx-w_/2+.14+i*.24,1.86,.13+j*.24),liso('azj%d'%((i*3+j*5)%3),('#18A8BE','#5CD0E0','#0E86A8')[(i*3+j*5)%3],.2,.7),bis=.006)
    caixa('testa',(7.8,.30,.95),(.3,1.80,3.42),az,bis=.04); PC.letreiro('PISCINAS DO RENATO',(.35,1.60,3.42),4.7,'#FFFFFF'); caixa('onda',(7.9,.34,.10),(.3,1.80,2.93),liso('ondaB','#FFFFFF',.4),bis=.03); boia(-2.6,1.70,2.18,.36,'#E8322E')
    for a in (x0,x1): caixa('tri',(.10,.20,h),(a,1.84,h/2),cromo(),bis=.01)
    # dentro
    caixa('din',(4.4,.1,2.8),(.4,3.6,1.4),liso('din','#E8F8FC',.9,emi=.35 if noite else .15),bis=0); prateleiras(.4,3.3,3.6,(.40,1.05,1.70),'gpg'); ret_('dch',x0,x1,2.,3.6,.004,liso('dch','#DCE8EE',.5)); luz((.4,2.7,2.4),45 if noite else 15,'#FFF0D0',.2)
    # porta: ripas presas num ponto no alto; encolhe para cima quando aberta
    v=vazio('porta',(0,0,h)); m1,m2=liso('rip1','#B8C6D0',.40,.5,met=.3),liso('rip2','#8FA2B0',.45,.5,met=.3)
    for i in range(26): caixa('rip',(x1-x0-.05,.05,.094),((x0+x1)/2,1.98,-.05-i*.10),(m1,m2)[i%2],pai=v,bis=.012)
    caixa('pux',(x1-x0-.05,.09,.10),((x0+x1)/2,1.96,-h+.05),liso('pux','#3A4A5A',.5),pai=v,bis=.02); caixa('al',(.5,.10,.05),((x0+x1)/2,1.90,-h+.20),liso('alca','#E8B83A',.4),pai=v,bis=.02)
    for x in (-3.15,3.75): vaso((x,1.25,0),.22,.42,AQ2); BB=Buque(); BB.folhas((x,1.25,.80),.42,60,rg(int(x*10)+99),'#3E9A48',.26,.9); BB.fecha('pl%d'%int(x*10))
    for x,hh,c in ((-8.2,5.4,'#F2C9A0'),(9.0,6.2,'#D8C8EC')): caixa('viz',(8.4,3,hh),(x,3.8,hh/2),liso('viz'+c,c,.85),bis=.03); [caixa('vj',(.9,.1,1.1),(x+(k-1)*2.1*(1 if x<0 else 1),2.28,z),liso('vjan','#6AB0D8',.2,.8),bis=.02) for k in range(3) for z in (1.5,3.9)]
    return v
def A():
    v=fachada(True); T=plano.PORTA
    def f(q): v.scale=(1,1,float(np.interp(q,[a for a,_ in T],[b for _,b in T])))
    f(plano.CLIPES['A']['q'][0]); PC.EXTRA.append(f)
def I():
    fachada(False); caixa('avz',(1.70,.05,.66),(.40,1.86,1.42),liso('avz','#E8322E',.5),bis=.03); PC.letreiro('FECHADO',(.40,1.80,1.42),1.40,'#FFFFFF')
# ------------------------------------------------------------ loja por dentro: branca e azul, forro liso com luminárias, piso frio
def loja(escura=False):
    if escura: mundo('ceu4_noite',amb='#3A50B0',forca=.40,chao='#1E2450'); sol((.5,.3,-.7),.25,'#7C94FF')
    else: mundo('ceu4_dia',amb='#DCE8FF',forca=1.2,chao='#D8E4EA'); sol((-.45,.55,-.70),2.4,'#FFF4E0',2.)
    ret_('piso',-5,5,-7,4,0,mtex('pf','marmore_x',(.22,.22),alt='marmore',fb=.05,rug=.25,esp=.5,tinta='#BFE8F0',cor_mul=1.25)); pa=liso('ljP',BRC,.8,.1); caixa('pf',(10,.2,3.7),(0,4.1,1.85),pa,bis=0); [caixa('pl',(.2,11,3.7),(s*4.4,-1.4,1.85),pa,bis=0) for s in (-1,1)]
    caixa('faixa',(10,.05,.80),(0,3.98,3.02),liso('fxA',AQ,.5),bis=0); PC.letreiro('PISCINAS DO RENATO',(0,3.90,3.02),3.0,'#FFFFFF'); te=caixa('forro',(9.4,11,.12),(0,-1.4,3.70),liso('forro','#FFFFFF',.9),bis=0); te.visible_shadow=False; te.visible_diffuse=False
    for x in (-1.9,1.9):
        for y in (-1.2,1.4): l=caixa('lum',(1.5,.32,.05),(x,y,3.62),mat('lum'+str(escura),'#FFFFFF' if not escura else '#5A6A9A',emi=2.2 if not escura else .0),bis=.01); l.visible_shadow=False
    prateleiras(-2.75,3.62,2.2,(.35,.95,1.55),'gpg'); prateleiras(2.75,3.62,2.2,(.35,.95,1.55),'pgp')
    for x,z,r,c in ((-3.3,2.25,.27,'#E8322E'),(-2.3,2.25,.27,'#F08A24'),(2.3,2.25,.27,'#2563EB'),(3.3,2.25,.27,'#2E9E6E')): boia(x,3.95,z,r,c)
    rede(-1.40,3.86); escova(-1.05,3.86); escova(1.10,3.86,1.9,'#2E9E6E'); rede(1.42,3.86,2.1,'#E8322E'); filtro(-3.6,1.7); filtro(3.3,1.9,0,1.1)
    # balcão claro com faixa azul e computador
    caixa('bal',(3.0,.66,.88),(.05,1.25,.44),liso('balB','#FFFFFF',.4,.5),bis=.04); caixa('balf',(2.9,.04,.34),(.05,.90,.50),liso('balA',AQ,.35,.6),bis=.02); caixa('balt',(3.16,.82,.07),(.05,1.25,.915),liso('balT',AQ2,.25,.7),bis=.03)
    for k in range(3): pote(-1.20+k*.24,1.30,.95,CORES[k]); 
    boia(1.25,1.25,.95,.17,'#F0629A',(0,0,0))
def C():   # loja fechada: só o celular aceso no balcão
    loja(True); v=vazio('cel',(.10,1.02,.965)); v.rotation_euler=(0,0,.18); caixa('cel',(.30,.56,.035),(0,0,0),liso('celP','#10141E',.3),pai=v,bis=.03); t=caixa('celT',(.26,.50,.01),(0,0,.022),mat('celT','#8AF0B8',emi=2.6),pai=v,bis=.004); L=luz((.10,.95,1.35),16,'#8AF0B8',.12,True)
    def f(q):   # vibra e pisca a cada toque
        t_=(q-plano.CLIPES['C']['q'][0])%26; on=1. if t_<14 else .30; L.data.energy=16*on; v.rotation_euler=(0,0,.18+(.05*math.sin(q*2.6) if t_<14 else 0)); v.location=(.10+(.008*math.sin(q*3.1) if t_<14 else 0),1.02,.965)
    PC.EXTRA.append(f)
def D(): loja()
def H(): loja()
def G():   # depósito: cloro até o teto
    mundo('ceu4_dia',amb='#B8C8F0',forca=.8,chao='#C8B8A8'); sol((-.35,.6,-.72),1.6,'#FFF0D8',2.); ret_('piso',-5,5,-7,5,0,liso('cim','#A8B0B8',.8,.2)); tj=mtex('tj','tijolo',(.55,.55),alt='tijolo',fb=.4,rug=.9,tinta='#D8E4F0',cor_mul=1.25); caixa('pf',(10,.2,4.4),(0,4.2,2.2),tj,eixo=2,bis=0)
    prateleiras(0,3.75,7.6,(.12,.72,1.32,1.92,2.52),'g',cor='#F08A24',fundo=.55,h=3.1)
    for s in (-1,1):
        m=liso('pratL','#F08A24',.5)
        for z in (.12,.72,1.32,1.92):
            caixa('pl',(.5,4.6,.04),(s*2.35,1.0,z-.02),m,bis=.006); [galao(s*2.30,-1.1+k*.33,z,CORES[(k//3+int(z*3))%6]) for k in range(13)]
        for y in (-1.3,3.3): caixa('pm',(.5,.05,2.6),(s*2.35,y,1.3),m,bis=.008)
    for i,(x,y) in enumerate(((-1.15,2.7),(1.2,2.75))):   # paletes
        [caixa('pal',(.95,.12,.10),(x,y-.35+k*.35,.05),MAD('#C09060'),bis=.01) for k in range(3)]
        for a in range(3):
            for b in range(2): galao(x-.30+a*.30,y-.20+b*.32,.10,CORES[i*2],.42,.14); galao(x-.30+a*.30,y-.20+b*.32,.54,CORES[i*2],.42,.14)
    zi=mtex('zi','zinco',(.35,.35),alt='zinco',fb=.4,rug=.6,esp=.3,tinta='#C8D4E0',cor_mul=1.1); te=[caixa('teto',(10,13,.12),(0,-1.5,4.20),zi,eixo=2,bis=0)]+[caixa('vig',(10,.14,.22),(0,y,4.02),liso('vigA','#E07A20',.5),bis=.01) for y in (-3.2,-1.,1.2,3.4)]+[caixa('lat',(.2,13,4.4),(s*3.9,-1.5,2.2),tj,eixo=2,bis=0) for s in (-1,1)]
    for o in te: o.visible_shadow=False; o.visible_diffuse=False
    for y in (0,2.4): tubo('fl',[(0,y,4.2),(0,y,3.45)],.012,liso('fio','#2A3442'),6); torno('cup',[(.04,.18),(.10,.12),(.34,-.02),(.32,-.03)],(0,y,3.35),liso('cupG','#2A3A4A',.4),n=30); luz((0,y-.05,3.15),70,'#FFE0A8',.15,True)
