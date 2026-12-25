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
TURBO = """import ctypes as c,sys
try:
    k=c.windll.kernel32; k.GetCurrentProcess.restype=c.c_void_p; k.SetProcessInformation.argtypes=[c.c_void_p,c.c_int,c.c_void_p,c.c_ulong]
    k.SetPriorityClass.argtypes=[c.c_void_p,c.c_ulong]; h=k.GetCurrentProcess(); k.SetPriorityClass(h,0x20); a=(c.c_ulong*3)(1,1,0); k.SetProcessInformation(h,4,a,12)
except Exception: pass
"""   # tira o modo economia (EcoQoS) que o Windows da a programa sem janela
exec(TURBO)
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
for f in ('compoe.py', 'bl.py', 'monta.py'):
    f = os.path.join(M, f); t = open(f, encoding='utf-8').read()
    if 'SetProcessInformation' not in t: open(f, 'w', encoding='utf-8').write(TURBO + t)
sys.path[:0] = [M, H]; import plano
def falta(c): return [q for q in range(C[c][0], C[c][1] + 1) if not inteiro(f'{K}/{c}/q{q:04d}.jpg', JPG)]
def compoe(c):
    """personagens em paralelo com o cenario da cena seguinte; so os quadros que faltam"""
    L = falta(c)
    if not L: return None
    f = open(os.path.join(T, f'compoe_{c}.txt'), 'w+', encoding='utf-8', errors='replace')
    return c, f, time.time(), sp.Popen([PY, 'compoe.py', H, c, ','.join(map(str, L)), '1', P, K, N], cwd=M, stdout=f, stderr=sp.STDOUT, stdin=sp.DEVNULL, creationflags=SEMJ)
def espera(j):
    if not j: return
    c, f, t0, p = j; r = p.wait(); f.seek(0); t = f.read(); f.close()
    if r or 'Traceback' in t: erro(f'personagens {c}', t)
    diz(f'   personagens {c} prontos em {(time.time() - t0) / 60:.1f} min')
C = {c: v['q'] for c, v in plano.CLIPES.items()}; ini = time.time()
diz(f'INICIO {NOME}: {len(C)} cenas, {sum(y - x + 1 for x, y in C.values())} quadros')
job = None
for i, (c, (x, y)) in enumerate(C.items(), 1):
    pc, kc = os.path.join(P, c), os.path.join(K, c)
    if all(inteiro(f'{kc}/q{q:04d}.jpg', JPG) for q in range(x, y + 1)): diz(f'cena {c} ({i} de {len(C)}): ja estava pronta'); continue
    if os.path.isdir(pc):   # imagem cortada no meio por uma parada: refaz
        for f in os.listdir(pc):
            if f.endswith('.png') and not inteiro(os.path.join(pc, f), PNG): os.remove(os.path.join(pc, f))
    t0 = time.time(); diz(f'cena {c} ({i} de {len(C)}): {y - x + 1} quadros')
    t = roda(['bl.py', '-b', '--factory-startup', '-P', 'cena3.py', '--', H, c, pc, QUAL, AMOS, f'{x}-{y}'], f'cenario {c}')
    pl = re.search(r'PLACA.*', t); diz(f'   cenario pronto em {(time.time() - t0) / 60:.1f} min', pl[0] if pl else '')
    espera(job); job = compoe(c)
espera(job)
diz('juntando cenas, legenda e som'); tmp = os.path.join(T, 'final.mp4')
roda(['monta.py', H, K, tmp, '--crf', '17'], 'montagem'); os.replace(tmp, os.path.join(S, NOME + '.mp4'))
sp.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(S, NOME + '.mp4'), '-c:v', 'libx264', '-preset', 'fast', '-crf', '21', '-maxrate', '6M', '-bufsize', '12M', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', os.path.join(S, NOME + '-envio.mp4')], check=True, stdin=sp.DEVNULL, creationflags=SEMJ)   # copia leve para mandar ao Claude
diz(f'PRONTO em {(time.time() - ini) / 60:.0f} min: saida\\{NOME}.mp4')
