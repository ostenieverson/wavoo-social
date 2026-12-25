"""Para cada media/**/historia com roteiro.tsv + voz (historia/voz.mp3 ou ../voz/narracao.mp3) sem som/tempo.json
atualizado, roda motor3d/motor/voz.py: gera som/voz.wav, som/tempo.json, som/legendas.tsv e som/tempo.txt (resumo em quadros)."""
import glob, hashlib, os, shutil, subprocess, sys
falhou = 0
for r in sorted(glob.glob("media/**/historia/roteiro.tsv", recursive=True)):
    h = os.path.dirname(r); v = f"{h}/voz.mp3"
    pacote = f"{os.path.dirname(h)}/voz/narracao.mp3"
    if not os.path.exists(v):
        if not os.path.exists(pacote): print("sem voz ainda:", h); continue
        shutil.copy(pacote, v)
    m = hashlib.sha1(open(v, "rb").read() + open(r, "rb").read()).hexdigest(); marca = f"{h}/som/.voz"
    if os.path.exists(marca) and open(marca).read() == m: continue
    p = subprocess.run([sys.executable, "motor3d/motor/voz.py", h, v], capture_output=True, text=True)
    print(h, p.stdout[-3000:], p.stderr[-1500:])
    if p.returncode: falhou = 1; continue
    open(f"{h}/som/tempo.txt", "w", encoding="utf-8").write(p.stdout); open(marca, "w").write(m)
sys.exit(falhou)
