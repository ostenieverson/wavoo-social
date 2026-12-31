# plano.py : "A piscina verde da Carla" (loja de piscinas). 9 cenas, 30 quadros por segundo. Cada cenário mostra o que a fala diz; nada vem de outro reel
# Câmeras e poses da academia (31/12) e da ótica (29/12), que vieram do pet shop, da confeitaria, do salão, da Rose e do Seu Joel.
# PET leva um quadro do pet shop para o da voz da ótica; OT leva esse para a voz da oficina (_OT) e dela para a voz da academia (_VA) e dela para esta voz (_NV) (âncoras = início das frases em som/tempo.txt)
import json, os
H = os.path.dirname(os.path.abspath(__file__))
NQ = 1178
import numpy as _np0
_PA=((0,0),(108,111),(151,138),(222,202),(298,259),(382,321),(456,425),(505,482),(587,535),(640,580),(694,688),(725,702),(812,735),(853,770),(901,800),(996,874),(1064,944),(1090,969),(1132,1031),(1197,1096))
_OT=((0,0),(111,169),(138,202),(202,263),(259,322),(321,373),(388,435),(432,508),(485,548),(535,600),(580,643),(688,727),(735,787),(770,829),(800,865),(856,924),(944,1050),(969,1082),(1031,1131),(1096,1208))
_VA=((0, 0), (169, 150), (202, 187), (263, 239), (322, 291), (373, 355), (435, 432), (508, 483), (548, 537), (600, 588), (643, 621), (727, 697), (787, 754), (829, 789), (865, 844), (1050, 988), (1082, 1049), (1131, 1088), (1208, 1154))
_NV=((0,0),(150,120),(187,164),(239,245),(291,306),(355,392),(432,454),(483,511),(537,542),(588,588),(621,620),(697,695),(754,742),(789,781),(844,805),(988,1008),(1049,1069),(1088,1105),(1154,1178))
def _i(q,T): return float(_np0.interp(q,[a for a,b in T],[b for a,b in T]))
def OT(q): return int(round(_i(_i(_i(q,_OT),_VA),_NV)))
def PET0(q): return float(_np0.interp(q,[a for a,b in _PA],[b for a,b in _PA]))
def PET(q): return OT(PET0(q))
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (-.55, .50, -.70)
TONS = dict(csombra='#6A3A5E', esc='#8A5A98', luz='#FFE8BE', florada=.24, vinheta=.20)
TARDE = dict(csombra='#7A3A4E', esc='#9A5A78', luz='#FFD8A0', florada=.30, vinheta=.24)
NOITE = dict(csombra='#1E1A48', esc='#3A3A8A', luz='#FFC880', amb=(.80, .80, 1.0), florada=.42, vinheta=.34)
E = lambda q, C, A, f, c='pico', g=0: (q, C, A, f, c, g)
def M0(a0, a1, b0, b1):
    """leva um quadro do clipe de origem (a0..a1) para o do pet shop (b0..b1)"""
    return lambda q: b0 + (q - a0) * (b1 - b0) / (a1 - a0)
def M(a0, a1, b0, b1):
    """origem (a0..a1) -> pet shop (b0..b1) -> esta voz"""
    m = M0(a0, a1, b0, b1); return lambda q: PET(m(q))
def cam(L, m, inv=False):
    L = [E(m(x[0]), *x[1:]) for x in L]
    if inv: L = [E(a[0], *b[1:]) for a, b in zip(L, L[::-1])]
    return L
def fo(L, m): return [(m(q), f) for q, f in L]
# origem: Rose B (142-332), Joel D (471-598), Rose F (793-929), Joel E (580-756), Rose D (491-649), Rose G (911-1053), Rose H (1035-1216)
# Câmeras feitas para os cenários deste reel, já nos quadros desta voz
PORTA = [(150, .10), (168, .16), (196, .62), (214, .97), (219, .93), (224, 1.0)]   # porta de aço descendo em "fecha a loja"
DIA = (.45, -.55, -.60)
CLIPES = dict(
    A=dict(q=(0, 250), tons=dict(luz='#FFC890', csombra='#5A3A7A'), sol=(-.6, -.4, -.5), fo=[(0, 5.0), (110, 4.2), (250, 4.4)], ab=6.,
           cam=[E(0, (-2.0, -4.3, 1.15), (.2, 1.6, 2.0), 1000), E(95, (-.8, -4.6, 1.30), (.25, 1.6, 2.0), 1010), E(165, (.2, -4.6, 1.35), (.32, 1.6, 1.95), 1030), E(250, (.9, -4.2, 1.30), (.35, 1.6, 1.85), 1040)]),
    B=dict(q=(230, 398), sol=DIA, fo=[(230, 5.), (300, 4.2), (398, 3.4)], ab=7.,
           cam=[E(230, (2.9, -2.6, 2.75), (.0, 2.6, .55), 1010), E(300, (1.7, -2.7, 2.45), (.15, 2.1, .75), 1060), E(398, (.4, -2.4, 2.10), (.30, 1.7, 1.00), 1120)]),
    C=dict(q=(378, 464), tons=NOITE, fo=[(378, 4.), (464, 2.6)], ab=7.,
           cam=[E(378, (-1.5, -2.6, 2.05), (.0, 1.8, 1.45), 1060), E(464, (-.45, -1.35, 1.85), (.08, 1.6, 1.38), 1120)]),
    D=dict(q=(444, 592), fo=[(444, 4.), (520, 3.2), (592, 2.9)], ab=8.,
           cam=[E(444, (2.3, -1.9, 1.60), (-.1, 1.9, 1.62), 1080), E(520, (1.2, -1.75, 1.58), (-.02, 1.9, 1.66), 1140), E(592, (.5, -1.45, 1.60), (.0, 1.9, 1.66), 1170)]),
    E=dict(q=(572, 706), sol=DIA, fo=[(572, 3.8), (706, 4.4)], ab=7.,
           cam=[E(572, (-1.5, -2.2, 1.70), (.45, 1.8, 1.22), 1130), E(640, (-1.0, -2.6, 2.05), (.40, 1.9, 1.05), 1100), E(706, (-.2, -3.0, 2.45), (.25, 2.2, .85), 1060)]),
    F=dict(q=(686, 752), sol=DIA, fo=[(686, 4.6), (752, 4.2)], ab=6.,
           cam=[E(686, (1.6, -3.0, 2.60), (.1, 2.4, .70), 1040), E(752, (.7, -2.7, 2.30), (.15, 2.1, .85), 1080)]),
    G=dict(q=(732, 818), fo=[(732, 4.6), (818, 3.2)], ab=7.,
           cam=[E(732, (.0, -3.9, 2.30), (.0, 2.0, 1.55), 1000), E(818, (.0, -2.2, 1.65), (.0, 1.8, 1.62), 1080)]),
    H=dict(q=(798, 1018), fo=[(798, 3.4), (880, 3.0), (1018, 2.8)], ab=8.,
           cam=[E(798, (-2.0, -1.7, 1.50), (-.1, 1.9, 1.66), 1080), E(890, (-1.0, -1.55, 1.58), (.0, 1.9, 1.70), 1130), E(1018, (.3, -1.35, 1.64), (.05, 1.9, 1.72), 1150)]),
    I=dict(q=(998, 1177), sol=DIA, fo=[(998, 5.), (1177, 6.4)], ab=5.,
           cam=[E(998, (1.7, -4.2, 1.10), (.25, 1.6, 2.30), 1010), E(1080, (.9, -4.4, 1.35), (.25, 1.6, 2.55), 1010), E(1177, (.2, -5.3, 1.60), (.30, 1.6, 2.80), 1010)]))
EMENDAS = [('A', 'B', 240, (1, 0), 'poste'), ('B', 'C', 388, (-1, 0), 'coluna'), ('C', 'D', 454, (0, 1), 'viga'), ('D', 'E', 582, (1, 0), 'tronco'), ('E', 'F', 696, (-1, 0), 'tronco2'), ('F', 'G', 742, (1, 0), 'caixotes'), ('G', 'H', 808, (-1, 0), 'coluna'), ('H', 'I', 1008, (1, 0), 'poste')]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
