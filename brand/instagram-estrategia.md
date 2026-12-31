# Estratégia Instagram — @wavoo.ai

## Objetivo
1. Atrair leads de PMEs que vendem pelo WhatsApp e levá-los a contratar um plano (Grow, Scale ou Elite). Não existe mais plano gratuito (31/12/2026).
2. Construir comunidade em torno do ecossistema (clientes, parceiros/indicadores, agências, fundadores).

## O que o algoritmo premia (Mosseri, 2025–2026)
- Tempo de visualização (Reels: segurar os 3 primeiros segundos e a retenção até o fim).
- Envios por DM / alcance — o sinal mais forte para chegar a não seguidores. Todo post precisa de um motivo para ser enviado ("manda pro seu sócio que…").
- Curtidas e salvamentos / alcance. Checklists e templates geram salvamento.
- Conteúdo original. Nada de repost ou marca d'água de outra rede.

## Cadência diária (2 a 5 publicações/dia contando Stories)
| Dia | Feed | Stories |
|---|---|---|
| Seg | Carrossel ATRAIR (12h) + **Reel 3D** (18h30) | 2 |
| Ter | **Reel 3D** (18h30) | 2 |
| Qua | Carrossel SUPORTE do blog (12h) + **Reel 3D** (18h30) | 2–3 |
| Qui | **Reel 3D LABORATÓRIO** (gancho/história nova) (18h30) | 2 |
| Sex | Carrossel CONVERTER (12h) + **Reel 3D** (18h30) | 2–3 |
| Sáb | **Reel 3D** (18h30) | 2 |
| Dom | **Reel 3D** (18h30) | 1–2 |
Regra desde 25/12/2026 (Osteni): 1 reel 3D por dia (padrão Seu Joel, brand/reel-3d.md) + 3 carrosséis por semana. Nos dias de carrossel são 2 feeds (12h e 18h30), exceção aprovada à regra v2 de 1 feed por dia. Post único de terça sai da programação.

## Pilares
- ATRAIR (40%): dores de quem vende pelo WhatsApp. Lead esquecido, demora na primeira resposta, vendedor que sai e leva o histórico, follow-up que ninguém faz, atendimento fora do horário, mensagens espalhadas em vários celulares.
- PROVAR (20%): o produto funcionando. Tela do Kanban, cadência de retomada, Nexus IA sugerindo resposta, inbox com 12 canais. Só o que existe.
- SUPORTE (15%): como fazer no WavooAI, boas práticas, templates de mensagem.
- COMUNIDADE (15%): bastidores do time, perguntas para a audiência, destaques de parceiros, "o que vocês querem que a gente construa?", ponte com o perfil @ostenisilva.
- CONVERTER (10%): garantia de 15 dias, comparação de planos, programa de indicação, implantação assistida.

## Formatos
- Carrossel 1080x1350, 6–9 slides: capa com gancho → problema → virada → passos/lista → prova/produto → CTA. Último slide pede envio ou palavra-chave.
- Post único 1080x1350: frase forte, dado verificável ou meme de rotina comercial.
- Story 1080x1920: pergunta aberta com "responde esse story", bastidor, dica, "novo post no feed" (repost), contagem/novidade.
- REGRA DE STICKER (desde 15/11/2026): a API da Meta NÃO publica stickers interativos (caixa de pergunta, enquete, quiz, link, contagem). NUNCA desenhar uma caixinha, enquete ou botão falso na arte: parece golpe e tira a credibilidade.
  - Story automático (Postiz): sem nada que pareça clicável. Interação pela barra de resposta nativa, mas no tom certo (ver "Stories: tom e tipos").
  - Story com sticker real: só se o Osteni for postar pelo app. Gere a arte LIMPA (fundo + pergunta, com espaço vazio de ~600 px no meio para o sticker), envie com SendUserFile, NÃO agende no Postiz e diga no relatório qual sticker e texto colocar.
- Reel 1080x1920: formato escolhido pelo rodízio da seção "Formatos de reel".

## Carrossel com imagens IA (toda quinta, mínimo 1x/semana)
Referência de formato: @lemoncaps.br (posts de 08/11 e 12/11/2026) — foto cinematográfica em tela cheia, degradê escuro embaixo, título grande em caixa alta, frase de apoio com destaque colorido, numeração 01/07 no topo e seta.
- Linhas de história: (1) caso de grande empresa com lição para PME (fato verificado, fonte na legenda; o nome da empresa vai no texto, NUNCA logo ou produto da marca na imagem); (2) cena do dia a dia de quem vende pelo WhatsApp (balcão de loja, recepção de clínica, celular vibrando à noite, vendedor com 3 celulares); (3) "antes e depois" do atendimento.
- 5–8 slides: 3–5 com foto IA + 1–2 só texto/produto + CTA. Imagens retrato, mesma luz e paleta em todo o carrossel.
- Prompt de imagem: descreva cena, ambiente, enquadramento e luz; nada de texto, logotipos, marcas ou pessoas reais conhecidas; deixe o terço inferior mais limpo para o texto. O estilo base é somado automaticamente.
- O Instagram pode marcar a postagem com "Info de IA" (metadados das imagens geradas). É esperado.

## Regras visuais (todo post de feed)
Post "só texto em fundo azul" não para o dedo. Em TODO carrossel/post:
- Capa com foto IA em tela cheia + título curto em caixa alta + `==marca-texto==` na palavra-chave do gancho + `selo` (adesivo amarelo inclinado com 2–4 palavras: "Salve antes de assinar", "\"Vou ver e te falo\"").
- 2 a 4 slides com foto IA ao longo do carrossel (a cada 2–3 slides), incluindo o CTA final. Os demais alternam escuro/claro.
- Pelo menos 1 elemento "de celular" que o lead reconhece: conversa (layout chat) ou `notificacoes` sobre a foto.
- Títulos com no máximo ~8 palavras; o resto vai no texto de apoio.
- Imagens: 4 por carrossel via `imagens.json` (GitHub Actions). Ver pessoas comuns em lojas, clínicas, escritórios, sofá à noite; mesma luz/paleta no carrossel; mesmo personagem quando a história continua.

## Áudio (regras)
- Voz de narração padrão: Gemini TTS, voz Charon (grátis), acelerada 1,12x, sem pausas, com trilha baixa por baixo e volume final -15 LUFS. Instruções de estilo: criador de conteúdo jovem, energia alta, entonação variada, nada de locutor.
- Pronúncia da marca (regra do Osteni, 23/12/2026): o "ai" de "@wavoo.ai" é falado SEMPRE igual ao de "WavooAI". No `narracao.json`, nunca escreva "ponto a i" nem "wavoo.ai": escreva "WavooAI" (ex.: "Segue o WavooAI"). Na tela e na legenda continua "@wavoo.ai".
- Som em alta via API (Postiz, configuração "audio"): só funciona em REEL. Carrossel e story não aceitam música pela API da Meta.
- Carrossel com música: publicar a versão "carrossel em vídeo" (slides animados como reel, com som em alta) OU deixar o carrossel como rascunho para o Osteni postar pelo app e escolher a música.
- Story com som: story em vídeo com áudio próprio (voz Charon e/ou trilha) embutido no arquivo.

## Reel padrão desde 25/12/2026: HISTÓRIA ANIMADA 3D
Todos os reels seguem o padrão do reel de teste do Seu Joel (24/12/2026), feito com a skill historias-em-codigo e renderizado no PC do Osteni (RTX 4050), nunca no GitHub: regras, pacote e fluxo em brand/reel-3d.md. O rodízio agora é de HISTÓRIA, SEGMENTO, PERSONAGEM e GANCHO (nunca o mesmo segmento ou dor em reels seguidos), não de formato. Os formatos abaixo ficam para carrossel/post e para o plano B do reel (mini-filme na nuvem). O laboratório de quinta vira teste de gancho/história dentro do padrão 3D.

## Formatos (rodízio para carrossel/post; reel só como plano B)
Diagnóstico: de 15/11 a 03/12 todos os reels saíram no mesmo molde ("Você não perde X por Y / Perde porque…" + telas do WavooAI), só trocando o público. Resultado: alcance perto de zero. Regra agora:
- NUNCA o mesmo formato em dois reels seguidos. Cada formato no máximo 1x por semana (o reel narrado com telas no máximo 1x a cada 2 semanas).
- Gancho também roda. Tipos: cena com horário ("18h. Você tranca a loja…"), POV ("POV: você vende pelo WhatsApp e…"), pergunta direta, número com fonte, frase polêmica/opinião, "ninguém te conta que…", desafio/teste ("Responde em 5 s:"), manchete do dia. Proibido repetir o mesmo tipo de gancho em reels seguidos e proibido as aberturas já gastas: "Você não perde venda por…", "Sua empresa não perde…", "O problema não é falta de…".
- Registre em historico.json: `formato_reel`, `tipo_gancho` e, no laboratório, `experimento` (hipótese em 1 linha).
Os formatos valem para TODO o feed, não só reels: cada um tem versão em carrossel ou post único (ex.: POV vira carrossel de 4–6 fotos com a mesma piada; lista do especialista vira carrossel para salvar; número-choque vira post único; mini-filme vira carrossel cinematográfico; manchete do dia vira post com a manchete recriada). Carrossel e post também rodam: não repetir o mesmo formato de carrossel em dias seguidos.
Referência principal: o que viraliza organicamente; anúncio pago é sinal secundário.
Formatos disponíveis (script entre parênteses):
1. MINI-FILME (render_filme.py): 25–35 s, 6–8 fotos IA cinematográficas em sequência com movimento de câmera, grão e cor de cinema, narração em 2ª pessoa com o tempo como fio (horários que avançam), legenda grande embaixo, cartela final com a marca. Ref.: @papo_ai, reel 01/12/2026. Exemplo: media/2026-12-08/filme-dezembro/.
2. CHAT AO VIVO (render_narrado.py, cenas `chat` em sequência): só a conversa de WhatsApp se desenrolando, com som de mensagem, e uma virada no fim (o cliente desiste, ou volta porque o follow-up chegou). Pouca ou nenhuma narração; quem assiste lê.
3. POV / HUMOR DE ROTINA (render.py cenas de texto + foto IA, sem voz): situação que o dono de PME reconhece e quer mandar pro sócio. Som em alta forte, 7–12 s, loop.
4. LISTA RELÂMPAGO (render.py, sem voz): "3 coisas que…" com 1 item por segundo e texto enorme, pede salvar. Som em alta.
5. ANTES x DEPOIS em tela dividida (render_narrado.py/render.py `comparacao`): caos de 3 celulares vs caixa única. Sem voz ou com 2–3 frases.
6. MANCHETE DO DIA (render.py com print/manchete recriada + narração): notícia real da semana sobre WhatsApp/Meta/IA/consumo e "o que muda pra quem vende no WhatsApp". Fonte obrigatória (WebSearch/WebFetch, link na legenda). No @papo_ai, posts de notícia foram os de maior curtida.
7. HISTÓRIA ANIMADA EM CAPÍTULOS (render_caso.py): ver seção própria.
8. REEL NARRADO COM TELAS (render_narrado.py): ver seção própria. Só a cada 2 semanas.
9. FUNDADOR (gravado pelo Osteni a partir dos roteiros do @ostenisilva): opinião de 20–40 s; o agente só sugere a pauta no relatório.
10. LISTA DO ESPECIALISTA (render.py/render_filme.py sem voz): "5 erros que…" / "o que vemos em quem organiza o WhatsApp", 1 item por tela, texto enorme, pede salvar. Nunca inventar número de implantações/clientes. Ref.: parceiros Kommo (Biblioteca da Meta).
11. NÚMERO-CHOQUE EM PERGUNTA: abre com um número verificável em forma de pergunta ("Quantos clientes você perdeu ontem sem ver?" / dado com fonte) e mostra a conta. Ref.: Comunidade Kommo.
12. DEPOIMENTO REAL: só com cliente real que autorizou (vídeo dele ou print autorizado). O agente nunca cria depoimento; só sugere no relatório.
13. DEMO DE UM FLUXO: uma ação real do WavooAI do começo ao fim em tela (ex.: lead do anúncio vira card e recebe o follow-up), com frase-resultado de até 6 palavras no topo. Ref.: ClickMassa + Asaas.
14. QUADRO NÃO x SIM: tabela "❌ Não fale / ✅ Fale" com frases de WhatsApp lado a lado (render.py `comparacao` em carrossel/post; em reel, linhas entrando uma a uma). Frases sempre nossas.
15. MENSAGENS PRONTAS: o gancho diz "manda essas 3 mensagens"; as mensagens aparecem em balões (carrossel) ou ficam na legenda (reel com gancho curto). Pede salvar.
16. ESTÉTICA CADERNO/PAPEL À MÃO (vale para qualquer formato): fundo de papel/caderno, fonte manuscrita (instale @fontsource/caveat via npm se faltar), riscos de caneta, ✓ e ✗ desenhados. Parece feito por gente.
Aprendizado da pesquisa orgânica de 04/12: no nicho, viraliza ajuda prática (frases, scripts, passo a passo) com cara de gente; produto entra no fim ou na legenda.
Modo sem voz do render_filme.py: `"sem_voz": true` no spec, `duracao` por cena, `topo` (texto fixo no alto, ex. "POV: …") e legenda inteira de uma vez; exemplo media/2026-12-04/pov-oi/.

## Laboratório semanal (toda quinta)
Objetivo: achar o padrão que viraliza. Toda quinta o reel é um EXPERIMENTO:
1. O experimento pode ser reel, carrossel ou post. Escolha um formato de brand/referencias.md ainda não testado (ou um formato novo visto em WebSearch "reels tendência" da semana) e escreva a hipótese em 1 linha (ex.: "cena cinematográfica com horário prende mais que tela de produto").
2. Produza adaptando FORMATO e RITMO, nunca assunto, frases ou arte da referência.
3. Publique como trial reel (Postiz settings `is_trial_reel: true`, `graduation_strategy: "SS_PERFORMANCE"`): o Instagram mostra primeiro para quem não segue e só leva ao perfil se performar. Ótimo para teste com perfil pequeno.
4. Registre `experimento` no historico.json. Quando o Osteni informar views/alcance, anote o resultado em referencias.md (seção "Resultados") e promova o formato vencedor no rodízio.

## Stories: tom e tipos (desde 04/12/2026)
Proibido o "comenta/responde 1 = X, 2 = Y, 3 = Z" e qualquer menu numerado: ninguém responde e soa robótico. Proibido também story de pergunta todo dia.
- Tom: conversa de gente, primeira pessoa, curto, como um dono falando com outro dono. Uma pergunta ABERTA e específica, no máximo 1 story de pergunta por dia e 3 por semana. Ex.: "Qual foi a mensagem mais estranha que um cliente já te mandou? 😂", "Qual horário seu WhatsApp mais lota?", "Me conta a pior desculpa que cliente já deu pra sumir."
- Tipos para variar (2–3 por dia, todos diferentes): bastidor real do produto ou do time (print de tela nova, "saindo do forno"), dica de 1 frase com print, opinião curta ("Opinião impopular: …"), repost do post/reel do dia com uma frase pessoal, micro-história em 2–3 stories seguidos, contagem para novidade/live, depoimento real (só se houver).
- Sticker real (enquete, caixinha, quiz) gera muito mais resposta: 1x por semana, gerar a arte limpa e mandar para o Osteni postar pelo app (ver REGRA DE STICKER).

## Reel narrado estilo anúncio (formato 8 do rodízio; no máximo a cada 2 semanas)
- 20–35 s, 6–8 cenas, uma frase falada por cena (≈ 8–14 palavras), voz Charon. Estrutura: gancho que contraria (0–2 s) → dor concreta (chat/notificações) → produto resolvendo em telas do WavooAI (caixa de entrada, funil, IA sugerindo, follow-up) → CTA com palavra-chave.
- Visual: fundo claro, telas do WavooAI animadas, tudo em movimento, legenda de 2–3 palavras no ritmo da fala com 1 palavra destacada. Só recursos reais.
- Gerar: narracao.json (falas) → push → Actions gera voz/cenaNN.mp3 → spec.json com as mesmas falas → `python3 scripts/render_narrado.py <spec>`. Exemplo: media/2026-11-15/reel-espera/.
- Publicar reel.mp4 (sem música) com som em alta do Postiz: audioSearch com q vazio, escolher instrumental animado, audio_volume 15, video_volume 100. reel-preview.mp4 (trilha sintética) só serve para revisão.

## Reel história animada (formato 7; sábado, alternando com o mini-filme)
Inspiração de FORMATO (não de assunto): @lemoncaps.br, reel de 13/11/2026 — infográfico animado em capítulos com barra de progresso no topo, 40–60 s.
- O assunto é sempre NOSSO: uma situação do dia a dia de quem vende pelo WhatsApp/Instagram, contada como uma história contínua com o MESMO personagem e o MESMO fio do começo ao fim (ex.: "a mensagem das 21h07" seguida até virar venda perdida). Nada de copiar o tema do exemplo nem contar a história de outra empresa só porque ela é famosa.
- Cada cena continua a anterior (horário que avança, a mesma conversa, a consequência). Teste: lendo só os textos na tela, em sequência, a história faz sentido.
- 4 capítulos com nomes da própria história (ex.: 21H07 → O SILÊNCIO → O NÚMERO → A SAÍDA): situação → o problema acontece → o dado que prova que não é azar → a mesma cena resolvida com o WavooAI + CTA.
- 7–9 cenas de 5–7 s: 3–4 cenas `foto` (imagem IA com zoom lento, hora grande, notificações de celular, frase com `==marca-texto==`) + cenas de dado (`numero`, `barras`) + `fluxo` com o WavooAI + `cta`.
- Dado com fonte verificada (WebSearch/WebFetch), na `nota` da cena e na legenda. Personagem é ilustrativo: nunca apresentar como cliente real. Nexus IA só Scale/Elite, com asterisco.
- Áudio: sem voz sintética. Na aprovação, trilha em alta (Postiz audioSearch) ou narração de `roteiro.md` gravada por cima.
- Gerar: `python3 scripts/render_caso.py media/AAAA-MM-DD/caso-<slug>/spec.json` → reel.mp4, capa.png, preview.png, roteiro.md. Exemplo: `media/2026-11-14/caso-mensagem-21h/spec.json`.

## Legendas
- Primeira linha = gancho (aparece antes do "mais", ~125 caracteres).
- Corpo curto, parágrafos de 1–2 linhas, emojis com moderação.
- CTA único: "Comenta WAVOO que eu te mando o acesso" / "Manda pra quem ainda controla venda no caderninho" / "Link na bio: escolha seu plano, com 15 dias de garantia".
- 3–5 hashtags de nicho no fim (#atendimentowhatsapp #crm #vendaspelowhatsapp #pequenasempresas #automacao). Nunca 30.

## Isca digital (desde 13/11/2026)
Guia PDF "Cliente sumiu?" (cadência de 4 toques + 20 mensagens), em materiais/guia-cliente-sumiu e no WordPress. Entrega 100% própria (N8N): comentário GUIA → Direct com botão "Sim, manda aí 🚀" → PDF; botões fixos no Direct do @wavoo.ai ("Quero o guia grátis 📘", "Quero conhecer o WavooAI"); quem digita GUIA no Direct também recebe. Use CTA "Comenta GUIA" em 1–2 posts por semana (carrosséis ATRAIR e SUPORTE) e no destaque "Comece aqui". Boas-vindas automáticas a novo seguidor não existem na API pública (só no beta da Meta com ManyChat).

## Palavra-chave nos comentários (captação)
Ativo desde 13/11/2026: comentário com AGENTE → N8N (flows.i10tecnologia.com.br, fluxo "Instagram @wavoo.ai — comentário com palavra-chave → Direct") manda a mensagem no Direct e responde no comentário "Te mandei no Direct". CTA preferido no feed: "Comenta AGENTE que eu te mando no Direct" (canal comentario no spec). Nova palavra só depois de criada no nó "Comentário tem palavra-chave?" do N8N e incluída em config.json.

Instagram é um canal do WavooAI (Direct e comentários). Usar palavras-chave fixas por campanha (WAVOO, KANBAN, FOLLOWUP, NEXUS) para a automação responder no Direct e criar o card no CRM. Só use a palavra-chave em post depois que a automação estiver ativa (ver config.json → keywords_ativas).

## Comunidade
- Responder todo comentário nas primeiras 2 horas (tarefa humana; o agente lembra no relatório).
- Toda semana: 1 story "qual sua maior dor no atendimento? responde aqui 👇" (barra de resposta nativa; ou caixinha real se o Osteni postar pelo app) — as respostas viram pauta.
- Mensal: destaque de cliente/parceiro, só com autorização e fatos reais.

## Banco de pautas (use antes de inventar tema; risque com [feito AAAA-MM-DD] ao usar)
Ideias adaptadas da observação de concorrentes (ex.: @neurochatbot, nov/2026). Nunca copiar texto, arte ou frase; fazer com gancho, história e visual próprios do WavooAI.
1. [feito 2026-11-17] "O problema não é falta de lead. É o que acontece depois que ele chega." Antes de pagar mais anúncio, veja quantos leads ficam sem resposta. (carrossel ou reel narrado)
2. [feito 2026-11-18] "5 números do atendimento que todo dono deveria olhar toda semana": tempo da 1ª resposta, conversas sem resposta, conversas por atendente, volume por canal, quantos voltaram depois do follow-up. Só citar no WavooAI os relatórios que existem na home.
3. [feito 2026-11-16] "O atendente saiu da empresa. Os clientes foram junto." Contatos e histórico no celular pessoal = carteira na mão de quem sai. Solução: número e histórico da empresa num só lugar. (reel narrado)
4. [feito 2026-11-19: "Vou ver e te aviso"] Frases do cliente que matam a venda, uma por post: "Vou ver e te aviso", "Tá caro", "Depois eu falo com você", "Vou pensar". Como responder + follow-up no dia certo. (série; reel ou carrossel)
5. [clínica feito 2026-11-24; prestador de serviço feito 2026-11-28; escola/curso feito 2026-12-01; loja feito 2026-12-03] Série por segmento, "Atendimento no WhatsApp para…": clínica (agenda e confirmação), loja (pedido e entrega), prestador de serviço (orçamento), escola/curso (matrícula). Um por semana.
6. [feito 2026-11-27] "Não é só juntar WhatsApp e Instagram": o que vem depois de centralizar (funil, follow-up, IA, relatórios, distribuição por equipe). Carrossel de recursos reais.
7. [feito 2026-11-17] "Quanto maior a equipe, mais o WhatsApp vira bagunça": 1 celular por atendente vs. caixa compartilhada com responsável por conversa.
8. Rosto do fundador (Osteni) em reels curtos de opinião, alternando com os sem rosto: aumenta confiança no produto.
O que NÃO repetir deles: legenda genérica, mesma legenda em posts diferentes, CTA só "agende uma demonstração", arte sem gancho. O engajamento deles é baixo apesar de 10 mil seguidores: vale a ideia, não a execução.


## Regras do agente v2 (07/12/2026) — ver brand/agente-prompt.md
- Meta da semana é conversão, não volume: quem nunca viu o perfil precisa entender em 5 segundos por que seguir @wavoo.ai. Se a peça não passa nesse teste, reescrever o gancho antes da arte.
- Tom: direto, confiante, "você", frases curtas, sem linguagem corporativa nem jargão de marketing; fale como quem atende loja todo dia.
- 1 ideia central e 1 CTA por peça (nunca seguir + salvar + comentar + enviar juntos). Em pelo menos 3 peças por semana o CTA é SEGUIR, com motivo concreto ("segue para receber a resposta pronta de amanhã"). Nos outros dias alternar salvar, enviar ou comentar, sempre com motivo.
- GUIA é recompensa de um post útil, nunca o tema do post. A DM do guia termina com uma pergunta que vira conversa.
- Proibido sugerir follow-back, troca de follows ou compra de seguidores.
- Fim de semana: medir por peça visitas ao perfil, novos seguidores, salvamentos e compartilhamentos (não só views). Formato sem salvamento, compartilhamento ou seguidor em 2 posts seguidos: trocar o gancho, não o tema.

## Aviso 2026-12-19: trial reel não suportado
O reel de laboratório de 17/12 (CORRIDA DE PLACAR) deu ERRO no Postiz: "This account doesn't support Trial Reels". Até a conta liberar o recurso, publicar o laboratório como reel normal (sem `is_trial_reel`/`graduation_strategy`) ou o Osteni posta como teste pelo app.
