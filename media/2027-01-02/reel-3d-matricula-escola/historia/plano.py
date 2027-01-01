# plano.py : "A matrícula do Pedro" (escola de inglês). 9 cenas, 30 quadros por segundo, tempos tirados de som/tempo.txt
# Câmeras feitas para estes cenários (nada copiado de outro reel)
import json, os
H = os.path.dirname(os.path.abspath(__file__))
NQ = 1239
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (-.45, .55, -.70)
TONS = dict(csombra='#5A4A7A', esc='#7A6A98', luz='#FFF0D0', florada=.22, vinheta=.20)
NOITE = dict(csombra='#1E1A48', esc='#3A3A8A', luz='#FFC880', amb=(.80, .80, 1.0), florada=.42, vinheta=.34)
FRIO = dict(csombra='#3A4A6A', esc='#5A6A8A', luz='#E8F0FF', florada=.16, vinheta=.26)
DIA = (.45, -.55, -.60)
E = lambda q, C, A, f, c='pico', g=0: (q, C, A, f, c, g)
CLIPES = dict(
    # A fachada (janeiro): "Matrícula não se perde em janeiro. Se perde numa conversa de dezembro."
    A=dict(q=(0, 162), sol=DIA, fo=[(0, 5.4), (80, 4.6), (162, 4.2)], ab=6.,
           cam=[E(0, (-1.9, -4.6, 1.15), (.15, 1.6, 2.35), 980), E(80, (-1.0, -4.3, 1.25), (.20, 1.6, 2.25), 1000), E(162, (-.2, -3.7, 1.30), (.25, 1.6, 2.05), 1030)]),
    # B sala de aula: "A Dona Sônia tem uma escola de inglês."
    B=dict(q=(142, 238), fo=[(142, 5.0), (238, 4.0)], ab=7.,
           cam=[E(142, (-.9, -2.4, 1.85), (.55, 3.2, 1.55), 1000), E(238, (.1, -1.3, 1.70), (.70, 3.1, 1.50), 1060)]),
    # C cozinha da Patrícia: "A Patrícia pergunta: Quanto é a matrícula do Pedro?"
    C=dict(q=(218, 338), fo=[(218, 3.8), (338, 3.2)], ab=7.,
           cam=[E(218, (1.9, -2.2, 1.55), (-.55, 1.7, 1.10), 1020), E(338, (1.0, -1.7, 1.45), (-.50, 1.6, 1.12), 1080)]),
    # D recepção em dezembro, com pinheiro: "A Sônia manda o valor. Vou ver com meu marido."
    D=dict(q=(318, 450), fo=[(318, 3.6), (450, 3.0)], ab=8.,
           cam=[E(318, (-2.0, -1.9, 1.75), (.15, 1.9, 1.35), 1040), E(450, (-.9, -1.55, 1.72), (.05, 1.9, 1.40), 1100)]),
    # E recepção fechada na noite de Natal: "Aí chega o Natal, e a conversa desce, desce, desce."
    E=dict(q=(430, 572), tons=NOITE, fo=[(430, 3.0), (572, 2.6)], ab=7.,
           cam=[E(430, (1.3, -2.6, 1.40), (.45, 1.4, 1.20), 980), E(572, (.6, -2.2, 1.35), (.35, 1.4, 1.15), 1010)]),
    # F sala vazia nas férias: "Ninguém perguntou de novo."
    F=dict(q=(552, 630), tons=FRIO, fo=[(552, 4.0), (630, 3.4)], ab=7.,
           cam=[E(552, (.0, -1.6, 1.75), (.9, 2.4, 1.25), 1000), E(630, (.3, -.9, 1.65), (.9, 2.4, 1.25), 1050)]),
    # G outra escola, em fevereiro: "Em fevereiro, o Pedro começa as aulas. Em outra escola."
    G=dict(q=(610, 762), fo=[(610, 5.0), (762, 4.4)], ab=6.,
           cam=[E(610, (2.6, -4.3, 1.35), (-.2, 1.6, 1.70), 1000), E(690, (1.7, -3.9, 1.30), (-.1, 1.6, 1.60), 1020), E(762, (1.0, -3.4, 1.25), (.0, 1.6, 1.50), 1050)]),
    # H recepção em janeiro, quadro Kanban do WavooAI
    H=dict(q=(742, 1118), fo=[(742, 3.4), (900, 3.0), (1118, 2.8)], ab=8.,
           cam=[E(742, (2.0, -1.9, 1.62), (.0, 1.9, 1.62), 1060), E(900, (1.0, -1.65, 1.62), (.0, 1.9, 1.66), 1100), E(1118, (-.4, -1.50, 1.64), (.05, 1.9, 1.68), 1130)]),
    # I fachada, fecho: "Ninguém some do quadro. Segue o @wavoo.ai"
    I=dict(q=(1098, 1238), sol=DIA, fo=[(1098, 5.0), (1238, 6.2)], ab=5.,
           cam=[E(1098, (1.6, -4.0, 1.10), (.2, 1.6, 2.40), 1010), E(1238, (.3, -5.0, 1.50), (.25, 1.6, 2.85), 1010)]))
EMENDAS = [('A', 'B', 152, (1, 0), 'poste'), ('B', 'C', 228, (-1, 0), 'coluna'), ('C', 'D', 328, (1, 0), 'cortina'), ('D', 'E', 440, (-1, 0), 'coluna'),
           ('E', 'F', 562, (1, 0), 'cortina'), ('F', 'G', 620, (-1, 0), 'tronco'), ('G', 'H', 752, (1, 0), 'poste'), ('H', 'I', 1108, (-1, 0), 'coluna')]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
