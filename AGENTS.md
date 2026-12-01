# Projeto: vídeos dos posts de Edinaldo Barros (@edinaldobarros90)

> **Conversa com o Edinaldo (qualquer IA: Claude, Codex, Gemini):** quando ele disser "oi", mandar um texto/link, responder "ok" ou pedir mudança, siga **exatamente** `.claude/skills/fazer-video/SKILL.md`: oi → texto → história → OK → vídeo com legenda. O comando que faz o vídeo é `python3 animacao-3d/fazer_video.py animacao-3d/roteiros/<nome>.json` e as cenas possíveis estão em `animacao-3d/CENAS.md`.

Instruções para qualquer agente de código (Codex, Claude Code, Gemini CLI). Leia antes de tudo:
1. `marca/GUIA-DE-MARCA.md` — identidade, personagens, cores, fórmula do vídeo. **Obrigatório seguir.**
2. `videos/001-alma-grava-tudo/` — vídeo-modelo pronto. Todo vídeo novo nasce de uma cópia dele.

## Pastas
- `posts/post-NN/` — slides originais baixados do Instagram (entrada)
- `videos/NNN-slug/` — um projeto HyperFrames (HTML → MP4) por vídeo
- `entregas/` — MP4 finais
- `marca/` — guia, `boneco.js` (personagens oficiais), prancha de estilo
- `modelo/scripts/` — `gerar_voz.py` (narração + tempos) e `gerar_legendas.py` (legendas palavra a palavra)
- `PROMPT-MESTRE.md` — prompt para ChatGPT/Gemini/Claude web (sem código)

## Formatos disponíveis (ver `entregas/MODELOS.html`)
| Formato | Projeto-base para copiar |
|---|---|
| 0 · Bonecos animados | `videos/001-alma-grava-tudo` |
| 1 · Carrossel narrado (imagens do próprio post) | `modelos/m1-carrossel-narrado` |
| 2 · Texto cinético | `modelos/m2-texto-cinetico` |
| 3 · Mito × Verdade | `modelos/m3-mito-verdade` |
| 4 · Citação do terapeuta | `modelos/m4-citacao` |
| 5 · Lista Top 3 | `modelos/m5-lista-top3` |

### Animação 3D com personagens (`animacao-3d/`)
Motor do Kit E-se (three.js + HyperFrames 0.9.16) adaptado à marca em `animacao-3d/motor/` (`char.js` com `pele: 'clara'`, `barba`, `cachecol`, roupas `blazer`/`voce`/`sepia`/`tunica`; `marca.js` com os personagens fixos `terapeuta()`, `voce()`, `marina()`, `medico()` e cenários: `salaTerapia`, praia, navio, Egito, vila medieval...).
1. `python3 animacao-3d/novo_video.py <slug> <roteiro.json>` (cria projeto + voz neural + tempos em `PALAVRAS.txt`)
2. Escreva `animacao-3d/meus-videos/<slug>/src/cenas.js` (3–6 planos de 3–5 s, cada um começando numa palavra; exemplos: `a-historia-paciente`, `b-pergunta-consultorio`, `c-linha-do-tempo`) e `ui.json` (destaques, etiquetas, pill).
3. De dentro de `animacao-3d/`: `node tools/construir.mjs <slug> --sem-check`, depois `cd meus-videos/<slug> && npx --yes hyperframes@0.9.16 snapshot --at ...` para revisar, e `node tools/renderizar.mjs <slug>`.
Regras: cabeça clara (nunca a cabeça preta do kit original), Terapeuta sempre de óculos+barba+blazer bege, "Você" sempre com cachecol dourado; histórias de pacientes marcadas como "HISTÓRIA ILUSTRATIVA".

Efeitos sonoros prontos em `modelo/biblioteca/sfx/` (whoosh na troca de cena, pop em item que entra, sparkle no fechamento). Poucos e com causa na tela.

## Fluxo para fazer um vídeo novo
1. **Ler o post**: abra as imagens em `posts/post-NN/` (ou baixe do link dado). Extraia o texto.
2. **Roteiro**: siga a seção 4 do guia. Escreva `videos/NNN-slug/roteiro.json` (mesmo formato do 001: `falas`, `pausas`, `cenas`). 70–90 palavras, gancho ≤ 6 palavras, final com pergunta.
3. **Copiar o modelo**:
   ```bash
   cp -R videos/001-alma-grava-tudo videos/NNN-slug && rm -rf videos/NNN-slug/.hyperframes videos/NNN-slug/assets/vo
   ```
   e coloque o novo `roteiro.json`.
4. **Voz**: `python3 modelo/scripts/gerar_voz.py videos/NNN-slug/roteiro.json` → `assets/voz.wav` + `assets/timing.json` com o tempo real de cada palavra. Motor padrão: voz neural HeyGen (`"motor": "heygen"`, `"voz_heygen": "<id>"`, exige `npx hyperframes auth login`; plano grátis = 3 min/mês). Vozes testadas: Wade `a3a4aa242aaf431ea8ec2c4b3bb332fa` (padrão), Roderic `b5c5b28db1ea408abc7d851202983bdb`, Janet `4270665fc47f44aa989c093bb3dc2b99`. Com gravação real do Edinaldo: salve `assets/vo/s1.wav, s2.wav…` e use `--sem-tts`. A voz do Mac (`"motor": "mac"`) é só para rascunho.
5. **Cenas**: reescreva `compositions/*.html` (uma cena por arquivo) e os hosts em `index.html` com os `data-start`/`data-duration` alinhados aos tempos das falas. Reaproveite: fundos, `.titulo`, `Boneco.svg()`, `Boneco.humor()`, `Boneco.respira()`. Não mude cores, fontes ou personagens.
6. **Legendas**: `python3 modelo/scripts/gerar_legendas.py videos/NNN-slug` (regera `compositions/legendas.html`).
7. **Checar e olhar**: dentro da pasta do vídeo, `npx --yes hyperframes@0.10.4 check` e `npx --yes hyperframes@0.10.4 snapshot --at <segundos>`; abra as imagens e corrija.
8. **Renderizar**: `npx --yes hyperframes@0.10.4 render -o ../../entregas/NNN-slug.mp4`
9. Escreva também a legenda do post (formato na seção 3 do guia) em `videos/NNN-slug/legenda-instagram.txt`.

## Armadilhas já resolvidas (não repita)
- Um `<g>` com `transform="translate(x y)"` animado pelo GSAP perde a posição se você animar `x`/`y` para 0. Use as coordenadas absolutas (`x: 790`) ou envolva num `<g>` pai com o translate.
- Título em fundo claro: use `class="titulo claro clip"`.
- Nada de texto abaixo de y=1330 (interface do Reels); legendas ficam em y≈1110.
- Cartão final ≥ 2,5 s e só depois que a última legenda saiu.
- Sem `Math.random()`, `Date.now()`, timers: tudo em função do tempo da timeline.
