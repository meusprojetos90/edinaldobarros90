---
name: baixar-atualizacao
description: Baixa a versão mais nova do projeto do GitHub (git pull) que o Edimar atualizou. Use quando o Edinaldo disser "baixar atualização", "atualizar", "atualiza o projeto", "o Edimar mandou atualização", "puxar".
---

# Baixar atualização

1. Rode: `python3 ferramentas/sincronizar.py atualizar`
   (ele guarda antes o que o Edinaldo fez neste computador, baixa a versão nova e reinstala o que precisar).
2. Responda em português simples:
   - "JÁ ATUALIZADO" → "✅ Você já está com a versão mais nova."
   - "ATUALIZADO" → "✅ Atualização baixada! O que mudou:" + as novidades em 1–4 itens curtos, sem termos técnicos.
   - "CONFLITO"/"ERRO" → "⚠️ Não consegui atualizar porque [motivo simples]. Nada foi perdido. Avise o Edimar." Nunca force nem apague nada.
3. Se a atualização mudou instruções (`CLAUDE.md`, skills), diga: "Para garantir, feche e abra esta conversa (nova sessão) antes do próximo vídeo."
