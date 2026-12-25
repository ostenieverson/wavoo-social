# renderiza_historia.py PASTA NOME : renderiza uma historia 3D na placa de video. Continua de onde parou.
#   PASTA tem motor/, comum/ e historia/ (com som/mix.wav pronto). Saida: saida\NOME.mp4 e saida\NOME.txt (andamento)
import os, re, shutil, subprocess as sp, sys, time
R = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(sys.argv[1]); NOME = sys.argv[2]
QUAL, AMOS = '100', '16'
M, H = os.path.join(B, 'motor'), os.path.join(B, 'historia')
T, S = os.path.join(R, 'trabalho', NOME), os.path.join(R, 'saida'); P, K = os.path.join(T, 'q'), os.path.join(T, 'k')
os.makedirs(P, exist_ok=True); os.makedirs(S, exist_ok=True); LOG = os.path.join(S, NOME + '.txt'); PY = sys.executable
N = str(max(2, min(8, (os.cpu_count() or 4) - 2))); PNG, JPG = b'IEND\xaeB`\x82', b'\xff\xd9'; SEMJ = getattr(sp, 'CREATE_NO_WINDOW', 0)
try: import ctypes; ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)   # nao deixa o PC dormir enquanto renderiza
except Exception: pass
def diz(*x):
    s = time.strftime('%H:%M:%S ') + ' '.join(map(str, x)); print(s, flush=True)
    with open(LOG, 'a', encoding='utf-8') as f: f.write(s + '\n')
def erro(onde, t): diz('ERRO em', onde); diz(t[-2500:]); sys.exit(1)
def inteiro(f, fim):
    try:
        with open(f, 'rb') as h: h.seek(-len(fim), 2); return h.read() == fim
    except OSError: return False
def roda(cmd, onde):
    r = sp.run([PY, *cmd], cwd=M, capture_output=True, text=True, encoding='utf-8', errors='replace', stdin=sp.DEVNULL, creationflags=SEMJ)
    t = r.stdout + r.stderr
    if r.returncode or 'Traceback' in t: erro(onde, t)
    return t
def completa(de, para):
    """copia o que falta das pecas do reel do Joel (texturas, fontes, marca). Nao altera a origem"""
    for d, _, fs in os.walk(de):
        if '__pycache__' in d: continue
        for f in fs:
            z = os.path.join(para, os.path.relpath(d, de), f)
            if not os.path.exists(z): os.makedirs(os.path.dirname(z), exist_ok=True); shutil.copy(os.path.join(d, f), z)
completa(os.path.join(R, 'skill', 'motor'), M)
for x in ('fontes', 'marca'): completa(os.path.join(R, 'joel', x), os.path.join(B, 'comum', x))
if not os.path.exists(H + '/som/mix.wav'): sp.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', H + '/som/mix.flac', H + '/som/mix.wav'], check=True, stdin=sp.DEVNULL, creationflags=SEMJ)
sys.path[:0] = [M, H]; import plano
C = {c: v['q'] for c, v in plano.CLIPES.items()}; ini = time.time()
diz(f'INICIO {NOME}: {len(C)} cenas, {sum(y - x + 1 for x, y in C.values())} quadros')
for i, (c, (x, y)) in enumerate(C.items(), 1):
    pc, kc = os.path.join(P, c), os.path.join(K, c)
    if all(inteiro(f'{kc}/q{q:04d}.jpg', JPG) for q in range(x, y + 1)): diz(f'cena {c} ({i} de {len(C)}): ja estava pronta'); continue
    if os.path.isdir(pc):   # imagem cortada no meio por uma parada: refaz
        for f in os.listdir(pc):
            if f.endswith('.png') and not inteiro(os.path.join(pc, f), PNG): os.remove(os.path.join(pc, f))
    t0 = time.time(); diz(f'cena {c} ({i} de {len(C)}): {y - x + 1} quadros')
    t = roda(['bl.py', '-b', '--factory-startup', '-P', 'cena3.py', '--', H, c, pc, QUAL, AMOS, f'{x}-{y}'], f'cenario {c}')
    pl = re.search(r'PLACA.*', t); diz(f'   cenario pronto em {(time.time() - t0) / 60:.1f} min', pl[0] if pl else '')
    t0 = time.time(); roda(['compoe.py', H, c, 'tudo', '1', P, K, N], f'personagens {c}'); diz(f'   personagens prontos em {(time.time() - t0) / 60:.1f} min')
diz('juntando cenas, legenda e som'); tmp = os.path.join(T, 'final.mp4')
roda(['monta.py', H, K, tmp, '--crf', '17'], 'montagem'); os.replace(tmp, os.path.join(S, NOME + '.mp4'))
diz(f'PRONTO em {(time.time() - ini) / 60:.0f} min: saida\\{NOME}.mp4')
