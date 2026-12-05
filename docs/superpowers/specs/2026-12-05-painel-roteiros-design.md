# Painel com banco de roteiros — desenho (aprovado em 05/12/2026)

**Por quê:** o Edinaldo (idoso, não programador) quer revisar, editar, aprovar, excluir e gerar vídeos num painel, a partir de ~80 roteiros do romance "Amor e Missão de Almas".

**Painel** (duplo clique): abas Para aprovar · Aprovados · Vídeos prontos · Lixeira · Modelos; busca e filtro por capítulo; Ler e editar (uma caixa por fala, aviso acima de 55 palavras); Aprovar; Gerar vídeo; Copiar para o Claude; Excluir (pergunta antes, vai para a Lixeira, recuperável). Título "Edinaldo Barros".

**Abordagens:** (A, escolhida) pequeno servidor local em Python (só biblioteca padrão) que grava as mudanças em arquivo e roda o `fazer_video.py`; (B) só página estática, descartada por não gerar por botão e perder edições.

**Dados:** um JSON por roteiro em `animacao-3d/banco/`, com `banco: {capitulo, status, excluido, mudou}`. Substitui a página estática `ASSISTIR.html`.

**Restrições:** código próprio; Mac e Windows; só 127.0.0.1; o livro não entra no projeto; sem promessa de cura; história de paciente real só com nomes e detalhes trocados.
