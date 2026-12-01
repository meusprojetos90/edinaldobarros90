---
name: salvar
description: Salva o projeto no GitHub (commit + push automático). Use quando o Edinaldo disser "salvar", "salva", "guardar", "salvar no github", e também automaticamente ao final de cada vídeo entregue pela skill fazer-video.
---

# Salvar no GitHub

1. Rode: `python3 ferramentas/sincronizar.py salvar "<resumo curto do que mudou, em português>"`
   (ex.: `"Vídeo: Medo de água (2 partes)"`). Sem resumo, ele usa data e hora.
2. Responda em 1 linha, simples:
   - "SALVO" → "✅ Salvo no GitHub."
   - "Nada novo" → "✅ Tudo já estava salvo."
   - "CONFLITO" ou "ERRO" → "⚠️ Não consegui salvar porque [motivo em palavras simples]. Nada foi perdido. Avise o Edimar." Não tente forçar (nunca `--force`, nunca apagar arquivos).
