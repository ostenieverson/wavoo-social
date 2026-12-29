# plano.py : "Quem responde primeiro leva" (oficina). 8 cenas, 30 quadros por segundo
# Câmeras e poses da ótica (29/12), que vieram do pet shop, da confeitaria, do salão, da Rose e do Seu Joel.
# PET leva um quadro do pet shop para o da voz da ótica e OT leva esse para o desta voz (âncoras = início das frases em som/tempo.txt)
import json, os
H = os.path.dirname(os.path.abspath(__file__))
NQ = 1208
import numpy as _np0
_PA=((0,0),(108,111),(151,138),(222,202),(298,259),(382,321),(456,425),(505,482),(587,535),(640,580),(694,688),(725,702),(812,735),(853,770),(901,800),(996,874),(1064,944),(1090,969),(1132,1031),(1197,1096))
_OT=((0,0),(111,169),(138,202),(202,263),(259,322),(321,373),(388,435),(432,508),(485,548),(535,600),(580,643),(688,727),(735,787),(770,829),(800,865),(856,924),(944,1050),(969,1082),(1031,1131),(1096,1208))
def OT(q): return int(round(float(_np0.interp(q,[a for a,b in _OT],[b for a,b in _OT]))))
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
mA = M(142, 332, 0, 212); mB = M(471, 598, 194, 372); mC = M(793, 929, 354, 580); mD = M(471, 598, 562, 700)
mE = M(580, 756, 682, 800); mF = M(491, 649, 782, 895); mG = M(911, 1053, 877, 1058); mH = M(1035, 1216, 1040, 1196)
JD = [E(471, (-2.0, -2.5, 1.02), (.3, 1.0, 1.10), 1080), E(520, (-.75, -2.05, 1.30), (.42, 1.1, 1.24), 1200), E(564, (.15, -1.65, 1.38), (.50, 1.15, 1.26), 1240), E(598, (.75, -1.55, 1.44), (.55, 1.15, 1.26), 1250)]
CLIPES = dict(
    A=dict(q=(PET(0), PET(212)), fo=fo([(142, 3.6), (200, 2.9), (332, 2.4)], mA), ab=8.,
           cam=cam([E(142, (-1.85, -2.30, 1.95), (-.10, 1.5, 1.35), 1100), E(205, (-1.00, -1.50, 1.66), (-.25, 1.7, 1.42), 1160), E(262, (-.30, -1.00, 1.62), (.02, 1.7, 1.55), 1150), E(332, (.55, -.75, 1.66), (.26, 1.7, 1.60), 1170)], mA)),
    B=dict(q=(PET(194), PET(372)), sol=(.45, -.55, -.60), fo=fo([(471, 1.6), (500, 3.0), (598, 2.3)], mB), ab=9., cam=cam(JD, mB)),
    C=dict(q=(PET(354), PET(580)), fo=fo([(793, 5.0), (850, 3.6), (929, 2.8)], mC), ab=8.,
           cam=cam([E(793, (1.75, -3.30, 2.30), (-.10, 1.2, 1.25), 1080), E(850, (.75, -2.75, 1.80), (-.02, 1.3, 1.42), 1140), E(929, (-.20, -2.10, 1.62), (.02, 1.4, 1.46), 1180)], mC)),
    D=dict(q=(PET(562), PET(700)), sol=(.45, -.55, -.60), fo=fo([(471, 2.3), (540, 3.0), (598, 1.6)], mD), ab=9., cam=cam(JD, mD, True)),
    E=dict(q=(PET(682), PET(800)), fo=fo([(580, 4.6), (640, 3.0), (690, 2.0), (756, 1.9)], mE), ab=8.,
           cam=cam([E(580, (2.0, -4.0, 2.75), (.1, .6, 1.15), 1120), E(640, (1.05, -2.6, 1.75), (.12, .5, 1.12), 1180), E(684, (.62, -2.00, 1.36), (.12, .42, 1.34), 1210), E(700, (.36, -1.66, 1.30), (.13, .42, 1.42), 1230), E(756, (-.22, -1.58, 1.40), (.14, .42, 1.40), 1230)], mE), treme=[(727, .022, 6)]),
    F=dict(q=(PET(782), PET(895)), fo=fo([(491, 2.0), (530, 2.9), (649, 2.4)], mF), ab=9.,
           cam=cam([E(491, (-1.65, -1.75, 1.25), (-.10, 1.5, 1.25), 1080), E(548, (-.85, -1.45, 1.55), (.02, 1.7, 1.48), 1170), E(600, (-.15, -1.15, 1.68), (.05, 1.7, 1.56), 1190), E(649, (.45, -1.00, 1.70), (.05, 1.7, 1.56), 1200)], mF)),
    G=dict(q=(PET(877), PET(1058)), fo=fo([(911, 1.6), (950, 2.7), (1053, 2.5)], mG), ab=8.,
           cam=cam([E(911, (-1.75, -1.30, 1.45), (-.40, 1.5, 1.30), 1100), E(960, (-.80, -1.15, 1.60), (-.05, 1.8, 1.55), 1170), E(1053, (.60, -.90, 1.66), (.06, 1.8, 1.62), 1170)], mG)),
    H=dict(q=(PET(1040), PET(1196)), sol=(.45, -.55, -.60), fo=fo([(1035, 2.8), (1075, 4.2), (1216, 6.0)], mH), ab=6.,
           cam=cam([E(1035, (-1.65, -3.4, .95), (-.1, .3, 1.30), 1130), E(1090, (-.75, -4.2, 1.35), (.05, .6, 1.75), 1100), E(1150, (.05, -5.2, 1.75), (.18, 1.2, 2.45), 1080), E(1216, (.28, -5.55, 1.90), (.20, 1.4, 2.70), 1070)], mH)))
EMENDAS = [('A', 'B', PET(203), (1, 0), 'poste'), ('B', 'C', PET(363), (-1, 0), 'cortina'), ('C', 'D', PET(571), (1, 0), 'trelica'), ('D', 'E', PET(691), (-1, 0), 'caixotes'), ('E', 'F', PET(791), (0, 1), 'viga'), ('F', 'G', PET(886), (1, 0), 'cortina'), ('G', 'H', PET(1049), (1, 0), 'poste')]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
