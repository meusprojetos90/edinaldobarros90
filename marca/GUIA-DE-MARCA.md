# Guia de Marca — Edinaldo Barros · "Memória da Alma"

> Fonte única da verdade. Todo vídeo, em qualquer IA (Claude, ChatGPT, Codex, Gemini), segue este guia.
> Prancha visual: `marca/referencia-visual/PRANCHA-ESTILO.jpg` · Vídeo-modelo: `entregas/001-alma-grava-tudo.mp4`

## 1. O que o perfil é hoje (análise de @edinaldobarros90, dez/2026)

| Ponto | Observação |
|---|---|
| Tema | Terapia de Regressão de Memória e Vidas Passadas (TRMVP): disciplinas, EQM, fragmentos de alma, limpeza de campo energético, vida antes do nascimento, crianças que lembram vidas passadas. |
| Formato | Carrosséis quadrados (1080×1080), 2+ slides, **texto longo** sobre imagem gerada por IA. Sem vídeo. |
| Voz | Professor/pesquisador: "nesta edição discorreremos…", "trataremos de cada disciplina". Séria, didática, em série ("na publicação passada…"). |
| Visual | **Inconsistente**: cada post tem fonte, cor e layout diferentes (serifada creme, roxo, cinza, bege, azul neon, verde). Não dá para reconhecer o perfil de longe. |
| Engajamento | 2–3 curtidas por post. Texto denso não para o polegar no feed. |

**Diagnóstico:** o conteúdo é rico e original; o que falta é (1) **um gancho em 1 segundo**, (2) **formato vídeo vertical** e (3) **uma identidade que se repete**. A referência (@palitocurioso.oficial, 1,2 mil curtidas) mostra o caminho: bonequinho carismático, cenas curtas, legenda grande palavra por palavra, pergunta no final.

> A referência inspira o *formato*. Nossos personagens, cores e cenários são **próprios** — não copiamos o boneco, nome ou arte do Palito Curioso.

## 2. Identidade

- **Nome da série:** *Memória da Alma* (assinatura: **Edinaldo Barros · Terapia de Regressão**)
- **Promessa:** "Curiosidades sobre a alma e a memória, explicadas em 30 segundos."
- **Tom:** acolhedor, curioso, sem jargão. Fala com "você". Uma ideia por vídeo. Termina com pergunta.

### Personagens (sempre os mesmos — código em `marca/boneco.js`)
| Personagem | Aparência fixa | Papel |
|---|---|---|
| **Você** | Cabeça redonda branca, traço preto grosso, corpo palito, **cachecol dourado** | O espectador: sente, pergunta, descobre |
| **O Terapeuta** (Edinaldo) | Mesma base + **óculos redondos, barba curta castanha, cabelo nas laterais, blazer bege com camisa clara** | Explica, acolhe, aponta o caminho |

Humores disponíveis: `neutro, curioso, triste, surpreso, feliz, pensativo, sereno`. Troca de humor sempre com "take" (amassa → muda rosto → assenta).

### Paleta
| Token | Hex | Uso |
|---|---|---|
| noite | `#16193A` | Fundo principal, contorno das letras |
| índigo | `#2A2F66` | Fundos (gradiente radial) |
| lavanda | `#8C7BC4` | Brilhos espirituais, detalhes |
| ouro | `#E0A63F` | Cachecol, alma, destaques |
| âmbar | `#F5C870` | Títulos, palavra falada na legenda |
| creme | `#FBF3E2` | Legendas, cartões |
| parede | `#EDD3A0` | Cenas "do mundo real" (consultório, sala) |
| tinta | `#1D1A2B` | Traço dos bonecos |

Regra: **cenas da alma/memória = noite + dourado**; **cenas do mundo físico = parede quente + madeira**.

### Tipografia
- **Títulos de cena:** Playfair Display 900, MAIÚSCULAS, âmbar com contorno noite 14px (em fundo claro: noite sem contorno).
- **Legendas:** Montserrat 900, MAIÚSCULAS, creme com contorno noite; **palavra falada acende em âmbar**. 1–3 palavras por vez.

## 3. Formato do vídeo (fórmula fixa)

| Item | Padrão |
|---|---|
| Tamanho | 1080×1920 (9:16), 30 fps, 25–40 s |
| Estrutura | **Gancho (0–4 s)** → **Explicação em 3–5 cenas de 2–6 s** → **Prova/número** → **Pergunta + CTA** → **Cartão de assinatura (2,5 s)** |
| Quadro 0 | Título-gancho já na tela + personagem. Nunca preto, nunca logo. |
| Título por cena | 1–4 palavras no topo (y ≈ 300px) |
| Legenda | Faixa y ≈ 1110px; nada de texto abaixo de 1330px (interface do Reels) |
| Narração | Voz do Edinaldo (ideal) ou TTS pt-BR. A voz é o relógio: cada ação cai na palavra. |
| Final | Pergunta pessoal ("E você…?") + "Me conta nos comentários" + cartão com @edinaldobarros90 |
| Legenda do post | 1 linha-gancho + 2–3 linhas + pergunta + 5 hashtags (#regressaodememoria #vidaspassadas #terapia #alma #autoconhecimento) |

## 4. Transformar um carrossel em roteiro
1. Ache **a frase mais surpreendente** do post → vira o gancho (máx. 6 palavras).
2. Corte o texto para **70–90 palavras faladas** (≈30 s). Linguagem de conversa, frases curtas.
3. Uma imagem mental por frase → uma cena.
4. Um número ou fato concreto vira cena de "prova".
5. Feche com pergunta que a pessoa responde sobre a própria vida.
6. Cuidado com promessa de cura: diga "pode estar ligada", "a terapia investiga", nunca "cura garantida".
