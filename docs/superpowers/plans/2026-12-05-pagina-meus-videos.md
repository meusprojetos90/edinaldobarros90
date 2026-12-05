# Página "Meus vídeos" Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans.

**Goal:** página local onde o Edinaldo assiste os vídeos e copia a legenda.
**Architecture:** `ferramentas/pagina.py` lê `entregas/videos/` e os roteiros e escreve `entregas/ASSISTIR.html`.
**Tech Stack:** Python 3 (biblioteca padrão), ffmpeg/ffprobe.
**Spec:** docs/superpowers/specs/2026-12-05-pagina-meus-videos-design.md

## Global Constraints
Mac e Windows; sem dependências novas; português simples; nada copiado do Labs. Sem commit sem pedido do usuário.

## Review Focus
- Nenhum vídeo ainda: página abre com convite e os modelos.
- Título/legenda com aspas, `<`, `&`: aparecem como texto.
- Vídeo sem roteiro ou sem legenda: aparece mesmo assim.
- MP4 quebrado / sem ffprobe: sem duração, sem erro.
- Falha ao montar a página nunca derruba o vídeo pronto.

## Tasks
- [ ] 1. `ferramentas/test_pagina.py` (falha primeiro), depois `ferramentas/pagina.py`: `coletar(raiz: str) -> list[dict]` (slug, titulo, arquivo, legenda, duracao, data, parte), `montar(raiz: str) -> str`; CLI `--abrir`. Séries mais novas primeiro; partes em ordem 1..N.
- [ ] 2. Prévias leves dos modelos em `entregas/modelos-previa/{a,b,c}.mp4` (versionadas).
- [ ] 3. `fazer_video.py` monta e abre a página uma vez no fim (também com partes); atalhos `Ver meus videos.command` / `.bat`; menu e preferências (`marca/PREFERENCIAS.md`) na skill `fazer-video`; LEIA-ME.
- [ ] 4. `python3 -m unittest ferramentas/test_pagina.py` e conferir no navegador.
