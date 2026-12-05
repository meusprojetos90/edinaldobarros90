# Painel de roteiros Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans.

**Goal:** painel local para revisar, aprovar e gerar vídeos.
**Architecture:** `ferramentas/painel.py` (servidor 127.0.0.1) + `ferramentas/painel.html`; reaproveita `pagina.coletar`.
**Tech Stack:** Python 3 biblioteca padrão, HTML/JS puro.
**Spec:** docs/superpowers/specs/2026-12-05-painel-roteiros-design.md

## Global Constraints
Os do desenho. Sem commit sem pedido.

## Review Focus
- Site de fora tentando mandar comando ao painel: recusado (Host, cabeçalho X-Painel).
- Nome de arquivo malicioso (`../`): recusado.
- Segundo "Gerar" com um em andamento: recusado com aviso.
- Voz falha no meio: a próxima tentativa funciona.
- Texto acima de 55 palavras: salva, mas não aprova nem gera.

## Tasks
- [ ] 1. `ferramentas/test_painel.py` (falha primeiro) e `painel.py` + `painel.html`.
- [ ] 2. `fazer_video.py`: refazer voz após falha ou troca de motor; abrir o painel no fim.
- [ ] 3. 80 roteiros em `animacao-3d/banco/` com teste de validade.
- [ ] 4. Atalhos, skill, guias; conferir no navegador e gerar um vídeo pelo botão.
