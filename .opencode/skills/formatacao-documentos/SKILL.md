---
name: formatacao-documentos
description: Regras de formatação, organização e leitura dos relatórios do repositório visto-trabalho-europa (português, tabelas, espaçamento, tradução de termos, grades curriculares). Use sempre que for criar ou revisar seções do relatório.
---

# Formatação e organização do relatório

## Idioma e estilo
- Todo o texto em **português do Brasil**. Termos oficiais estrangeiros ficam entre parênteses na primeira ocorrência.
- **Nunca** usar travessão (`—`) nem linhas separadoras (`---`). Use `:` ou `,` no lugar do travessão.
- **Código limpo**: nenhum comentário interno e nenhuma docstring informativa nos bots. O código deve ser autoexplicativo por nomes claros de funções e variáveis.

## Tradução obrigatória
- Curso, programa, vaga, disciplina ou entidade com nome em outro idioma exige coluna ou campo paralelo em português (`cargo_pt`, `curso_pt`, `nome`).
- Disciplinas aparecem como `nome original (tradução)`.
- Use `bots/traducao.py` (dicionário do projeto) para manter a tradução consistente em todo o relatório.

## Tabelas
- Máximo de 6 colunas em retrato; acima disso a seção vira paisagem automaticamente.
- Ordem das colunas: identidade (país, universidade) > classificação > dados > fonte.
- Tabela com mais de 12 linhas deve ter resumo antes (frase curta dizendo o que a tabela mostra e o critério de ordenação).
- Células longas: quebrar em linhas separadas, não em parágrafo único.

## Espaçamento e leitura
- Um parágrafo por ideia; no máximo 4 linhas por parágrafo.
- Linha em branco entre parágrafo e lista, entre lista e tabela, e entre tabela e texto.
- Listas numeradas para etapas de processo; listas com marcador para documentos e requisitos.
- Títulos de subseção sempre precedidos de linha em branco.

## Grades curriculares
- Uma tabela por ano com colunas `Disciplina | Créditos | Tipo`.
- Resumo do curso antes (nome, sigla, duração, carga total, centro).
- Totais de ECTS conferidos com o plano oficial.

## Verificação
- Toda URL citada deve responder HTTP 200; links fora disso são removidos (nunca listados como inacessíveis).
- Número de páginas não é restrição: pode aumentar.