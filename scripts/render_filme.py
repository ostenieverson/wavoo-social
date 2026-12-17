#!/usr/bin/env python3
"""MINI-FILME: reel cinematográfico com fotos IA em movimento, narração (voz Charon) e legenda grande. @wavoo.ai.

Uso:
  python3 scripts/render_filme.py media/AAAA-MM-DD/<slug>/spec.json [--trilha]

Precisa, ao lado do spec: as imagens (imagens.json → GitHub Actions) e voz/cenaNN.mp3 (narracao.json → GitHub Actions),
uma fala por cena, na mesma ordem. Saída na pasta "saida": reel.mp4 (sem música; o som em alta entra pelo Postiz),
reel-preview.mp4 (com trilha sintética, só revisão), capa.png, preview.png.

Spec:
{
 "formato": "filme", "saida": "media/AAAA-MM-DD/<slug>", "acelerar": 1.08,
 "cenas": [
   {"imagem": "img01.png", "fala": "**18h.** Você apaga a luz e vai pra casa.", "hora": "18:00",
    "movimento": "zoom_in|zoom_out|pan_esq|pan_dir|subir", "foco": "50% 40%",
    "chat": [{"de": "cliente", "texto": "Oi, ainda dá pra agendar?", "hora": "20:14"}],
    "notificacao": {"app": "WhatsApp", "nome": "Cliente", "texto": "Qual o valor?"}},
   ...
   {"tipo": "cartela", "fala": "…", "titulo": "Seu cliente não fecha às 18h.", "sub": "WavooAI atende enquanto você descansa",
    "palavra": "AGENTE", "canal": "comentario|direct"}
 ]
}
- **palavra** na fala = destaque amarelo na legenda. "hora" = marcador de horário no topo. "chat"/"notificacao" = elementos de celular
  que surgem sobre a foto. A cartela final usa fundo escuro com a logo oficial (brand/logo).
- Fotos: retrato 2:3, cena de cinema (luz baixa, contraluz, cidade à noite, interiores com luz quente), pessoas comuns, sem texto/logos.
"""
import html, json, re, shutil, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from render_narrado import font_css, chunks, adur, make_sfx, make_bed, CANAIS, icon  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LOGO_B = ROOT / "brand" / "logo" / "wavoo-logo-branco.png"
W, H, FPS = 1080, 1920, 30
MOV = ["zoom_in", "pan_dir", "zoom_out", "pan_esq", "subir"]


def esc(t):
    return html.escape(t or "")


def page(c, D, caps, img_uri, idx, start, total):
    mov = c.get("movimento") or MOV[idx % len(MOV)]
    foco = c.get("foco", "50% 45%")
    hora = f'<div class="hora a" data-in="0.15"><i></i>{esc(c["hora"])}</div>' if c.get("hora") else ""
    topo = f'<div class="topo">{esc(c["topo"])}</div>' if c.get("topo") else ""
    placar = ""
    pl = c.get("placar")
    if pl:
        cols = pl.get("colunas", ["A", "B"]); win = pl.get("vencedor")
        head = "".join(f'<b class="{"w" if win == k else ""}">{esc(x)}</b>' for k, x in enumerate(cols))
        rows = []
        for k, r in enumerate(pl.get("linhas", [])):
            novo = k == len(pl["linhas"]) - 1 and pl.get("anima_ultima", True)
            cls = ' a" data-in="0.2" data-sfx="pop' if novo else ''
            vals = "".join(f'<b class="{"w" if win == j else ("l" if win is not None else "")}">{esc(v)}</b>' for j, v in enumerate(r[1:]))
            rows.append(f'<div class="pr{cls}"><span>{esc(r[0])}</span>{vals}</div>')
        nota = f'<div class="pn">{esc(pl["nota"])}</div>' if pl.get("nota") else ""
        placar = f'<div class="pl"><div class="ph2"><span></span>{head}</div>{"".join(rows)}{nota}</div>'
    chat = ""
    msgs = c.get("chat") or []
    if msgs:
        rows = []
        for k, m in enumerate(msgs):
            t0 = 0.35 + k * max(0.5, (D * 0.6) / max(1, len(msgs)))
            de = m.get("de", "cliente")
            rows.append(f'<div class="b {de} a" data-in="{t0:.2f}" data-sfx="pop"><div>{esc(m.get("texto"))}</div><span>{esc(m.get("hora",""))}</span></div>')
        chat = f'<div class="chat">{"".join(rows)}</div>'
    notif = ""
    n = c.get("notificacao")
    if n:
        cor, ic = CANAIS.get(n.get("app", "WhatsApp"), ("#25D366", "message-circle"))
        notif = (f'<div class="nt a" data-in="0.3" data-sfx="ping"><div class="bd" style="background:{cor}">{icon(ic, 34, 2.6)}</div>'
                 f'<div><b>{esc(n.get("nome",""))}</b><span>{esc(n.get("texto",""))}</span></div><em>{esc(n.get("hora","agora"))}</em></div>')
    if c.get("tipo") == "cartela":
        verbo = "Manda no Direct" if c.get("canal") == "direct" else "Comenta"
        kw = f'<div class="kw a" data-in="0.9" data-sfx="ping"><span>{verbo}</span><b>{esc(c["palavra"])}</b></div>' if c.get("palavra") else ""
        stage = (f'<div class="cart"><img class="lg a" data-in="0.05" src="file://{LOGO_B}">'
                 f'<div class="ct a" data-in="0.25">{esc(c.get("titulo",""))}</div>'
                 f'<div class="cs a" data-in="0.55">{esc(c.get("sub",""))}</div>{kw}</div>')
        bg = '<div class="glow"></div>'
    else:
        stage = f'{topo}{placar}{hora}{notif}{chat}'
        bg = f'<div class="ph" style="background-image:url(\'{img_uri}\');background-position:{foco}" data-mov="{mov}"></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{font_css()}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#05070d}}
body{{font-family:Inter,sans-serif;color:#fff;position:relative}}
.ph{{position:absolute;inset:-6%;background-size:cover;filter:contrast(1.08) saturate(.88) brightness(.92)}}
.glow{{position:absolute;inset:0;background:radial-gradient(60% 40% at 50% 45%,#2a46ff55,transparent 70%),#05070d}}
.vig{{position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 40%,transparent 45%,#000a 100%),linear-gradient(transparent 55%,#000c 100%)}}
.tint{{position:absolute;inset:0;background:linear-gradient(160deg,#ff9a3c14,transparent 40%,#1a3cff1f);mix-blend-mode:overlay}}
.grain{{position:absolute;inset:-50%;opacity:.10;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}}
.a{{opacity:0}}
.topo{{position:absolute;top:120px;left:60px;right:60px;text-align:center;font:900 64px/1.1 Outfit;background:#fff;color:#111;padding:22px 30px;border-radius:26px;box-shadow:0 12px 40px #0006}}
.topo~.hora{{top:300px}} .topo~.chat,.topo~.hora~.chat{{top:420px}}
.hora{{position:absolute;top:150px;left:80px;display:flex;align-items:center;gap:18px;font:800 64px Outfit;letter-spacing:2px;text-shadow:0 4px 24px #000}}
.hora i{{width:14px;height:14px;border-radius:50%;background:#FF4D5E;box-shadow:0 0 18px #FF4D5E}}
.chat{{position:absolute;left:90px;right:90px;top:330px;display:flex;flex-direction:column;gap:18px}}
.b{{max-width:80%;padding:20px 26px 12px;border-radius:28px;font-size:38px;line-height:1.28;backdrop-filter:blur(14px);box-shadow:0 18px 50px #0008}}
.b span{{display:block;text-align:right;font-size:22px;opacity:.7;margin-top:4px}}
.b.cliente{{align-self:flex-start;background:#ffffffe6;color:#111;border-top-left-radius:8px}}
.b.loja{{align-self:flex-end;background:#d9fdd3f0;color:#111;border-top-right-radius:8px}}
.b.ia{{align-self:flex-end;background:#2b45ffe8;color:#fff;border-top-right-radius:8px}}
.nt{{position:absolute;left:60px;right:60px;top:300px;display:flex;align-items:center;gap:22px;padding:26px 30px;border-radius:34px;background:#1d2130cc;backdrop-filter:blur(18px);box-shadow:0 20px 60px #000a}}
.nt .bd{{width:70px;height:70px;border-radius:20px;display:flex;align-items:center;justify-content:center;flex:none}}
.nt b{{display:block;font:700 32px Inter}} .nt span{{display:block;font:400 32px Inter;opacity:.85}} .nt em{{margin-left:auto;align-self:flex-start;font:500 24px Inter;opacity:.6;font-style:normal}}
.cap{{position:absolute;left:70px;right:70px;top:1180px;height:260px;display:flex;align-items:center;justify-content:center;text-align:center}}
.cap div{{font:900 88px/1.06 Outfit;letter-spacing:-1px;text-shadow:0 6px 30px #000,0 2px 6px #000}}
.cap .ck{{color:#FFD43B}}
.cart{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px;padding:0 90px;text-align:center}}
.lg{{height:86px}}
.ct{{font:900 104px/1.02 Outfit;letter-spacing:-2px}}
.cs{{font:500 44px/1.3 Inter;opacity:.85}}
.kw{{display:flex;flex-direction:column;gap:4px;border:5px dashed #FFD43B;border-radius:34px;padding:26px 54px;margin-top:20px}}
.kw span{{font:600 36px Outfit;opacity:.85}} .kw b{{font:900 104px/1 Outfit;color:#FFD43B}}
.cart~.cap{{top:1500px}}
.pl{{position:absolute;left:50px;right:50px;top:360px;background:#0b1020d9;backdrop-filter:blur(16px);border-radius:34px;padding:26px 30px 20px;box-shadow:0 20px 60px #000a}}
.ph2,.pr{{display:grid;grid-template-columns:1.35fr 1fr 1fr;align-items:center;gap:14px}}
.ph2 b{{font:900 44px Outfit;text-align:center;padding:8px 0;border-radius:16px;background:#ffffff1a}}
.ph2 b.w{{background:#22C55E;color:#06210f}}
.pr{{padding:16px 0;border-top:2px solid #ffffff22}}
.pr span{{font:600 32px/1.15 Inter;opacity:.85}}
.pr b{{font:900 50px/1.05 Outfit;text-align:center}}
.pr b.w{{color:#4ADE80}} .pr b.l{{opacity:.55}}
.pn{{font:500 24px Inter;opacity:.6;text-align:right;margin-top:8px;letter-spacing:1px;text-transform:uppercase}}
</style></head><body>
{bg}<div class="tint"></div><div class="vig"></div><div class="grain"></div>
{stage}
<div class="cap"><div id="cap"></div></div>
<script>
const CAPS={json.dumps(caps)},D={D:.3f};
const ease=x=>x<=0?0:x>=1?1:1-Math.pow(1-x,3);
const back=x=>{{const c1=1.70158,c3=c1+1;x=Math.min(1,Math.max(0,x));return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2);}};
function draw(t){{
  const p=document.querySelector('.ph');
  if(p){{const u=t/D, m=p.dataset.mov; let s=1,x=0,y=0;
    if(m==='zoom_in'){{s=1+0.10*u}} else if(m==='zoom_out'){{s=1.10-0.10*u}} else if(m==='pan_dir'){{s=1.06;x=-30+60*u}} else if(m==='pan_esq'){{s=1.06;x=30-60*u}} else {{s=1.06;y=25-50*u}}
    p.style.transform=`translate(${{x}}px,${{y}}px) scale(${{s}})`; p.style.opacity=0.55+0.45*ease(t/0.25);}}
  document.querySelector('.grain').style.transform=`translate(${{(Math.floor(t*24)*37)%100-50}}px,${{(Math.floor(t*24)*53)%100-50}}px)`;
  document.querySelectorAll('.a').forEach(e=>{{const k=(t-parseFloat(e.dataset.in))/0.35;e.style.opacity=ease(k*1.6);
    e.style.transform=`translateY(${{(1-ease(k))*30}}px) scale(${{0.9+0.1*back(k)}})`;}});
  let cur=CAPS[0];for(const c of CAPS){{if(t>=c[0])cur=c;}}
  const el=document.getElementById('cap');if(cur){{if(el.dataset.k!==String(cur[0])){{el.innerHTML=cur[1];el.dataset.k=String(cur[0]);}}
  const k=(t-cur[0])/0.14;el.style.opacity=ease(k*2);el.style.transform=`scale(${{0.94+0.06*back(k)}})`;}}
}}
</script></body></html>"""


def render(spec_path, trilha=False):
    spec_path = Path(spec_path).resolve()
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    base = spec_path.parent
    out = (ROOT / spec["saida"]).resolve(); out.mkdir(parents=True, exist_ok=True)
    tmpd = out / "_tmp"; tmpd.mkdir(exist_ok=True)
    cenas = spec["cenas"]; acel = float(spec.get("acelerar", 1.08))
    vozes, durs = [], []
    for i, c in enumerate(cenas):
        src = base / "voz" / f"cena{i+1:02d}.mp3"
        pv = tmpd / f"v{i+1:02d}.wav"
        if spec.get("sem_voz") or c.get("sem_voz"):
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", "0.1", str(pv)], check=True)
            vozes.append(pv); durs.append(float(c.get("duracao", 2.0))); continue
        if not src.exists():
            raise SystemExit(f"falta {src} (rode o workflow de voz)")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-af",
                        "silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.22:stop_threshold=-42dB,"
                        f"atempo={acel},aresample=44100,aformat=channel_layouts=stereo", str(pv)], check=True)
        vozes.append(pv); durs.append(round(max(float(c.get("min", 2.4)), adur(pv) + float(c.get("respiro", 0.25))), 3))
    if not spec.get("sem_voz"):
        durs[-1] += 1.6
    total = sum(durs)
    from playwright.sync_api import sync_playwright
    silent = tmpd / "video.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", str(silent)], stdin=subprocess.PIPE)
    events, finals, t_abs = [], [], 0.0
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": W, "height": H})
        tmp = tmpd / "page.html"
        for i, c in enumerate(cenas):
            D = durs[i]
            vd = max(1.5, adur(vozes[i])) if adur(vozes[i]) > 0.3 else D * 0.85
            ch = chunks(c.get("fala", "")); tw = sum(w for _, w in ch) or 1
            caps, acc = [], 0.05
            if spec.get("sem_voz") or c.get("sem_voz"):  # legenda inteira de uma vez
                caps = [[0.08, " ".join(hh for hh, _ in ch)]] if ch else []
            else:
                for hh, w in ch:
                    caps.append([round(acc, 3), hh]); acc += vd * w / tw
            img = (base / c["imagem"]).resolve() if c.get("imagem") else None
            if img is not None and not img.exists():
                raise SystemExit(f"falta imagem {img}")
            tmp.write_text(page(c, D, caps, img.as_uri() if img else "", i, t_abs, total), encoding="utf-8")
            pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(150)
            for e in pg.evaluate("[...document.querySelectorAll('.a')].map(e=>[parseFloat(e.dataset.in),e.dataset.sfx||''])"):
                if e[1]:
                    events.append((e[1], t_abs + e[0]))
            if i:
                events.append(("whoosh", t_abs - 0.1))
            for f in range(int(round(D * FPS))):
                pg.evaluate(f"draw({f / FPS})")
                ff.stdin.write(pg.screenshot(type="jpeg", quality=88))
            pg.evaluate(f"draw({min(D - 0.05, max(1.2, D * 0.7))})")
            fin = tmpd / f"f{i+1:02d}.png"; pg.screenshot(path=str(fin)); finals.append(fin)
            t_abs += D
        b.close()
    ff.stdin.close(); ff.wait()
    sx = make_sfx(tmpd / "sfx")
    ins, filt, labs = [], [], []
    def add(f, at, vol=1.0):
        k = len(ins) // 2; ins.extend(["-i", str(f)]); ms = max(0, int(at * 1000))
        filt.append(f"[{k}]aresample=44100,aformat=channel_layouts=stereo,volume={vol},adelay={ms}|{ms}[a{k}]"); labs.append(f"[a{k}]")
    t0 = 0.0
    for i, v in enumerate(vozes):
        add(v, t0 + 0.08, 1.0); t0 += durs[i]
    for name, at in events:
        add(sx[name], at, 0.7 if name == "whoosh" else 0.85)
    voice = tmpd / "voz.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex",
                    ";".join(filt) + f";{''.join(labs)}amix=inputs={len(labs)}:normalize=0:duration=longest,apad,atrim=0:{total:.2f}[o]",
                    "-map", "[o]", str(voice)], check=True)
    bed = tmpd / "bed.wav"; make_bed(total + 1, bed)
    def mux(dst, with_bed):
        if with_bed:
            fc = (f"[1]aformat=channel_layouts=stereo[v];[2]aformat=channel_layouts=stereo,volume=0.12,afade=t=out:st={total-0.8:.2f}:d=0.8[b];"
                  "[v][b]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
            extra = ["-i", str(bed)]
        else:
            fc, extra = "[1]loudnorm=I=-14:TP=-1.5:LRA=11[a]", []
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(voice), *extra, "-filter_complex", fc,
                        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(dst)], check=True)
    mux(out / "reel.mp4", trilha); mux(out / "reel-preview.mp4", True)
    shutil.copy(finals[0], out / "capa.png")
    from PIL import Image
    ims = [Image.open(f) for f in finals]; tw_, th_ = 270, 480; cols = min(len(ims), 8); rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * (tw_ + 14) + 14, rows * (th_ + 14) + 14), "#dddddd")
    for j, im in enumerate(ims):
        S.paste(im.resize((tw_, th_)), (14 + (j % cols) * (tw_ + 14), 14 + (j // cols) * (th_ + 14)))
    S.save(out / "preview.png")
    shutil.rmtree(tmpd, ignore_errors=True)
    print(json.dumps({"reel": str(out / "reel.mp4"), "duracao_s": round(total, 1), "cenas": [round(d, 2) for d in durs]}, ensure_ascii=False))


if __name__ == "__main__":
    render(sys.argv[1], "--trilha" in sys.argv)
