# mundo.py : "The Empty Minivan" (car rental, Orlando). Cenários escritos para esta história
# A, J, L pátio da locadora (dia / fim de tarde / dia) · B, G casa da família na neve · C fachada perto do aeroporto · D, F, K balcão · E lavagem · H sala da equipe · I desembarque do aeroporto
from carros3d import *
import plano
VAN='#F4F7FB'; TEA='#14A098'; AMA='#FFC62E'
def dia(ar=1.05): mundo('ceu4_dia',amb='#C4DCFF',forca=ar,chao='#B8C0CC'); sol((.45,.50,-.74),3.3,'#FFF2DA',1.4)
def teto(z=3.4,cor='#F8F8F6'):
    te=caixa('forro',(9,11,.12),(0,-1.4,z),liso('forro',cor,.9),bis=0); te.visible_shadow=False; te.visible_diffuse=False
# ------------------------------------------------------------ pátio coberto de painéis: vagas com telheiro, a van sozinha
def patio(hora='dia',familia=False):
    if hora=='tarde': mundo('ceu4_por',amb='#E0A8B8',forca=.95,chao='#9A7A98'); sol((-.78,.42,-.30),2.6,'#FFB070',1.2)
    else: dia()
    asfalto(cor='#646C7C'); vagas(-7.5,5,3.,.6,5.8); ret_('gramP',-40,40,8.6,40,.01,liso('gram','#5A9A4A',.95,.05)); ret_('cant',-40,40,-3.2,-2.6,.02,liso('gram','#5A9A4A',.95,.05))
    tl=liso('tel',TEA,.5,.4)
    for x in (-7.5,-1.5,1.5,7.5): cil('pt',.09,2.9,(x,6.2,1.45),liso('ptb','#F4F6FA',.5),n=14)
    caixa('cob',(17,3.6,.16),(0,4.8,3.0),tl,(-.07,0,0),bis=.03); caixa('cobf',(17.1,.10,.36),(0,3.0,2.88),liso('cobf','#F4F6FA',.5),bis=.03)
    caixa('pla',(6.2,.14,.85),(0,3.0,3.62),liso('plaF','#0E5A58',.5),bis=.08); PC.letreiro('SOFIA CAR RENTAL',(0,2.90,3.62),5.5,'#FFFFFF')
    R=-math.pi/2; carro(0,2.9,R,'van',VAN,placa_='RENT ME')
    for i in range(24): caixa('cer',(.05,.05,1.5),(-11.5+i,8.2,.75),liso('cerc','#8A96A8',.5,.5),bis=.005)
    [caixa('ceh',(23.5,.04,.05),(0,8.2,z),liso('cerc','#8A96A8',.5,.5),bis=.005) for z in (.3,.9,1.45)]
    for i,(x,y,h) in enumerate(((-9.2,7.2,6.2),(9.4,6.8,6.6),(-12.5,2.,5.8))): palmeira(x,y,h,.5-i%2,i+2)
    if not familia:   # cones: as outras vagas vazias
        for x in (-3.,3.): caixa('cob2',(.40,.40,.04),(x,2.2,.02),liso('con','#1E2230'),bis=.01); cil('con',.15,.55,(x,2.2,.30),liso('conL','#F26A1E',.5),r2=.03,n=20); cil('con2',.105,.12,(x,2.2,.34),liso('conB','#FFFFFF',.5),r2=.08,n=20)
def A(): patio()
def J(): patio('tarde')
def L(): patio(familia=True)
# ------------------------------------------------------------ B, G : casa dos Carter, frente com neve
def neve():
    mundo('ceu_limpo',amb='#D4E2FF',forca=.95,chao='#C8D4E8'); sol((.45,.50,-.62),2.2,'#FFF0DC',1.6)
    nx,ny=60,50; X,Y=np.meshgrid(np.linspace(-16,16,nx),np.linspace(-9,14,ny)); Z=.06*np.sin(X*.9)*np.cos(Y*.7)+.03*np.sin(X*2.1+Y); malha('nev',np.stack([X,Y,Z-.05],-1).reshape(-1,3),[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],liso('nev','#D4DFF2',.9,.15),liso=True)
    nv=liso('nevB','#EEF4FF',.9,.15); pa=liso('casN','#B8483E',.85,.08); br=liso('casB','#F4F6FA',.6)
    caixa('casa',(8,4,3.2),(.3,6.6,1.6),pa,bis=.02); [caixa('ta',(8.02,.03,.03),(.3,4.58,.3+k*.26),liso('casL','#9A3A32',.85),bis=0) for k in range(11)]
    malha('emp',[(-4.1,4.4,3.2),(4.7,4.4,3.2),(.3,4.4,5.3)],[(0,1,2)],pa); 
    for s in (-1,1): an=math.atan2(2.1,4.4); caixa('tel',(5.2,5.,.16),(.3+s*2.25,6.5,4.28),liso('telN','#3A4456',.7),(0,s*an,0),bis=.03); caixa('teln',(5.25,5.05,.20),(.3+s*2.28,6.5,4.44),nv,(0,s*an,0),bis=.09)
    caixa('por',(1.1,.08,2.15),(.3,4.56,1.25),liso('porN','#1E4A7A',.5),bis=.02); cil('gui',.30,.06,(.3,4.48,1.75),liso('guiN','#2E7A3E',.9),(math.pi/2,0,0),n=24); cil('gui2',.17,.07,(.3,4.47,1.75),liso('porN','#1E4A7A',.5),(math.pi/2,0,0),n=24)
    for x in (-2.2,2.8): caixa('jan',(1.4,.06,1.2),(x,4.57,1.75),mat('janN','#FFE2A0',emi=1.3),bis=.01); [caixa('jf',d,p,br,bis=.01) for d,p in (((.07,.1,1.3),(x-.72,4.54,1.75)),((.07,.1,1.3),(x+.72,4.54,1.75)),((.05,.1,1.3),(x,4.54,1.75)),((1.5,.1,.07),(x,4.54,2.38)),((1.6,.18,.10),(x,4.52,1.12)))]; caixa('nj',(1.55,.16,.09),(x,4.50,1.21),nv,bis=.04)
    caixa('deg',(1.8,.9,.16),(.3,4.1,.10),liso('degN','#8A94A4',.9),bis=.02); [ret_('cam%d'%i,-.3+.1*i,.9+.1*i,3.5-.75*(i+1),3.5-.75*i,.055,liso('camN','#A8B2C4',.9)) for i in range(0)]
    # boneco de neve com óculos escuros (sonhando com a Flórida)
    V0,F0=ico(3)
    for r,z in ((.48,.40),(.34,1.05),(.25,1.55)): malha('bn',V0*[r,r,r*.95]+[-2.1,1.9,z],F0,nv,liso=True)
    cil('nar',.05,.26,(-2.1,1.55,1.54),liso('nar','#F2801E',.6),(math.pi/2,0,0),r2=.005,n=12); [caixa('oc',(.17,.04,.11),(-2.1+s*.11,1.66,1.62),liso('oc','#14161E',.15,.9),bis=.03) for s in (-1,1)]; caixa('ocp',(.10,.03,.02),(-2.1,1.66,1.65),liso('oc','#14161E',.15,.9),bis=0)
    cil('chA',.34,.03,(-2.1,1.9,1.77),liso('pal','#E8C46A',.9),n=30); cil('chB',.19,.16,(-2.1,1.9,1.86),liso('pal','#E8C46A',.9),r2=.16,n=26); cil('chF',.195,.05,(-2.1,1.9,1.81),liso('chF','#E8322E',.7),n=26); [tubo('br',[(-2.1+s*.30,1.9,1.10),(-2.1+s*.62,1.85,1.32),(-2.1+s*.74,1.84,1.46)],.02,MAD('#6A4A2E'),6) for s in (-1,1)]; [cil('bt',.03,.03,(-2.1,1.57,z),liso('oc','#14161E',.15,.9),(math.pi/2,0,0),n=10) for z in (.95,1.10)]
    r=rg(4)
    for x,y,h in ((-6.,7.5,5.),(-7.8,4.,4.2),(6.8,6.4,5.4),(8.6,3.4,4.4)):   # pinheiros nevados
        cil('tr',.14,.9,(x,y,.4),MAD('#6A4A2E'),n=10)
        for k in range(4): t=k/4.; cil('pn',(1.25-t*.95),h*.34,(x,y,.9+h*.20*k+h*.12),liso('pnV','#2E6A4A',.9,.05),r2=.05,n=18); cil('pnn',(1.02-t*.8),h*.22,(x,y,1.08+h*.20*k+h*.17),nv,r2=.03,n=18)
def B(): neve()
def G(): neve()
# ------------------------------------------------------------ C : fachada da locadora com a torre do aeroporto e um avião passando
def C():
    dia(); asfalto(cor='#646C7C'); caixa('cal',(60,2.4,.14),(0,1.2,.07),liso('calC','#C4C8D0',.95,.05),bis=.03); ret_('gramC',-50,50,2.4,60,.03,liso('gram','#5A9A4A',.95,.05))
    br=liso('lob','#F8F8F4',.8,.1); tl=liso('tel',TEA,.5,.4); caixa('loj',(6.4,3.6,3.1),(-.3,5.2,1.55),br,bis=.03); caixa('mar',(7.,2.0,.16),(-.3,3.1,2.72),tl,(.10,0,0),bis=.03); caixa('pla',(5.4,.16,.95),(-.3,3.36,3.55),liso('plaF','#0E5A58',.5),bis=.08); PC.letreiro('SOFIA CAR RENTAL',(-.3,3.25,3.55),4.8,'#FFFFFF')
    vi=liso('vit','#A8D4EA',.1,.9); caixa('por',(1.1,.08,2.2),(-.3,3.38,1.15),liso('porC','#0E5A58',.5),bis=.02); caixa('pvi',(.82,.05,1.9),(-.3,3.33,1.18),vi,bis=.01)
    for x in (-2.3,1.7): caixa('vit',(1.9,.06,1.5),(x,3.38,1.45),vi,bis=.01); [caixa('vf',(.06,.10,1.6),(x+k*.95,3.36,1.45),br,bis=.01) for k in (-1,0,1)]
    caixa('ope',(.9,.05,.36),(-2.3,3.30,1.95),liso('opn','#1E8A54',.5),bis=.04); PC.letreiro('OPEN',(-2.3,3.26,1.95),.66,'#FFFFFF')
    for x in (-3.2,2.6): vaso((x,2.1,.14),.28,.46,TEA); BB=Buque(); BB.folhas((x,2.1,.95),.45,60,rg(int(x+9)),'#3E9A48',.30,.9); BB.fecha('plC%d'%int(x+9))
    # placa de trânsito AIRPORT, torre e avião
    for s in (-1,1): cil('pa',.04,2.6,(3.55+s*.45,1.5,1.3),cromo(),n=10)
    caixa('air',(1.6,.06,.95),(3.55,1.45,2.5),liso('airF','#1E8A54',.5),bis=.06); caixa('airb',(1.68,.05,1.03),(3.55,1.48,2.5),liso('airB','#FFFFFF',.5),bis=.07); PC.letreiro('AIRPORT',(3.55,1.40,2.62),1.32,'#FFFFFF'); PC.letreiro('1 MILE',(3.55,1.40,2.27),.85,'#FFFFFF')
    cil('tor',1.1,11,(-9.,26,5.5),liso('tor','#E8ECF2',.7),r2=.8,n=24); torno('cab',[(.9,0),(1.9,1.0),(2.3,2.6),(2.1,2.7),(.001,3.0)],(-9.,26,11.),liso('torV','#3A6A9A',.15,.9),n=24); cil('ant',.06,2.4,(-9.,26,15.),liso('antV','#E8322E'),n=8)
    V0,F0=ico(3); v=vazio('aviao',(0,0,0)); wb=liso('avB','#FFFFFF',.35,.6); ta=liso('avT',TEA,.4,.5); malha('fus',V0*[3.3,.42,.44],F0,wb,liso=True,pai=v); malha('asa',[(.9,0,-.1),(-.3,3.3,.1),(-.9,3.3,.1),(-.6,0,-.1),(-.3,-3.3,.1),(-.9,-3.3,.1)],[(0,1,2,3),(0,3,5,4)],wb,pai=v); malha('lem',[(-2.3,0,.25),(-3.0,0,1.5),(-3.5,0,1.5),(-3.2,0,.15)],[(0,1,2,3)],ta,pai=v); malha('est',[(-2.6,0,.15),(-3.2,1.2,.2),(-3.5,1.2,.2),(-3.2,0,.15),(-3.2,-1.2,.2),(-3.5,-1.2,.2)],[(0,1,2,3),(0,3,5,4)],wb,pai=v)
    for s in (-1,1): cil('tur',.20,.7,(.1,s*1.3,-.25),ta,(0,math.pi/2,0),n=18,pai=v)
    for i in range(9): [caixa('ja',(.13,.02,.12),(-1.6+i*.42,s*.415,.10),liso('oc','#22344E'),pai=v,bis=.02) for s in (-1,1)]
    v.rotation_euler=(.0,.14,0); chaves(v,'location',[(104,(-7.5,15,12.6)),(222,(7.5,15,9.4))])
    palmeira(-6.2,4.4,6.,.5,2); palmeira(6.6,5.6,6.4,-.5,5)
# ------------------------------------------------------------ D, F, K : balcão da locadora por dentro
def balcao_():
    mundo('ceu4_dia',amb='#DCE8FF',forca=.95,chao='#D8DCE4'); sol((-.50,.50,-.68),2.2,'#FFF2DC',1.8)
    ret_('piso',-5,5,-7,4,0,mtex('pisoL','xadrez',(.5,.5),fb=.04,rug=.4,esp=.4,tinta='#C8D8DC')); pa=liso('paL','#CFE6E2',.9,.08); br=liso('brL','#F4F4F0',.9,.08)
    caixa('pfb',(10,.2,1.1),(0,3.1,.55),liso('tel',TEA,.5,.4),bis=0); caixa('pf',(10,.2,2.3),(0,3.1,2.25),pa,bis=0); [caixa('pl',(.2,11,3.4),(s*3.7,-2.,1.7),br,bis=0) for s in (-1,1)]; teto()
    PC.letreiro('SOFIA CAR RENTAL',(0,2.96,2.95),3.3,'#0E5A58')
    # mapa da Flórida e quadro de chaves com poucas chaves
    caixa('map',(1.3,.05,1.15),(-2.1,2.97,2.0),liso('mapA','#8AD0EA',.7),bis=.02); V,F=PC.prisma([(-.50,.42),(.16,.42),(.20,.20),(.34,-.06),(.40,-.34),(.30,-.44),(.16,-.24),(.06,-.02),(.02,.20),(-.14,.24),(-.50,.28)],.03,(-2.1,2.93,2.02)); malha('fl',V,F,liso('flV','#6ABF5A',.7)); cil('pin',.05,.05,(-1.90,2.89,2.06),liso('pinV','#E8322E',.4),(math.pi/2,0,0),n=14)
    caixa('qch',(1.35,.06,.95),(2.1,2.96,1.95),MAD('#B8783E',1.4),bis=.02)
    for i in range(12): x=1.62+(i%4)*.32; z=2.27-(i//4)*.30; cil('g',.012,.06,(x,2.90,z),cromo(),(math.pi/2,0,0),n=8)
    caixa('ch',(.12,.02,.17),(1.94,2.88,1.84),liso('chM',AMA,.5),bis=.02); cil('chA',.02,.02,(1.94,2.88,1.95),cromo(),(math.pi/2,0,0),n=8)
    # balcão em curva branca com friso verde
    caixa('bb',(3.5,.70,.95),(0,1.0,.475),liso('bbB','#F8FAFC',.4,.5),bis=.05); caixa('bf',(3.52,.72,.14),(0,1.0,.28),liso('tel',TEA,.5,.4),bis=.02); caixa('bt',(3.7,.86,.07),(0,1.0,.985),MAD('#C8925A',1.5),bis=.03)
    caixa('mon',(.85,.05,.55),(.95,1.12,1.42),liso('mon','#161C2C',.4),bis=.03); cil('mp',.035,.20,(.95,1.14,1.10),liso('mon','#161C2C',.4),n=12); caixa('mb',(.30,.22,.02),(.95,1.12,1.03),liso('mon','#161C2C',.4),bis=.01)
    caixa('fol',(.40,.28,.03),(-.1,.85,1.03),liso('folB','#FFFFFF',.8),(0,0,.15),bis=.005); cil('pen',.10,.14,(-1.45,1.1,1.09),liso('penV','#E8322E',.4),n=16); [tubo('cn',[(-1.45+.03*k,1.1,1.1),(-1.45+.06*k,1.1,1.30)],.012,liso('cn',('#2563EB','#14161E','#FFC62E')[k+1],.5),6) for k in (-1,0,1)]
def D(): balcao_()
def F(): balcao_(); celular3((-.62,.92,1.035),.25,'#8AF0B8',3.,24)
def K(): balcao_()
# ------------------------------------------------------------ E : lavagem com espuma
def E_():
    dia(.95); asfalto(cor='#7A8494'); ret_('agu',-3.2,3.2,-.9,4.,.015,liso('agu','#5A86A8',.06,1.)); tl=liso('tel',TEA,.5,.4)
    caixa('fun',(8,.25,3.3),(0,5.,1.65),liso('azu','#BFE0EA',.35,.6),bis=0); [caixa('ju',(8,.02,.025),(0,4.86,.33*k),liso('juV','#8AB8C8',.8),bis=0) for k in range(1,10)]; [caixa('jv',(.025,.02,3.3),(-4+.5*k,4.86,1.65),liso('juV','#8AB8C8',.8),bis=0) for k in range(17)]
    for s in (-1,1): caixa('par',(.25,4.,3.3),(s*4.,3.,1.65),liso('brW','#F4F6FA',.7),bis=.02)
    caixa('tet',(8.6,4.6,.22),(0,3.,3.42),tl,bis=.03); caixa('pla',(4.6,.14,.70),(0,.72,3.75),liso('plaF','#0E5A58',.5),bis=.08); PC.letreiro('CAR WASH',(0,.62,3.75),3.3,'#FFFFFF')
    carro(.2,2.4,math.pi,'seda','#E8322E'); V0,F0=ico(2); r=rg(7); es=liso('esp','#FFFFFF',.5,.5); P=[]
    for i in range(70): x=r.uniform(-1.8,2.3); y=r.choice([1.48,1.52]) if r.random()<.6 else r.uniform(1.6,3.); z=r.uniform(.5,.95) if y<1.55 else 1.47+r.uniform(-.02,.03) if -.1<x<1.1 else .98; P.append((x,y,z,r.uniform(.05,.15)))
    for i in range(26): P.append((r.uniform(-2.2,2.4),r.uniform(.5,1.3),.02,r.uniform(.05,.16)))
    malha('esp',np.concatenate([V0*[q[3],q[3],q[3]*.8]+[q[0],q[1],q[2]] for q in P]),np.concatenate([F0+i*len(V0) for i in range(len(P))]),es,liso=True)
    for x,c in ((-2.9,'#2563EB'),(-2.45,AMA)): balde((x,.9,.01),.20,.34,c)
    for x in (-2.,2.): caixa('lw',(1.8,.14,.05),(x,2.6,3.28),mat('lw','#F4FAFF',emi=3.),bis=0)
    palmeira(-6.,3.6,5.8,.5,2); palmeira(6.2,4.4,6.2,-.5,4)
# ------------------------------------------------------------ H : sala da equipe, cada um com o seu celular
def H():
    mundo('ceu4_dia',amb='#FFE8D0',forca=.90,chao='#E0D0C0'); sol((.50,.50,-.66),2.,'#FFF0D8',1.8)
    ret_('piso',-5,5,-7,4,0,MAD('#B88A5A',1.3)); pa=liso('paH','#F2B45A',.9,.06); br=liso('brH','#F8EEDC',.9,.06)
    caixa('pf',(10,.2,3.4),(0,3.1,1.7),pa,bis=0); [caixa('pl',(.2,11,3.4),(s*3.7,-2.,1.7),br,bis=0) for s in (-1,1)]; teto()
    caixa('gel',(.95,.80,2.0),(-2.75,2.55,1.0),liso('gel','#D8E0EA',.3,.7),bis=.06); caixa('gelL',(.93,.02,.02),(-2.75,2.14,1.35),liso('gelL','#8A96A8'),bis=0); [caixa('gelP',(.03,.05,.45),(-2.40,2.12,z),cromo(),bis=.01) for z in (.95,1.65)]
    caixa('arm',(2.6,.62,.90),(-.85,2.68,.45),liso('armH','#0E7A74',.5),bis=.02); caixa('armT',(2.7,.68,.06),(-.85,2.66,.93),liso('armTH','#F4F4F0',.3,.6),bis=.02); [caixa('armP',(.58,.02,.70),(-1.80+k*.64,2.36,.45),liso('armPH','#14928A',.5),bis=.02) for k in range(4)]
    caixa('caf',(.42,.36,.52),(-1.45,2.62,1.22),liso('caf','#1E2230',.3,.6),bis=.04); cil('jar',.11,.20,(-1.45,2.48,1.08),liso('jar','#4A2A16',.1,.9),n=18); [cil('can',.05,.10,(-.85+k*.17,2.52,1.01),liso('can',('#E8322E','#FFC62E','#2563EB')[k],.4),n=16) for k in range(3)]; caixa('mic',(.72,.42,.40),(-.15,2.66,1.16),liso('mic','#E8ECF2',.4,.5),bis=.03); caixa('micV',(.45,.02,.27),(-.22,2.44,1.16),liso('oc','#22344E',.1,.9),bis=.01)
    # armários de metal e quadro com escala
    for k in range(3): caixa('loc',(.52,.55,1.9),(1.55+k*.55,2.72,.95),liso('locA','#3E74C8',.45,.5),bis=.02); [caixa('locr',(.28,.01,.02),(1.55+k*.55,2.44,1.55+j*.06),liso('locR','#1E3A78'),bis=0) for j in range(4)]; caixa('locp',(.03,.03,.12),(1.73+k*.55,2.43,1.0),cromo(),bis=.005)
    caixa('qua',(1.5,.05,.85),(-.6,2.97,2.2),liso('quaB','#FFFFFF',.4,.5),bis=.02); caixa('quaM',(1.58,.03,.93),(-.6,2.99,2.2),cromo(),bis=.02); PC.letreiro('FRIDAY: FULL HOUSE',(-.6,2.93,2.45),1.25,'#E8322E',px=1.6); [caixa('ql',(1.2-.25*(k%2),.01,.03),(-.6-.12*(k%2),2.935,2.22-k*.13),liso('ql','#4A6A9A'),bis=0) for k in range(3)]
    cil('mes',.62,.05,(0,1.15,.76),liso('mesH','#F8F4EC',.4,.5),n=40); cil('mep',.05,.74,(0,1.15,.37),cromo(),n=12); caixa('piz',(.52,.52,.05),(0,1.15,.81),liso('piz','#D8A868',.9),(0,0,.4),bis=.01); cil('pizz',.20,.02,(0,1.15,.845),liso('pizz','#F2A83E',.7),n=24); [cil('pep',.03,.012,(.11*math.cos(a),1.15+.11*math.sin(a),.86),liso('pep','#C8322E',.6),n=10) for a in (0,1.3,2.5,3.8,5.)]
# ------------------------------------------------------------ I : desembarque do aeroporto, a família com outra locadora
def I():
    mundo('ceu4_dia',amb='#CFE0FF',forca=1.,chao='#B8C0CC'); sol((-.45,.50,-.72),2.8,'#FFF2DA',1.5); asfalto(cor='#565E6E'); caixa('cal',(60,7,.16),(0,5.,.08),liso('calI','#C8CCD6',.9,.06),bis=.03); [ret_('zeb%d'%i,-4+i*.9,-3.5+i*.9,-3.6,1.2,.012,liso('faixa','#E8EAF0',.9,.05)) for i in range(0)]; caixa('gui',(60,.14,.17),(0,1.52,.085),liso('guiY',AMA,.7),bis=.02)
    vi=liso('vit','#8AC0E4',.08,1.); caixa('ter',(30,.3,6.5),(0,8.2,3.2),vi,bis=0); [caixa('mu',(.14,.3,6.5),(-15+2*k,8.02,3.2),liso('muI','#F4F6FA',.5),bis=.01) for k in range(16)]; [caixa('mh',(30,.3,.14),(0,8.02,z),liso('muI','#F4F6FA',.5),bis=.01) for z in (2.5,4.4)]
    caixa('mar',(30,5.4,.35),(0,5.3,4.3),liso('marI','#E8ECF4',.5),bis=.05); caixa('faz',(30,.2,.9),(0,2.55,4.35),liso('fazI','#22407A',.5),bis=.03); PC.letreiro('ARRIVALS',(0,2.42,4.35),3.6,'#FFD23E')
    for x in (-5.2,5.2): cil('pil',.24,4.1,(x,3.6,2.1),liso('pilI','#F4F6FA',.5),n=20)
    carro(2.15,.25,math.pi,'van',AMA,placa_='BYE'); v=vazio('mk',(0,0,0)); PC.letreiro('BIG RENTAL CO.',(2.35,-.745,.80),2.4,'#1B2440',px=2.)
    for x,c,h in ((-1.45,'#E8322E',.62),(-.98,'#2563EB',.52),(-1.9,'#2E9E6E',.46)): caixa('mala',(.38,.24,h),(x,1.05 if x<-1.2 else .92,.16*(1.05>1.5)+.06+h/2),liso('mal'+c,c,.4,.5),bis=.05); tubo('alc',[(x-.09,1.05 if x<-1.2 else .92,h+.05),(x-.09,1.05 if x<-1.2 else .92,h+.30),(x+.09,1.05 if x<-1.2 else .92,h+.30),(x+.09,1.05 if x<-1.2 else .92,h+.05)],.013,cromo(),6)
E=E_
