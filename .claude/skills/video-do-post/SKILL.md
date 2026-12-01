---
name: video-do-post
description: Transforma um post (carrossel/link do Instagram ou texto) do Edinaldo Barros em vídeo vertical 9:16 no padrão da marca "Memória da Alma". Use quando pedirem "faz o vídeo deste post", colarem um link do Instagram dele ou um texto sobre regressão de memória/vidas passadas.
---

# Vídeo do post — padrão "Memória da Alma"

1. Leia `marca/GUIA-DE-MARCA.md` e `AGENTS.md` (raiz do projeto). Eles mandam.
2. Carregue a skill `hyperframes` antes de editar composições.
3. Entrada:
   - Link do Instagram → abra no navegador embutido, feche o pop-up de login, pegue as imagens do carrossel (`img[alt*="Edinaldo Barros"]` com largura 1080) e salve em `posts/post-NN/`. Leia as imagens.
   - Texto colado → use direto.
4. Próximo número livre em `videos/` → `NNN`. Slug curto do gancho.
5. Escreva `roteiro.json` (seção 4 do guia) e mostre ao usuário o roteiro em 6–8 linhas antes de animar, a menos que ele tenha pedido "sem paradas".
6. Siga os passos 3–9 do `AGENTS.md` (copiar modelo, voz, cenas, legendas, check, snapshot, render).
7. Entregue: caminho do MP4 em `entregas/`, a legenda do post, e diga que a voz é TTS de protótipo (trocar pela voz do Edinaldo com `--sem-tts`).
