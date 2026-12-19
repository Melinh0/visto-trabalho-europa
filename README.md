# 🇪🇺🇧🇷 Visto de Trabalho na Europa — Relatório Automatizado

Repositório com um pipeline de bots de pesquisa web e um relatório formal (ABNT) sobre como brasileiros conseguem visto de trabalho na Europa, com análise separada para as formações de **Ciência da Computação** e **Biotecnologia**.

## 📁 Estrutura do Projeto

```
visto-trabalho-europa/
├── bots/                          # Pipeline de coleta de dados
│   ├── config.py                  # Caminhos, fontes e lista de países-alvo
│   ├── utils.py                   # Helpers de I/O, HTTP e logging
│   ├── eurostat_bot.py            # DADOS OFICIAIS: salários mínimos, taxas e setoriais
│   ├── fontes_online_bot.py       # VAGAS REAIS: Arbetsförmedlingen, Remote OK, Jobicy, Remotive, Himalayas, Arbeitnow, We Work Remotely
│   ├── vagas_bot.py               # Base de referência de vagas (fallback por país)
│   ├── vistos_bot.py              # Rotas de visto e requisitos por país
│   ├── salarios_bot.py            # Salários de referência e faixas setoriais
│   ├── impostos_bot.py            # Tributação comparada
│   ├── plataformas_bot.py         # Plataformas de emprego e palavras-chave
│   ├── perfis_bot.py              # Perfis profissionais, empresas-alvo e adequação
│   ├── formacao_bot.py            # Análise independente de cada formação (curso, diploma, ENIC-NARIC)
│   ├── processo_visto_bot.py      # Etapas do processo de visto por país (fontes oficiais UE)
│   ├── novidades_2026_bot.py      # Dados e novidades referentes a 2026 (Eurostat, ETIAS, Blue Card)
│   ├── academico_bot.py           # Rota acadêmica: universidades, bolsas e trabalho de estudante
│   ├── bolsas_pos_bot.py          # Bolsas de pós-graduação em toda a Europa, modalidades e candidatura
│   ├── upv_bot.py                 # Admissão e transferência de curso na UPV (PDF oficial, prazos e taxas)
│   ├── transferencia_bot.py       # Transferência de curso e mudança de universidade (23 países)
│   ├── ingresso_graduados_bot.py  # Ingresso de graduados de outras áreas e visto de estudante
│   ├── carga_horaria_bot.py       # Carga horária (ECTS), limite de trabalho e salários de estudante
│   ├── cursos_stem_bot.py         # Graus e mestrados de Computação e Biotecnologia na UPV
│   ├── universidades_publicas_bot.py # Universidades públicas da Europa e calendários de editais
│   ├── verificar_links_bot.py     # Testa todos os links do relatório: apenas HTTP 200 permanece
│   ├── detalhes_vagas_bot.py       # Lê os anúncios e classifica a exigência de formação (diploma, técnica, estágio)
│   ├── traduzir_bot.py             # Traduz nomes de cursos, programas e cargos para português
│   ├── trabalho_remoto_bot.py      # Plataformas de microtarefas e freelance remoto (EUR, GBP, USD)
│   ├── baixo_orcamento_bot.py       # Comprovação de meios, custos fixos, moradia e rotas sem dinheiro
│   ├── cursos_gratuitos_bot.py      # Cursos gratuitos e de baixo custo para os dois perfis
│   ├── golpes_bot.py              # Red flags e verificação de URLs
│   ├── docx_builder.py            # Conversor Markdown -> DOCX (paginação, tabelas, links, preto)
│   ├── gerar_relatorio.py         # Sintetiza os dados em Markdown e DOCX
│   └── run_all.py                 # Orquestra todo o pipeline
├── data/raw/                      # Dados coletados em JSON (saída dos bots)
├── reports/                       # Relatórios finais (somente aqui)
│   ├── relatorio.md               # Relatório em Markdown (estrutura ABNT)
│   └── relatorio.docx             # Relatório em Word (estrutura ABNT)
├── requirements.txt               # Dependências (na raiz do projeto)
├── pyproject.toml                 # Metadados do projeto (compatível com uv sync)
└── README.md
```

## 🚀 Como Executar

Na raiz do projeto, com `pip`:

```bash
pip install -r requirements.txt
python bots/run_all.py
```

Ou com `uv` (recomendado):

```bash
uv sync
uv run python bots/run_all.py
```

O `pyproject.toml` fica na raiz e o projeto é marcado como não instalável
(`[tool.uv] package = false`), então `uv sync` apenas cria o ambiente virtual
com as dependências do pipeline.

O pipeline executa 26 etapas e ao final escreve:

- `reports/relatorio.md`
- `reports/relatorio.docx`

Os dados intermediários ficam em `data/raw/*.json` e são a base de todo o relatório.

## 🌐 Fontes Online Reais

| Fonte | Tipo | Dados obtidos |
|---|---|---|
| **Eurostat** (API oficial UE) | API JSON | Salários mínimos nacionais (`earn_mw_cur`, até 2026-S2), taxas efetivas de IR (`earn_nt_taxrate`, até 2025), salários medianos por setor NACE (`earn_ses_pub2n`, 2022) |
| **StepStone Alemanha** | Scraping HTML | ~700 vagas reais com cargo, empresa, cidade e resumo |
| **ITJobs.pt** | Scraping HTML | ~160 vagas reais de TI em Portugal, com empresa, cidade, modalidade e data |
| **StepStone Bélgica** | Scraping HTML | ~75 vagas reais com cargo, empresa e cidade |
| **Ticjob.es** | Scraping HTML | ~65 vagas reais de TI na Espanha, com empresa, região e data |
| **Arbetsförmedlingen** (agência pública sueca) | API JSON | ~92 vagas reais da Suécia com ocupação classificada |
| **Remote OK** | API JSON | 100 vagas remotas globais com faixa salarial em USD |
| **Jobicy** | API JSON | Vagas remotas europeias (Alemanha, França, Irlanda) |
| **Remotive** | API JSON | Vagas remotas globais, incluindo posições elegíveis à Europa |
| **Himalayas** | API JSON | Vagas remotas com restrição de país (Europa e mundo) |
| **Arbeitnow** | API JSON | Vagas de tecnologia na Alemanha, com tipo de contrato e cidade |
| **We Work Remotely** | Feed RSS | Vagas remotas de programação com categoria e região |

**Total: mais de 1.100 vagas reais coletadas por execução, cobrindo 8 países/regiões, mais 127 vagas de base de referência em 20 países.**

### Fontes descartadas por bloqueio

- **EURES** — API retorna HTTP 404 (sem endpoint alternativo acessível)
- **Indeed, Adzuna, Jooble, NationaleVacaturebank, Monsterboard** — bloqueiam requisições automatizadas (HTTP 401/403)

## 🤖 Os 27 Bots

| Bot | Arquivo | O que coleta |
|---|---|---|
| Eurostat | `eurostat_bot.py` | Salários mínimos oficiais, taxas efetivas de IR e salários por setor NACE |
| Vagas APIs | `fontes_online_bot.py` | Vagas reais de Arbetsförmedlingen, Remote OK, Jobicy, Remotive, Himalayas, Arbeitnow e We Work Remotely |
| **Vagas portais HTML** | **`portais_html_bot.py`** | **~1.000 vagas reais de StepStone DE/BE, ITJobs.pt e Ticjob.es** |
| Vagas (referência) | `vagas_bot.py` | Base de referência por país e empresa (123 vagas em 20 países, com biotecnologia focada em alimentos, microbiologia e qualidade, mais vagas de TI e vagas gerais sem limite de formação) |
| Vistos | `vistos_bot.py` | 26 rotas de visto com renda mínima, taxa, prazo e patrocínio |
| Salários | `salarios_bot.py` | Médias setoriais de referência e 12 faixas por cargo |
| Impostos | `impostos_bot.py` | IR, contribuição social e regimes especiais |
| Plataformas | `plataformas_bot.py` | 12 portais de emprego (EURES, LinkedIn, StepStone, InfoJobs, Glassdoor, Indeed, Jobicy, Remotive etc.) e palavras-chave por perfil |
| Perfis | `perfis_bot.py` | Skills, certificações, empresas-alvo e ranking de adequação |
| Formações | `formacao_bot.py` | Análise independente de cada formação: curso, diploma, reconhecimento ENIC-NARIC, documentos e uso no visto |
| Processo do visto | `processo_visto_bot.py` | Etapas do processo de visto por país com fontes oficiais da UE testadas online |
| Novidades 2026 | `novidades_2026_bot.py` | Dados e regras de 2026: salário mínimo 2026-S2, ETIAS, Blue Card, vagas de 2026 |
| Rota acadêmica | `academico_bot.py` | Universidades europeias, bolsas (Erasmus Mundus, DAAD etc.) e trabalho paralelo de estudante |
| Bolsas de pós | `bolsas_pos_bot.py` | Programas de pós-graduação de toda a Europa (29 países) e catálogo de bolsas financiadas por país, com valor 2026, visto de estudante, modalidade (exclusiva, projeto com empresa, trabalho paralelo), processo de candidatura, requisitos e rota pela escola de idiomas com conversão do visto; 92 programas e 45 bolsas financiadas (EMJM, MSCA, FCT, DGES, CPLP, MAEC-AECID, Eiffel, Chevening, GREAT, Commonwealth, DAAD, Radboud, Master Mind, Swiss Government, SISGP, Stipendium Hungaricum, Quota Scheme etc.) |
| Universidades públicas e calendário | `universidades_publicas_bot.py` | 60 universidades públicas de toda a Europa (com propina zero ou baixa e o valor praticado), 52 rotas de candidatura com mês de abertura e prazo típico, e calendário mês a mês do que abre durante o ano |
| UPV | `upv_bot.py` | Admissão e transferência de curso na Universitat Politècnica de València a partir do PDF oficial (U0985513): prazos de 2026, taxa de reconhecimento, mínimo de 30 ECTS, etapas da solicitação, documentos de estrangeiros e graus com requisito de espanhol B2 |
| Transferência | `transferencia_bot.py` | Processo de transferência de curso e mudança de universidade em 23 países, etapas do processo e checklist de documentos, com fontes oficiais testadas online |
| Ingresso de graduados | `ingresso_graduados_bot.py` | 10 rotas de conversão de graduação em outra área para mestrado, 38 universidades que aceitam graduados de outras áreas e o caminho do visto de estudante após a mudança de curso |
| Carga horária | `carga_horaria_bot.py` | Sistema de créditos (ECTS) em 20 países, regras de limite de trabalho por país, tipos de vaga para estudantes e salários de estudante, incluindo renda com 15 horas por semana |
| Cursos STEM | `cursos_stem_bot.py` | 7 graus e 10 mestrados de Computação e Biotecnologia na UPV com nota de corte, vagas, crédito, preço por ECTS, idioma de instrução, rotas de conversão e portais oficiais testados |
| Verificador de links | `verificar_links_bot.py` | Testa um a um todos os links usados no relatório (portais, universidades, formulários e vagas) e grava o resultado em `status_links.json`: somente URLs com resposta HTTP 200 entram no documento |
| Leitura de anúncios | `detalhes_vagas_bot.py` | Abre os anúncios de vagas das duas áreas e classifica a exigência de formação: diploma superior declarado, sem diploma declarado, requisitos sem citar diploma, técnica ou estágio |
| Tradução | `traduzir_bot.py` | Dicionário único do projeto (`bots/traducao.py`) que traduz cursos, programas e cargos de qualquer idioma para português e marca o perfil do cargo (técnico/vocacional, nível superior ou intermediário) |
| Trabalho remoto | `trabalho_remoto_bot.py` | 18 plataformas de microtarefas (revisão, análise, tradução e classificação), tradução e transcrição, freelance de TI e freelance para biotecnologia e ciências, todas com endereço oficial verificado e moeda de pagamento |
| Baixo orçamento | `baixo_orcamento_bot.py` | Comprovação de meios do visto de estudante (992 €/mês na Alemanha) e suas alternativas mais baratas, custos fixos de estudante, moradia e alimentação baratas, rotas que remuneram desde o início (Ausbildung, au pair, voluntariado, sazonal) e plano de contingência |
| Cursos gratuitos | `cursos_gratuitos_bot.py` | 20 cursos gratuitos e de baixo custo para os dois perfis (CS50, freeCodeCamp, Microsoft Learn, Cisco, Kaggle, OpenWHO, FAO eLearning, Khan Academy, Coursera, edX etc.), com nome em português, custo, duração, idioma e endereço oficial verificado |
| Golpes | `golpes_bot.py` | Sinais de fraude e verificações recomendadas |
| Gerador | `gerar_relatorio.py` | Consolida tudo nos dois formatos de relatório |

## 📄 Estrutura do Relatório

1. Introdução (objeto, metodologia, indicadores, fontes)
2. **Procedência dos dados** — o que é online e o que é base de referência
3. **Dados oficiais Eurostat** — salários mínimos, taxas e setoriais + **novidades de 2026 (3.4)**
4. Panorama dos vistos de trabalho + **processo passo a passo por país (4.3)**
5. Perfil profissional: Ciência da Computação
6. Perfil profissional: Biotecnologia
7. **Análise das formações (independente por graduação)** — curso, diploma, reconhecimento e uso no visto
8. **Rota acadêmica: universidades, bolsas e trabalho paralelo** + bolsas de pós-graduação por universidade em toda a Europa (8.4), modalidades de dedicação (8.5), portais verificados (8.6), processo de candidatura (8.7), rota pela escola de idiomas com conversão do visto (8.8), catálogo de bolsas financiadas por país (8.9) e universidades públicas sem propina ou com propina baixa (8.10). **Critério de seleção: nas listas de universidades (8.1, 8.4, 8.10 e 10.2) entram apenas instituições sem propina (admitida contribuição administrativa) ou com taxa única de processo, ordenadas do maior valor para o menor; universidades com propina anual ou mensalidade ficam de fora do relatório.**; perfil de Biotecnologia focado em alimentos, microbiologia e qualidade
9. **Transferência de curso e mudança de universidade** — processo oficial na UPV (9.1), transferência em outros países (9.2), etapas com checklist de documentos (9.3), calendário de editais por país (9.4) e processo oficial detalhado em outras universidades, com etapas, documentos, prazos, reconhecimento de créditos e link do formulário (9.5)
10. **Ingresso de graduados de outros cursos e visto de estudante** — rotas de conversão (10.1), universidades que aceitam graduados de outras áreas (10.2), visto de estudante após a mudança de curso (10.3), calendário de editais por país (10.4) e visão mês a mês do que abre durante o ano (10.5)
11. **Carga horária, trabalho de estudante e salários** — sistemas de créditos e ECTS (11.1), limite de trabalho por país (11.2), vagas e tipos de trabalho (11.3) e salários de estudante com 15 horas por semana (11.4)
12. **Cursos de Ciência da Computação e Biotecnologia** (todos com o nome do curso em português) — graus na UPV (12.1), mestrados oficiais (12.2), rotas de conversão de graduação (12.3), requisitos, prazos e custos de admissão (12.4), grades curriculares completas dos graus da UPV com todas as disciplinas e créditos ECTS (12.5) e grades curriculares dos cursos correlatos em outras universidades sem propina (12.6)
13. Tributação comparada
14. Mercado de trabalho: vagas coletadas (**com link clicável para cada vaga e cargo traduzido para português**), com distribuição por país (14.1), vagas de APIs (14.2), base de referência (14.3), **vagas dos portais de emprego da Alemanha, Portugal, Bélgica e Espanha com o nome do cargo em português, o perfil do cargo e a exigência de formação declarada no anúncio (14.4)** e **a seleção de vagas de perfil técnico e vocacional nas duas áreas, que costumam aceitar formação profissionalizante em lugar do diploma superior (14.5)**
15. Salários e referências de mercado
16. Empresas e instituições-alvo **por setor, para os dois perfis** (alimentos, ingredientes, farmacêutica, diagnóstico, big tech, software, semicondutores, fintechs e pesquisa)
17. Plataformas de busca e palavras-chave **(12 portais com link verificado, termos de busca por perfil)**
18. Segurança: golpes e red flags
19. Plano de ação
20. Referências
21. **Trabalho remoto: microtarefas e freelance** (21.1 microtarefas de revisão, análise, tradução e classificação; 21.2 tradução, transcrição e revisão; 21.3 freelance de TI em euro, libra e dólar; 21.4 freelance para biotecnologia, alimentos e ciências; 21.5 como escolher a plataforma e cuidados)
22. **Chegar e se manter com quase nenhum dinheiro** (22.1 quanto dinheiro o consulado exige; 22.2 comprovar meios sem ter o dinheiro; 22.3 custos fixos que sobram mesmo sem propina; 22.4 moradia, alimentação e transporte baratos; 22.5 rotas de entrada que não exigem dinheiro e chegam a remunerar; 22.6 economia no dia a dia; 22.7 plano de contingência)
23. **Cursos gratuitos e de baixo custo** (23.1 critérios e como usar; 23.2 cursos gratuitos; 23.3 cursos de baixo custo; 23.4 roteiro de estudo para Ciência da Computação; 23.5 roteiro de estudo para Biotecnologia)

### Formatação do DOCX (`docx_builder.py`)

O documento Word segue uma formatação editorial rigorosa:

- **Um tópico por página** — todo capítulo e subseção inicia em nova página (quebra por propriedade do parágrafo, sem gerar páginas vazias)
- **Sumário com páginas** — o sumário lista capítulos e subseções (76 entradas) com o número da página em que cada um inicia, medido automaticamente por exportação do PDF (Word via PowerShell no Windows, LibreOffice `soffice` como alternativa) e realimentado até o número estabilizar; há ainda número de página no rodapé
- **Sem páginas vazias ou "só título"** — o conversor faz previsão da estrutura
  (blocos Markdown parseados antes da escrita): um título só abre página se já
  houver conteúdo antes dele, e títulos seguidos de tabela com mudança de
  orientação carregam a quebra de seção consigo. Validado por renderização do
  PDF página a página: 0 páginas vazias e 0 páginas com menos de 0,5% de tinta
- **Sem linha azul na capa** — o estilo de título do Word traz, por padrão, uma
  borda inferior azul (tema `accent1`); o construtor remove a borda do estilo
  (`Title`, `Heading`) e ainda neutraliza qualquer borda em nível de parágrafo
- **Tabelas padronizadas** — todas as tabelas ocupam exatamente a largura útil
  da página, com layout fixo (`w:tblLayout`), grade de colunas (`w:tblGrid`)
  definida e piso de 2,0 cm por coluna: quando o texto não cabe na largura, a
  linha cresce para baixo (o texto é quebrado dentro da célula, inclusive em
  URLs longas) em vez de comprimir as colunas na horizontal
- **Tabelas largas em paisagem** — tabelas com mais de 6 colunas vão para seção paisagem automaticamente
- **Cabeçalho repetido** — tabelas com mais de 120 linhas são divididas em blocos, sempre repetindo o cabeçalho e marcando-o como linha de repetição do Word
- **Todo o texto em preto** — todos os estilos e runs do documento usam `RGB(0,0,0)`; validado no XML: `word/document.xml` contém somente `w:color val="000000"`
- **Links clicáveis** — vagas, portais de bolsa e fontes oficiais têm hyperlink real (`[texto](url)`) no MD e no DOCX
- **Citações internas navegáveis** — toda menção a "Capítulo N" ou "item X.Y" no texto é um hyperlink interno: no DOCX salta para o capítulo ou subseção citada (marcadores `sec_...` nos 76 títulos numerados) e no MD usa âncora `#slug-do-título`
- **Cidades e países em português** — nomes das cidades coletadas são convertidos para português (Berlim, Munique, Lovaina, Zurique etc.) e países pelo nome oficial
- **Cargos traduzidos** — as vagas coletadas em inglês, espanhol ou alemão ganham uma coluna "Cargo em português" com a tradução do que é a vaga
- **Sem menção a geração automática** — o documento não declara em nenhum ponto que foi gerado por pipeline; a autoria da metodologia aparece como coleta em fontes oficiais e APIs públicas
- **Sem travessões e sem linhas `---`** — o texto final é sanitizado: `—` vira `:` e linhas separadoras `---` são removidas

## 🎯 Objetivo

Servir de estudo estratégico e documentado para brasileiros que buscam trabalho na Europa sem nacionalidade europeia, oferecendo comparativo de vistos, salários, tributos, mercado de trabalho e rotas por perfil profissional — com dados oficiais coletados em tempo real e rastreabilidade completa da origem de cada número.