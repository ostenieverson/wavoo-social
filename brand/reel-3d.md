# Reel padrão @wavoo.ai: HISTÓRIA ANIMADA 3D (desde 25/12/2026)

Referência aprovada pelo Osteni: reel do Seu Joel, 24/12/2026 (instagram.com/p/DhVa8TjKy16, arquivo media/2026-12-24/reel-joel-3d/reel.mp4).
Ferramenta: skill historias-em-codigo (github.com/paullabs/historias-em-codigo): personagem 2D em mundo 3D, cenário no Blender por código, narração, legenda palavra a palavra, trilha e efeitos. Render só no PC do Osteni (placa RTX 4050; cerca de 40–60 min por reel de 35–40 s). Projeto de exemplo no PC: D:\Source\reels-3d (pasta joel/ = a história do Seu Joel; skill/motor = motor da skill; rodar.ps1 e renderiza.py = render).

## A linguagem do padrão (copiar sempre)
- 30–40 s, vertical 1080x1920, 6–8 cenas com câmera em movimento e emendas suaves entre cenários.
- Um protagonista dono de pequeno negócio com nome (Seu Joel, Dona Lu…), visual de boneco 2D com expressões, num cenário 3D caprichado do segmento (floricultura, padaria, oficina, salão, pet shop, loja de roupas, clínica…). Trocar o segmento a cada reel. Personagens ilustrativos (dizer na legenda).
- O tempo como fio: relógio no topo (09:04 → 11:30 → 15:20 → 19:10 → 23:00).
- Elementos de WhatsApp na tela: balões de conversa com hora e ✓✓, lista "Conversas" num celular com o contato descendo, "+1", "Visualizada".
- Narração em 2ª pessoa, frases curtas (roteiro.tsv, uma por linha); legenda grande palavra a palavra no centro; trilha alegre que vira tensa e volta; efeitos (ping, telefone, baque).
- Virada no fim com o WavooAI (só recurso real: caixa única, conversa com responsável/dono, histórico, follow-up), cena final externa da loja com frase-tese em caixa alta e "Segue o @wavoo.ai" com a logo oficial.
- Gancho nos 3 primeiros segundos contraditório ou curioso ("Ninguém te conta: dá pra perder uma venda dizendo 'consigo'").
- Narração: sempre "WavooAI" (nunca "ponto a i"); na tela e na legenda, "@wavoo.ai".

## Fluxo (nuvem prepara, PC renderiza)
1. TODO DIA o agente diário na nuvem cria o PACOTE do reel de AMANHÃ (1 reel por dia, desde 25/12/2026) em media/AAAA-MM-DD/reel-3d-<slug>/ (AAAA-MM-DD = dia da publicação):
   - briefing.md: protagonista (nome, negócio, visual), outros personagens, cenários, e por cena: horário no relógio, ação, câmera, balões (quem, texto, hora), elementos de celular, efeitos; cartela final; CTA único; hipótese.
   - roteiro.tsv: a narração, uma frase curta por linha (25–30 linhas, 90–110 palavras ≈ 35–40 s).
   - narracao.json com UMA fala (o roteiro inteiro, arquivo voz/narracao.mp3), voz Charon, tom de narrador de curta, energia, ritmo firme; commit e push só dele → GitHub Actions gera a voz.
   - legenda.txt (1ª linha = gancho, CTA único, "Personagens ilustrativos.", 3–5 hashtags).
   - status.json {"status":"aguardando render","publicar":"AAAA-MM-DDT18:30:00-03:00","cta":"…"}.
   - Registro em historico.json com status "aguardando render 3D".
2. Tarefa agendada no PC ("Render reel 3D @wavoo.ai (PC)", todo dia às 8h13 e 20h13; pega o pacote pendente mais próximo): pega o pacote, monta a história com a skill historias-em-codigo numa pasta nova D:\Source\reels-3d\<slug>\ (mesma estrutura do exemplo joel/), mostra-se provas a si mesma, renderiza na placa, copia reel.mp4 e capa.jpg para a pasta do pacote, faz commit/push, agenda no Postiz (som em alta baixo por baixo, audio_volume 10–15, video_volume 100) e atualiza status.json e historico.json.
3. Se o PC não responder ou o render falhar, a própria tarefa do PC (ou o agente diário, se encontrar status "erro") usa o PLANO B na nuvem: mini-filme com render_filme.py usando o mesmo roteiro e voz (fotos IA), e avisa no relatório.
