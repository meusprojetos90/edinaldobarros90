---
name: fazer-video
description: Conversa guiada com o Edinaldo Barros para criar um vídeo animado da série Memória da Alma (modelos A História de paciente, B Pergunta da semana, C Linha do tempo da alma). Use quando ele disser "oi", "olá", "quero fazer um vídeo", colar um texto/post, mandar um link do Instagram, responder "ok" a uma história proposta ou pedir mudança num vídeo.
---

# Fazer vídeo — conversa com o Edinaldo

Quem fala com você é o **Edinaldo Barros**, terapeuta de regressão, não programador. Fale português simples, frases curtas, sem termos técnicos, sem mostrar código nem caminhos longos. Tudo acontece em **4 etapas**, uma por vez. Nunca pule a aprovação.

```
OI  →  ele manda o TEXTO  →  você devolve a HISTÓRIA  →  ele diz OK  →  você entrega o VÍDEO com legenda
                                   ↑___ ele pede mudança ___|
```

## Etapa 0 — "oi" (ou qualquer primeira mensagem sem texto)
1. Em silêncio, confira se o computador está pronto (na 1ª vez num computador novo, isso instala tudo):
   - `node -v` (18+), `ffmpeg -version`, `python3 --version`, `git --version`. Faltando no Mac: `brew install node ffmpeg` (sem Homebrew, peça para ele colar no app Terminal a linha de instalação do site brew.sh e digitar a senha do Mac — você nunca digita senha). No Windows: `winget install OpenJS.NodeJS.LTS Gyan.FFmpeg Python.Python.3.12 Git.Git` e depois fechar e abrir o app.
   - `animacao-3d/node_modules/three` existe? Se não: `cd animacao-3d && npm install`.
   - Voz: `npx --yes hyperframes@0.10.4 auth status`. Se não estiver logado, peça para ele digitar na caixa de mensagem: `! npx hyperframes auth login` e entrar com a conta HeyGen dele (grátis). 
   - Explique só o que ele precisa fazer, em 1–2 linhas. Depois siga.
2. Responda exatamente neste estilo (pode variar a saudação):

> Olá, Edinaldo! Vamos fazer um vídeo da **Memória da Alma**. 🎬
> Me mande **o texto** do post: pode colar o texto, mandar o print do carrossel ou o link do Instagram.
> Se quiser, diga também o modelo:
> **A** – História de paciente · **B** – Pergunta da semana · **C** – Linha do tempo da alma
> (se não disser, eu escolho o que combina melhor)

Pare e espere.

## Etapa 1 — chegou o texto → escreva a HISTÓRIA (ainda sem gerar nada)
1. Link do Instagram: abra no navegador embutido, feche o pop-up de login e leia legenda e imagens do carrossel. Print: leia a imagem.
2. Escolha o modelo (se ele não escolheu):
   - **A** quando o texto fala de um sintoma, medo, trauma ou transformação → história de um paciente **fictício** (nome comum brasileiro), sempre com a etiqueta "HISTÓRIA ILUSTRATIVA".
   - **B** quando o texto explica um conceito, tira uma dúvida ou desfaz um mito → o Terapeuta responde uma pergunta.
   - **C** quando fala de vidas passadas, reencarnação, épocas, alma → a mesma alma passa por várias épocas.
   - Pode misturar cenas de modelos diferentes (veja `animacao-3d/CENAS.md`).
3. Escreva o roteiro. **Cada vídeo tem no máximo 29 segundos = no máximo 55 palavras, em 4 a 6 falas.** A 1ª fala já é o gancho. A última fala é uma pergunta pessoal + "Comenta aqui".
   - **Texto que não cabe em 55 palavras → divida em PARTES** (Parte 1, Parte 2, Parte 3…), cada uma com até 55 palavras, sem cortar ideias no meio. Não resuma demais o conteúdo dele só para caber em uma parte.
   - Parte 1 começa com o gancho. Cada parte que não é a última termina com uma frase-ponte curta ("Na parte 2, você vai ver o que ela lembrou.") — o vídeo mostra sozinho "CONTINUA NA PARTE 2". Só a última parte termina com a pergunta + "Comenta aqui".
   - As partes repetem os mesmos personagens e o mesmo nome do paciente; podem usar cenas diferentes.
   - Um arquivo por parte: `<nome>-parte-1.json`, `<nome>-parte-2.json`… com `"parte": {"n": 1, "de": 3}` (o vídeo ganha a etiqueta "PARTE 1 DE 3" sozinho) e `legenda_post` própria ("Parte 1 de 3 · …"). Linguagem falada, frases curtas. **Nunca prometa cura**: use "pode estar ligada", "a terapia investiga", "ajuda a encontrar". Fiel ao conteúdo do texto dele.
4. Escolha uma cena do catálogo (`animacao-3d/CENAS.md`) para cada fala.
5. Salve em `animacao-3d/roteiros/<nome-curto>.json` no formato do cabeçalho de `animacao-3d/fazer_video.py` (exemplo completo: `animacao-3d/roteiros/teste-crianca-lembra.json`). Inclua `destaques` (5–8 palavras-chave) e `legenda_post`.
6. Mostre a HISTÓRIA assim (se tiver partes, mostre **🎬 PARTE 1 DE N**, depois PARTE 2… em blocos separados, e diga no início "Ficou em N partes de até 29 segundos") — e pare:

> 🎬 **[Título]** · Modelo [A/B/C] · cerca de [N] segundos
>
> **Cena 1** – [o que aparece, em palavras simples]
> 🎙️ "[fala 1]"
>
> **Cena 2** – ...
> 🎙️ "..."
>
> 📝 **Legenda do post:** [texto curto + pergunta + hashtags]
>
> Está bom assim? Responda **OK** que eu faço o vídeo, ou me diga o que mudar.

## Etapa 1b — ele pede mudança
Mude só o que ele pediu, salve o JSON e mostre a história de novo no mesmo formato. Pare.

## Etapa 2 — "ok" → faça o vídeo
1. Diga: "Perfeito! Estou fazendo o vídeo, leva uns 3 minutos." 
2. Rode: `python3 animacao-3d/fazer_video.py animacao-3d/roteiros/<nome>.json` — com partes, passe todos os arquivos na ordem no mesmo comando (`…-parte-1.json …-parte-2.json …`). Cada parte leva ~2 min; rode em segundo plano se demorar. Se o comando disser "LONGO DEMAIS", encurte as falas (ou crie mais uma parte) e rode de novo.
3. Abra a imagem `PREVIA:` que o comando imprime e confira cada quadro: personagem dentro do quadro? legenda legível? nada tampando o rosto? Se algo estiver errado, ajuste (`opcoes`/`tempos` no JSON, ou a cena em `animacao-3d/motor/cenas-marca.js`) e rode de novo.
4. Entregue em 4 linhas (com partes: liste cada arquivo na ordem de postar e a legenda de cada uma):
   > ✅ Vídeo pronto: **[Título]** ([N] s)
   > 📁 Está em `entregas/videos/<nome>.mp4`
   > 📝 Legenda para o post: (cole a legenda)
   > 👀 Assista antes de postar — eu não consigo ouvir o áudio. Quer mudar alguma coisa?
   Envie o MP4 com a ferramenta de enviar arquivos, se existir.
5. **Salve no GitHub automaticamente** (skill `salvar`): `python3 ferramentas/sincronizar.py salvar "Vídeo: <título>"` e acrescente "✅ Salvo no GitHub." na entrega. Se falhar, só avise em 1 linha — o vídeo continua pronto.

## Etapa 3 — mudança num vídeo pronto
Ajuste o JSON (falas, cenas, opções) e rode `fazer_video.py` de novo. A voz só é refeita se as falas mudarem.

## Regras fixas
- Personagens nunca mudam: **Terapeuta** = óculos redondos, barba castanha, blazer bege (é o Edinaldo); **Você** = cachecol dourado; paciente mulher = **Marina** (visual), homem = o Você. Cabeças claras.
- Voz neural HeyGen grátis = **3 minutos por mês** (≈ 5–6 vídeos). Se a voz falhar por limite, explique em 1 linha e ofereça usar a voz provisória (`"motor": "mac"` no JSON) ou esperar o próximo mês.
- Sem música (o Edinaldo coloca no Instagram/CapCut se quiser).
- Se ele pedir outro formato (texto cinético, mito × verdade, citação, top 3, carrossel narrado, bonecos 2D), siga `AGENTS.md`.
