# Catálogo de cenas — Memória da Alma

Cada cena dura de 2 a 6 s e começa na primeira palavra da fala indicada no roteiro. A mesma cena pode ser usada mais de uma vez. Opções vão em `"opcoes"`.

Opção comum: `"prot": "mulher"` (Marina, cabelo longo, blusa azul) ou `"prot": "homem"` (o "Você", moletom azul-marinho e cachecol dourado). `"tempos": {...}` muda em que segundo da cena acontece a ação.

## Modelo A — História de paciente (sempre com etiqueta "HISTÓRIA ILUSTRATIVA" na 1ª cena)
| cena | O que aparece | Bom para a fala que diz… | tempos |
|---|---|---|---|
| `praia_medo` | Praia ao entardecer, protagonista longe da água, se encolhe de medo | o problema / o medo / o sintoma | `medo` |
| `consultorio_medico` | Médico de jaleco com prancheta "EXAMES ✓ NORMAL"; protagonista triste encolhe os ombros | "fez exames", "nada explicava", médicos | `nada` · opção `prancheta: ["Sangue","Coração","Imagem"]` |
| `sala_regressao` | Sala de terapia índigo; protagonista deitado(a) no divã fecha os olhos; o Terapeuta ao lado; memórias douradas sobem; clarão no fim | "na terapia", "fechou os olhos", "lembrou" | `fecha` |
| `navio_tempestade` | Lembrança em tons frios: convés de navio, chuva, mar bravo, relâmpago | a lembrança de vida passada / trauma / perigo | `raio` |
| `praia_feliz` | Praia de dia, protagonista entra no mar e comemora | a transformação / "hoje ela…" | — |

## Modelo B — Pergunta no consultório (o Terapeuta é o protagonista)
| cena | O que aparece | Bom para | tempos / opções |
|---|---|---|---|
| `pergunta` | O "Você" chega e levanta a mão; balão com "?" sobre a cabeça; Terapeuta na mesa | a pergunta do paciente/seguidor | `balao` · `simbolo: "?"` · `prot` |
| `porta_luz` | Terapeuta (balança a cabeça "não"), aponta e a porta de luz se abre | a resposta / "não", "é só a porta…" | `abre` · `nega: false` se não for negação |
| `caminho_origem` | Os dois caminham num corredor de memórias até uma luz | explicação do processo / "encontrar a origem" | — |
| `chamada_comentarios` | Terapeuta acena, balão "..." dourado | chamada final para comentar / mandar pergunta | — |

## Modelo C — Linha do tempo da alma (o cachecol dourado mostra que é a mesma alma)
| cena | O que aparece | etiqueta sugerida |
|---|---|---|
| `egito` | Deserto ao entardecer, pirâmides, palmeiras; caminha de túnica | EGITO ANTIGO |
| `medieval` | Rua de pedra à noite, casas de enxaimel e tochas | IDADE MÉDIA |
| `guerra` | Cidade em sépia, escombros e fumaça; expressão triste | SÉCULO XX |
| `hoje_memorias` | Consultório hoje; o Você e o Terapeuta; quadros das épocas giram no alto | HOJE |
| `janela_pergunta` | Close pensativo na janela, cidade à noite | — (use `pill` "COMENTA AQUI") |

## Limite e partes
Cada vídeo: **no máximo 29 s (≈ 55 palavras, 4 a 6 falas, 3 a 5 cenas)**. Texto maior vira partes (`"parte": {"n": 1, "de": 3}`).

## Misturar modelos
Pode misturar cenas de modelos diferentes na mesma história (ex.: `pergunta` → `sala_regressao` → `egito` → `chamada_comentarios`). Mantenha 3 a 5 cenas por vídeo (máx. 29 s).
