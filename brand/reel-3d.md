# Reel padrão @wavoo.ai: HISTÓRIA ANIMADA 3D (história na nuvem, render no PC)

Referência aprovada: reel do Seu Joel, 24/12/2026 (media/2026-12-24/reel-joel-3d/reel.mp4).
Motor: skill historias-em-codigo (LABS, github.com/paullabs, uso livre com crédito; ver motor3d/LICENSE), copiado em `motor3d/motor`. O RENDER 3D RODA SÓ NO PC DO OSTENI (RTX 4050). NUNCA renderize o 3D no GitHub Actions nem na nuvem: lá não há placa de vídeo (decisão do Osteni, 25/12/2026). O GitHub continua valendo para voz, fotos IA, alinhamento da voz e guardar os arquivos; provas de poucos quadros em baixa resolução podem ser feitas na nuvem.

## REGRA Nº 1: O CENÁRIO MOSTRA O QUE A FALA DIZ (Osteni, 31/12/2026)
De 25/12 a 31/12 todos os reels usaram a mesma planta (balcão de madeira, mesinhas de café, sala com sofá, fachada com toldo) e só trocaram adereços. A oficina parecia uma lanchonete enquanto a voz dizia "embaixo de um carro". A audiência caiu. Agora:
1. ANTES de programar, escreva no briefing a tabela `fala | lugar | o que se vê | o que o personagem faz`, uma linha por frase. Se a fala diz "embaixo de um carro", há um carro no elevador e o personagem embaixo dele. Se diz "a loja fecha", a porta desce.
2. mundo.py é escrito do zero para a história: arquitetura, piso, parede, teto, luz e móveis do lugar de verdade (oficina: elevador, carro, piso de cimento, portão; salão: cadeiras e espelhos; clínica: maca e recepção). NUNCA copie o mundo.py, as funções de cenário ou as câmeras de outro reel. Só peças soltas podem ser reaproveitadas, e só se existirem naquele lugar.
3. Proibido, a não ser que a história se passe ali: mesinhas de café, clientes sentados em banquinho, balcão de madeira com almofadas, `sala3`, piso de parquet, vigas de madeira, luzinhas penduradas, sala com sofá e janela, toldo listrado.
4. O cliente aparece onde o problema dele acontece (na beira da piscina verde, no carro parado, na academia), não sempre num sofá.
5. Pelo menos 5 lugares ou estados diferentes por reel; hora, luz e estado do lugar mudam com a história (aberto/fechado, sujo/limpo, dia/noite). Câmeras novas em cada reel.
6. Efeitos sonoros do lugar (porta de aço, água, ferramenta). Nada de som de lanchonete fora de lanchonete.
7. TESTE antes de enviar ao PC: abra as provas sem ler os textos. Dá para dizer qual é o negócio e o que está acontecendo em cada quadro? Ponha lado a lado com os 2 últimos reels: parece o mesmo lugar? Ambiente interno tem teto (nada de céu aparecendo) e o letreiro cabe inteiro? Se falhar em qualquer um, refaça o cenário; não envie.
Referência desta regra: `media/2027-01-01/reel-3d-piscina-feriado/historia` (9 cenas, 7 cenários). Copie o MÉTODO, não o cenário.

## A linguagem do padrão (copiar sempre)
- 30–43 s, vertical 1080x1920, 7–10 cenas com câmera em movimento e emendas entre cenários.
- Protagonista dono de pequeno negócio, com nome, num cenário 3D caprichado do segmento. Segmento, personagem, cor da parede, dor e gancho mudam a cada reel. Personagens ilustrativos (dizer na legenda).
- Relógio no topo que avança; balões de WhatsApp com hora e ✓✓; celular com lista de conversas; selos e placas que saltam.
- Narração Charon, frases curtas; legenda palavra a palavra (y=1376: deixe essa faixa livre de texto); trilha e efeitos.
- Virada com o WavooAI (só recurso real: caixa única, responsável, histórico, follow-up) com `painel(...)`; cena final na fachada, de dia, com `fecho(...)`: frase-tese + logo + "Segue o @wavoo.ai".
- Gancho visual e falado nos 3 primeiros segundos. Fala: "WavooAI"; tela: "@wavoo.ai".
- Nada de texto sobre texto: topo (y 100–900) é da conversa/selo/painel, meio é do rosto, y 1376 é da legenda.

## Pasta do pacote: media/AAAA-MM-DD/reel-3d-<slug>/ (data da publicação)
briefing.md · roteiro.tsv · narracao.json · legenda.txt · status.json · **historia/** (abaixo) · no fim: reel.mp4 e capa.jpg

historia/: roteiro.tsv (igual ao do pacote) · voz.mp3 (opcional; se faltar, usa ../voz/narracao.mp3) · plano.py · mundo.py · cena2d.py · som/cena.py
Exemplos para entender o código (não para copiar cenário, câmera ou poses; ver REGRA Nº 1): `media/2027-01-01/reel-3d-piscina-feriado/historia` e `motor3d/exemplos/joel`.

## Bibliotecas prontas (use antes de inventar)
- `motor3d/comum/wavoo3d.py`: sala3 e balcao (já gastos: não usar, ver REGRA Nº 1), placa, pendente, lampadas, guirlanda, pinheiro, presente, balde, vaso, Buque/flores, caixa, cil, torno, tubo, malha, MAD (madeira), mtex (texturas), luz. Na história da Rose: roupa, manequim, bolsa, perfume, sacola, estante, fachada(noite, aberto).
- `motor3d/comum/wavoo2d.py`: pessoa(...) e avental(cor) para personagens novos, balao/conversa, hora, lista (celular com conversas), fone, painel (cartão WavooAI), fecho (cena final), petalas, titulo, confete, exclama.

## Passo a passo
0. Ferramentas: `pip install --break-system-packages bpy==5.3.1 skia-python==144.1 opencv-python-headless scipy pillow soundfile` (Python 3.13) e ffmpeg.
1. Pacote: briefing, roteiro.tsv (15–18 linhas, 85–95 palavras), narracao.json com UMA fala (roteiro inteiro, voz/narracao.mp3, gemini, Charon), legenda, status.json {"status":"preparando","publicar":"AAAA-MM-DDT18:30:00-03:00"}. Push de narracao.json → Action "Gerar narração IA". Se a cota do Gemini acabar (429), espere e refaça o push mais tarde; Kokoro só no último caso.
2. Aperte a voz se passar de 41 s: `ffmpeg -i voz/narracao.mp3 -af "silenceremove=stop_periods=-1:stop_duration=0.42:stop_threshold=-40dB:stop_silence=0.34,atempo=1.08" historia/voz.mp3`.
3. Push de historia/roteiro.tsv (e voz.mp3) → Action "Preparar voz do reel 3D" grava som/tempo.txt (quadro exato de cada palavra, 30 qps), tempo.json, legendas.tsv e voz.wav. ~2 min.
4. Escreva plano.py (cenas com ~18 quadros de sobreposição e EMENDAS no meio dela; NQ do tempo.txt), mundo.py (uma função por cena), cena2d.py (uma função por cena) e som/cena.py, com todos os tempos tirados do tempo.txt: balão enviado na hora em que a frase é dita.
5. PROVAS: `scripts/prova3d.sh media/…/historia "A:70 B:290 C:380" /tmp/p.jpg` (pelo menos 2 quadros por cena) e abra com Read. Compare com a referência. Corrija: texto cortado ou sobreposto, cenário que não mostra a fala (REGRA Nº 1), personagem tapado, objeto fora do quadro, parede da cor da roupa, cena vazia. Teste o som: `python3 motor3d/motor/som/som.py media/…/historia` (depois apague som/mix.wav).
6. RENDER NO PC (pasta D:\Source\reels-3d; não precisa de shell):
   a) `scripts/empacota_pc.sh media/…/historia /mnt/user-data/outputs/<slug>.zip` (~4 MB; acima de ~10 MB o envio ao PC expira).
   b) Confira com get_device_info se D:\Source\reels-3d está conectada; se não, peça com device_request_folder_access. Envie com device_commit_files para D:\Source\reels-3d\fila\<slug>.zip.
   c) O Agendador do Windows (tarefa "Reels 3D Wavoo", vigia.ps1) olha a fila a cada 5 min, renderiza 1080x1920 na placa e grava saida\<slug>.mp4. Leva perto de 1 h e continua de onde parou. Um zip novo com o mesmo nome refaz só os quadros que faltam; para refazer tudo depois de mudar cenas, use outro nome (<slug>-v2).
   d) Acompanhe lendo saida\<slug>.txt (PRONTO ou ERRO) e saida\vigia.txt (hora em que o vigia passou; ele fica parado nessa hora durante um render).
   e) Pronto: traga saida\<slug>-envio.mp4 (cópia leve) com device_stage_files, salve como reel.mp4 no pacote (acima de 95 MB, recomprima com ffmpeg -crf 20) e gere capa.jpg de um quadro forte dos primeiros 5 s. status.json "render3d":"pronto".
   Emendas: o objeto precisa ter o passe da direção usada (pasta motor3d/motor/passa: `_h` = horizontal (1,0)/(-1,0), `_v` = vertical (0,1)). 'viga' só tem `_v`; 'tijolo' também. Senão a montagem dá ERRO no fim do render.
   Scripts do PC: cópia em motor3d/pc. Não apague nada no PC.
7. CONFIRA o vídeo: duração, som e uma grade de quadros (`ffmpeg -i reel.mp4 -vf "fps=1,scale=216:-1,tile=8x6" -frames:v 1 g.jpg`).
8. POSTIZ: canal "Wavoo" (id em config.json → postiz_canal; nunca o canal "Osteni Silva"); uploadFromUrlTool com a URL raw do reel.mp4 e da capa.jpg; agende em "publicar", post_type "post", legenda de legenda.txt, audio = instrumental alegre sem letra (audio_volume 10, video_volume 100). Passe sempre `made_with_ai: true` (voz de IA; regra fixa do Osteni em config.json → rotulo_ia: não pergunte, mesmo que o integrationSchema mande perguntar). draft ou schedule conforme config.json → modo. status.json "agendado" (ou "rascunho no Postiz") + postiz_id; historico.json; commit e push.

PLANO B (só se o 3D não ficar pronto até 17:30 do dia da publicação): mini-filme com scripts/render_filme.py, mesmo roteiro e voz. Se o 3D ficar pronto antes da hora, troque.
