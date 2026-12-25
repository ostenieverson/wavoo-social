"""plano3d.py PASTA_HISTORIA [N] : divide as cenas em N lotes parecidos e imprime a matriz do GitHub Actions"""
import json, os, sys
h = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 19
sys.path[:0] = [h, "motor3d/motor", "motor3d/comum"]
import plano
C = {c: v["q"] for c, v in plano.CLIPES.items()}; total = sum(b - a + 1 for a, b in C.values()); alvo = total / n
L = []
for c, (a, b) in C.items():
    q = b - a + 1; k = max(1, round(q / alvo)); P = [a + round(q * i / k) for i in range(k + 1)]
    L += [dict(cena=c, quadros=f"{P[i]}-{P[i+1]-1}") for i in range(k)]
assert all(int(x["quadros"].split("-")[1]) >= int(x["quadros"].split("-")[0]) for x in L)
print(json.dumps(dict(include=L)))
