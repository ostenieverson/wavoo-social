# mundo.py : "Saturday Night" (used car dealer, Orlando). Cenários escritos para esta história
# A quarto do Ray · B, D2 pátio à noite · C ponto de ônibus · D escritório fechado · E outra loja acesa · F, H, J, K pátio de dia · G rua em frente · I quintal com churrasqueira
from carros3d import *
import plano
SUV='#F6F8FC'
def teto(z=3.4,cor='#F4F0EA'):
    te=caixa('forro',(9,11,.12),(0,-1.4,z),liso('forro',cor,.9),bis=0); te.visible_shadow=False; te.visible_diffuse=False
# ------------------------------------------------------------ A : quarto do Ray, de noite
def A():
    mundo('ceu4_noite',amb='#4A5CB8',forca=.55,chao='#2A2A5A'); sol((.5,.35,-.6),.35,'#8CA4FF')
    ret_('piso',-5,5,-7,4,0,liso('carp','#6A7290',.98,.03)); pa=liso('parq','#3E5C8C',.9,.08)
    caixa('pf',(10,.2,3.4),(0,2.6,1.7),pa,bis=0); [caixa('pl',(.2,11,3.4),(s*3.6,-2.,1.7),pa,bis=0) for s in (-1,1)]; teto(3.4,'#8A90A8')
    caixa('rod',(10,.05,.14),(0,2.48,.07),liso('rod','#E8ECF4',.6),bis=.01)
    # cama ao longo de x, cabeceira à esquerda
    caixa('cab',(.14,1.9,1.25),(-1.72,1.35,.62),MAD('#8A5A34',1.4),bis=.05); caixa('cb',(3.1,1.75,.34),(-.1,1.35,.24),MAD('#7A4E2C',1.4),bis=.03); caixa('col',(3.0,1.70,.26),(-.12,1.35,.52),liso('col','#F4F6FC',.95,.05),bis=.08)
    for y in (.98,1.75): caixa('trav',(.52,.68,.20),(-1.32,y,.74),liso('trav','#FFFFFF',.95,.05),(0,.18,0),bis=.09)
    # coberta com o volume do corpo
    n,mm=46,26; X,Y=np.meshgrid(np.linspace(-.92,1.46,n),np.linspace(.44,2.26,mm)); co=np.exp(-((Y-.98)/.27)**2)*(.30-.05*((X+.92)/2.38))*np.clip((X+1.02)/.12,0,1)*np.clip((1.36-X)/.16,0,1); Z=.67+co+.012*np.sin(X*9+Y*5)+.01*np.sin(Y*13); Z[0]=.30; Z[-1]=.30
    malha('cob',np.stack([X,Y,Z],-1).reshape(-1,3),[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(mm-1) for i in range(n-1)],liso('cob','#D8503A',.95,.05),liso=True); caixa('dob',(.26,1.76,.07),(-.90,1.35,.80),liso('dob','#FFF4E4',.95,.05),bis=.03)
    # criado-mudo em primeiro plano com o celular aceso, abajur apagado e boné
    caixa('cri',(.62,.56,.60),(-1.45,-.02,.30),MAD('#8A5A34',1.4),bis=.03); caixa('gav',(.50,.03,.20),(-1.45,-.31,.38),MAD('#A8703E',1.4),bis=.02); cil('pux',.025,.04,(-1.45,-.34,.38),ouro(),(math.pi/2,0,0),n=12)
    celular3((-1.33,-.10,.63),.30,'#7AB0FF',4.,46)
    cil('abP',.09,.02,(-1.62,.12,.61),ouro(),n=20); cil('abH',.015,.30,(-1.62,.12,.76),ouro(),n=8); cil('abC',.17,.22,(-1.62,.12,.98),liso('abj','#E8DCC4',.9),r2=.11,n=24)
    # janela com lua e palmeira lá fora, quadro de carro, cômoda
    caixa('jc',(1.3,.05,1.25),(.95,2.47,1.95),mat('jceu','#1C2C6C',emi=.7),bis=0); V0,F0=ico(2); malha('lua',V0*.13+np.array([1.25,2.43,2.25]),F0,mat('lua','#FFF6D8',emi=4.),liso=True); [caixa('jf',d,p,liso('jfr','#F4F6FC',.5),bis=.01) for d,p in (((.07,.09,1.35),(.30,2.44,1.95)),((.07,.09,1.35),(1.60,2.44,1.95)),((1.37,.09,.07),(.95,2.44,1.30)),((1.37,.09,.07),(.95,2.44,2.60)),((.05,.07,1.25),(.95,2.44,1.95)))]
    luz((.95,1.9,2.1),70,'#7C94FF',.6)
    caixa('qd',(1.1,.05,.70),(-.95,2.46,2.05),liso('qdB','#F2DDB0',.7),bis=.02); V,F=PC.prisma([(-.38,-.10),(-.38,.02),(-.22,.04),(-.12,.16),(.12,.16),(.24,.04),(.38,.01),(.38,-.10)],.03,(-.95,2.42,2.06)); malha('qdc',V,F,liso('qdR','#E8322E',.5)); [cil('qdp',.065,.05,(-.95+s*.22,2.42,1.95),liso('borr','#202229'),(math.pi/2,0,0),n=18) for s in (-1,1)]
    caixa('com',(1.1,.5,.85),(2.55,2.15,.42),MAD('#8A5A34',1.4),bis=.02); [caixa('cg',(.95,.03,.20),(2.55,1.89,.22+.25*k),MAD('#A8703E',1.4),bis=.01) for k in range(3)]
# ------------------------------------------------------------ pátio da loja do Ray
def patio(hora='dia',fechado=False,sai=None,suv=True,faixa=True):
    nt=hora=='noite'
    if nt: mundo('ceu4_noite',amb='#5870D8',forca=.80,chao='#343A6E'); sol((.5,.3,-.7),.55,'#8CA4FF')
    else: mundo('ceu4_dia',amb='#C4DCFF',forca=1.05,chao='#B8C0CC'); sol((-.42,.50,-.75),3.3,'#FFF2DA',1.4)
    asfalto(cor='#5A6272'); ret_('gram',-40,40,9.,40,.01,liso('gram','#5A9A4A',.95,.05)); vagas(-7.5,5,3.,-.2,5.2)
    # escritório baixo de bloco branco com faixa vermelha
    br=liso('blo','#F6F2EA',.85,.1); vm=liso('fxv','#D8322E',.5,.4); caixa('esc',(8.,3.6,3.2),(0,8.6,1.6),br,bis=.03); caixa('mar',(8.6,4.3,.34),(0,8.45,3.32),vm,bis=.05); caixa('fx2',(8.05,.06,.35),(0,6.79,.55),vm,bis=.01)
    vj=mat('vj'+hora+str(fechado),'#20305C' if nt else '#A8D0EA',rug=.1,esp=.9,emi=.25 if nt else .10)
    for x in (-2.7,2.7): caixa('vit',(2.3,.06,1.5),(x,6.78,1.75),vj,bis=.01); [caixa('vf',(.07,.10,1.6),(x+k*1.15,6.76,1.75),br,bis=.01) for k in (-1,0,1)]
    caixa('por',(1.1,.08,2.25),(0,6.77,1.13),liso('porV','#2A4A8C',.5),bis=.02); caixa('pov',(.8,.05,1.3),(0,6.73,1.45),vj,bis=.01)
    # letreiro alto em dois postes
    for s in (-1,1): cil('pl',.11,5.4,(s*2.9,6.55,2.7),liso('poste','#5A6478',.5,.5),n=14)
    caixa('let',(7.2,.30,1.35),(0,6.5,5.3),liso('letF','#1E3A8A',.5),bis=.10); caixa('letb',(7.4,.22,1.55),(0,6.56,5.3),mat('letB'+hora,'#FFD23E',emi=1.2 if nt and not fechado else .15),bis=.12); PC.letreiro("RAY'S USED CARS",(0,6.30,5.3),6.5,'#FFFFFF')
    R=-math.pi/2   # de frente para a rua
    L=[(-6.,'seda','#C8323A','$8,900'),(-3.,'van','#8A96A8','$12,500'),(0,'suv',SUV,'$14,900'),(3.,'seda','#2A5CC8','$9,700'),(6.,'suv','#2E3442','$16,200')]
    for i,(x,t,c,p) in enumerate(L):
        if x==0 and not suv: continue
        carro(x,2.7,R,t,c,p)
    if faixa: bandeirinhas((-9,-1.2,4.8),(-2.9,6.3,4.5)); bandeirinhas((9,-1.2,4.8),(2.9,6.3,4.5))
    for i,(x,y,h) in enumerate(((-9.5,5.6,6.2),(9.8,5.2,6.6),(-12.5,1.,5.8),(13.,0.,6.))): palmeira(x,y,h,.5-i%2,i+1)
    poste(-7.6,6.0,5.6,nt,.0,-1.2); poste(7.6,6.0,5.6,nt,.0,-1.2)
    if fechado:   # corrente na entrada com a placa CLOSED
        for x in (-4.4,-1.5,1.5,4.4): cil('bal',.09,1.0,(x,-1.5,.5),liso('bal','#FFC62E',.5),n=16)
        for a,b in ((-4.4,-1.5),(-1.5,1.5),(1.5,4.4)): tubo('cor',[(a+(b-a)*t,-1.5,.86-.9*t*(1-t)) for t in np.linspace(0,1,14)],.028,cromo(),8)
        caixa('clo',(1.7,.06,.62),(0,-1.58,.66),liso('cloF','#E8322E',.5),bis=.05); PC.letreiro('CLOSED',(0,-1.64,.66),1.4,'#FFFFFF'); luz((0,-3.2,2.4),150,'#FFD8A0',.3); luz((0,5.2,4.6),160,'#FFE2B0',.3)
def B(): patio('noite',True)
def F(): patio()
def H(): patio()
def J(): patio()
def K(): patio(suv=True)
# ------------------------------------------------------------ C : ponto de ônibus à noite, a Ashley sem carro
def C():
    mundo('ceu4_noite',amb='#4A60C0',forca=.60,chao='#2A2E58'); sol((.5,.3,-.7),.30,'#8CA4FF')
    asfalto(cor='#3E4656'); ret_('calc',-30,30,-.4,7,.14,liso('calc','#9098AC',.95,.05)); caixa('guia',(60,.16,.16),(0,-.42,.08),liso('guia','#D8DCE6',.9),bis=.02); [ret_('fx%d'%i,-20+i*3,-18.6+i*3,-3.1,-2.95,.01,liso('fxa','#F2C632',.9)) for i in range(14)]
    az=liso('abr','#2A66C8',.4,.5)
    for x in (-1.7,1.7): cil('col',.05,2.45,(x,2.5,1.36),az,n=14); cil('col',.05,2.45,(x,1.0,1.36),az,n=14)
    caixa('tet',(3.9,2.0,.12),(0,1.75,2.62),az,(-.05,0,0),bis=.04); caixa('luzT',(2.6,.16,.04),(0,1.6,2.53),mat('luzT','#FFF0C8',emi=9.),bis=0); luz((0,1.3,2.35),120,'#FFE4B0',.25,True)
    caixa('tes',(2.5,.08,.40),(0,.72,2.86),liso('pvF','#1E8A54',.5),bis=.05); PC.letreiro('BUS STOP',(0,.66,2.86),2.0,'#FFFFFF')
    caixa('vidF',(3.3,.04,1.7),(0,2.5,1.35),mat('vidA','#5A86C8',rug=.08,esp=.9),bis=0); caixa('ban',(2.0,.42,.08),(-.4,2.1,.62),MAD('#B8783E',1.5),bis=.02); [caixa('bp',(.07,.36,.46),(-.4+s*.8,2.1,.37),az,bis=.01) for s in (-1,1)]
    caixa('pan',(.14,1.3,1.8),(1.72,1.75,1.25),liso('panF','#1B2440',.5),bis=.03); caixa('panL',(.05,1.1,1.55),(1.64,1.75,1.27),mat('panL','#FFC870',emi=1.1),bis=.01)
    r=rg(8)
    for i in range(12):
        x=-16+i*2.9; h=r.uniform(3.5,8.5); caixa('pr',(2.6,2.4,h),(x,12+r.uniform(0,3),h/2),liso('prn',('#3A4674','#46386C','#2E4A78')[i%3],.9),bis=.02)
        for k in range(int(h/1.2)):
            for j in (-.7,0,.7):
                if r.random()<.55: caixa('pj',(.42,.02,.50),(x+j,10.6,1.0+k*1.15),mat('pjl','#FFD98A',emi=1.8),bis=0)
    palmeira(-5.2,5.,5.6,.5,3); palmeira(5.6,4.4,6.,-.5,5); poste(4.2,.2,5.,True,-1.0,0)
# ------------------------------------------------------------ D : escritório da loja, apagado, com a tela cheia de mensagens
def D():
    mundo('ceu4_noite',amb='#4458B0',forca=.42,chao='#22264E'); sol((.5,.3,-.7),.25,'#8CA4FF')
    ret_('piso',-5,5,-7,4,0,mtex('pisoE','xadrez',(.6,.6),fb=.05,rug=.5,esp=.35,tinta='#B8C4DC')); pa=liso('pare','#5A6E98',.9,.08)
    caixa('pf',(10,.2,3.4),(0,3.1,1.7),pa,bis=0); [caixa('pl',(.2,11,3.4),(s*3.5,-2.,1.7),pa,bis=0) for s in (-1,1)]; teto(3.4,'#8A94B0')
    # janela para o pátio: dois carros e a placa CLOSED virada
    caixa('jc',(2.5,.05,1.3),(-1.3,2.97,1.95),mat('jce','#22387C',emi=.8),bis=0); [caixa('jf',d,p,liso('jfr','#E8ECF6',.5),bis=.01) for d,p in (((.08,.1,1.4),(-2.55,2.94,1.95)),((.08,.1,1.4),(-.05,2.94,1.95)),((2.6,.1,.08),(-1.3,2.94,1.28)),((2.6,.1,.08),(-1.3,2.94,2.62)))]
    for x,c in ((-1.95,'#C8323A'),(-.75,'#F4F6FC')): V,F=PC.prisma([(-.46,-.10),(-.46,.06),(-.26,.09),(-.14,.24),(.16,.24),(.28,.09),(.46,.05),(.46,-.10)],.03,(x,2.93,1.50)); malha('cj',V,F,liso('cj',c,.5)); [cil('cjp',.075,.05,(x+s*.27,2.92,1.40),liso('borr','#202229'),(math.pi/2,0,0),n=16) for s in (-1,1)]
    caixa('clo',(.9,.04,.36),(-1.3,2.88,2.28),liso('cloF','#E8322E',.5),bis=.03); PC.letreiro('CLOSED',(-1.3,2.85,2.28),.74,'#FFFFFF')
    # quadro de chaves
    caixa('qch',(1.5,.06,1.0),(1.75,2.96,2.0),MAD('#A8703E',1.4),bis=.02)
    for i in range(12): x=1.20+(i%4)*.37; z=2.34-(i//4)*.32; cil('g',.012,.06,(x,2.90,z),cromo(),(math.pi/2,0,0),n=8); caixa('ch',(.10,.02,.14),(x,2.88,z-.12),liso('chv',('#E8322E','#FFD23E','#4A8CFF')[i%3],.6),bis=.02)
    # mesa com computador, cadeira vazia, celular e xícara
    caixa('mt',(2.6,1.0,.07),(.1,1.05,.80),MAD('#B8783E',1.4),bis=.02); [caixa('mg',(.55,.85,.76),(.1+s*.95,1.05,.38),MAD('#8A5A34',1.4),bis=.02) for s in (-1,1)]
    caixa('mon',(1.15,.07,.72),(.35,1.25,1.35),liso('mon','#161C2C',.4),bis=.03); caixa('tel',(1.05,.02,.62),(.35,1.205,1.35),mat('tel','#DCE8FF',emi=1.5),bis=0); cil('mp',.05,.25,(.35,1.27,.92),liso('mon','#161C2C',.4),n=12); caixa('mb',(.40,.26,.03),(.35,1.25,.845),liso('mon','#161C2C',.4),bis=.01); luz((.35,.7,1.4),60,'#9CC0FF',.3,True)
    for k in range(4): caixa('tl',(.80,.01,.085),(.40,1.19,1.56-k*.135),liso('tl',('#6A3CE8','#C8D4EA','#C8D4EA','#C8D4EA')[k],.8),bis=.01); cil('tb',.035,.01,(-.10,1.19,1.56-k*.135),liso('tb',('#FFD23E','#E8322E','#2E9E6E','#F08A24')[k],.8),(math.pi/2,0,0),n=14)
    caixa('tec',(.75,.26,.03),(.35,.80,.85),liso('tec','#E8ECF4',.6),bis=.01); celular3((-.55,.85,.855),.25,'#7AB0FF',4.,40); cil('xic',.06,.13,(1.05,.85,.90),liso('xic','#E8322E',.4,.6),n=18)
    v=vazio('cad',(.2,2.15,0)); caixa('ce',(.62,.10,.80),(0,.18,1.10),liso('cad','#1E2A4A',.7),pai=v,bis=.06); caixa('ca',(.62,.58,.12),(0,-.10,.58),liso('cad','#1E2A4A',.7),pai=v,bis=.05); cil('cp',.04,.5,(0,0,.28),cromo(),n=10,pai=v)
# ------------------------------------------------------------ E : a outra loja, aberta e acesa
def E():
    mundo('ceu4_noite',amb='#5464C8',forca=.60,chao='#2A2E58'); sol((.5,.3,-.7),.30,'#8CA4FF'); asfalto(cor='#485064'); lj=liso('lja','#F08A24',.5,.4); br=liso('ljb','#F8F6F0',.7)
    caixa('pis',(12,4.,.14),(0,5.6,.07),liso('pisL','#E8E4DC',.5,.5),bis=.02); caixa('fun',(11,.2,3.6),(0,7.4,1.9),liso('funL','#FFE8C4',.8),bis=0); caixa('tet',(12,4.6,.5),(0,5.5,3.85),lj,bis=.06)
    for x in (-5.4,-2.7,2.7,5.4): caixa('pil',(.20,.20,3.5),(x,3.7,1.85),br,bis=.02)
    for x in (-4.,4.): caixa('lumi',(2.0,.2,.04),(x,5.2,3.57),mat('lum','#FFF2D0',emi=8.),bis=0); luz((x,4.8,3.2),230,'#FFE2AC',.4,True)
    luz((0,2.,3.2),170,'#FFD8A0',.4,True); caixa('let',(6.4,.22,.95),(0,3.15,4.35),liso('letS','#1B2440',.5),bis=.10); PC.letreiro('SUNRISE MOTORS',(0,3.0,4.35),5.7,'#FFD23E')
    caixa('ope',(1.3,.08,.5),(-1.95,3.55,2.55),mat('opeB','#1E8A54',emi=.6),bis=.06); PC.letreiro('OPEN',(-1.95,3.48,2.55),.95,'#FFFFFF')
    carro(-3.9,5.5,-math.pi/2-.3,'seda','#2A5CC8'); carro(3.7,5.4,-math.pi/2+.3,'suv','#E8B83A'); carro(5.6,.6,-math.pi/2+.2,'suv','#C8323A',farol=True); palmeira(-7.4,3.,5.8,.5,2); palmeira(7.8,4.,6.2,-.5,4)
# ------------------------------------------------------------ G : rua em frente à loja; a Ashley passa no SUV da concorrente
def G():
    mundo('ceu4_dia',amb='#C4DCFF',forca=1.05,chao='#B8C0CC'); sol((-.42,.50,-.75),3.3,'#FFF2DA',1.4)
    asfalto(y0=-20,y1=0,cor='#525A68'); ret_('lote',-40,40,1.7,40,.10,liso('lote','#727A8A',.95,.05)); ret_('gramG',-40,40,9.5,40,.12,liso('gram','#5A9A4A',.95,.05)); caixa('calc',(80,1.7,.14),(0,.85,.07),liso('calcD','#C4C8D0',.95,.05),bis=.03)
    [ret_('fx%d'%i,-26+i*3.4,-24.3+i*3.4,-4.15,-4.0,.01,liso('fxa','#F2C632',.9)) for i in range(16)]
    br=liso('blo','#F6F2EA',.85,.1); vm=liso('fxv','#D8322E',.5,.4); caixa('esc',(8,3.6,3.2),(1.2,9.6,1.7),br,bis=.03); caixa('mar',(8.6,4.2,.34),(1.2,9.5,3.42),vm,bis=.05); [caixa('vit',(2.2,.06,1.4),(1.2+x,7.77,1.85),liso('vjd','#A8D0EA',.1,.9),bis=.01) for x in (-2.6,2.6)]
    for s in (-1,1): cil('pl',.11,4.6,(1.2+s*2.6,5.6,2.3),liso('poste','#5A6478',.5,.5),n=14)
    caixa('let',(6.4,.28,1.2),(1.2,5.5,4.5),liso('letF','#1E3A8A',.5),bis=.10); caixa('letb',(6.6,.2,1.4),(1.2,5.56,4.5),liso('letBd','#FFD23E',.5),bis=.12); PC.letreiro("RAY'S USED CARS",(1.2,5.3,4.5),5.8,'#FFFFFF')
    for x,t,c,p in ((-5.4,'seda','#C8323A','$8,900'),(-2.4,'van','#8A96A8','$12,500'),(.8,'suv',SUV,'$14,900'),(4.,'seda','#2A5CC8','$9,700')): carro(x,4.6,-math.pi/2,t,c,p,z=.10)
    bandeirinhas((-9,2.,4.6),(-1.4,5.4,4.2)); palmeira(-8.,6.,6.,.5,2); palmeira(8.6,5.2,6.4,-.5,5)
    carro(0,-1.9,math.pi,'suv','#E8B83A',mov=[(q,plano.pista(q)) for q in range(590,706,4)])
# ------------------------------------------------------------ I : quintal do Ray no sábado à noite, churrasqueira acesa
def I():
    mundo('ceu4_noite',amb='#6478D8',forca=.75,chao='#4A4478'); sol((.5,.3,-.7),.45,'#8CA4FF'); luz((-.6,-1.2,3.2),230,'#FFD8A0',.4,True)
    ret_('gramI',-20,20,-14,14,0,liso('gramI','#4E8A4A',.95,.05)); caixa('pati',(6.,4.4,.10),(.2,.9,.05),liso('pati','#C8B8A8',.9,.05),bis=.03); [tubo('junt',[(-2.8+k*1.2,-1.3,.105),(-2.8+k*1.2,3.1,.105)],.008,liso('junt','#9A8C80'),4) for k in range(6)]
    for i in range(34): caixa('cerca',(.30,.05,1.75),(-6.1+i*.37,4.6,.90),MAD('#A8784A',1.5),bis=.02)
    [caixa('cerH',(13,.05,.12),(0,4.66,z),MAD('#8A5A34',1.4),bis=.01) for z in (.5,1.4)]
    # churrasqueira preta redonda e brasa
    for a in range(3): tubo('pe',[(1.05+.1*math.cos(a*2.1),.9+.1*math.sin(a*2.1),.70),(1.05+.36*math.cos(a*2.1),.9+.36*math.sin(a*2.1),.10)],.022,cromo(),8)
    torno('chu',[(.001,.52),(.22,.56),(.38,.72),(.42,.90),(.40,.90),(.36,.76),(.001,.66)],(1.05,.9,.05),liso('chu','#1B1E28',.35,.7),n=36); cil('bra',.36,.03,(1.05,.9,.86),mat('bra','#FF6A1E',emi=3.),n=30); [tubo('gre',[(1.05-.36,.9+k*.07,.95),(1.05+.36,.9+k*.07,.95)],.008,cromo(),5) for k in range(-4,5)]; luz((1.05,.8,1.25),40,'#FF8A3A',.15,True)
    for x,y in ((.90,.80),(1.18,.98),(1.20,.74),(.92,1.04)): cil('bur',.095,.045,(x,y,.985),liso('bur','#6A3418',.8),n=18,bis=.015)
    # mesa de piquenique, guarda-sol fechado, cooler
    caixa('mp',(1.9,.75,.07),(-1.7,2.3,.82),MAD('#B8783E',1.5),bis=.02); [caixa('mb',(1.9,.28,.06),(-1.7,2.3+s*.68,.52),MAD('#B8783E',1.5),bis=.02) for s in (-1,1)]; [caixa('mpe',(.08,1.3,.08),(-1.7+s*.7,2.3,.48),MAD('#8A5A34',1.4),bis=.01) for s in (-1,1)]; [caixa('mpv',(.08,.10,.72),(-1.7+s*.7,2.3,.45),MAD('#8A5A34',1.4),bis=.01) for s in (-1,1)]
    for x,c in ((-2.2,'#E8322E'),(-1.9,'#FFD23E'),(-1.3,'#FFFFFF')): cil('copo',.045,.13,(x,2.2,.92),liso('copo',c,.4),n=16)
    caixa('coo',(.62,.40,.38),(2.35,1.9,.29),liso('coo','#2A66C8',.5),bis=.05); caixa('coT',(.66,.44,.10),(2.35,1.9,.52),liso('cooT','#FFFFFF',.5),bis=.03)
    caixa('casa',(.3,7,3.4),(-4.1,2.,1.7),liso('casaI','#F2D8B8',.85),bis=.02); caixa('pvi',(.06,1.7,2.2),(-3.92,1.3,1.15),mat('pvi','#FFD890',emi=1.1),bis=.01); luz((-3.2,1.3,1.8),90,'#FFD090',.4)
    palmeira(3.8,5.6,5.8,-.5,3); palmeira(-1.8,6.4,6.4,.5,6)
