# Memória da Alma — vídeos dos posts de Edinaldo Barros

**Vídeo-modelo pronto:** [entregas/001-alma-grava-tudo.mp4](entregas/001-alma-grava-tudo.mp4) (34 s, 1080×1920, feito a partir do post de 30/set sobre doenças emocionais)

## O Painel
Duplo clique em **Abrir o Painel** (`.command` no Mac, `.bat` no Windows). Nele estão os roteiros do livro (ler, editar, aprovar, excluir), o botão **Gerar vídeo**, a escolha da voz e do idioma (Português ou Español) e os vídeos prontos. Para criar um vídeo de um texto novo, converse com o Claude: diga **oi**.

## O que tem aqui
| Arquivo | Para quê |
|---|---|
| [marca/GUIA-DE-MARCA.md](marca/GUIA-DE-MARCA.md) | Análise do Instagram + identidade fixa (personagens, cores, fontes, fórmula do vídeo) |
| [marca/referencia-visual/PRANCHA-ESTILO.jpg](marca/referencia-visual/PRANCHA-ESTILO.jpg) | Prancha com 8 quadros do estilo, para anexar em qualquer IA |
| [marca/boneco.js](marca/boneco.js) | Os dois personagens oficiais ("Você" e "O Terapeuta") em código |
| [PROMPT-MESTRE.md](PROMPT-MESTRE.md) | Prompt para **ChatGPT, Gemini e Claude.ai** (roteiro + cenas + prompts de imagem + legenda) |
| [AGENTS.md](AGENTS.md) | Passo a passo para **Codex** (e qualquer agente) gerar o MP4 completo |
| [CLAUDE.md](CLAUDE.md) · `.claude/skills/video-do-post` | **Claude Code**: digite `/video-do-post` + link do post |
| [GEMINI.md](GEMINI.md) | **Gemini CLI** |
| `videos/001-alma-grava-tudo/` | Projeto editável do vídeo-modelo (roteiro, cenas, voz, legendas) |
| `posts/` | Slides originais dos 2 posts enviados |

## Fazer o próximo vídeo
- **Claude Code** (nesta pasta): `/video-do-post https://www.instagram.com/p/...`
- **Codex** (`codex` nesta pasta) ou **Gemini CLI** (`gemini` nesta pasta): "Faça o vídeo deste post seguindo o AGENTS.md: <link ou texto>"
- **ChatGPT / Gemini / Claude.ai (web)**: crie um GPT/Gem/Projeto com o PROMPT-MESTRE, gere roteiro e imagens, monte no CapCut.

## Para melhorar
- **Voz:** a do vídeo-modelo é a voz sintética do Mac (protótipo). O ideal é o próprio Edinaldo gravar as 8 falas do `roteiro.json` no celular → `assets/vo/s1.wav…` → `gerar_voz.py --sem-tts`.
- **Música:** o vídeo não tem trilha. Adicione uma trilha calma (~70 bpm) bem baixa no CapCut ou no app de edição.
