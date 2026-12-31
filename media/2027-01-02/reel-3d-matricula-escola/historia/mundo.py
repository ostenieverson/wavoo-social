# mundo.py : "A matrícula do Pedro" (escola de inglês). Cenários escritos do zero para esta história
# A, I fachada da escola (janeiro, faixa de matrículas) · B sala de aula com lousa · C cozinha da Patrícia · D, H recepção da escola (dezembro com pinheiro / janeiro)
# E recepção fechada na noite de Natal, só o pinheiro aceso · F sala vazia nas férias, cadeiras em cima das mesas · G outra escola, de tijolo, com ônibus escolar
from wavoo3d import *
import plano
CORES=('#2563EB','#E8322E','#2E9E6E','#F08A24','#8450C8','#E8B83A')
VERM,AMA,AZE='#E2483A','#F2B632','#2F5FD0'
liso=lambda n,c,rug=.5,esp=.4,**k: mat(n,c,rug=rug,esp=esp,**k)
def cromo(): return mat('cromo','#C8D0DA',rug=.22,met=.85,esp=.9)
def ret_(nome,x0,x1,y0,y1,z,m): return malha(nome,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
def tri_(nome,pts,cor): return malha(nome,pts,[(0,1,2)],liso(nome+cor,cor,.6,.2))
def bandeirinhas(a,b,n=14,z0=0,seed=2):
    """varal de bandeirinhas coloridas entre a e b"""
    a,b=np.array(a,float),np.array(b,float); tubo('varal',[tuple(a+(b-a)*t-np.array([0,0,.12*4*t*(1-t)])) for t in np.linspace(0,1,12)],.006,liso('fio','#2A3442'),6)
    for i in range(n):
        t0,t1=(i+.1)/n,(i+.9)/n; p0=a+(b-a)*t0-np.array([0,0,.48*t0*(1-t0)]); p1=a+(b-a)*t1-np.array([0,0,.48*t1*(1-t1)]); m=(p0+p1)/2-np.array([0,0,.20])
        tri_('band',[tuple(p0),tuple(p1),tuple(m)],CORES[(i+seed)%6])
def livros(x,y,z,w,seed=1):
    """fileira de livros coloridos numa prateleira (lombada para a câmera)"""
    r=rg(seed); xx=x-w/2
    while xx<x+w/2-.05:
        e=r.uniform(.035,.07); h=r.uniform(.20,.30); c=CORES[int(r.integers(6))]; caixa('liv',(e,.20,h),(xx+e/2,y,z+h/2),liso('liv'+c,c,.6),bis=.004); xx+=e+.006
def estante(x,y,w=1.2,h=1.9,cor='#F4EEE2',seed=1):
    m=liso('est'+cor,cor,.6)
    for s in (-1,1): caixa('em',(.04,.32,h),(x+s*w/2,y,h/2),m,bis=.006)
    for i,z in enumerate(np.linspace(.05,h-.04,5)):
        caixa('ep',(w,.32,.035),(x,y,z),m,bis=.004)
        if i<4: livros(x,y-.02,z+.02,w-.12,seed+i)
def carteira(x,y,rot=0,virada=False):
    """mesinha de aluno com cadeira; virada = cadeira de pernas para cima em cima da mesa (férias)"""
    v=vazio('cart',(x,y,0)); v.rotation_euler=(0,0,rot); tp=liso('tpo','#F2E2C0',.45,.4); fe=liso('fer','#2F5FD0',.45,.4,met=.2); ca=liso('cad','#F08A24',.45,.4)
    caixa('mt',(.62,.46,.035),(0,.0,.72),tp,pai=v,bis=.008)
    for sx in (-1,1):
        for sy in (-1,1): cil('mp',.018,.70,(sx*.27,sy*.19,.35),fe,n=10,pai=v)
    if virada:
        caixa('cs',(.42,.40,.03),(0,-.02,.92),ca,pai=v,bis=.008); caixa('cc',(.42,.03,.34),(0,.17,.74),ca,pai=v,bis=.008)
        for sx in (-1,1):
            for sy in (-1,1): cil('cp',.015,.44,(sx*.18,-.02+sy*.17,1.14),fe,n=10,pai=v)
    else:
        caixa('cs',(.42,.40,.03),(0,-.50,.44),ca,pai=v,bis=.008); caixa('cc',(.42,.03,.36),(0,-.71,.70),ca,pai=v,bis=.008)
        for sx in (-1,1):
            for sy in (-1,1): cil('cp',.015,.44,(sx*.18,-.50+sy*.17,.22),fe,n=10,pai=v)
        caixa('cad_',(.22,.30,.02),(.10,.02,.75),liso('cdn',CORES[int(abs(x*7+y*3))%6],.6),pai=v,bis=.004)
# ------------------------------------------------------------ B, F : sala de aula
def sala(ferias=False):
    if ferias: mundo('ceu4_dia',amb='#B8C8E8',forca=.75,chao='#C8D0D8'); sol((-.40,.55,-.70),1.4,'#E8F0FF',2.)
    else: mundo('ceu4_dia',amb='#D8E4FF',forca=1.15,chao='#E8E0C8'); sol((-.45,.55,-.70),3.0,'#FFF0D0',2.)
    ret_('piso',-5,5,-7,4,0,mtex('vin','xadrez',(.5,.5),fb=.05,rug=.5,esp=.35,tinta='#E6E0D2',cor_mul=1.1))
    am=liso('salA','#F8DA7A',.85,.1); br=liso('salB','#FBF6EC',.85,.1)
    caixa('pfb',(10,.2,1.1),(0,4.1,.55),am,bis=0); caixa('pfa',(10,.2,2.6),(0,4.1,2.4),br,bis=0); caixa('fx',(10,.06,.08),(0,3.98,1.12),liso('fxS','#2F5FD0',.5),bis=0)
    for s in (-1,1): caixa('plb',(.2,11,1.1),(s*4.4,-1.4,.55),am,bis=0); caixa('pla',(.2,11,2.6),(s*4.4,-1.4,2.4),br,bis=0)
    te=caixa('forro',(9,11,.12),(0,-1.4,3.70),liso('forroS','#FFFFFF',.9),bis=0); te.visible_shadow=False; te.visible_diffuse=False
    for x in (-1.8,1.8):
        for y in (-1.,1.6): l=caixa('lum',(1.3,.28,.05),(x,y,3.62),mat('lum'+str(ferias),'#FFFFFF' if not ferias else '#9AA6BA',emi=2.0 if not ferias else 0.),bis=.01); l.visible_shadow=False
    # janelas na parede da esquerda: luz do dia entra
    for y in (-.6,1.6):
        caixa('jan',(.05,1.5,1.3),(-4.29,y,2.05),mat('janL','#DCEBFF',emi=1.6 if not ferias else .9),bis=0); caixa('janM',(.08,1.6,.06),(-4.26,y,2.05),liso('jm','#FFFFFF'),bis=.01); caixa('janV',(.08,.06,1.4),(-4.26,y,2.05),liso('jm','#FFFFFF'),bis=.01)
    luz((-3.2,.5,2.4),90 if not ferias else 40,'#EAF2FF',1.2)
    # lousa verde com moldura de madeira
    caixa('lou',(3.3,.06,1.35),(-.2,3.96,1.95),liso('lousa','#2E5A44',.9,.05),bis=.01); [caixa('lm',d,p,MAD('#B07A48'),bis=.01) for d,p in (((3.45,.09,.08),(-.2,3.93,2.66)),((3.45,.09,.08),(-.2,3.93,1.24)),((.08,.09,1.45),(-1.92,3.93,1.95)),((.08,.09,1.45),(1.52,3.93,1.95)))]
    caixa('giz',(3.3,.16,.04),(-.2,3.86,1.22),MAD('#B07A48'),bis=.01)
    if ferias: PC.letreiro('FÉRIAS',(-.2,3.91,2.0),1.5,'#F4F4EC')
    else: PC.letreiro('HELLO!',(-.2,3.91,2.22),1.45,'#F4F4EC'); PC.letreiro('GOOD MORNING',(-.2,3.91,1.72),1.9,'#FFE89A')
    # mapa-múndi azul e calendário
    caixa('mapa',(1.25,.03,.85),(2.75,3.97,2.15),liso('mapaA','#5CB2E8',.7),bis=.01)
    for x,z,w,h in ((2.45,2.30,.28,.22),(2.55,2.00,.18,.26),(2.90,2.32,.38,.18),(3.0,2.05,.16,.14),(3.18,1.92,.16,.10)): caixa('cont',(w,.03,h),(x,3.955,z),liso('contV','#7ACB5A',.7),bis=.02)
    caixa('cal',(.62,.03,.72),(-3.2,3.97,2.2),liso('calB','#FFFFFF',.7),bis=.01); caixa('calT',(.62,.035,.18),(-3.2,3.96,2.48),liso('calV',VERM,.6),bis=.01); PC.letreiro('JAN' if ferias else 'DEZ',(-3.2,3.93,2.48),.38,'#FFFFFF')
    for i in range(4):
        for j in range(3): caixa('cq',(.10,.02,.08),(-3.42+i*.15,3.95,2.30-j*.13),liso('cq','#D8DEE8',.7),bis=.005)
    if not ferias: bandeirinhas((-4.3,3.6,3.35),(4.3,3.6,3.35),18)
    # mesa da professora e carteiras dos dois lados do corredor
    caixa('mpT',(1.4,.7,.05),(2.0,2.9,.76),MAD('#C8925A',1.6),bis=.01); caixa('mpC',(1.3,.05,.6),(2.0,2.58,.45),MAD('#A8703E'),bis=.01); [caixa('mpP',(.05,.6,.74),(2.0+s*.66,2.9,.37),MAD('#A8703E'),bis=.01) for s in (-1,1)]
    livros(1.75,2.95,.785,.5,7); cil('mac',.09,.02,(2.45,2.85,.79),liso('maca',VERM,.3,.6),n=20); torno('macA',[(.001,0),(.07,.01),(.095,.06),(.08,.12),(.03,.15),(.001,.14)],(2.45,2.85,.785),liso('maca',VERM,.3,.6),n=20)
    for x in (-2.9,-1.75,1.45,2.6):
        for y in ((.2,1.35) if abs(x)>2 else (-.2,.95)): carteira(x,y,0,ferias)
    estante(-3.6,3.6,1.1,1.6,'#FFFFFF',3)
def B(): sala(False)
def F(): sala(True)
# ------------------------------------------------------------ C : cozinha da Patrícia, em casa
def C():
    mundo('ceu4_dia',amb='#FFE0C8',forca=1.1,chao='#E8D0B8'); sol((.5,.55,-.65),3.2,'#FFE8C8',2.)
    ret_('piso',-5,5,-7,4,0,mtex('lajC','xadrez',(.6,.6),fb=.05,rug=.4,esp=.45,tinta='#F2DCC0',cor_mul=1.15))
    az=liso('azuC','#D2ECEA',.4,.5); pa=liso('parC','#FFF1DE',.85,.1)
    caixa('pfa',(10,.2,1.6),(0,4.1,2.9),pa,bis=0); caixa('pl',(.2,11,3.7),(4.4,-1.4,1.85),pa,bis=0); caixa('pl',(.2,11,3.7),(-4.4,-1.4,1.85),pa,bis=0)
    for i in range(40):
        for j in range(9): caixa('azu',(.235,.03,.235),(-4.75+i*.245,4.0,.13+j*.245),liso('az%d'%((i+j)%2),('#D2ECEA','#FFFFFF')[(i+j)%2],.3,.6),bis=.004)
    te=caixa('forro',(9,11,.12),(0,-1.4,3.7),liso('forroC','#FFFFFF',.9),bis=0); te.visible_shadow=False; te.visible_diffuse=False
    # armários, pia e geladeira na parede do fundo
    ar=liso('arm','#6FB6C4',.45,.4); tp=liso('tampoC','#F4F0EA',.3,.5)
    caixa('armB',(3.2,.62,.86),(1.6,3.6,.43),ar,bis=.02); caixa('tamp',(3.3,.68,.05),(1.6,3.58,.89),tp,bis=.01); caixa('armA',(3.2,.38,.75),(1.6,3.78,2.35),ar,bis=.02)
    for x in np.linspace(.35,2.85,5): caixa('pux',(.18,.03,.03),(x,3.27,.70),cromo(),bis=.008); caixa('pux',(.18,.03,.03),(x,3.57,2.05),cromo(),bis=.008); caixa('vao',(.012,.03,.80),(x+.31,3.28,.44),liso('vao','#4E94A2',.5),bis=0)
    caixa('pia',(.7,.45,.05),(1.0,3.55,.915),cromo(),bis=.01); tubo('torn',[(1.0,3.82,.92),(1.0,3.82,1.22),(1.0,3.62,1.26),(1.0,3.55,1.18)],.022,cromo(),10)
    caixa('gel',(.95,.75,2.05),(-.55,3.55,1.03),liso('gelB','#F6F8FA',.25,.7),bis=.06); caixa('gelL',(.95,.02,.02),(-.55,3.17,1.38),liso('gelL','#C8D0DA',.4),bis=0); [caixa('gpx',(.04,.05,.42),(-.18,3.14,z),cromo(),bis=.01) for z in (1.10,1.70)]
    for i,(x,z,c) in enumerate(((-.75,1.70,'#F2B632'),(-.45,1.55,'#E2483A'),(-.80,1.25,'#2E9E6E'))): caixa('ima',(.14,.02,.12),(x,3.16,z),liso('ima'+c,c,.6),bis=.01)   # desenhos do Pedro na geladeira
    caixa('des',(.30,.02,.24),(-.62,3.155,1.45),liso('desB','#FFFFFF',.8),bis=.005)
    # janela com cortina na parede da esquerda
    caixa('jan',(.05,1.6,1.2),(-4.29,1.2,1.95),mat('janC','#E4F2FF',emi=1.8),bis=0); [caixa('cor',(.10,.55,1.5),(-4.22,1.2+s*.75,1.95),liso('cort','#F28A8A',.9,.05),bis=.03) for s in (-1,1)]; luz((-3.4,1.2,2.2),80,'#FFF4E0',1.)
    # mesa redonda com toalha, fruteira e o caderno do Pedro
    cil('mesa',.80,.05,(-.9,1.15,.76),mtex('toalha','xadrez',(.14,.14),fb=.05,rug=.85,tinta='#F28A8A',cor_mul=1.2),n=48); cil('mpe',.06,.74,(-.9,1.15,.37),MAD('#A8703E'),n=14); cil('mbase',.30,.03,(-.9,1.15,.015),MAD('#A8703E'),n=30)
    torno('frut',[(.001,0),(.10,0),(.20,.08),(.22,.11),(.001,.11)],(-1.25,1.30,.785),liso('frutF','#F4F0EA',.35,.5),n=30)
    for i,c in enumerate(('#F2B632','#E2483A','#F08A24','#7ACB5A')): V0,F0=ico(2); malha('fr',V0*.065+np.array([-1.25+.07*math.cos(i*1.6),1.30+.07*math.sin(i*1.6),.86+.02*i]),F0,liso('fr'+c,c,.35,.6),liso=True)
    caixa('cdn',(.34,.24,.02),(-.62,1.05,.795),liso('cdnB','#FFFFFF',.8),bis=.004); caixa('lap',(.16,.012,.012),(-.55,1.0,.81),liso('lapA',AMA,.5),bis=.002)
    for x,y,r_ in ((-1.75,1.25,-1.2),(-.05,1.05,1.3)):   # cadeiras
        v=vazio('cdC',(x,y,0)); v.rotation_euler=(0,0,r_); m=MAD('#C8925A',1.5); caixa('as',(.42,.42,.04),(0,0,.46),m,pai=v,bis=.01); caixa('ec',(.42,.04,.48),(0,.20,.72),m,pai=v,bis=.01)
        for sx in (-1,1):
            for sy in (-1,1): caixa('pe',(.035,.035,.46),(sx*.18,sy*.18,.23),m,pai=v,bis=.004)
    vaso((3.6,1.8,0),.24,.46,'#E8B83A'); BB=Buque(); BB.folhas((3.6,1.8,.85),.48,70,rg(11),'#3E9A48',.28,.9); BB.fecha('plC')
# ------------------------------------------------------------ D, E, H : recepção da escola
def recepcao(natal=False,noite=False):
    if noite: mundo('ceu4_noite',amb='#3A4CA8',forca=.38,chao='#1E2450'); sol((.5,.3,-.7),.22,'#7C94FF')
    else: mundo('ceu4_dia',amb='#DCE6FF',forca=1.2,chao='#E0E4EC'); sol((-.45,.55,-.70),2.6,'#FFF4E0',2.)
    ret_('piso',-5,5,-7,4,0,mtex('prc','marmore_x',(.30,.30),alt='marmore',fb=.05,rug=.25,esp=.5,tinta='#F2EEE6',cor_mul=1.15))
    az=liso('recA',AZE,.75,.15); br=liso('recB','#FBF8F2',.8,.1)
    caixa('pf',(10,.2,3.7),(0,4.1,1.85),az,bis=0); [caixa('pl',(.2,11,3.7),(s*4.4,-1.4,1.85),br,bis=0) for s in (-1,1)]; caixa('rod',(10,.06,.12),(0,3.97,.06),liso('rodR','#FFFFFF',.5),bis=0)
    te=caixa('forro',(9,11,.12),(0,-1.4,3.7),liso('forroR','#FFFFFF',.9),bis=0); te.visible_shadow=False; te.visible_diffuse=False
    for x in (-1.9,1.9):
        for y in (-1.,1.6): l=caixa('lum',(1.2,1.2,.05),(x,y,3.62),mat('lumR'+str(noite),'#FFFFFF' if not noite else '#3A4470',emi=2.0 if not noite else 0.),bis=.01); l.visible_shadow=False
    # letreiro e balão de fala na parede azul
    PC.letreiro('INGLÊS DA SÔNIA',(0,3.92,2.95),3.6,'#FFFFFF'); caixa('bal',(.95,.04,.62),(2.95,3.96,2.95),liso('balF',AMA,.5),bis=.12); tri_('balP',[(2.75,3.93,2.66),(2.98,3.93,2.66),(2.68,3.93,2.45)],AMA); PC.letreiro('HI!',(2.95,3.91,2.95),.55,'#1B2440')
    # mural de cortiça com recados coloridos
    caixa('mur',(1.5,.04,1.0),(-2.75,3.97,1.75),mtex('cort','casca',(.3,.3),fb=.2,rug=.9,tinta='#C89A62',cor_mul=1.3),eixo=2,bis=.02); r=rg(4)
    for i in range(9): c=('#FFF07A','#FFB8C8','#B8E8FF','#C8F0B0')[i%4]; caixa('rec',(.24,.012,.22),(-3.3+(i%3)*.52+r.uniform(-.06,.06),3.94,2.05-(i//3)*.30+r.uniform(-.04,.04)),liso('rec'+c,c,.8),(0,r.uniform(-.15,.15),0),bis=.004)
    estante(2.95,3.72,1.3,1.75,'#FFFFFF',5)
    # balcão da recepção branco com faixa amarela, computador e globo
    caixa('bc',(2.8,.62,.80),(0,1.30,.40),liso('bcB','#FFFFFF',.4,.5),bis=.04); caixa('bcf',(2.8,.04,.14),(0,.97,.62),liso('bcF',AMA,.4,.5),bis=.02); caixa('bct',(2.95,.78,.06),(0,1.30,.83),liso('bcT','#E8ECF2',.3,.6),bis=.03)
    caixa('mon',(.62,.04,.40),(-1.05,1.50,1.16),liso('monP','#1B2230',.3,.5),(.0,0,.25),bis=.02); caixa('monT',(.56,.01,.34),(-1.06,1.475,1.16),mat('monT','#BFD8FF',emi=.6 if not noite else 0.),(.0,0,.25),bis=.01); cil('mpe',.03,.25,(-1.03,1.56,.95),liso('monP','#1B2230'),n=12)
    V0,F0=ico(3); malha('glb',V0*.15+np.array([1.05,1.35,1.10]),F0,liso('glbA','#4AA8E8',.4,.6),liso=True); tubo('glbE',[(.92,1.35,.90),(.92,1.35,1.10),(1.05,1.35,1.26)],.012,ouro(),8); cil('glbB',.09,.04,(1.05,1.35,.88),ouro(),n=20)
    # cadeiras de espera laranja do lado esquerdo
    for i in range(3):
        x=-3.6+i*.62; m=liso('cesp','#F08A24',.4,.5); caixa('cs',(.52,.48,.05),(x,.2,.46),m,bis=.03); caixa('cc',(.52,.05,.46),(x,.42,.72),m,(-.12,0,0),bis=.03)
        for sx in (-1,1): cil('cpe',.018,.44,(x+sx*.22,.2,.22),cromo(),n=10)
    vaso((3.7,.4,0),.22,.42,'#2F5FD0'); BB=Buque(); BB.folhas((3.7,.4,.80),.45,64,rg(13),'#3E9A48',.26,.9); BB.fecha('plR')
    if natal: pinheiro((2.35,2.55,0),1.75,6,9. if noite else 4.); guirlanda((-1.4,3.9,2.45),(1.4,3.9,2.45),3,48,.09); presente((2.0,2.0,0),(.30,.30,.24),VERM,'#FFD23E',.3); presente((2.65,2.05,0),(.24,.24,.30),'#2E9E6E','#FFFFFF',-.2)
    if noite: luz((2.35,2.3,1.2),60,'#FFD08A',.3,True)
def D(): recepcao(True)
def E():   # noite de Natal, escola fechada: só o pinheiro e o celular da recepção acesos
    recepcao(True,True); v=vazio('cel',(.10,1.10,.865)); v.rotation_euler=(0,0,-.15); caixa('cel',(.30,.56,.035),(0,0,0),liso('celP','#10141E',.3),pai=v,bis=.03); caixa('celT',(.26,.50,.01),(0,0,.022),mat('celT','#8AF0B8',emi=2.4),pai=v,bis=.004); luz((.10,1.0,1.25),14,'#8AF0B8',.12,True)
def H(): recepcao(False)
# ------------------------------------------------------------ A, I : fachada da escola, de dia, faixa de matrículas
def fachada(festa=False):
    mundo('ceu4_dia',amb='#C8DCFF',forca=1.15,chao='#D8DCE0'); sol((.40,.55,-.70),3.6,'#FFF0D4',1.6)
    ret_('calc',-14,14,-3.6,2.,0,mtex('calcE','paver',(.4,.4),alt='paver',fb=.4,rug=.85,tinta='#E8E0D8',cor_mul=1.15)); ret_('rua',-14,14,-14,-3.75,-.12,liso('asf','#4A5260',.95,.1)); caixa('guia',(28,.18,.14),(0,-3.68,-.05),liso('guia','#D8DEE4',.8),bis=.02)
    for x in np.linspace(-6,6,5): caixa('faixaP',(.9,.3,.01),(x,-6,-.11),liso('fxp','#F4F4F4',.8),bis=0)
    pa=liso('faE','#F7E6C4',.85,.12); te=liso('faT',VERM,.5,.4); W0,W1,H_=-3.8,3.8,6.2
    caixa('pr1',(W1-W0,.35,H_),(0,2.25,H_/2),pa,bis=.02); caixa('cimo',(W1-W0+.3,.5,.22),(0,2.10,H_+.08),te,bis=.03); caixa('marq',(3.2,1.1,.14),(0,1.55,2.75),te,bis=.04); caixa('marqB',(3.2,.06,.22),(0,1.00,2.70),liso('marqB','#FFFFFF',.5),bis=.02)
    # porta de vidro aberta e janelas com bandeirinhas
    caixa('port',(1.7,.06,2.4),(0,2.05,1.2),mtex('vidE','vidraca',(1,1),fb=.1,rug=.08,esp=.9,tinta='#A8D4F0',cor_mul=1.1),bis=.01); caixa('pm',(.06,.08,2.4),(0,2.02,1.2),cromo(),bis=.005); [caixa('pm2',(.06,.08,2.4),(s*.86,2.02,1.2),cromo(),bis=.005) for s in (-1,1)]
    caixa('din',(3,.1,2.6),(0,3.2,1.3),liso('dinE','#FFF2D0',.9,emi=.12),bis=0)
    for x in (-2.55,2.55):
        caixa('jE',(1.5,.06,1.3),(x,2.05,1.55),mtex('vidE','vidraca',(1,1),fb=.1,rug=.08,esp=.9,tinta='#A8D4F0',cor_mul=1.1),bis=.01); caixa('jEm',(1.62,.12,.10),(x,2.02,.86),liso('jEm','#FFFFFF',.5),bis=.02)
        for xx in np.linspace(x-.55,x+.55,4): tri_('bjE',[(xx-.14,2.0,2.10),(xx+.14,2.0,2.10),(xx,2.0,1.88)],CORES[int((xx+5)*3)%6])
    for x in (-2.4,0,2.4): caixa('jS',(1.4,.06,1.2),(x,2.05,4.4),mtex('vidE','vidraca',(1,1),fb=.1,rug=.08,esp=.9,tinta='#A8D4F0',cor_mul=1.1),bis=.01); caixa('jSm',(1.52,.12,.10),(x,2.02,3.76),liso('jEm','#FFFFFF',.5),bis=.02)
    caixa('plac',(5.6,.20,.75),(0,1.98,5.55),liso('placA',AZE,.45,.4),bis=.05); PC.letreiro('INGLÊS DA SÔNIA',(0,1.86,5.55),5.0,'#FFFFFF')
    # faixa de matrículas presa na marquise
    caixa('fxm',(3.0,.03,.55),(0,1.00,3.20),liso('fxM',AMA,.7,.1),bis=.01); PC.letreiro('MATRÍCULAS 2027',(0,.97,3.20),2.6,'#1B2440')
    for x in (-5.6,5.6): vaso((x,1.4,0),.30,.55,'#2F5FD0'); BB=Buque(); BB.ramo((x,1.4,1.05),.50,14,'marga',('#FFFFFF','#FFD23E'),.09,rg(int(x+20))); BB.fecha('flE%d'%int(x))
    for x,hh,c in ((-8.6,5.0,'#CFE4F4'),(8.8,4.6,'#F4D2C4')): caixa('viz',(9.4,3,hh),(x,3.8,hh/2),liso('viz'+c,c,.85),bis=.03); [caixa('vj',(.9,.1,1.1),(x+(k-1)*2.4,2.28,z),liso('vjan','#6AB0D8',.2,.8),bis=.02) for k in range(3) for z in (1.6,3.6)]
    cil('poste',.07,4.6,(-4.6,-3.2,2.3),liso('posteE','#3A4450',.4,.3,met=.4),n=14)
def A(): fachada()
def I(): fachada(True)
# ------------------------------------------------------------ G : outra escola (tijolo, portão verde, ônibus escolar)
def G():
    mundo('ceu4_dia',amb='#C8DCFF',forca=1.2,chao='#D0D8C8'); sol((-.45,.50,-.72),3.8,'#FFF2D8',1.6)
    ret_('calc',-14,14,-3.6,1.5,0,mtex('calcG','paver',(.35,.35),alt='paver',fb=.4,rug=.85,tinta='#D4CCC4',cor_mul=1.1)); ret_('rua',-14,14,-14,-3.75,-.12,liso('asfG','#4A5260',.95,.1)); caixa('guia',(28,.18,.14),(0,-3.68,-.05),liso('guia','#D8DEE4',.8),bis=.02)
    ret_('patio',-14,14,1.5,12,0,liso('patio','#C8C0B4',.9,.1))
    tj=mtex('tjG','tijolo',(.5,.5),alt='tijolo',fb=.4,rug=.9,tinta='#E8A07A',cor_mul=1.2)
    caixa('pred',(12,.4,5.2),(0,8.0,2.6),tj,eixo=2,bis=.02); caixa('pc',(12.3,.6,.24),(0,7.8,5.25),liso('pcG','#2E8A5A',.5),bis=.03)
    for x in (-4,-1.3,1.3,4):
        for z in (1.6,3.7): caixa('jG',(1.5,.06,1.2),(x,7.78,z),mtex('vidG','vidraca',(1,1),fb=.1,rug=.08,esp=.9,tinta='#BFE0F4',cor_mul=1.1),bis=.01); caixa('jGm',(1.62,.12,.10),(x,7.76,z-.62),liso('jGm','#FFFFFF',.5),bis=.02)
    caixa('fxv',(5.2,.03,.62),(0,7.76,2.75),liso('fxV','#FFFFFF',.7,.1),bis=.01); PC.letreiro('VOLTA ÀS AULAS',(0,7.73,2.75),4.5,'#2E8A5A')
    # muro baixo e portão verde aberto
    ve=liso('portV','#2E9E6E',.45,.4,met=.2); mb=liso('muroG','#F2E8DA',.85,.1)
    for a,b in ((-9,-1.6),(1.6,9)): caixa('muro',(b-a,.25,1.0),((a+b)/2,1.7,.5),mb,bis=.02)
    for s in (-1,1):
        caixa('col',(.35,.35,2.4),(s*1.75,1.7,1.2),mb,bis=.02); v=vazio('folha',(s*1.58,1.7,0)); v.rotation_euler=(0,0,-s*1.25)
        for k in range(9): cil('gr',.022,2.0,(-s*(.08+k*.17),0,1.05),ve,n=8,pai=v)
        for z in (.15,1.0,1.95): caixa('grh',(1.5,.05,.06),(-s*.75,0,z),ve,pai=v,bis=.01)
    # ônibus escolar amarelo estacionado na rua, à esquerda
    v=vazio('onibus',(-5.6,-2.4,0)); am=liso('oniA','#F4BA1E',.4,.5); pr=liso('oniP','#1B2230',.4,.4)
    caixa('ob',(6.0,1.9,2.2),(0,0,1.45),am,pai=v,bis=.15); caixa('ofx',(6.02,1.92,.10),(0,0,1.05),pr,pai=v,bis=.01); [caixa('ojan',(.8,.02,.62),(-2.3+i*1.05,.96,1.95),liso('ojan','#9CC8E8',.15,.8),pai=v,bis=.04) for i in range(5)]
    for x in (-1.9,1.9): cil('roda',.42,.35,(x,.82,.42),pr,(math.pi/2,0,0),n=24,pai=v); cil('cub',.18,.37,(x,.82,.42),cromo(),(math.pi/2,0,0),n=18,pai=v)
    PC.letreiro('ESCOLAR',(.5,.97,1.45),2.0,'#1B2230',pai=v)
    for x in (4.6,7.2): tubo('trG',[(x,4.0,0),(x+.1,4.0,1.6)],.12,MAD('#8A5A3A'),10); V0,F0=ico(2); malha('copa',V0*[1.1,1.1,1.0]+np.array([x+.1,4.0,2.4]),F0,liso('copaG','#3E9A48',.8,.1),liso=True)
    cil('poste',.07,4.6,(3.4,-3.2,2.3),liso('posteE','#3A4450',.4,.3,met=.4),n=14)
