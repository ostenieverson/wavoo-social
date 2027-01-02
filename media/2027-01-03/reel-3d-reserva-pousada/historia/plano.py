# plano.py : "O quarto da Fernanda" (pousada na praia). 10 cenas, 30 quadros por segundo, tempos tirados de som/tempo.txt
# Câmeras feitas para estes cenários (nada copiado de outro reel)
import json, os
H = os.path.dirname(os.path.abspath(__file__))
NQ = 1209
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (-.45, .55, -.70)
TONS = dict(csombra='#4A5A8A', esc='#6A7AA8', luz='#FFF2D8', florada=.22, vinheta=.20)
AURORA = dict(csombra='#6A4A7A', esc='#8A6A98', luz='#FFD8B0', florada=.34, vinheta=.24)
TARDE = dict(csombra='#7A4A5A', esc='#9A6A78', luz='#FFD0A0', florada=.30, vinheta=.26)
NOITE = dict(csombra='#1E1A48', esc='#3A3A8A', luz='#FFC880', amb=(.80, .80, 1.0), florada=.42, vinheta=.34)
DIA = (.45, -.55, -.60)
E = lambda q, C, A, f, c='pico', g=0: (q, C, A, f, c, g)
CLIPES = dict(
    # A fachada ao amanhecer: "Sete da manhã. A pousada da Dona Graça está lotada. E o WhatsApp também."
    A=dict(q=(0, 170), tons=AURORA, fo=[(0, 6.4), (90, 5.6), (170, 5.0)], ab=6.,
           cam=[E(0, (2.4, -5.6, .95), (-.3, 1.6, 2.55), 960), E(90, (1.3, -5.0, 1.10), (-.3, 1.6, 2.30), 990), E(170, (.5, -4.3, 1.20), (-.35, 1.6, 2.05), 1030)]),
    # B quarto com vista do mar: "Ela arruma os quartos,"
    B=dict(q=(150, 212), fo=[(150, 3.8), (212, 3.4)], ab=7.,
           cam=[E(150, (2.9, -1.2, 1.80), (-.6, 2.7, 1.05), 1000), E(212, (2.4, -.6, 1.70), (-.6, 2.7, 1.05), 1040)]),
    # C piscina da pousada: "limpa a piscina,"
    C=dict(q=(192, 245), fo=[(192, 4.3), (245, 3.6)], ab=7.,
           cam=[E(192, (-.2, -1.0, 2.00), (2.4, 3.0, .85), 1000), E(245, (.4, -.4, 1.85), (2.5, 3.0, .90), 1040)]),
    # D recepção de manhã, o celular sozinho no balcão: "e o celular fica na recepção."
    D=dict(q=(225, 300), fo=[(225, 3.2), (300, 2.2)], ab=9.,
           cam=[E(225, (1.6, -1.6, 1.75), (-.6, 1.6, 1.25), 1000), E(300, (.7, -.5, 1.45), (-.3, 1.2, .98), 1080)]),
    # E varanda do apartamento da Fernanda: "A Fernanda pergunta: Tem quarto no sábado? Aceita cachorro?"
    E=dict(q=(282, 420), fo=[(282, 3.6), (420, 3.0)], ab=7.,
           cam=[E(282, (-1.4, -2.6, 1.45), (.35, 1.4, 1.20), 1000), E(420, (-.7, -2.0, 1.40), (.35, 1.4, 1.20), 1060)]),
    # F recepção à tarde, a luz andou e ninguém responde: "Dez horas. Meio-dia. Três da tarde. Ninguém responde."
    F=dict(q=(402, 582), tons=TARDE, fo=[(402, 3.6), (582, 2.6)], ab=9.,
           cam=[E(402, (-2.2, -1.8, 1.35), (.0, 1.2, 1.00), 990), E(490, (-1.5, -1.1, 1.30), (-.1, 1.1, .98), 1030), E(582, (-.9, -.5, 1.25), (-.2, 1.05, .97), 1080)]),
    # G outra pousada, casa amarela: "A Fernanda reserva em outra pousada."
    G=dict(q=(564, 650), fo=[(564, 5.2), (650, 4.6)], ab=6.,
           cam=[E(564, (-2.6, -5.6, 1.30), (.2, 1.4, 1.75), 1000), E(650, (-1.6, -5.0, 1.25), (.2, 1.4, 1.65), 1030)]),
    # H recepção à noite: "À noite, a Graça responde: Temos sim! Tarde demais."
    H=dict(q=(632, 778), tons=NOITE, fo=[(632, 3.2), (778, 2.7)], ab=8.,
           cam=[E(632, (1.7, -1.5, 1.60), (-.1, 1.8, 1.82), 1030), E(778, (.8, -1.1, 1.58), (-.05, 1.8, 1.85), 1090)]),
    # I beira da piscina, de dia, com a Nexus IA respondendo
    I=dict(q=(760, 1090), fo=[(760, 3.4), (930, 3.0), (1090, 2.8)], ab=8.,
           cam=[E(760, (4.6, -2.4, 1.55), (1.9, 1.6, 1.55), 1040), E(930, (4.2, -1.9, 1.55), (2.0, 1.5, 1.58), 1080), E(1090, (3.6, -1.6, 1.58), (2.05, 1.45, 1.62), 1110)]),
    # J fachada de dia, fecho: "Cliente de férias não espera. Segue o @wavoo.ai"
    J=dict(q=(1068, 1208), sol=DIA, fo=[(1068, 5.4), (1208, 6.4)], ab=5.,
           cam=[E(1068, (-1.8, -4.6, 1.05), (.1, 1.6, 2.45), 1000), E(1208, (-.4, -5.6, 1.45), (.0, 1.6, 2.85), 1000)]))
EMENDAS = [('A', 'B', 160, (1, 0), 'poste'), ('B', 'C', 202, (-1, 0), 'cortina'), ('C', 'D', 235, (1, 0), 'tronco'), ('D', 'E', 292, (-1, 0), 'coluna'),
           ('E', 'F', 412, (1, 0), 'cortina'), ('F', 'G', 574, (-1, 0), 'poste'), ('G', 'H', 642, (1, 0), 'tronco'), ('H', 'I', 770, (-1, 0), 'coluna'), ('I', 'J', 1078, (1, 0), 'tronco2')]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
