# RELATÓRIO DE ANÁLISE — VISTO DE TRABALHO NA EUROPA PARA BRASILEIROS

**Autor:** Pesquisa automatizada (pipeline de bots)
**Data:** 2026
**Versão:** 2.0
**Classificação:** Documento técnico de apoio à decisão

---

## SUMÁRIO

1. Introdução
2. Procedência dos Dados
3. Dados Oficiais Eurostat
4. Panorama dos Vistos de Trabalho
5. Perfil Profissional: Ciência da Computação
6. Perfil Profissional: Biotecnologia
7. Perfil Híbrido: Intersecção das Duas Formações
8. Tributação Comparada
9. Mercado de Trabalho: Vagas Coletadas
10. Salários e Referências de Mercado
11. Empresas e Instituições-Alvo
12. Plataformas de Busca e Palavras-Chave
13. Segurança: Golpes e Red Flags
14. Plano de Ação
15. Referências

---

## 1. INTRODUÇÃO

### 1.1 Objeto

O presente relatório analisa os requisitos e as possibilidades de obtenção de visto de trabalho na União Europeia para profissionais brasileiros, com análise separada para duas formações distintas: **Ciência da Computação** e **Biotecnologia**. Adicionalmente, avalia o perfil híbrido resultante da combinação das duas formações.

### 1.2 Metodologia

A análise foi conduzida por meio de coleta automatizada de dados em **fontes oficiais e APIs públicas**, abrangendo:

- **Eurostat (API oficial da União Europeia)**: salários mínimos nacionais, taxas efetivas de imposto de renda e salários setoriais por atividade econômica;
- **APIs públicas de emprego**: Arbetsförmedlingen (JobSearch), Remote OK, Jobicy e Arbeitnow;
- **Bases curadas com fontes declaradas**: rotas de visto, tributos por país, plataformas, perfis profissionais e catálogo de fraudes.

A distinção entre dado **coletado online** e **base curada** está explícita em cada seção, no Capítulo 2 (procedência) e nas colunas de origem das tabelas.

### 1.3 Dados coletados e origem

| Indicador | Valor coletado | Origem |
|---|---|---|
| Vagas reais coletadas online | 1202 | fontes_online_bot.py + portais_html_bot.py |
| Países/regiões com vagas online | 8 (Bélgica, Alemanha, Espanha, França, Irlanda, Portugal, Remoto (global), Suécia) | fontes_online_bot.py |
| Salários mínimos oficiais | 12 países | eurostat_bot.py (earn_mw_cur) |
| Taxas de imposto oficiais | 17 países | eurostat_bot.py (earn_nt_taxrate) |
| Salários setoriais oficiais | 85 combinações país × setor | eurostat_bot.py (earn_ses_pub2n) |
| Rotas de visto mapeadas | 26 | vistos_bot.py |
| Plataformas de busca | 10 | plataformas_bot.py |
| Perfis analisados | 3 | perfis_bot.py |

### 1.4 Fontes primárias

- **Eurostat** — API oficial da União Europeia. Disponível em: https://ec.europa.eu/eurostat
- **Arbetsförmedlingen** — Agência pública de emprego da Suécia (JobSearch API). Disponível em: https://arbetsformedlingen.se
- **Remote OK** — Agregador de vagas remotas (API pública). Disponível em: https://remoteok.com
- **Jobicy** — Agregador de vagas remotas (API pública). Disponível em: https://jobicy.com
- **Arbeitnow** — Agregador de vagas na Alemanha (API pública). Disponível em: https://www.arbeitnow.com
- **Comissão Europeia — Tributação e Alfândega**. Disponível em: https://taxation-customs.ec.europa.eu

---

## 2. PROCEDÊNCIA DOS DADOS

A tabela abaixo detalha a origem de cada base utilizada, separando registros **coletados online nesta execução** daqueles oriundos de **base curada** com fonte declarada.

| Base de dados | Registros | Coletados online | Base curada | Fonte declarada |
|---|---|---|---|---|
| Vagas (APIs públicas) | 195 | 195 | 0 | Arbetsförmedlingen (JobSearch API) |
| Vagas (portais HTML) | 1007 | 1007 | 0 | StepStone (stepstone.de) |
| Salários mínimos (Eurostat) | 12 | 12 | 0 | Eurostat (API oficial da União Europeia) |
| Taxas efetivas (Eurostat) | 17 | 17 | 0 | Eurostat (API oficial da União Europeia) |
| Salários setoriais (Eurostat) | 85 | 85 | 0 | Eurostat (API oficial da União Europeia) |
| Salários de referência | 17 | 0 | 17 | INE Portugal / SalaryExplorer |
| Faixas por cargo | 12 | 0 | 12 | base curada |
| Rotas de visto | 26 | 0 | 26 | base curada |
| Tributação por país | 17 | 0 | 17 | taxation-customs.ec.europa.eu |
| Plataformas | 10 | 0 | 10 | base curada |
| Perfis profissionais | 3 | 0 | 3 | base curada |
| Empresas-alvo | 4 | 0 | 4 | base curada |
| Red flags | 8 | 0 | 8 | curated fraud database |
| Vagas (base curada) | 58 | 0 | 58 | EURES (base curada) |

### 2.1 Fontes online efetivamente consultadas

| Fonte | Endpoint | Vagas obtidas |
|---|---|---|
| Eurostat (API oficial UE) | `ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/` | Dados oficiais de 2025/2026 |
| StepStone Alemanha | `https://www.stepstone.de/jobs/` | 708 |
| StepStone Bélgica | `https://www.stepstone.be/jobs/` | 75 |
| ITJobs Portugal | `https://www.itjobs.pt/emprego/` | 159 |
| Ticjob Espanha | `https://ticjob.es/esp/ofertas-trabajo-it/` | 65 |
| Arbetsförmedlingen (JobSearch) | `https://jobsearch.api.jobtechdev.se/search` | 92 |
| Remote OK | `https://remoteok.com/api` | 100 |
| Jobicy | `https://jobicy.com/api/v2/remote-jobs` | 3 |
| Arbeitnow | `https://api.arbeitnow.com/api/job-openings` | Indisponível no ambiente de execução (falha de rede) |

**Total de vagas reais coletadas: 1202**

### 2.2 Limitações declaradas

1. A API do EURES (`ec.europa.eu/eures`) retornou HTTP 404 nesta execução, sem endpoint alternativo acessível. Para Portugal e Espanha, a cobertura real foi obtida por *scraping* do ITJobs.pt e do Ticjob.es.
2. Indeed e Adzuna bloqueiam requisições automatizadas (HTTP 401/403), razão pela qual não foram utilizados como fonte.
3. O dataset de salários setoriais do Eurostat (`earn_ses_pub2n`) tem como ano de referência mais recente **2022**, último levantamento publicado do *Structure of Earnings Survey*.
4. Para Países Baixos, França, Itália e países nórdicos fora da Suécia, não foi identificada fonte pública acessível sem chave de API; as vagas permanecem na base curada do item 9.3.
5. Aproximadamente 2% dos registros de vagas obtidos por *scraping* não expõem o nome da empresa na página de listagem, e 5% não expõem a cidade.

---

## 3. DADOS OFICIAIS EUROSTAT

### 3.1 Salários mínimos nacionais

Valores oficiais coletados diretamente da API do Eurostat (dataset `earn_mw_cur`), complementados com médias setoriais de referência.

| País | Salário mínimo nacional (oficial) | Período Eurostat | Média setor TI (referência) | Média setor Biotecnologia (referência) |
|---|---|---|---|---|
| Bélgica | € 2.234 | 2026-S2 | € 3.100 | € 2.800 |
| Alemanha | € 2.343 | 2026-S2 | € 4.200 | € 3.800 |
| Estônia | € 946 | 2026-S2 | € 2.300 | € 2.100 |
| Espanha | € 1.425 | 2026-S2 | € 2.400 | € 2.100 |
| França | € 1.867 | 2026-S2 | € 2.900 | € 2.600 |
| Grécia | € 1.073 | 2026-S2 | € 1.600 | € 1.500 |
| Croácia | € 1.050 | 2026-S2 | € 1.500 | € 1.400 |
| Irlanda | € 2.391 | 2026-S2 | € 3.900 | € 3.400 |
| Lituânia | € 1.153 | 2026-S2 | € 1.400 | € 1.300 |
| Letônia | € 780 | 2026-S2 | € 1.500 | € 1.400 |
| Países Baixos | € 2.338 | 2026-S2 | € 3.400 | € 3.000 |
| Portugal | € 1.073 | 2026-S2 | € 2.100 | € 1.800 |

### 3.2 Taxas efetivas de imposto de renda

Taxa calculada pelo Eurostat (dataset `earn_nt_taxrate`) para o perfil *solteiro sem filhos auferindo 100% do salário médio* — indicador padrão de carga tributária sobre o trabalho.

| País | Taxa efetiva de imposto de renda | Ano | Perfil tributário |
|---|---|---|---|
| Áustria | 32,4% | 2025 | Solteiro sem filhos, 100% do salário médio |
| Bélgica | 38,8% | 2025 | Solteiro sem filhos, 100% do salário médio |
| Alemanha | 37,0% | 2025 | Solteiro sem filhos, 100% do salário médio |
| Dinamarca | 36,6% | 2025 | Solteiro sem filhos, 100% do salário médio |
| Estônia | 23,2% | 2025 | Solteiro sem filhos, 100% do salário médio |
| Espanha | 22,9% | 2025 | Solteiro sem filhos, 100% do salário médio |
| Finlândia | 30,9% | 2025 | Solteiro sem filhos, 100% do salário médio |
| França | 27,1% | 2025 | Solteiro sem filhos, 100% do salário médio |
| Grécia | 27,5% | 2025 | Solteiro sem filhos, 100% do salário médio |
| Croácia | 31,4% | 2025 | Solteiro sem filhos, 100% do salário médio |
| Irlanda | 24,0% | 2025 | Solteiro sem filhos, 100% do salário médio |
| Itália | 31,1% | 2025 | Solteiro sem filhos, 100% do salário médio |
| Lituânia | 39,2% | 2025 | Solteiro sem filhos, 100% do salário médio |
| Letônia | 27,4% | 2025 | Solteiro sem filhos, 100% do salário médio |
| Países Baixos | 32,7% | 2025 | Solteiro sem filhos, 100% do salário médio |
| Portugal | 22,8% | 2025 | Solteiro sem filhos, 100% do salário médio |
| Suécia | 23,0% | 2025 | Solteiro sem filhos, 100% do salário médio |

### 3.3 Salários medianos por setor de atividade

Salário mediano por hora coletado do dataset `earn_ses_pub2n`, por setor NACE.

| País | TI e comunicação | Ativ. profissionais/científicas | Indústria (farma/biotec) | Saúde | Economia geral | Ano |
|---|---|---|---|---|---|---|
| Áustria | € 24,84 | € 21,47 | € 20,06 | € 18,15 | € 17,65 | 2022 |
| Bélgica | € 28,57 | € 30,41 | € 24,07 | € 22,62 | € 23,84 | 2022 |
| Alemanha | € 28,21 | € 24,33 | € 22,75 | € 19,67 | € 19,39 | 2022 |
| Dinamarca | € 37,81 | € 38,41 | € 34,70 | € 27,75 | € 29,83 | 2022 |
| Estônia | € 16,07 | € 11,94 | € 8,89 | € 9,46 | € 9,38 | 2022 |
| Espanha | € 15,06 | € 13,06 | € 11,70 | € 12,16 | € 11,02 | 2022 |
| Finlândia | € 27,61 | € 24,31 | € 21,48 | € 17,82 | € 19,33 | 2022 |
| França | € 25,18 | € 22,17 | € 17,80 | € 16,43 | € 16,81 | 2022 |
| Grécia | € 10,00 | € 8,00 | € 7,00 | € 8,00 | € 8,00 | 2022 |
| Croácia | € 12,26 | € 9,26 | € 6,18 | € 8,30 | € 6,82 | 2022 |
| Irlanda | € 32,82 | € 24,84 | € 22,10 | € 22,57 | € 20,25 | 2022 |
| Itália | € 15,27 | € 15,16 | € 13,11 | € 14,22 | € 13,05 | 2022 |
| Lituânia | € 16,83 | € 12,69 | € 8,81 | € 10,15 | € 8,82 | 2022 |
| Letônia | € 12,06 | € 10,12 | € 7,25 | € 7,66 | € 7,15 | 2022 |
| Países Baixos | € 24,51 | € 23,14 | € 20,86 | € 20,30 | € 18,95 | 2022 |
| Portugal | € 10,75 | € 9,29 | € 5,63 | € 5,94 | € 6,24 | 2022 |
| Suécia | € 25,95 | € 24,09 | € 20,55 | € 18,44 | € 19,29 | 2022 |

---

## 4. PANORAMA DOS VISTOS DE TRABALHO

### 4.1 Tipos de visto disponíveis

A tabela a seguir apresenta as 26 rotas de visto mapeadas pelo `vistos_bot`, com renda mínima, taxa do visto, prazo de análise, prazo para residência permanente e exigência de patrocínio do empregador.

| País | Tipo de visto | Renda mínima | Taxa | Prazo (meses) | RP (anos) | Patrocínio |
|---|---|---|---|---|---|---|
| Portugal | Digital Nomad Visa | € 3.280/mês | € 90 | 2-4 | 5 | Não |
| Portugal | D7 (renda passiva) | € 7.200/ano | € 90 | 2-6 | 5 | Não |
| Espanha | Digital Nomad Visa | € 2.268/mês | € 90 | 2-4 | 2 | Não |
| Espanha | Visto de trabalho (empregador) | € 1.134/mês | € 90 | 2-4 | 5 | Sim |
| Alemanha | EU Blue Card | € 48.000/ano | € 100 | 2-3 | 5 | Sim |
| Alemanha | EU Blue Card (escassez TI/saúde/engenharia) | € 24.000/ano | € 100 | 2-3 | 5 | Sim |
| Alemanha | Visto de trabalho por acordo coletivo | não informado | € 90 | 2-3 | 5 | Sim |
| Países Baixos | Highly Skilled Migrant (HSM) | € 48.071/ano | € 300 | 2-4 | 5 | Sim |
| Países Baixos | HSM jovens (<30 anos) | € 35.821/ano | € 300 | 2-4 | 5 | Sim |
| Países Baixos | Startup Visa | não informado | € 1.500 | 3-6 | 5 | Sim |
| Irlanda | Critical Skills Employment Permit | € 44.000/ano | € 500 | 2-4 | 5 | Sim |
| Irlanda | General Employment Permit | € 44.000/ano | € 500 | 3-6 | 5 | Sim |
| Irlanda | Third Level Graduate Visa | não informado | € 300 | 2-3 | 5 | Não |
| França | Passeport Talent | € 55.000/ano | € 90 | 2-3 | 5 | Sim |
| França | Talent Visa (ICT) | € 55.000/ano | € 90 | 2-3 | 5 | Sim |
| Suécia | Visto de trabalho (empregador) | € 2.200/mês | € 100 | 3-4 | 4 | Sim |
| Dinamarca | Visto de trabalho (lista positiva) | € 59.000/ano | € 100 | 3-6 | 3 | Sim |
| Grécia | Digital Nomad Visa | € 3.000/mês | € 90 | 2-3 | 7 | Não |
| Croácia | Digital Nomad Visa | € 2.300/mês | € 90 | 2-3 | 5 | Não |
| Estônia | Digital Nomad Visa | € 2.000/mês | € 80 | 2-3 | 5 | Não |
| Áustria | EU Blue Card | € 48.000/ano | € 100 | 2-3 | 5 | Sim |
| Bélgica | Work Permit A (salário qualificado) | € 48.000/ano | € 100 | 3-4 | 5 | Sim |
| Finlândia | Visto de trabalho (empregador) | € 2.200/mês | € 100 | 3-4 | 4 | Sim |
| Itália | Visto de trabalho (quotas) | € 25.000/ano | € 90 | 4-6 | 5 | Sim |
| Letônia | Digital Nomad Visa | € 2.000/mês | € 80 | 2-3 | 5 | Não |
| Lituânia | Digital Nomad Visa | € 2.000/mês | € 80 | 2-3 | 5 | Não |

### 4.2 ETIAS (2026)

A **Autorização Europeia de Viagem (ETIAS)**, prevista para vigorar em 2026, será obrigatória para brasileiros em viagens de curta duração ao espaço Schengen. Profissionais portadores de visto de trabalho de longa duração estão dispensados dessa exigência.

---

## 5. PERFIL PROFISSIONAL: CIÊNCIA DA COMPUTAÇÃO

**Descrição:** Profissional de desenvolvimento e engenharia de software, dados, inteligência artificial ou plataformas digitais.

**Salário-alvo de referência:** € 4.000/mês

### 5.1 Competências técnicas identificadas

| # | Competência técnica |
|---|---|
| 1 | Python |
| 2 | Java |
| 3 | Go |
| 4 | TypeScript |
| 5 | SQL |
| 6 | Cloud (AWS/GCP/Azure) |
| 7 | Docker |
| 8 | Kubernetes |
| 9 | Machine Learning |
| 10 | System Design |

### 5.2 Certificações recomendadas

| Certificação |
|---|
| AWS Certified Solutions Architect |
| CKA (Kubernetes) |
| Google Cloud Professional |
| IELTS 7.0+ / TOEFL 95+ |

### 5.3 Países prioritários

| País prioritário | Salário-alvo de referência |
|---|---|
| Países Baixos | € 4.000 |
| Alemanha | € 4.000 |
| Irlanda | € 4.000 |
| Portugal | € 4.000 |
| Suécia | € 4.000 |

### 5.4 Salários oficiais por setor (Eurostat)

| País | Setor NACE | Salário mediano/hora (oficial) | Ano |
|---|---|---|---|
| Áustria | TI e comunicação | € 24,84 | 2022 |
| Bélgica | TI e comunicação | € 28,57 | 2022 |
| Alemanha | TI e comunicação | € 28,21 | 2022 |
| Dinamarca | TI e comunicação | € 37,81 | 2022 |
| Estônia | TI e comunicação | € 16,07 | 2022 |
| Espanha | TI e comunicação | € 15,06 | 2022 |
| Finlândia | TI e comunicação | € 27,61 | 2022 |
| França | TI e comunicação | € 25,18 | 2022 |
| Grécia | TI e comunicação | € 10,00 | 2022 |
| Croácia | TI e comunicação | € 12,26 | 2022 |
| Irlanda | TI e comunicação | € 32,82 | 2022 |
| Itália | TI e comunicação | € 15,27 | 2022 |
| Lituânia | TI e comunicação | € 16,83 | 2022 |
| Letônia | TI e comunicação | € 12,06 | 2022 |
| Países Baixos | TI e comunicação | € 24,51 | 2022 |
| Portugal | TI e comunicação | € 10,75 | 2022 |
| Suécia | TI e comunicação | € 25,95 | 2022 |

### 5.5 Vagas reais coletadas para este perfil

| País | Vagas reais coletadas | Prioritário |
|---|---|---|
| Alemanha | 376 | Sim |
| Portugal | 151 | Sim |
| Bélgica | 60 | Não |
| Suécia | 53 | Sim |
| Remoto (global) | 29 | Não |
| Espanha | 22 | Não |
| França | 1 | Não |

---

## 6. PERFIL PROFISSIONAL: BIOTECNOLOGIA

**Descrição:** Profissional de pesquisa, análise ou produção em ciências biológicas, bioinformática e processos biotecnológicos.

**Salário-alvo de referência:** € 3.500/mês

### 6.1 Competências técnicas identificadas

| # | Competência técnica |
|---|---|
| 1 | PCR/qPCR |
| 2 | Cromatografia |
| 3 | Cultura celular |
| 4 | Anotação genômica |
| 5 | Python/R para bioinformática |
| 6 | GLP/GMP/GCP |
| 7 | Análise de dados clínicos |

### 6.2 Certificações recomendadas

| Certificação |
|---|
| ENIC-NARIC |
| Good Laboratory Practice (GLP) |
| Good Manufacturing Practice (GMP) |
| IELTS 6.5+ |

### 6.3 Países prioritários

| País prioritário | Salário-alvo de referência |
|---|---|
| Alemanha | € 3.500 |
| Países Baixos | € 3.500 |
| França | € 3.500 |
| Suécia | € 3.500 |

### 6.4 Salários oficiais por setor (Eurostat)

| País | Setor NACE | Salário mediano/hora (oficial) | Ano |
|---|---|---|---|
| Áustria | Indústria (farmacêutica e biotecnologia) | € 20,06 | 2022 |
| Áustria | Atividades profissionais e científicas | € 21,47 | 2022 |
| Áustria | Saúde | € 18,15 | 2022 |
| Bélgica | Indústria (farmacêutica e biotecnologia) | € 24,07 | 2022 |
| Bélgica | Atividades profissionais e científicas | € 30,41 | 2022 |
| Bélgica | Saúde | € 22,62 | 2022 |
| Alemanha | Indústria (farmacêutica e biotecnologia) | € 22,75 | 2022 |
| Alemanha | Atividades profissionais e científicas | € 24,33 | 2022 |
| Alemanha | Saúde | € 19,67 | 2022 |
| Dinamarca | Indústria (farmacêutica e biotecnologia) | € 34,70 | 2022 |
| Dinamarca | Atividades profissionais e científicas | € 38,41 | 2022 |
| Dinamarca | Saúde | € 27,75 | 2022 |
| Estônia | Indústria (farmacêutica e biotecnologia) | € 8,89 | 2022 |
| Estônia | Atividades profissionais e científicas | € 11,94 | 2022 |
| Estônia | Saúde | € 9,46 | 2022 |
| Espanha | Indústria (farmacêutica e biotecnologia) | € 11,70 | 2022 |
| Espanha | Atividades profissionais e científicas | € 13,06 | 2022 |
| Espanha | Saúde | € 12,16 | 2022 |
| Finlândia | Indústria (farmacêutica e biotecnologia) | € 21,48 | 2022 |
| Finlândia | Atividades profissionais e científicas | € 24,31 | 2022 |
| Finlândia | Saúde | € 17,82 | 2022 |
| França | Indústria (farmacêutica e biotecnologia) | € 17,80 | 2022 |
| França | Atividades profissionais e científicas | € 22,17 | 2022 |
| França | Saúde | € 16,43 | 2022 |
| Grécia | Indústria (farmacêutica e biotecnologia) | € 7,00 | 2022 |
| Grécia | Atividades profissionais e científicas | € 8,00 | 2022 |
| Grécia | Saúde | € 8,00 | 2022 |
| Croácia | Indústria (farmacêutica e biotecnologia) | € 6,18 | 2022 |
| Croácia | Atividades profissionais e científicas | € 9,26 | 2022 |
| Croácia | Saúde | € 8,30 | 2022 |
| Irlanda | Indústria (farmacêutica e biotecnologia) | € 22,10 | 2022 |
| Irlanda | Atividades profissionais e científicas | € 24,84 | 2022 |
| Irlanda | Saúde | € 22,57 | 2022 |
| Itália | Indústria (farmacêutica e biotecnologia) | € 13,11 | 2022 |
| Itália | Atividades profissionais e científicas | € 15,16 | 2022 |
| Itália | Saúde | € 14,22 | 2022 |
| Lituânia | Indústria (farmacêutica e biotecnologia) | € 8,81 | 2022 |
| Lituânia | Atividades profissionais e científicas | € 12,69 | 2022 |
| Lituânia | Saúde | € 10,15 | 2022 |
| Letônia | Indústria (farmacêutica e biotecnologia) | € 7,25 | 2022 |
| Letônia | Atividades profissionais e científicas | € 10,12 | 2022 |
| Letônia | Saúde | € 7,66 | 2022 |
| Países Baixos | Indústria (farmacêutica e biotecnologia) | € 20,86 | 2022 |
| Países Baixos | Atividades profissionais e científicas | € 23,14 | 2022 |
| Países Baixos | Saúde | € 20,30 | 2022 |
| Portugal | Indústria (farmacêutica e biotecnologia) | € 5,63 | 2022 |
| Portugal | Atividades profissionais e científicas | € 9,29 | 2022 |
| Portugal | Saúde | € 5,94 | 2022 |
| Suécia | Indústria (farmacêutica e biotecnologia) | € 20,55 | 2022 |
| Suécia | Atividades profissionais e científicas | € 24,09 | 2022 |
| Suécia | Saúde | € 18,44 | 2022 |

### 6.5 Vagas reais coletadas para este perfil

| País | Vagas reais coletadas | Prioritário |
|---|---|---|
| Alemanha | 141 | Sim |
| Suécia | 25 | Sim |
| Remoto (global) | 3 | Não |
| Espanha | 1 | Não |

---

## 7. PERFIL HÍBRIDO: INTERSECÇÃO DAS DUAS FORMAÇÕES

**Descrição:** Profissional que combina desenvolvimento de software com conhecimento biológico — atuação em bioinformática, HealthTech e dados clínicos.

**Salário-alvo de referência:** € 4.500/mês

### 7.1 Competências técnicas identificadas

| # | Competência técnica |
|---|---|
| 1 | Python/R |
| 2 | Pipelines de análise genômica |
| 3 | Nextflow/Snakemake |
| 4 | SQL/NoSQL |
| 5 | Cloud |
| 6 | Visualização de dados científicos |

### 7.2 Certificações recomendadas

| Certificação |
|---|
| ENIC-NARIC |
| Cloud fundamentals |
| Curso de bioinformática (Galaxy/EMBL-EBI) |

### 7.3 Países prioritários

| País prioritário | Salário-alvo de referência |
|---|---|
| Alemanha | € 4.500 |
| Países Baixos | € 4.500 |
| França | € 4.500 |
| Irlanda | € 4.500 |

### 7.4 Salários oficiais por setor (Eurostat)

| País | Setor NACE | Salário mediano/hora (oficial) | Ano |
|---|---|---|---|
| Áustria | Indústria (farmacêutica e biotecnologia) | € 20,06 | 2022 |
| Áustria | TI e comunicação | € 24,84 | 2022 |
| Áustria | Atividades profissionais e científicas | € 21,47 | 2022 |
| Bélgica | Indústria (farmacêutica e biotecnologia) | € 24,07 | 2022 |
| Bélgica | TI e comunicação | € 28,57 | 2022 |
| Bélgica | Atividades profissionais e científicas | € 30,41 | 2022 |
| Alemanha | Indústria (farmacêutica e biotecnologia) | € 22,75 | 2022 |
| Alemanha | TI e comunicação | € 28,21 | 2022 |
| Alemanha | Atividades profissionais e científicas | € 24,33 | 2022 |
| Dinamarca | Indústria (farmacêutica e biotecnologia) | € 34,70 | 2022 |
| Dinamarca | TI e comunicação | € 37,81 | 2022 |
| Dinamarca | Atividades profissionais e científicas | € 38,41 | 2022 |
| Estônia | Indústria (farmacêutica e biotecnologia) | € 8,89 | 2022 |
| Estônia | TI e comunicação | € 16,07 | 2022 |
| Estônia | Atividades profissionais e científicas | € 11,94 | 2022 |
| Espanha | Indústria (farmacêutica e biotecnologia) | € 11,70 | 2022 |
| Espanha | TI e comunicação | € 15,06 | 2022 |
| Espanha | Atividades profissionais e científicas | € 13,06 | 2022 |
| Finlândia | Indústria (farmacêutica e biotecnologia) | € 21,48 | 2022 |
| Finlândia | TI e comunicação | € 27,61 | 2022 |
| Finlândia | Atividades profissionais e científicas | € 24,31 | 2022 |
| França | Indústria (farmacêutica e biotecnologia) | € 17,80 | 2022 |
| França | TI e comunicação | € 25,18 | 2022 |
| França | Atividades profissionais e científicas | € 22,17 | 2022 |
| Grécia | Indústria (farmacêutica e biotecnologia) | € 7,00 | 2022 |
| Grécia | TI e comunicação | € 10,00 | 2022 |
| Grécia | Atividades profissionais e científicas | € 8,00 | 2022 |
| Croácia | Indústria (farmacêutica e biotecnologia) | € 6,18 | 2022 |
| Croácia | TI e comunicação | € 12,26 | 2022 |
| Croácia | Atividades profissionais e científicas | € 9,26 | 2022 |
| Irlanda | Indústria (farmacêutica e biotecnologia) | € 22,10 | 2022 |
| Irlanda | TI e comunicação | € 32,82 | 2022 |
| Irlanda | Atividades profissionais e científicas | € 24,84 | 2022 |
| Itália | Indústria (farmacêutica e biotecnologia) | € 13,11 | 2022 |
| Itália | TI e comunicação | € 15,27 | 2022 |
| Itália | Atividades profissionais e científicas | € 15,16 | 2022 |
| Lituânia | Indústria (farmacêutica e biotecnologia) | € 8,81 | 2022 |
| Lituânia | TI e comunicação | € 16,83 | 2022 |
| Lituânia | Atividades profissionais e científicas | € 12,69 | 2022 |
| Letônia | Indústria (farmacêutica e biotecnologia) | € 7,25 | 2022 |
| Letônia | TI e comunicação | € 12,06 | 2022 |
| Letônia | Atividades profissionais e científicas | € 10,12 | 2022 |
| Países Baixos | Indústria (farmacêutica e biotecnologia) | € 20,86 | 2022 |
| Países Baixos | TI e comunicação | € 24,51 | 2022 |
| Países Baixos | Atividades profissionais e científicas | € 23,14 | 2022 |
| Portugal | Indústria (farmacêutica e biotecnologia) | € 5,63 | 2022 |
| Portugal | TI e comunicação | € 10,75 | 2022 |
| Portugal | Atividades profissionais e científicas | € 9,29 | 2022 |
| Suécia | Indústria (farmacêutica e biotecnologia) | € 20,55 | 2022 |
| Suécia | TI e comunicação | € 25,95 | 2022 |
| Suécia | Atividades profissionais e científicas | € 24,09 | 2022 |

### 7.5 Vagas reais coletadas para este perfil

| País | Vagas reais coletadas | Prioritário |
|---|---|---|
| Alemanha | 21 | Sim |
| Suécia | 11 | Não |
| Bélgica | 4 | Não |
| Portugal | 1 | Não |
| Remoto (global) | 1 | Não |
| Irlanda | 1 | Sim |

---

## 8. TRIBUTAÇÃO COMPARADA

A estrutura tributária determina o salário líquido efetivo do profissional. As taxas efetivas oficiais constam do item 3.2; a tabela abaixo apresenta as faixas legais e regimes especiais por país.

| País | Imposto de renda | Contribuição social | Regime especial | Observação |
|---|---|---|---|---|
| Portugal | 0,0% – 0,5% | 0,1% | 20% flat para renda de trabalho qualificado | NHR encerrado para novos residentes |
| Espanha | 0,2% – 0,5% | 0,1% | Nenhum | Tributação estadual varia por região |
| Alemanha | 0,1% – 0,5% | 0,2% | Adicional de solidariedade de 5,5% | Carga efetiva pode superar 47% |
| Países Baixos | 0,0% – 0,5% | 0,3% | 30% ruling (parcial para expatriados) | Box 1 atinge 36% de referência prática |
| Irlanda | 0,2% – 0,5% | 0,0% | Nenhum | Seguro social custeado pelo empregador |
| França | 0,0% – 0,5% | 0,2% | CSG 17,2% + CRDS 0,5% | Cota patronal elevada reduz o salário líquido |
| Suécia | 0,0% – 0,5% | 0,3% | Nenhum | Imposto municipal somado ao nacional |
| Dinamarca | 0,0% – 0,6% | 0,1% | Topskat para rendas muito elevadas | Maior carga tributária da União Europeia |
| Áustria | 0,0% – 0,6% | 0,2% | Nenhum | Imposto progressivo organizado em seis faixas |
| Bélgica | 0,2% – 0,5% | 0,1% | Nenhum | Cotização elevada para empregados |
| Finlândia | 0,0% – 0,6% | 0,0% | Progressivo municipal + estadual | Sem contribuição social do empregado |
| Itália | 0,2% – 0,4% | 0,1% | IRAP sobre renda autônoma | Adicionais regionais aplicáveis |
| Grécia | 0,1% – 0,4% | 0,1% | Contribuição de solidariedade para altas rendas | Reforma de 2023 ampliou faixas de isenção |
| Croácia | 0,0% – 0,3% | 0,2% | Nenhum | Carga total inferior à média da União Europeia |
| Estônia | 0,0% – 0,2% | 0,3% | Contribuição social a cargo do empregador | Imposto de renda baixo para o padrão europeu |
| Letônia | 0,2% – 0,3% | 0,3% | Nenhum | Contribuição social integral a cargo do empregador |
| Lituânia | 0,1% – 0,3% | 0,2% | Nenhum | Carga social elevada sobre o empregador |

---

## 9. MERCADO DE TRABALHO: VAGAS COLETADAS

### 9.1 Distribuição por país

| País / região | Vagas coletadas online |
|---|---|
| Alemanha | 709 |
| Portugal | 159 |
| Remoto (global) | 100 |
| Suécia | 92 |
| Bélgica | 75 |
| Espanha | 65 |
| Irlanda | 1 |
| França | 1 |

### 9.2 Vagas coletadas online (com fonte e data de publicação)

| País | Cidade | Cargo | Empresa | Perfil | Faixa salarial | Publicação | Fonte |
|---|---|---|---|---|---|---|---|
| Espanha | Cataluña | Especialista  Observabilidad y Monitorización IT  **  L'Hospitalet de Llobregat | Grupo Digital | Outros | não informado | 2026-11-30 | Ticjob.es |
| Suécia | Västerås | Mjukvaruutvecklare C#/.NET  robotik/HMI  Västerås | Soros Consulting AB | Ciência da Computação | não informado | 2026-11-30 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Västerås | Mjukvaruutvecklare C++/Python (ROS 2) | Soros Consulting AB | Ciência da Computação | não informado | 2026-11-30 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Södertälje | Data Engineer AWS | Soros Consulting AB | Interseção | não informado | 2026-11-30 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Devops Engineer | Techrytera AB | Ciência da Computação | não informado | 2026-11-30 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Solna | DevOps engineer | Deploja AB | Ciência da Computação | não informado | 2026-11-30 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Kungsängen | 1:a Laboratorieingenjör till QC Support i Brunna | Fresenius Kabi AB | Biotecnologia | não informado | 2026-11-30 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Kungsängen | Laboratorieingenjörer till Brunna | Fresenius Kabi AB | Biotecnologia | não informado | 2026-11-30 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Mättekniker till globalt teknikföretag i Danderyd | Wrknest AB | Outros | não informado | 2026-11-30 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Bioinformatiker | REGION ÖSTERGÖTLAND | Biotecnologia | não informado | 2026-11-30 | Arbetsförmedlingen (JobSearch API) |
| Irlanda | Ireland,  Poland,  UK | Candidate Experience Specialist, Contractor (EMEA) | GitLab | Interseção | não informado | 2026-11-30 | Jobicy |
| Alemanha | Germany | Project Sceptrum - Multilingual AI Coding Evaluation Specialist - German | Welo Global | Ciência da Computação | não informado | 2026-11-30 | Jobicy |
| França | France | Project Sceptrum - Multilingual AI Coding Evaluation Specialist - French | Welo Global | Ciência da Computação | não informado | 2026-11-30 | Jobicy |
| Portugal | Lisboa | Engenheiro Segurança Cloud | YellowIpe | Ciência da Computação | não informado | 29/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Engenheiro Dados Cloud | YellowIpe | Ciência da Computação | não informado | 29/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Engenheiro IA Cloud | YellowIpe | Ciência da Computação | não informado | 29/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Cloud Specialist | YellowIpe | Ciência da Computação | não informado | 29/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Cloud & Identity Engineer | Integer Consulting | Ciência da Computação | não informado | 29/11/2026 | ITJobs.pt |
| Portugal | Lisboa | AWS Senior Cloud Engineer | Integer Consulting | Ciência da Computação | não informado | 29/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Cloud Support Analyst | HOT | Ciência da Computação | não informado | 29/11/2026 | ITJobs.pt |
| Remoto | US Only | Leadership Recruiter, R&D | TRM Labs | Outros | não informado | 2026-11-29 | Remote OK |
| Remoto | US Only | Fieldglass/Beeline/VNDLY Technology Consultant | Allegis Global Solutions | Outros | não informado | 2026-11-29 | Remote OK |
| Remoto | US Only | Regional Payroll Director, Americas | NielsenIQ | Outros | US$ 132.000–182.000 | 2026-11-29 | Remote OK |
| Remoto | UK Only | Data Analyst - Platform Migration | Veremark | Ciência da Computação | não informado | 2026-11-29 | Remote OK |
| Remoto | US Only | Principal Backend Architect â Rust & Distributed Systems | Travoom | Ciência da Computação | não informado | 2026-11-29 | Remote OK |
| Remoto | Latin America | Senior Product Designer - Travel & Hospitality | Truelogic Software | Outros | não informado | 2026-11-29 | Remote OK |
| Remoto | Latin America | Senior Full-Stack Engineer (React/Next.js) - Media Production | Truelogic Software | Ciência da Computação | não informado | 2026-11-29 | Remote OK |
| Remoto | Latin America | Senior Full-stack Engineer (Python/React) - Advertising | Truelogic Software | Ciência da Computação | não informado | 2026-11-29 | Remote OK |
| Portugal | Lisboa | Integration Platform Engineer Expert | Olisipo | Ciência da Computação | não informado | 28/11/2026 | ITJobs.pt |
| Remoto | Remoto | Appointment Setter | Convertros | Outros | não informado | 2026-11-28 | Remote OK |
| Remoto | UK Only | Account Manager | Veremark | Outros | não informado | 2026-11-28 | Remote OK |
| Remoto | US Only | Endoluminal Sales Representative | Intuitive | Outros | não informado | 2026-11-28 | Remote OK |
| Remoto | US Only | Principal AI translation architect 200 languages Rust | Travoom | Ciência da Computação | não informado | 2026-11-28 | Remote OK |
| Remoto | US Only | Virtual Sales Representative - Dermatology - Remote | EVERSANA | Outros | US$ 65.000–85.000 | 2026-11-28 | Remote OK |
| Remoto | US Only | Pricing & Monetization Strategist / Manager | The Nielsen Company | Outros | US$ 105.600–196.240 | 2026-11-28 | Remote OK |
| Remoto | US Only | Commercial Business Development Manager - Syringes | Gerresheimer | Outros | não informado | 2026-11-28 | Remote OK |
| Remoto | US Only | Senior Research Director, Customer Success | NielsenIQ | Biotecnologia | não informado | 2026-11-28 | Remote OK |
| Remoto | UK Only | Senior Solution Engineer | Snowflake | Ciência da Computação | não informado | 2026-11-28 | Remote OK |
| Remoto | Europe | Commercial Counsel - Germany | ElevenLabs | Outros | não informado | 2026-11-28 | Remote OK |
| Remoto | US Only | Talent Operations Specialist | TRM Labs | Outros | não informado | 2026-11-28 | Remote OK |
| Remoto | US Only | Senior Product Manager, Custody | Paxos | Outros | US$ 216.000–247.650 | 2026-11-28 | Remote OK |
| Remoto | US Only | Logistics Analyst | Vultr | Outros | não informado | 2026-11-28 | Remote OK |
| Remoto | US Only | Senior Software Engineer, Cloud Networking | Vultr | Ciência da Computação | não informado | 2026-11-28 | Remote OK |
| Remoto | Latin America | Senior Full-stack Engineer (React/Node) (Backend-Focused) - Real Estate  - Brazil/Remote | Truelogic Software | Ciência da Computação | não informado | 2026-11-28 | Remote OK |
| Remoto | Latin America | Senior Data Engineer - Real Estate | Truelogic Software | Ciência da Computação | não informado | 2026-11-28 | Remote OK |
| Remoto | Latin America | Senior Data Engineer - Real Estate - Brazil | Truelogic Software | Ciência da Computação | não informado | 2026-11-28 | Remote OK |
| Remoto | US Only | Lead Product Manager, Financial Institutions | TRM Labs | Outros | não informado | 2026-11-28 | Remote OK |
| Remoto | Canada Only | Senior Product Manager, Offers & Loyalty Partnerships | Hopper | Outros | US$ 299.000–380.000 | 2026-11-28 | Remote OK |
| Remoto | US Only | Threat Intelligence Analyst, Crypto (Transnational Crime Organizations) | TRM Labs | Outros | US$ 85.770–168.333 | 2026-11-28 | Remote OK |
| Portugal | Lisboa | Mid-Level Microsoft BI Developer | ITDS Portugal | Ciência da Computação | não informado | 27/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Network Security Engineer | Neotalent Conclusion | Ciência da Computação | não informado | 27/11/2026 | ITJobs.pt |
| Espanha | Madrid | Especialista Senior en GitLab Enterprise ** Madrid | Grupo Digital | Biotecnologia | não informado | 2026-11-27 | Ticjob.es |
| Espanha | Cataluña | Salesforce Developer – Apex & LWC | Remoto | Grupo Digital | Ciência da Computação | não informado | 2026-11-27 | Ticjob.es |
| Espanha | Cataluña | Salesforce Developer – Apex & LWC (Híbrido) | Grupo Digital | Ciência da Computação | não informado | 2026-11-27 | Ticjob.es |
| Suécia | Arboga | Mjukvaruutvecklare Aircraft Simulation | SAAB Aktiebolag | Ciência da Computação | não informado | 2026-11-27 | Arbetsförmedlingen (JobSearch API) |
| Suécia | LUND | Data Engineer | Truxco Energy AB | Ciência da Computação | não informado | 2026-11-27 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | DevOps Engineer | Alten Sverige Aktiebolag | Ciência da Computação | não informado | 2026-11-27 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Uppsala | Forskningsspecialist | Sveriges Lantbruksuniversitet | Interseção | não informado | 2026-11-27 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Malmö | R&D Test Engineer – Materials & Surfaces | Friday Väst AB | Interseção | não informado | 2026-11-27 | Arbetsförmedlingen (JobSearch API) |
| Remoto | UK Only | Data Scientist, Enterprise Analytics | GitLab | Ciência da Computação | não informado | 2026-11-27 | Remote OK |
| Remoto | Remoto | Senior Data Engineer | Lemon.io | Ciência da Computação | US$ 50.000–140.000 | 2026-11-27 | Remote OK |
| Remoto | US Only | Demo Specialist I | HighLevel | Outros | não informado | 2026-11-27 | Remote OK |
| Remoto | US Only | Account Manager II | HighLevel | Outros | não informado | 2026-11-27 | Remote OK |
| Remoto | Canada Only | Area Sales Representative | Intuitive | Outros | não informado | 2026-11-27 | Remote OK |
| Remoto | US Only | Strategic Account Manager - Louisiana and Mississippi | AbbVie | Outros | US$ 80.000–140.000 | 2026-11-27 | Remote OK |
| Remoto | US Only | Diagnostic Specialist - Appalachia | EVERSANA | Biotecnologia | US$ 170.000–190.000 | 2026-11-27 | Remote OK |
| Remoto | UK Only | Social Systems Lead Auditor - North UK | SGS | Outros | não informado | 2026-11-27 | Remote OK |
| Remoto | UK Only | Senior Marketing Manager | Sibylline Ltd | Outros | não informado | 2026-11-27 | Remote OK |
| Remoto | US Only | Director, Sales - Retail Merchandising Analytics | NielsenIQ | Outros | US$ 117.500–130.000 | 2026-11-27 | Remote OK |
| Remoto | US Only | Client Manager, Retail Collaboration | NielsenIQ | Outros | US$ 83.700–95.000 | 2026-11-27 | Remote OK |
| Remoto | UK Only | Senior Microsoft Dynamics 365 Consultant | Version 1 | Outros | não informado | 2026-11-27 | Remote OK |
| Remoto | US Only | Account Manager, Financial Services Team | NielsenIQ | Outros | US$ 83.700–85.000 | 2026-11-27 | Remote OK |
| Remoto | US Only | Bilingual Spanish Customer Support Specialist | Experian | Outros | não informado | 2026-11-27 | Remote OK |
| Remoto | Canada Only | Bilingual French Support Representative - Streaming Services | Sutherland | Outros | não informado | 2026-11-27 | Remote OK |
| Remoto | US Only | Subsidiary General Ledger Accountant | Vultr | Outros | não informado | 2026-11-27 | Remote OK |
| Remoto | Canada Only | Founding Engineer | 3Y Health | Ciência da Computação | US$ 150.000–200.000 | 2026-11-27 | Remote OK |
| Remoto | Canada Only | Senior Software Engineer | 3Y Health | Ciência da Computação | US$ 150.000–200.000 | 2026-11-27 | Remote OK |
| Remoto | Asia | Software Engineer - Backend | Sardine | Ciência da Computação | US$ 3.000.000–5.000.000 | 2026-11-27 | Remote OK |
| Remoto | US Only | Manager, DC Commercial Diligence | Vultr | Outros | não informado | 2026-11-27 | Remote OK |
| Remoto | US Only | Senior Forward Deployed Engineer (United States) | Coder Technologies Inc. | Ciência da Computação | US$ 160.000–246.000 | 2026-11-27 | Remote OK |
| Remoto | US Only | Associate, External Resource Management | Snowflake | Outros | US$ 75.000–98.700 | 2026-11-27 | Remote OK |
| Remoto | US Only | Senior Account Executive (US West) | Coder Technologies Inc. | Outros | US$ 123.000–167.000 | 2026-11-27 | Remote OK |
| Remoto | US Only | VP of Brand and Communications | Oscilar | Outros | US$ 293.500–329.600 | 2026-11-27 | Remote OK |
| Remoto | Toronto | Senior Software Developer | Loopio Inc. | Ciência da Computação | US$ 125.300–167.000 | 2026-11-27 | Remote OK |
| Portugal | Lisboa | DevOps/Platform Engineer | Neotalent Conclusion | Ciência da Computação | não informado | 26/11/2026 | ITJobs.pt |
| Suécia | Linköping | Mjukvaruutvecklare inom inbyggda system | Sigma Technology Embedded Solutions AB | Ciência da Computação | não informado | 2026-11-26 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Junior DevOps Engineer|Linköping | NXT Interim AB | Ciência da Computação | não informado | 2026-11-26 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Umeå | Staff scientist inom tillämpning av in vitro-  och in vivo-modeller | Umeå Universitet | Biotecnologia | não informado | 2026-11-26 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Hardware Quality Assurance Engineer | MultiMind Holding AB | Interseção | não informado | 2026-11-26 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Lund | Projektassistent tidsbegränsad 100 % | Lunds Universitet | Biotecnologia | não informado | 2026-11-26 | Arbetsförmedlingen (JobSearch API) |
| Remoto | Europe | Partner Sales Manager - EMEA Central (Eastern Europe) | Snowflake | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | District Manager, Majors Financial Services | Snowflake | Outros | US$ 190.000–249.375 | 2026-11-26 | Remote OK |
| Remoto | Europe | MSP Account Executive - DACH | Rubrik Job Board | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | Asia | Account Executive, Japan | Socket | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Director, Demand Generation | ClickUp | Outros | US$ 235.000–302.000 | 2026-11-26 | Remote OK |
| Remoto | US Only | Senior Service Delivery Manager | Vultr | Outros | US$ 150.000–160.000 | 2026-11-26 | Remote OK |
| Remoto | US Only | Service Delivery Manager | Vultr | Outros | US$ 135.000–150.000 | 2026-11-26 | Remote OK |
| Remoto | US Only | Customer Success Manager | Outmarket AI | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Support Operations Lead | Zip | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | Europe | Senior Frontend Engineer | LastPass | Ciência da Computação | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Customer Service Representative | Vultr | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Content Engineer, Developer Documentation | LiveKit | Ciência da Computação | US$ 170.000–230.000 | 2026-11-26 | Remote OK |
| Remoto | Europe | Enterprise Sales Engineer - Germany | Datadog | Ciência da Computação | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Staff Compliance Engineer | LiveKit | Ciência da Computação | US$ 230.000–275.000 | 2026-11-26 | Remote OK |
| Remoto | US Only | Sr Dynamics 365 App Developer (remote) | Protective Life | Ciência da Computação | US$ 84.000–125.000 | 2026-11-26 | Remote OK |
| Remoto | US Only | Senior Energy Markets Analyst, PJM | Voltus | Outros | US$ 98.000–120.000 | 2026-11-26 | Remote OK |
| Remoto | US Only | Sales Engineer | Ethena | Ciência da Computação | US$ 125.000–150.000 | 2026-11-26 | Remote OK |
| Remoto | US Only | Senior Director, Client Service (FIT) | Bounteous | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | UK Only | Android Developer | Airalo | Ciência da Computação | US$ 74.800–112.200 | 2026-11-26 | Remote OK |
| Remoto | US Only | Senior Accountant | Ethena | Outros | US$ 115.000–135.000 | 2026-11-26 | Remote OK |
| Remoto | US Only | Senior Engineering Manager - Agentic Products | Spotify | Ciência da Computação | não informado | 2026-11-26 | Remote OK |
| Remoto | Canada Only | Director of Software Engineering | Warner Music Group | Ciência da Computação | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Partner Solution Architect, Partner Center of Excellence | agiloft | Interseção | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Head of Professional Services, NICE | TTEC Digital | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Developer Advocate - Network APIs | aduna | Ciência da Computação | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Enterprise Account Executive - Western US | agiloft | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | UK Only | Sales Director - Quality | Veeva Systems | Biotecnologia | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Partner Director, Federal | Netomi | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Enterprise Account Executive - New York | zimperium | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Paid Media Manager (Remote) | Silverback Strategies | Outros | US$ 80.000–90.000 | 2026-11-26 | Remote OK |
| Remoto | US Only | Account Executive - Chicago | Saviynt | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Brazilian Subject Matter Expert in Games, Puzzles & Play | Welo Data | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Sales Engineer, US East | Secure Code Warrior | Ciência da Computação | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Consultant - People Science | Veeva Systems | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Strategic Account Executive - NYC | Saviynt | Outros | US$ 180.000–200.000 | 2026-11-26 | Remote OK |
| Remoto | US Only | Client Account Executive | Jobgether | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Product Marketing Manager - Ostro | Veeva Systems | Outros | não informado | 2026-11-26 | Remote OK |
| Portugal | Lisboa | Frontend Developer – React | YellowIpe | Ciência da Computação | não informado | 25/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Frontend Developer | YellowIpe | Ciência da Computação | não informado | 25/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Frontend Developer (Angular) | HOT | Ciência da Computação | não informado | 25/11/2026 | ITJobs.pt |
| Portugal | Lisboa | SRE Engineer | Neotalent Conclusion | Ciência da Computação | não informado | 25/11/2026 | ITJobs.pt |
| Espanha | Comunidad Valenciana | Desarrolladores/as Java, Angular, Oracle (Híbrido) | Grupo Digital | Ciência da Computação | não informado | 2026-11-25 | Ticjob.es |
| Espanha | Andalucía | Security & Trust Architect - Málaga | Híbrido | Grupo Digital | Ciência da Computação | não informado | 2026-11-25 | Ticjob.es |
| Espanha | Madrid | Técnico/a Nómina y SS (Peoplenet) Híbrido | Grupo Digital | Outros | não informado | 2026-11-25 | Ticjob.es |
| Suécia | Umeå | Utvecklare inom mjukvara till Umeå! | Academic Work Sweden AB | Ciência da Computação | não informado | 2026-11-25 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Uppsala | Forskare med inriktning mot det florala mikrobiomets roll | Sveriges Lantbruksuniversitet | Biotecnologia | não informado | 2026-11-25 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Lysekil | Miljöanalysspecialist till SLU Aqua, Lysekil | Sveriges Lantbruksuniversitet | Interseção | não informado | 2026-11-25 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Semestervikariat BMA/biolog, laboratoriemedicin | REGION ÖSTERGÖTLAND | Biotecnologia | não informado | 2026-11-25 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Uppsala | Laboratorieingenjör | Sveriges Lantbruksuniversitet | Biotecnologia | não informado | 2026-11-25 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Uppsala | Laboratory Engineer | Sveriges Lantbruksuniversitet | Interseção | não informado | 2026-11-25 | Arbetsförmedlingen (JobSearch API) |
| Remoto | UK Only | Commercial Manager - Europe | Lyra Health | Outros | US$ 51.000–70.000 | 2026-11-25 | Remote OK |
| Remoto | US Only | SEO - Manager | Bounteous | Outros | não informado | 2026-11-25 | Remote OK |
| Remoto | US Only | Manager, Account Managment | agiloft | Outros | não informado | 2026-11-25 | Remote OK |
| Remoto | US Only | Creative Director | Luxury Presence | Outros | US$ 185.000–215.000 | 2026-11-25 | Remote OK |
| Remoto | US Only | Account Executive | IDMWORKS | Outros | não informado | 2026-11-25 | Remote OK |
| Remoto | US Only | Lifecycle Marketing Manager | Lifeforce | Outros | US$ 85.000–135.000 | 2026-11-25 | Remote OK |
| Remoto | US Only | Director of Sales, North America | Insider One | Outros | não informado | 2026-11-25 | Remote OK |
| Remoto | Canada Only | Regional Sales Manager (Automotive Software Sales) | Keyloop | Ciência da Computação | não informado | 2026-11-25 | Remote OK |
| Remoto | US Only | Enterprise Sales Executive | Loadsmart | Outros | US$ 127.000–150.000 | 2026-11-25 | Remote OK |
| Remoto | UK Only | English to Belarusian Review Lead for UI, Marketing & Product Content | Welo Data | Outros | não informado | 2026-11-25 | Remote OK |
| Espanha | Madrid | Senior IBM FileNet Technical Consultant / SME | Grupo Digital | Outros | não informado | 2026-11-24 | Ticjob.es |
| Suécia | Stockholm | Data Engineer | NORLA AB | Ciência da Computação | não informado | 2026-11-24 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Lysekil | Två miljöanalysassistenter med mycket fälttjänstgöring, SLU Aqua Lysekil | Sveriges Lantbruksuniversitet | Interseção | não informado | 2026-11-24 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Uppsala | Laboratorieingenjörer till Quality Control Mikrobiologi | Fresenius Kabi AB | Biotecnologia | não informado | 2026-11-24 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Härnösand | Företagsläkare till Regionhälsan, Sundsvall | REGION VÄSTERNORRLAND | Biotecnologia | não informado | 2026-11-24 | Arbetsförmedlingen (JobSearch API) |
| Portugal | Lisboa | Mid-Level Java/GCP Technical Lead | ITDS Portugal | Outros | não informado | 23/11/2026 | ITJobs.pt |
| Portugal | não informado | Tech Lead Frontend | Neotalent Conclusion | Ciência da Computação | não informado | 23/11/2026 | ITJobs.pt |
| Suécia | Göteborg | Embedded utvecklare inom VHDL/FGPA | Friday Väst AB | Ciência da Computação | não informado | 2026-11-23 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Jönköping | Mjukvaruutvecklare C# | Procruitment AB | Ciência da Computação | não informado | 2026-11-23 | Arbetsförmedlingen (JobSearch API) |
| Suécia | MALMÖ | Laboratorietekniker - Kvalitetskontroll (QC) Kimrök Kemiindustrin | Norcarb Engineered Carbons AB | Biotecnologia | não informado | 2026-11-23 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Researcher in Bioinformatics | Göteborgs Universitet | Biotecnologia | não informado | 2026-11-23 | Arbetsförmedlingen (JobSearch API) |
| Portugal | Lisboa | Software Engineer (Java) | Devoteam | Ciência da Computação | não informado | 22/11/2026 | ITJobs.pt |
| Portugal | não informado | AWS Cloud Engineer | Neotalent Conclusion | Ciência da Computação | não informado | 22/11/2026 | ITJobs.pt |
| Suécia | GÖTEBORG | Forensisk tekniker - vapen till Nationellt Forensiskt Centrum | Polismyndigheten | Outros | não informado | 2026-11-21 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Junior utvecklare inom Embedded C/C++ | AFRY AB | Ciência da Computação | não informado | 2026-11-20 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Arboga | Senior mjukvaruutvecklare | SAAB Aktiebolag | Ciência da Computação | não informado | 2026-11-20 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Data Engineer | Cognizant Technology Solutions Sweden AB | Ciência da Computação | não informado | 2026-11-20 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Uppsala | Biolog med inriktning marina däggdjur - vikariat | Statens Veterinärmedicinska Anstalt | Biotecnologia | não informado | 2026-11-20 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Sundsvall | Vi söker naturvärdesinventerare och entreprenörer till SCA Skog och Skötsel | SCA Forest Products Aktiebolag | Biotecnologia | não informado | 2026-11-20 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Uppsala | Laboratorietekniker Uppsala | Jurek Recruitment & Consulting AB | Biotecnologia | não informado | 2026-11-20 | Arbetsförmedlingen (JobSearch API) |
| Portugal | Lisboa | Site Reliability Engineer (SRE) | KWAN | Ciência da Computação | não informado | 19/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Site Reliability Engineer | KWAN | Ciência da Computação | não informado | 19/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Database Platform Engineer | Sonae MC | Ciência da Computação | não informado | 19/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Data Platform Engineer | KCS IT | Ciência da Computação | não informado | 19/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Platform Engineer | Sonae MC | Ciência da Computação | não informado | 19/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Senior Platform Engineer | Fyld | Ciência da Computação | não informado | 19/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Cloud e Data Platform Engineer | KCS IT | Ciência da Computação | não informado | 19/11/2026 | ITJobs.pt |
| Portugal | Porto | Android Developer | Ebankit - Omnichannel Innovation | Ciência da Computação | não informado | 19/11/2026 | ITJobs.pt |
| Espanha | Madrid | Solution Architect - Security & IAM | Remoto | Grupo Digital | Ciência da Computação | não informado | 2026-11-19 | Ticjob.es |
| Suécia | FINSPÅNG | Metallograf till Gränges | DC Talents AB | Biotecnologia | não informado | 2026-11-19 | Arbetsförmedlingen (JobSearch API) |
| Espanha | Madrid | DevOps Automation Engineer (Ansible) | remoto España | Grupo Digital | Ciência da Computação | não informado | 2026-11-18 | Ticjob.es |
| Espanha | Madrid | Consultor/a SAP SuccessFactors Learning (LMS) | Remoto | Grupo Digital | Outros | não informado | 2026-11-18 | Ticjob.es |
| Suécia | LUND | Bioinformatician with experience in eDNA and AI | Microdentify Sweden AB | Interseção | não informado | 2026-11-18 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Företagsläkare – konsultuppdrag i hela Sverige | Medcura AB | Outros | não informado | 2026-11-18 | Arbetsförmedlingen (JobSearch API) |
| Portugal | Lisboa | SAP SD Consultant – Master Data & EDI | YellowIpe | Ciência da Computação | não informado | 17/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Backend Developer – .NET / Azure | YellowIpe | Ciência da Computação | não informado | 17/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Mid-Level Java AEM Backend Developer | Aubay | Ciência da Computação | não informado | 17/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Senior Java Backend Developer | IT House - Global Business Solutions | Ciência da Computação | não informado | 17/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Kotlin Backend Engineer | Adentis | Ciência da Computação | não informado | 17/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Python Backend Engineer | Neotalent Conclusion | Ciência da Computação | não informado | 17/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Senior Backend Software Engineer | Dellent | Ciência da Computação | não informado | 17/11/2026 | ITJobs.pt |
| Espanha | Madrid | Desarrollador/a WMB (WebSphere Message Broker) (Remoto) | Grupo Digital | Outros | não informado | 2026-11-17 | Ticjob.es |
| Suécia | Karlskrona | Erfaren utvecklare till Softhouse | Softhouse Nordic AB | Ciência da Computação | não informado | 2026-11-17 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Data Engineer | Charlie AB | Ciência da Computação | não informado | 2026-11-17 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Malmö | Data Engineer | Sigma Industry Evolution AB | Ciência da Computação | não informado | 2026-11-17 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Malmö | Data Engineer | IKEA IT Aktiebolag | Ciência da Computação | não informado | 2026-11-17 | Arbetsförmedlingen (JobSearch API) |
| Espanha | Madrid | Analista Programador PHP / PHPRunner  España | Grupo Digital | Outros | não informado | 2026-11-16 | Ticjob.es |
| Espanha | Madrid | Consultor/a SAP SuccessFactors (ECP) Temporal | Grupo Digital | Outros | não informado | 2026-11-16 | Ticjob.es |
| Espanha | País Vasco | Técnico de Sistemas - Especialista en Microsoft | S&M Services | Outros | não informado | 2026-11-16 | Ticjob.es |
| Suécia | Linköping | Utvecklare inom Embedded C/C++ | AFRY AB | Ciência da Computação | não informado | 2026-11-16 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | IT-specialist DevOps | Svenska Kraftnät | Ciência da Computação | não informado | 2026-11-16 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Karlskrona (KARLS) | Laboratory Engineer | NKT HV Cables AB | Interseção | não informado | 2026-11-16 | Arbetsförmedlingen (JobSearch API) |
| Portugal | Lisboa | Senior Fullstack Java & React Developer | Dellent | Ciência da Computação | não informado | 13/11/2026 | ITJobs.pt |
| Espanha | Madrid | Gestor Observabilidad " Eventos"  Remoto  España | Grupo Digital | Outros | não informado | 2026-11-13 | Ticjob.es |
| Suécia | Stockholm | BI Utvecklare till Stockholms stad | Stockholms kommun | Ciência da Computação | não informado | 2026-11-13 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Biolog/Biomedicinsk analytiker inom precisionsmedicin | REGION ÖSTERGÖTLAND | Biotecnologia | não informado | 2026-11-13 | Arbetsförmedlingen (JobSearch API) |
| Portugal | Lisboa | Senior Mobile Developer - React Native | YellowIpe | Ciência da Computação | não informado | 12/11/2026 | ITJobs.pt |
| Suécia | Sundsvall | DevOps Engineer | Knightec Group Software and Cloud AB | Ciência da Computação | não informado | 2026-11-12 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | 1:e forskningsingenjör inom biofysik | Göteborgs Universitet | Biotecnologia | não informado | 2026-11-12 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Avonova Hälsa söker nationell medicinsk ledningsansvarig företagsläkare | Avonova Hälsa AB | Biotecnologia | não informado | 2026-11-12 | Arbetsförmedlingen (JobSearch API) |
| Portugal | Lisboa | Data Analyst | Neotalent Conclusion | Ciência da Computação | não informado | 11/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Data Engineer | HOT | Ciência da Computação | não informado | 11/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Azure Data Engineer | YellowIpe | Ciência da Computação | não informado | 11/11/2026 | ITJobs.pt |
| Portugal | Lisboa | AI Data Scientist | YellowIpe | Ciência da Computação | não informado | 11/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Senior Data Engineer | HOT | Ciência da Computação | não informado | 11/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Data Quality Engineer | YellowIpe | Interseção | não informado | 11/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Big Data Hadoop Developer | Dellent | Ciência da Computação | não informado | 11/11/2026 | ITJobs.pt |
| Espanha | Madrid | Ingeniero/a (SRE) | Observabilidad | Remoto España | Grupo Digital | Ciência da Computação | não informado | 2026-11-11 | Ticjob.es |
| Espanha | Madrid | Consultor/a  Observabilidad | Dynatrace / Elastic |  Remoto  España | Grupo Digital | Outros | não informado | 2026-11-11 | Ticjob.es |
| Suécia | Stockholm | Full Stack utvecklare | ELKAB Studios AB | Ciência da Computação | não informado | 2026-11-11 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Kiruna | Biolog | AFRY AB | Biotecnologia | não informado | 2026-11-11 | Arbetsförmedlingen (JobSearch API) |
| Espanha | Madrid | Consultor/a  SAP Analytics, BW y Datasphere | Grupo Digital | Ciência da Computação | não informado | 2026-11-10 | Ticjob.es |
| Espanha | Madrid | Consultor/a SAP FICA (CFM) Remoto (Horario 13:00 a 22:00 h) | Grupo Digital | Outros | não informado | 2026-11-10 | Ticjob.es |
| Espanha | Madrid | Consultor/a SAP Ariba SLP  España  Remoto | Grupo Digital | Outros | não informado | 2026-11-10 | Ticjob.es |
| Suécia | Linköping | Senior Mjukvaruutvecklare | Combitech Aktiebolag | Ciência da Computação | não informado | 2026-11-10 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Bromma | Backend Utvecklare PL/SQL | Aktiebolaget Trav och Galopp | Ciência da Computação | não informado | 2026-11-09 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Data Engineer | Gears of Leo AB | Ciência da Computação | não informado | 2026-11-09 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Umeå | Labchef till IVF-lab | Livio AB | Biotecnologia | não informado | 2026-11-09 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Örebro | Mjukvaruutvecklare C/C++ | Krets Consulting Group AB | Ciência da Computação | não informado | 2026-11-06 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Senior mjukvaruutvecklare Embedded | AFRY AB | Ciência da Computação | não informado | 2026-11-06 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | DevOps Engineer | Eccera Professionals AB | Ciência da Computação | não informado | 2026-11-06 | Arbetsförmedlingen (JobSearch API) |
| Portugal | Lisboa | Security Expert | YellowIpe | Ciência da Computação | não informado | 05/11/2026 | ITJobs.pt |
| Portugal | Lisboa | AWS Security Architect | Integer Consulting | Ciência da Computação | não informado | 05/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Security Engineer | HOT | Ciência da Computação | não informado | 05/11/2026 | ITJobs.pt |
| Suécia | Linköping | IaC utvecklare Linux | NXT Interim Stockholm AB | Ciência da Computação | não informado | 2026-11-05 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Laboratorieingenjör till diagnostikföretag i Stockholm | Wrknest AB | Interseção | não informado | 2026-11-05 | Arbetsförmedlingen (JobSearch API) |
| Portugal | Lisboa | FullStack Developer | HOT | Ciência da Computação | não informado | 04/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Mobile Solutions Architect | YellowIpe | Ciência da Computação | não informado | 04/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Programador Mobile Flutter | HOT | Ciência da Computação | não informado | 04/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Flutter Developer | YellowIpe | Ciência da Computação | não informado | 04/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Senior .NET Developer | Dellent | Ciência da Computação | não informado | 04/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Deskside Support | Olisipo | Ciência da Computação | não informado | 04/11/2026 | ITJobs.pt |
| Suécia | Göteborg | Data Engineer | Etraveli Group AB | Ciência da Computação | não informado | 2026-11-04 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Gothenburg | DevOps Engineer | Explipro Group AB | Ciência da Computação | não informado | 2026-11-04 | Arbetsförmedlingen (JobSearch API) |
| Portugal | não informado | Ingénieur/ Ingénieure BI / Data | Dellent | Ciência da Computação | não informado | 03/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Senior Python Developer | Neotalent Conclusion | Ciência da Computação | não informado | 03/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Engenheiro de AI/ML | HOT | Ciência da Computação | não informado | 03/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Senior Data Scientist | agap2IT | Ciência da Computação | não informado | 03/11/2026 | ITJobs.pt |
| Portugal | Lisboa | Data Analyst | HOT | Ciência da Computação | não informado | 03/11/2026 | ITJobs.pt |
| Espanha | Madrid | Técnico/a de Redes y Seguridad Junior - (presencial) | Grupo Digital | Outros | não informado | 2026-11-03 | Ticjob.es |
| Suécia | Jönköping | Mjukvaruutvecklare inom testutrustning | Procruitment AB | Ciência da Computação | não informado | 2026-11-03 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Data Engineer | Eccera Professionals AB | Ciência da Computação | não informado | 2026-11-03 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Senior utvecklare med AI-fokus | Knowit Aktiebolag (publ) | Ciência da Computação | não informado | 2026-11-02 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Embedded Utvecklare - Försvarsindustri | Knowit Aktiebolag (publ) | Ciência da Computação | não informado | 2026-11-02 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Mjukvaruutvecklare inom simuleringsteknik | New Terms AB | Interseção | não informado | 2026-11-02 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Mjukvaruutvecklare inom försvarsindustri | Knowit Aktiebolag (publ) | Ciência da Computação | não informado | 2026-11-02 | Arbetsförmedlingen (JobSearch API) |
| Suécia | GÖTEBORG | Vi söker Marinbiolog | VI SVENSKA FISKARE IDEELL FÖREN | Biotecnologia | não informado | 2026-11-02 | Arbetsförmedlingen (JobSearch API) |
| Portugal | Lisboa | QA Engineer | YellowIpe | Ciência da Computação | não informado | 29/10/2026 | ITJobs.pt |
| Portugal | Lisboa | Business Analyst (QA) | Dellent | Ciência da Computação | não informado | 29/10/2026 | ITJobs.pt |
| Portugal | Lisboa | QA Engineer - Manual Testing | YellowIpe | Ciência da Computação | não informado | 29/10/2026 | ITJobs.pt |
| Espanha | Madrid | Desarrollador/a de Aplicaciones Python y JavaScript | Torrejón de Ardoz | Híbrido | Grupo Digital | Outros | não informado | 2026-10-28 | Ticjob.es |
| Espanha | Madrid | Consultor/a SAP Logística (MM/SD) Temporal | Grupo Digital | Outros | não informado | 2026-10-28 | Ticjob.es |
| Suécia | Jönköping | Senior utvecklare inom .NET | AFRY AB | Ciência da Computação | não informado | 2026-10-28 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Ljungby | Mjukvaruutvecklare Tecnau | Purple Rekrytering & Interim AB | Ciência da Computação | não informado | 2026-10-28 | Arbetsförmedlingen (JobSearch API) |
| Espanha | Madrid | Técnico/a DevSecOps Junior 7:30-15:30h (Remoto 100 %) | Grupo Digital | Ciência da Computação | não informado | 2026-10-26 | Ticjob.es |
| Espanha | Madrid | Consultor/a SAP S/4Hana IIS & MM (Remoto) | Grupo Digital | Outros | não informado | 2026-10-26 | Ticjob.es |
| Suécia | Göteborg | Junior .NET utvecklare | CANEA Partner Group Aktiebolag | Ciência da Computação | não informado | 2026-10-26 | Arbetsförmedlingen (JobSearch API) |
| Espanha | Madrid | Data & AI / Full-Stack Software Engineer ** ASPERA | Grupo Digital | Ciência da Computação | não informado | 2026-10-23 | Ticjob.es |
| Espanha | Madrid | Analista Programador/a Senior SAP HCM (Temporal) | Grupo Digital | Outros | não informado | 2026-10-13 | Ticjob.es |
| Espanha | Madrid | Consultor/a SAP SuccessFactors (SFSF) Remoto | Grupo Digital | Outros | não informado | 2026-10-13 | Ticjob.es |
| Suécia | Stockholm | Data Engineer | Newsec Property Asset Management Sweden AB | Ciência da Computação | não informado | 2026-10-13 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | DevOps Engineer | AFRY AB | Ciência da Computação | não informado | 2026-10-13 | Arbetsförmedlingen (JobSearch API) |
| Suécia | GÖTEBORG | DevOps Engineer | Zool Engineering AB | Ciência da Computação | não informado | 2026-10-12 | Arbetsförmedlingen (JobSearch API) |
| Espanha | Madrid | Desarrollador/a Senior Core Banking (Híbrido) | Grupo Digital | Ciência da Computação | não informado | 2026-10-09 | Ticjob.es |
| Suécia | Uppsala | Labbingenjör inom frisättning till Uppsala | Wrknest AB | Biotecnologia | não informado | 2026-10-08 | Arbetsförmedlingen (JobSearch API) |
| Espanha | Andalucía | Especialistas / Arquitecto/a Datos, Grafos y Ontologías (Remoto) | Grupo Digital | Outros | não informado | 2026-10-07 | Ticjob.es |
| Espanha | Cataluña | Consultor/a Funcional SAP T&RM / FI-CA (Remoto) | Grupo Digital | Outros | não informado | 2026-10-05 | Ticjob.es |
| Espanha | não informado | Consultor SAP SD & LE SAP logístico Barcelona Remoto | Grupo Digital | Outros | não informado | 2026-09-30 | Ticjob.es |
| Espanha | Andalucía | SAP HCM / Payroll Senior - Getafe o Sevilla - Presencial | Grupo Digital | Outros | não informado | 2026-09-25 | Ticjob.es |
| Espanha | Andalucía | SAP PP Senior / Expert - Sevilla o Getafe - Presencial | Grupo Digital | Outros | não informado | 2026-09-25 | Ticjob.es |
| Espanha | Andalucía | Senior SEO & GEO Strategist - E-E-A-T & AI Search | 100 % Remoto | Grupo Digital | Ciência da Computação | não informado | 2026-09-25 | Ticjob.es |
| Espanha | Madrid | Desarrollo WMS Gran Consumo | España | Remoto | Grupo Digital | Outros | não informado | 2026-09-24 | Ticjob.es |
| Espanha | Madrid | Técnico/a de Contabilidad y Subvenciones (100% Remoto) | Grupo Digital | Outros | não informado | 2026-09-16 | Ticjob.es |
| Suécia | Göteborg | Senior Java utvecklare | Deverything AB | Ciência da Computação | não informado | 2026-09-16 | Arbetsförmedlingen (JobSearch API) |
| Suécia | não informado | Företagsläkare | HÄLSOLÄNKEN Aktiebolag | Biotecnologia | não informado | 2026-09-16 | Arbetsförmedlingen (JobSearch API) |
| Espanha | Madrid | Full Stack Developer Java (AI-Native) Inglés Alto | Grupo Digital | Ciência da Computação | não informado | 2026-09-15 | Ticjob.es |
| Espanha | Madrid | Desarrollador/a Senior Drupal — España · Remoto | Grupo Digital | Outros | não informado | 2026-09-14 | Ticjob.es |
| Espanha | Castilla y León | Técnico/a Comunicaciones En Servicio Emergencias Sector Público | Telefónica Soluciones de Outsourcing | Outros | não informado | 2026-09-11 | Ticjob.es |
| Suécia | Stockholm | Erfaren DevOps Engineer | Kumpan Sweden AB | Ciência da Computação | não informado | 2026-09-11 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | DevOps Engineer | ConsultingIT Stockholm AB | Ciência da Computação | não informado | 2026-09-03 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Luleå | Utvecklare med GIS-erfarenhet | Softhouse Nordic AB | Ciência da Computação | não informado | 2026-08-19 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Azure DevOps Specialist | A Hub AB | Ciência da Computação | não informado | 2026-08-14 | Arbetsförmedlingen (JobSearch API) |
| Espanha | Galicia | Operador/a de Sistemas Distribuidos (Unix / Entornos Mixtos) 24x7 | ISS Profesionalia | Outros | não informado | 2026-08-10 | Ticjob.es |
| Espanha | Galicia | Operador/a de Sistemas Mainframe (z/OS) 24x7 | ISS Profesionalia | Outros | não informado | 2026-08-10 | Ticjob.es |
| Suécia | Stockholm | Företagsläkare till Kry Företag i Stockholm | Kry Primärvård AB | Biotecnologia | não informado | 2026-07-10 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Embedded Mjukvaruutvecklare | Consat Digital Solutions AB | Ciência da Computação | não informado | 2026-07-08 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Data Engineer | Viaplay Group Sweden AB | Ciência da Computação | não informado | 2026-06-23 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Senior Mjukvaruutvecklare | Sigma Embedded Engineering AB | Ciência da Computação | não informado | 2026-06-12 | Arbetsförmedlingen (JobSearch API) |
| Alemanha | Frankfurt am Main | Software Entwickler*in für digitale Geldanlage | Union Investment | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Renningen | Software Entwickler (m/w/d) | Exentec Germany GmbH | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Kassel | Software-Entwickler C++ (m/w/d) | KNDS | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bad Laer bei Osnabrück | Software-Entwickler (m/w/d) | B. Strautmann & Söhne GmbH u. Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Kassel | Software-Entwickler (m/w/d) | KNDS | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Duisburg | Software Entwickler – Mainframe (w/m/d) | TARGOBANK | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Brunnthal | Software-Entwickler C# / DevOps (m/w/d) | Multi Leiterplatten GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Besigheim | Senior Software Entwickler (m/w/d) | LQ Mechatronik-Systeme GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Heilbronn | Senior Software Entwickler (m/w/d) | Critalog GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Dresden | Software-Entwickler – Microservices und systemnahe Programmierung (m/w/d) | secunet Security Networks AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Software-Entwickler*in Geo- und Netzinformationssystem | Stromnetz Berlin GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Augsburg | (Junior) Fullstack Software Entwickler (m/w/d) Camper | CHECK24 | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Vechta | Embedded-Software-Entwickler (m/w/d) | FERCHAU – Connecting People and Technologies | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Solingen | Software-Entwickler Schwerpunkt Schnittstellenentwicklung (m/w/d) | item Industrietechnik GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Losheim am See | Software-Entwickler (Delphi) (m/w/d) | KÜS-Bundesgeschäftsstelle | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ravensburg | Senior Software Entwickler Delphi (m/w/d) | Wolters Kluwer Tax & Accounting Deutschland GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart | Full Stack Software Entwickler (m/w/d) – Software Security & Vulnerability Management | Optica Abrechnungszentrum Dr. Güldener GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Schramberg | Full Stack Software Entwickler (w/m/d) Lasersteuerungssysteme | TRUMPF Laser SE | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Heilbronn | (Junior) Embedded Software Entwickler (m/w/d) | FERCHAU – Connecting People and Technologies | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Kißlegg | Software-Entwickler (m/w/d) – Embedded & Windows-Applikationen | GLW GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Duisburg | Software Entwickler - Mainframe (w/m/d) | TARGOBANK | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hannover, Münster, Frankfurt am Main | Fullstack Software-Entwickler für die Internet-Filiale (m/w/d) | Finanz Informatik GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart | Full Stack Software Entwickler (m/w/d) | Optica Abrechnungszentrum Dr. Güldener GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Augsburg | (Junior) Software-Entwickler/in C++ (m/w/d) | CADENAS GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Eitorf | Software-Entwickler/in (m/w/d) Schwerpunkt Microsoft Dynamics NAV / Data Engineer | Johannes Gerstäcker Verlag GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Java Fullstack Software-Entwickler*in | Stromnetz Berlin GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Puchheim | SPS-Software-Entwickler Automatisierungstechnik (m/d/w) | SINGULUS TECHNOLOGIES AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Wiernsheim | Software-Entwickler C++/MFC und .NET Core/C#/Angular für Windows (m/w/d) | Kuhnle Computer-Software GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Fullstack Software-Entwickler*in Web-Plattform | Stromnetz Berlin GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln, Ratingen bei Düsseldorf | Java Software Entwickler (m/w/d) | SEVEN PRINCIPLES GROUP | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Wangen | Software-Entwickler/in  Tech-Lead /(m/w/d) | Stender GmbH – Technische Kommunikation | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Würzburg | Software-Entwickler / Low-Code Developer (m/w/d) – Digital Banking & Atruvia | Fürstlich Castell'sche Bank, Credit-Casse AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Software Entwickler Android / iOS / Flutter (m/w/d) - Mid-Level & Senior - Sehr gutes Deutsch (C1+) - Berlin - Programmierer - Mobile App Developer - Engineer | CHEQSITE GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bochum, Berlin | SAP Entwickler / IT Software Engineer SAP PM/EAM (m/w/d) | Vonovia | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Maulburg bei Freiburg | Softwareentwickler (w/m/d) | Endress+Hauser SE+Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Regensburg, Deggendorf | Softwareentwickler (m/w/d) | FERCHAU – Connecting People and Technologies | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ravensburg, Hamburg | Softwareentwickler (m/w/d) | SCHULER KONSTRUKTIONEN GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Darmstadt, München, Berlin, Köln, Ludwigsburg | Softwareentwickler (m/w/d) | BAYOONET AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hannover | Software Developer:in | HDI Global | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Berichtentwickler / Data Engineer (m/w/d) | ABK Allgemeine Beamten Bank AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln, Düsseldorf, Münster, Dortmund, Home-Office | Data Engineer (m/w/d) - Dateningenieur | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | Data Engineer Analytics (m/w/d) | REWE GROUP | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Essen | Data Engineer – Marketing & Loyalty Analytics (m/w/d) | ALDI Einkauf SE & Co. oHG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Hamburg | (Senior) Data Engineer | Vattenfall | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf | (Senior) Data Engineer (gn) | iq digital media marketing gmbh | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | Senior Data Engineer (w/m/d) Cloud/Big Data | Cologne Intelligence | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mauerstetten | BI- und Data-Analytics-Engineer (m/w/d) | Chr. Mayr GmbH + Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bielefeld | Data & AI Engineer (m/w/d) | Dr. August Oetker Nahrungsmittel KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf | Data Engineer (d/w/m) Microsoft Data Warehouse & BI | LEG Technologie und Digitalisierung GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Dortmund, Graz | Data Engineer (f/m/x) | NETCONOMY GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mannheim | Big Data Engineer (m/w/d) | Solve42 GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bonn | Data Engineer (m/w/d) | General-Anzeiger Bonn | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Hamburg, Frankfurt am Main, Düsseldorf, München, Stuttgart | Data Engineer (all genders) | PRODYNA SE | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Essen | Team Lead Data Engineering (m/w/d) | Deichmann SE | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Münster | Data Engineer (m/w/d) | sanotact GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Dresden, Düsseldorf, Frankfurt, Hamburg, Karlsruhe, Kassel, Köln, Mannheim, München, u.a. | Data Engineer (m/w/d) Data Platforms & AI | PTA GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | Senior Data Engineer (w/m/d) | TÜV SÜD AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Data Engineer (m/w/d) – Datenmanagement | S Rating und Risikosysteme GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | (Senior) Data Engineer (w/m/d) | Cofinpro AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf | Data Engineer Solution Architect (m/w/d) - Google BigQuery & Looker | RHEINISCHE POST Medien GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Kleve | Data Engineer (m/w/d) (Mid-Senior) | scheufler.it GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Massing | Senior Data Engineering Specialist (m/w/d) | MjAMjAM Petfood GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Biberach | Data Engineer Bereich Shared Service Center IT (m/w/d) | Liebherr-Components Biberach GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | St. Georgen im Schwarzwald, Hannover, bundesweit, Home-Office | Senior Data Engineer (m/w/d) | M&M Software GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Data Engineer (m/w/d) | IntReal Solutions GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit, Berlin, Frankfurt, Hamburg, Köln, Leipzig, München | Senior Data Engineer (m/w/d) | Sopra Steria | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hannover | Senior Cloud Data Engineer (m/w/d) | Swiss Life Deutschland Vertriebsservice GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ochsenhausen | Data Engineer - Data & Analytics (m/w/d) | Liebherr-Hausgeräte Ochsenhausen GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bielefeld | Data Engineer – Production Data und Analytics (m/w/d) | GOLDBECK Produktions GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Schkeuditz | Data & Analytics Engineer (w/m/d) | European Air Transport Leipzig GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Data Engineer (m/w/d) – Datenintegration & BI | SUND GmbH + Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | DATA ENGINEER (M/W/D) | Schmitt Engineering | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Essen | (Senior) ML Engineer / Data Scientist Customer Data (m/w/d) | Deichmann SE | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | Senior Data Engineer and Platform Architect (m/w/d) Application Integration | WWK Lebensversicherung a. G. | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf, Köln, Essen, Münster, Hamburg | Cloud Data Consultant (m/w/d) - Cloud Data Engineer | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bochum | Data Analytics Engineer (m/w/d) | BV Bestseller Verlag GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Sindelfingen | Werkstudent*in E-Systemintegration für Data Engineering und Analytics | Mercedes-Benz AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Neuss | KI & Data Engineer (w/m/d) | Creditreform | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart, Frankfurt/M | Data Engineer / Scientist (m/w/d) Payment | S-Payment GmbH - Ein Unternehmen der DSV-Gruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart, Berlin, Düsseldorf | Junior Data Engineer (m/w/d) | S-Communication Services GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit, Berlin, Frankfurt, Hamburg, Köln, Leipzig, München | Senior Big Data Engineer (m/w/d) | Sopra Steria | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt | Chief Engineer - Data Center Engineering Operations (m/f), DC Engineering and Facility Operations | Amazon Workforce Staffing | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Data Scientist / Data Engineer (m/w/d) – Rating | S Rating und Risikosysteme GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | AWS AI & Data Engineer (m/w/d) | Reply | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Brandenburg | PhD position (f/m/x) - Privacy-Aware Data Engineering | Hasso-Plattner-Institut für Digital Engineering gGmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Duisburg | Senior Data Engineer / Data Architect Risk Regulation (w/m/d) | TARGOBANK | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | Data Engineer (m/w/d) Schwerpunkt Snowflake | Infomotion GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hirschau, München | Data Engineer (m/w/d) - Big Data Platform | Conrad Electronic SE | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Aachen, Aschaffenburg, Berlin, Oldenburg, Karlsruhe | DevOps Engineer (m/w/d) | PSI Software SE Grid & Energy Management | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | DevOps Engineer (m/w/d) | Medical AI Analytics and Information GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Boppard bei Koblenz, Hamburg, Köln, Dortmund, Alzenau | DevOps Engineer (m/w/d) | Ehrhardt + Partner Group | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf, Köln, Frankfurt, Münster | DevOps Engineer (m/w/d) - Full Stack DevOps Entwickler | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart | DevOps Engineer (m/w/d) | S-Management Services GmbH - Ein Unternehmen der DSV-Gruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Heidelberg, Berlin, Ulm | (Senior) DevOps Engineer – Cloud & Platform (mwd) | HMS Analytical Software GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit | DevOps Engineer – Container und Cloud (m/w/d) | SVA System Vertrieb Alexander GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Nürnberg | DevOps-Engineers (m/w/d) in den Bereichen Public Cloud / Plattform­dienste | Bundesamt für Migration und Flüchtlinge | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Wiesbaden | Senior DevOps Engineer (m/w/d) | SVA System Vertrieb Alexander GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Essen | Senior DevOps Engineer (m/w/d) | Deichmann SE | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Leipzig | DevOps Engineer (gn) | Energy2market GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Balingen | DevOps Engineer - Kubernetes & Application Operations (w/m/d) (Remote) | KubeOps GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mühldorf am Inn | DevOps Engineer (m/w/d) | Kufer Software GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Hamburg, Frankfurt am Main, Düsseldorf, München, Stuttgart | DevOps Engineer (all genders) | PRODYNA SE | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Schwaig bei Nürnberg | DevOps Engineer (m/w/d) | devops excellence AG | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Senior DevOps Engineer (m/w/d) | EOS Deutscher Inkasso-Dienst | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Gräfelfing | DevOps Engineer / Platform Engineer (m/w/d) | Allguth GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, München, Stuttgart, Frankfurt, Hamburg | DevOps Engineer (m/w/d) - Cloud DevOps Engineer | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit, Home-Office | Cloud Platform / DevOps Engineer (m/w/d) | epostbox epb GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Oldenburg | DevOps Engineer (w/d/m) | EWE NETZ GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | DevOps Engineer Containerbetrieb | Deutsche Rentenversicherung Bund | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ingolstadt | Cloud Engineer / DevOps (m/w/d) | FERCHAU – Connecting People and Technologies | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg, Kiel | DevOps-Engineer * (m/w/d) | TECCON Consulting & Engineering GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bonn | DevOps Engineer - On Premises Cloud (m/w/d) | Bundesdruckerei-Gruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Starnberg | Senior DevOps-Engineer / Backend-Developer (m/w/d) | Deutsche Kautionskasse  AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Rostock | Senior DevOps Engineer (m/w/d) | Paychex Europe Germany GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Lemwerder, Rendsburg, Bremen, Hamburg | DevOps Engineer / Platform Engineer (m/w/d) | Lürssen Werft Bremen GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | (Senior) DevOps Engineer (m/w/d) Mobilfunk | CHECK24 | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | (Senior) DevOps Engineer (m/w/d) | EDEKABANK AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Erlangen | Senior Azure Cloud DevOps Engineer (m/w/d) | Bertrandt AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ravensburg | OT DevOps Engineer - Equipment Integration (m/w/d) | Vetter Pharma-Fertigung GmbH & Co. KG | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Bonn, Dresden, Hamburg, Jena, Leipzig, Mannheim, München, Rostock oder Stuttgart | Senior Cloud & DevOps Engineer (m/w/d) | Deutsche Telekom MMS GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | DevOps Engineer Schwerpunkt E-Commerce (m/w/d) | Bijou Brigitte | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | DevOps Engineer - OS und Cloud-Management (m/w/d) | Bundesdruckerei-Gruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München, Bonn, Munster | Senior DevOps Engineer Schwerpunkt KI im CERT (m/w/d) | BWI GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Diepenau | Senior DevOps Engineer (m/w/d) | POLIPOL Holding GmbH&Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | DevOps Engineer - Cloud, AI & Java (m/w/d) | SBK Siemens-Betriebskrankenkasse | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mönchengladbach bei Düsseldorf | Toolchain Engineer / DevOps (m/w/d) Fokus C++ & Tool Administration | Scheidt & Bachmann Signalling Systems GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | DevOps Engineer - Platform Services (m/w/d) | Bundesdruckerei-Gruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | DevOps Engineer- ID Management (m/w/d) | Bundesdruckerei-Gruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Karlsruhe, Köln, München, Hamburg, Stuttgart, Erlangen oder Berlin | DevOps Engineer* Linux | inovex GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Erfurt | DevOps Engineer (m/w/d) | Bildungswerk BAU Hessen-Thüringen e.V. | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | DevOps Engineer (m/w/d) | Randstad Digital Germany AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | DevOps Engineer - Cloud Native & Kubernetes (m/w/d) | Bundesdruckerei-Gruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart | DevOps Engineer CI/CD Embedded Systems (w/m/d) | Brunel GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg-Bramfeld | Azure DevOps Engineer mit Fokus Azure AI (a*) | Hamburger Energienetze GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | (Junior) DevOps Software Engineer (m/w/d) | Reply | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | Senior Fullstack Developer (m/w/d) | Techpilot - DynamicMarkets GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt | Senior Fullstack Developer (m/w/d) KI-Fokus | CHECK24 | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln, Konstanz, Berlin | Fullstack Developer (m/w/d) – Konstanz, Berlin oder remote | SEITENBAU GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart | Java Fullstack Developer (m/w/d) | scireum GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Senior Fullstack-Developer (m/w/d) | Autohaus Royal GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Lübeck | Fullstack Software Developer (m/w/d) | FERCHAU – Connecting People and Technologies | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | Junior Fullstack Developer (m/w/d) KI-Fokus | CHECK24 | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg, Hannover, Stuttgart, Köln, Berlin, Düsseldorf, München, Frankfurt | Senior Java Fullstack Developer (m/w/d) | Computer Futures | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bochum | Manager Tax Technology - Fullstack Developer (m/w/d) | Vonovia | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf | (Senior) Software Developer Fullstack (gn) | Handelsblatt GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Senior .NET Fullstack Developer (m/w/d) Digitalisierung & DevOps | Computer Futures | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Home-Office, München, Berlin, Hamburg, Stuttgart, Köln, Frankfurt, Düsseldorf, Leipzig | Softwareentwickler/Fullstack-Developer (m/w/d) - Lohn & HR-Lösungen | a.b.s. Rechenzentrum GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln, Berlin, Hamburg, München, Frankfurt | Praktikant (m/w/d) Fullstack Developer – React / TypeScript / Next.js / Node.js | DuoByte | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ilmenau | Werkstudent Fullstack Software Developer (m/w/d) | REWE digital | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf | (Junior) Full Stack Entwickler (m/w/d) Ferienwohnungen | CHECK24 | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf | (Senior) Fullstack Entwickler Schwerpunkt Skalierung & KI (m/w/d) | ARAG IT GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Aachen | (Senior) Fullstack Entwickler:in Azure (m/w/d) | Trianel GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hannover | Fullstack Entwickler (m/w/d) industrielle Anwendungen | FERCHAU – Connecting People and Technologies | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Freiburg | Full Stack Engineer (m/w/d) | ESONO AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hannover, München, Berlin, Leipzig, Passau, Home Office | Software Engineer Fullstack (.NET / Vue.js) mit Perspektive Software Architect (m/w/d) - Hybrid oder remote | Meierhofer AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Augsburg | Fullstack Entwickler (m/w/d) | euregon AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Dingden | Fullstack-Entwickler (m/w/d) / Cloud-Native / DevOps / Web & API | validdata GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Essen | Fullstack-Entwickler:in SAP (ABAP und SAPUI5) | TÜV NORD SERVICE GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Bonn, Frankfurt, Hamburg, München, Nürnberg, Wien | (Senior) Fullstack Softwareentwickler (m/w/d) | Senacor Technologies AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ulm | Full Stack Java Entwickler (m/w/d) | FERCHAU – Connecting People and Technologies | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hannover | Full Stack Developer (w/m/d) | GETEC Energie GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | (Senior) Fullstack Engineer (d/w/m) | ZEIT Verlagsgruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ludwigsburg | Senior Fullstack Softwareentwickler (m/w/d) | Wolters Kluwer Tax & Accounting Deutschland GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | Full-Stack-Entwickler (m/w/d) | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Aachen, Bamberg, Berlin, Dresden, Hamburg, Köln, Leipzig, München-Nord, München-Süd, Nürnberg | Fullstack Entwickler für KI-gestützte Enterprise-Software (m/w/d) | mgm technology partners GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | Full-Stack Engineer – AI Platform (w/m/d) | Universitätsklinikum Köln (AöR) | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main, München, Berlin, Karlsruhe, Hannover, Köln, Stuttgart | Full Stack Developer Java (w/m/d) | Cofinpro AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart | Senior Fullstack- Softwareentwickler (m/w/d) | GTÜ Gesellschaft für Technische Überwachung mbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | Fullstack Softwareentwickler (w/m/d) | DKS Dienstleistungsgesellschaft für Kommunikationsanlagen des Stadt- | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | (Junior) Full Stack Engineer (m/w/d) Zahlungssysteme | CHECK24 | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt | (Senior) Full-Stack Developer (m/w/d) | GWH Digital GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | IT-Architekt Fullstack / ServiceNow (m/w/d) | operational services GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | Senior Fullstack-Entwickler (m/w/d) – Java & Angular | Majori GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Essen, Würzburg | Backend-Developer (m/w/d) Cloud & Fullstack | Tough Training Gmbh | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München, Nürnberg | Full-Stack Java Entwickler :in (all gender) | ALTEN GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | Senior Full-Stack Developer (m/w/d) – Go, React & Flutter | Green Convenience GmbH c/o TechQuartier | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bensheim | Fullstack .Net Entwickler*in (m/w/d) | PensExpert GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | SAP Entwickler Fullstack - Fiori / ABAP / S/4HANA (m/w/d) | KEK Anwendungssysteme GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Würzburg, Kreuzwertheim | Software Engineer Fullstack - Corporate Platform (m/w/d) | KURTZ Holding GmbH & Co. Beteiligungs KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ehingen (Donau) | Agentic Engineer / Full Stack Developer (m/w/d) | Liebherr-Werk Ehingen GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Regensburg | Fullstack-Entwickler (m/w/d) | TECVIA GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | (Senior) Machine Learning Engineer (m/w/d) | Medical AI Analytics and Information GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Essen | Applied AI Engineer / Machine Learning Engineer (m/w/d) | HOCHTIEF PPP Solutions GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hannover | Data Scientist/Machine Learning Engineer (m/w/d) | VGH Versicherungen | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Heidelberg | Senior Machine Learning Engineer (m/f/d) - GeoAI for Humanitarian Applications | HeiGIT gGmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Karlsruhe, Köln, München, Hamburg, Stuttgart, Berlin, Erlangen | Data Engineer* / Machine Learning Engineer* | inovex GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Dortmund, Düsseldorf, Essen, Hamburg, Kiel, weitere Standorte in DE | Senior Machine Learning Engineer / Data Scientist | adesso health solutions GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf | Machine Learning Engineer m/f/d | JSP International | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | Analytics Engineer - Machine Learning / Data Science / SQL (m/w/d) | DENIC eG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | Senior AI / ML Engineer (w/m/d) | Cofinpro AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Kiel, Hamburg, Hannover | AI-/ML-Engineer (m/w/d) | crossnative GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Heidelberg, bundesweit, Berlin, Düsseldorf, Ulm | AI Engineer / Data Scientist (mwd) – Machine Learning & Generative AI | HMS Analytical Software GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ulm | Senior KI Spezialist (m/w/d) | ulrich GmbH & Co. KG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Münster, Köln, Berlin | (Senior) Data Scientist – Machine Learning & Optimization | flaschenpost SE | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Renningen | Expert Robotics AI (f/m/div.) | Bosch Gruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Senior Data-Scientist (m/w/d) Künstliche Intelligenz | S Rating und Risikosysteme GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | AI Engineer (m/w/d) | abcfinance GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt | KI-Entwickler – KI-Anwendungen und LLM-Agenten m/w/d | DZ BANK AG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Schongau | Junior Inhouse Consultant / Projektingenieur AI (m/w/d) | HOERBIGER Antriebstechnik Holding GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Gütersloh, Köln | Senior Data Scientist (m/w/d) | Arvato Systems GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | Data Scientist | MEAG MUNICH ERGO AssetManagement GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hilden | AI Engineer – Schwerpunkt Automatisierung | HDI AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Langenfeld (Rheinland) | Senior Data Scientist (gn) Focus on AI Engineering | Control Expert GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Bonn, Frankfurt, Hamburg, München, Nürnberg | Senior Data Scientist (m/w/d) | Senacor Technologies AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Arvato Systems GmbH | AI Architect (m/w/d) | Machine Learning & Agentic AI | Machine Learning & Agentic AI | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | AI Engineer (w/m/d) für den Bereich Künstliche Intelligenz, Datenbanken und -analyse | Bundesanstalt für Finanzdienstleistungsaufsicht (BaFin) | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Münster | Data Scientist (m/w/d) | andsafe AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hürth, Aachen | AI Engineer (m/w/d) | SKOPOS | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Wiesloch bei Heidelberg | AI Engineer (m/w/d) | MLP Finanzberatung SE | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Osnabrück | KI-Entwickler (m/w/d) | BKK firmus | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Düsseldorf, Frankfurt, Hamburg, München, Stuttgart | Consultant / Team Lead (w/m/d) Data & AI (all levels) | Horváth | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | AI Engineer – KI-Enablement & Solutions (m/w/d) | Löwenstein Medical Technology GmbH + Co. KG | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Lübeck | AI Engineer (m/w/d) | Drägerwerk AG & Co. KGaA | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | Integration Lead - Daten & KI (w/m/d) | MAN Truck & Bus Group | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | (Senior) Data Science Consultant (d/w/m) | 4flow | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Aachen, Berlin, Bonn, Bremen, Dortmund, Dresden | Senior ML Engineer (all genders) | adesso SE | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Dortmund, Düsseldorf, Köln, Münster, Osnabrück | Solution Architect (m/w/d) - AI, MLOps & Software Engineer | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ettlingen bei Karlsruhe | AI Engineer (m/w/d) | SoftProject GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Gütersloh, München | AI Strategy & Adoption Consultant (m/w/d) | Reply | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | Product Owner Data & AI (w/m/d) - AI Impact Accelerator | MAN Truck & Bus Group | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Starnberg | AI Engineer (w/m/d) | Aenova Group | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | KI-Entwicklung (m/w/d) | innovas GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Senior KI Engineer (m/w/d) | DZ HYP | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf, Hannover, Neu-Isenburg | Expert Artificial Intelligence (m/w/d) | Genoverband e.V. | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Rosenheim | Spezialist für Microsoft Copilot & Künstliche Intelligenz (m/w/d) | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Unterföhring bei München | Azure Cloud Engineer/ SRE (m/f/d) | SimonsVoss Technologies GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln, Düsseldorf, Dortmund, Münster, Home-Office | Cloud Engineer (m/w/d) - Cloud Architekt | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Essen, Hamburg, Köln, Frankfurt, München | Cloud Engineer Azure (m/w/d) - Cloud System Administrator | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Jena | Azure Cloud Engineer (m/w/d) | Elevion GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Karlsruhe, München | Private Cloud Engineer (f/m/d) | GMX, WEB.DE & mail.com | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mainz, Mannheim, Frankfurt, Würzburg, München | Azure Cloud Engineer (m/w/d) - Cloud Specialist | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | d) - Dein Stack: Beratung, Plattformdenken, Automatisierung | Cloud Engineer (w|m|d) - Dein Stack: Beratung, Plattformdenken, Automatisierung | m | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit, Hamburg, Frankfurt, München, Nürnberg, Ulm, Berlin, Bonn, Leipzig | Cloud Engineer Anwendungsbetrieb (m/w/d) | BWI GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Cloud Engineer (d/w/m) | ZEIT Verlagsgruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bad Ems | Cloud Infrastruktur Engineer (m/w/d) | Löwenstein Medical Technology GmbH + Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Essen | Senior Cloud Engineer (m/w/d) | Deichmann SE | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Hamburg, Frankfurt am Main, Düsseldorf, München, Stuttgart | Cloud Engineer (all genders) | PRODYNA SE | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Aachen | Cloud Engineer Azure (m/w/d) | Trianel GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart, Karlsruhe, Mainz, Hagen, Hannover | Microsoft Cloud Engineer (m/w/d) - Microsoft 365/ Azure | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Karlsruhe, Mannheim, Frankfurt, Nürnberg, München | Cloud Engineer (m/w/d) - Cloud Spezialist | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart, München, Frankfurt am Main | AI & Cloud Platform Engineer (all genders) | Porsche Consulting GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | Azure Cloud Engineer (w/m/d) | Claranet GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ulm | Cloud Software Engineer (m/f/d) | Liebherr-Digital Development Center GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Hamburg, Frankfurt am Main, Düsseldorf, München, Stuttgart | Cloud Operations Engineer (all genders) | PRODYNA SE | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Staff Platform Engineer - Cloud Platform (all genders) | ABOUT YOU SE & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Cloud & Application Engineer (m/w/d) | CMS Hasche Sigle Partnerschaft mbB | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Neu-Isenburg | Cloud & Systems Engineer* | Viridium Gruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | (Senior) Cloud Engineer / Linux-Spezialist (m/w/d) | Bundesdruckerei-Gruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ulm | Java / Golang Senior Cloud Software Engineer (m/f/d) | Liebherr-Digital Development Center GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Wiesbaden | Senior Cloud Platform Engineer (m/w/d) CI/CD & Kubernetes | R+V Allgemeine Versicherung AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bad Friedrichshall | Cloud Network Engineer - STACKIT Access (m/w/d) | Schwarz Digits | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Augustdorf | Microsoft Cloud & Infrastructure Engineer (m/w/d) | alphacaps GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bonn | (Senior) Cloud Engineer / Linux-Spezialist im Bereich kritischer Infrastruktur (m/w/d) | Bundesdruckerei-Gruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg, Dortmund | Public Cloud Engineer (m/w/d) Schwerpunkt Generative AI | SIGNAL IDUNA Gruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart | Cloud Engineer Azure - Schwerpunkt Governance (w/m/d) | Ernst Klett Verlag GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Nürnberg | Senior Specialist (m/w/d) System & Cloud Engineering | CAL Consult GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Steadman & Chase | Lead Cloud Engineer / Cloud Architect / Engineering Lead (German Speaking) | bis 130.000 € Gesamtpaket | bis 130.000 € Gesamtpaket | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Überlingen am Bodensee | Cloud Platform Engineer (m/w/d) – Red Hat OpenShift | Diehl Defence GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Rostock, Cottbus, Meißen, Dresden, Bielefeld, Hannover | (Senior) Infrastructure & Cloud Systems Engineer (m/w/d) | UKA Umweltgerechte Kraftanlagen GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Lilienthal | Senior AWS Cloud Engineer / IT Administrator (m/w/d) | CWA GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Karlsruhe, Köln, München, Hamburg, Stuttgart,  Erlangen oder Berlin | Cloud Platform / Kubernetes Engineer* | inovex GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit | Senior Cloud Native Software Engineer – Go & Kubernetes (m/w/d) | SVA System Vertrieb Alexander GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Team Lead Cloud Platform & Network Engineering (m/f/d) | EOS Technology Solutions GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bad Friedrichshall | Cloud Operation Engineer - Sovereign Workspace - STACKIT (m/w/d) | Schwarz Digits | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | Cloud Infrastructure Engineer (w/m/d) | SCHIFFL group Holding GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | St. Georgen im Schwarzwald | (Senior) Cloud Engineer - Azure (m/w/d) | M&M Software GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | Cloud Platform Engineer* Data & AI | BarmeniaGothaer | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit | Azure Cloud Engineer (gn) | SoftwareOne Deutschland GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Senior Cloud Engineer (m/w/d) AWS | Academic Work Germany GmbH Hamburg | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hagen, Dortmund, Herten, Bochum, Lünen, Castrop-Rauxel | Senior Azure Cloud Engineer / Azure Platform Engineer (m/w/d) // 35 Stunden & 50 % Homeoffice | Majori GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ulm | .NET / Golang Senior Cloud Software Engineer (m/f/d) | Liebherr-Digital Development Center GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | Senior Software Engineer – Cloud & AI Integration (m/w/d) | TekkMinds AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Darmstadt bei Frankfurt am Main | Cybersecurity Spezialist (w/m/d) | COUNT+CARE GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Amberg, Oberpfalz | CYBERSECURITY-EXPERTE (M/W/D) SCHWACHSTELLENMANAGEMENT | Schmitt Engineering | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Kreuzwertheim, Würzburg | Cybersecurity Consultant (m/w/d) | KURTZ Holding GmbH & Co. Beteiligungs KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Rheine | Cybersecurity Spezialist (m/w/d) (Informatiker, Elektrotechniker o. ä.) | Prognost Systems GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Verl | Softwareentwickler (m/w/d) mit Schwerpunkt Cybersecurity | Beckhoff Automation GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Erlangen | INDUSTRIAL CYBERSECURITY ENGINEER (M/W/D) | Schmitt Engineering | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Klaus | Cybersecurity Sales Engineering Lead, 80-100% (f/m/x) | OMICRON electronics GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Verl | Fachinformatiker (m/w/d) für Anwendungsentwicklung – Cybersecurity | Beckhoff Automation GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Nürnberg | IT-Sicherheitsexperte / Cybersecurity (m/w/d) | Brunel GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Röthenbach a. d. Pegnitz / Metropolregion Nürnberg, Überlingen am Bodensee | Service Engineer (m/w/d) Cybersecurity | Diehl Defence GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Klaus | Sales Manager Cybersecurity (Europe), 80-100% (f/m/x) | OMICRON electronics GmbH | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Verl | Produktmanager (m/w/d) für Cybersecurity in Softwareprodukten | Beckhoff Automation GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bremen, Berlin, Osnabrück | Cybersecurity Engineer, all genders | SALT AND PEPPER Technology GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf | Transaction Lawyer (m/w/d) mit Berufserfahrung im Bereich Cybersecurity | McDermott Will & Schulte Rechtsanwälte Steuerberater LLP | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Pfedelbach bei Heilbronn | Werkstudent oder Praktikant im Bereich Produkt-Cybersecurity für Maschinen und Fahrzeuge (m/w/d) | SCHEUERLE Fahrzeugfabrik GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Langenau | Head of Cybersecurity / Managed Security Service Provider (m/w/d) | SOFT-CONSULT Häge GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | Cybersecurity Product and Offerings Manager (m/f/d) | EPAM Systems GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Karlsruhe, Potsdam, Appenweier | Cybersecurity Consultant - IT-Sicherheit / Cloud Security (m/w/d) | Q-FOX® Gruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hannover | Ausbildung zum Fachinformatiker für Daten- & Prozessanalyse (w/m/d) mit Schwerpunkt Cybersecurity | GETEC Energie GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | Java Developer (w/m/d) – Cybersecurity | Data-Warehouse GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit | Sales Executive / Business Development Manager (m/f/d) Defence (Cybersecurity & Uncrewed Systems) | SGS Germany GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mönchengladbach bei Düsseldorf | Informatikerin / Informatiker (m/w/d) IT-Sicherheit | Scheidt & Bachmann Signalling Systems GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Verl | Product Security Engineer (m/w/d) | Beckhoff Automation GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Waldkirch | Medical Devices Product Security Engineer | Brainlab | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Reutte (AT), Kempten | Information Security Architect (f/m/d) | Plansee Group Functions Austria GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf | Experte Cyber Resilience (m/w/d) | Stadtwerke Düsseldorf AG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Wolfsburg | Senior Content Engineer IT-Security (m/w/d) | operational services GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Regensburg | IT Security Analyst (m/w/d) | ASMPT AMICRA GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf | Senior IT-Security Consultant (d/w/m) | LEG Technologie und Digitalisierung GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Aachen, Düsseldorf, Stockholm | IT Security Specialist | Utimaco GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit, Berlin, Frankfurt, Hamburg, Köln, Leipzig, München | Cyber Security Expert - Aerospace (m/w/d) | Sopra Steria | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart, Garching | (Inhouse) IT Security Specialist (m/w/d) | Leadec Automation & Engineering GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Wolfsburg | Senior Penetration Tester IT-Security (m/w/d) | operational services GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Düsseldorf, Frankfurt/Main, Hamburg, Hannover, Freiburg, Stuttgart, Dortmund, Nürnberg | Berater Product - Cyber Security (w/m/d) | EY Deutschland | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Erlangen, Leipzig, Garching, Wien | OT Security Engineer (m/w/d) - Bahnsektor | in-tech | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ettlingen | Senior Cyber Security Consultant (m/w/d) | Conscia Deutschland GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hannover | Analystin / Analyst (m/w/d) im Security Operations Center (SOC) | Landesbetrieb IT.Niedersachsen | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit | (Senior) Cyber Security Expert (m/w/d) DFIR, Adversary Operations & Assessments | TÜV Informationstechnik GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Espelkamp | Industrial Cyber Security Engineer EMEA (m/w/d) | HARTING Electric Stiftung GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mannheim | IT Security Engineer (m/w/d) | BAUHAUS | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Fürstenfeldbruck | Duales Studium: "Cybersicherheit" (w/m/d), Fürstenfeldbruck, Start 2027 | HENSOLDT | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ettlingen | Account Manager Public & Healthcare (m/w/d) | Conscia Deutschland GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | IT Security Experte (m/w/d) | Computer Futures | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit | Senior oder Principal Consultant / Engineer für OT Security (m/w/d) | SVA System Vertrieb Alexander GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Paderborn | Senior Security Engineer (m/w/d) | achelos GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart, Karlsruhe, München, Düsseldorf, Dortmund | Informationssicherheitsbeauftragter (m/w/d) - IT Security Manager | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | IT Security Operations Engineer (m/w/d) | Bundesdruckerei-Gruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | System Engineer (m/w/d) Infrastruktur & Sicherheit | FERCHAU – Connecting People and Technologies | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Erfurt, München, Frankfurt am Main | IT Consultant – Public Sector (w/m/d) | Fabasoft International Services GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Fulda | IT-Security Consultant (m/w/d) | RhönEnergie Fulda GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Senacor Technologies AG | Business IT Consultant | Technical Consultant (m/w/d) | Technical Consultant (m/w/d) | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Bonn, Frankfurt, Hamburg, München, Nürnberg, Wien | IT Management Consultant - Insurance (m/w/d) | Senacor Technologies AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Bonn, Frankfurt, Hamburg, München, Nürnberg, Wien | Senior Consultant IT Strategy & Digital Transformation | Senacor Technologies AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Garching bei München, Augsburg | IT-Business Consultant in der Versicherungsbranche Senior (m/w/d) | conet Deutschland GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Senacor Technologies AG | IT Management Consultant | IT-Projektmanager (m/w/d) | IT-Projektmanager (m/w/d) | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Essen | Technology Consultant (m/w/d) – Risk & Compliance im IT-Umfeld | ALDI Einkauf SE & Co. oHG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Duisburg, Frankfurt am Main, Berlin, Kassel, Hannover, Münster, Weida, Koblenz, Karlsruhe, Velburg | Senior Consultant (m/w/d) Microsoft 365 | Ratiodata SE | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | d) | IT-Consultant (w|m|d) | m | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Friedberg (Hessen) | Consultant IT - Governance, Risk & Compliance Technology (m/w/d) | DIGITAL IMPACTS GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln, Bochum oder Bensheim | Senior IT Consultant (m/w/d) | TELEKOM HEALTHCARE SOLUTIONS Deutsche Telekom Clinical Solutions GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Darmstadt | IT Security Consultant | Alnatura Produktions- und Handels GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bonn, Berlin, Dresden, Frankfurt, Hamburg, Köln, München | Consultant Digitalisierung und IT-Infrastruktur der Luftwaffe (m/w/d) | BWI GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Kaiserslautern, Stuttgart, Bremen | Professional IT-Consultant (m/w/d) | DCON GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Lünen | IT Demand & Solutions Consultant (m/w/d) | REMONDIS IT Services GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart | IT-Consultant (m/w/d) | S-Management Services GmbH - Ein Unternehmen der DSV-Gruppe | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Düsseldorf, Köln, Leipzig, Frankfurt (Main), Hamburg, Hannover, München, Stuttgart | Consultant IT-Assurance, Risk & Compliance - Financial Services (m/w/d) | Deloitte | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | (Senior) Consultant Datacenter (w/m/d) | Bechtle GmbH - Hamburg | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Düsseldorf, Frankfurt (Main), Hamburg, München, Stuttgart | Consultant IT-Audit / Financial Services (m/w/d) | Deloitte | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit | Cloud Consultant (m/w/d) | SVA System Vertrieb Alexander GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart, Frankfurt am Main | Senior Consultant (all genders) | Bolzhauser AG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hannover | IT Consultant / IT-Berater (gn) | OPTIMAL SYSTEMS Vertriebsgesellschaft mbH Hannover | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Straubing | Service Consultant (m/w/d) | HENRICHSEN AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Straubing | Consultant Rechnungswesen IT (m/w/d) | HENRICHSEN AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln,Düsseldorf,Frankfurt am Main,Hamburg,Berlin,München,Stuttgart | Senior Consultant (w/m/d) Rechenzentren | Drees & Sommer SE | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Düsseldorf, Frankfurt, Hamburg, München, Stuttgart | (Junior) Consultant (w/m/d) Digital Transformation & Information Technology | Horváth | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Kirchheim bei München, Berlin, Köln, Stuttgart | IT-Security Consultant (d/m/w) - Implementierung & Integration | genua GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Essen | Inhouse Consultant (w/m/d) IT-Strategie | Ruhrbahn GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Aachen, Bensheim, Düsseldorf, Freiburg, Karlsruhe, Köln, Stuttgart, Meersburg, München, Nürnberg | System Engineer / IT-Consultant – VMware Automation (m/w/d) | SVA System Vertrieb Alexander GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bonn | Solution Consultant Microsoft 365 Modern Work (m/w/d) | ORBIT Gesellschaft für Applikations- und Informationssysteme mbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Kaiserslautern, Stuttgart, Bremen | Senior IT-Consultant ITSM (m/w/d) | DCON GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Würzburg, Köln, Leipzig, Saarbrücken | Business Consultant Energiewirtschaft (m/w/d) | Intense AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Saarlouis | IT-Administrator & Consultant (m/w/d) | aproo consulting GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit | ERP (Senior) Consultant (m/w/d) | Asseco Solutions AG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Wolfsburg | Consultant Informationssicherheit (m/w/d) | operational services GmbH & Co. KG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Straubing | ECM-Consultant (m/w/d) | HENRICHSEN AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Halle (Westf.) | IT Inhouse Consultant - SAP FI (m/w/d) | AUGUST STORCK KG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bundesweit (Frankfurt, Mannheim, Essen, Hannover, München, Köln, Stuttgart, Bielefeld) | IT Consultant, SAP & Digitalisierung – Quereinstieg mit Qualifizierung und Festanstellung (m/w/d) | gotoitcareer GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf, Köln, Münster, Dortmund | AI Consultant (m/w/d) - KI Berater | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Porta Westfalica | Microsoft 365 Consultant / Collaboration Expert (m/w/d) | HAPEKO Deutschland GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hövelhof (33161) | Junior Inhouse Consultant (m/w/d) IT | Kaimann GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bonn | Senior Digital Consultant (m/w/d) | ORBIT Gesellschaft für Applikations- und Informationssysteme mbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Kaiserslautern | Professional IT-Consultant & zukünftiger Trainer (m/w/d) | DCON GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hannover | IT-Consultant (m/w/d) Schwerpunkt: HR-Digitalisierung Personalprozesse & FI-Personalsystem | ventuno GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf | Scientific Consultant (m/w/d) | Leyton Deutschland GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf, München, Nürnberg, Stuttgart | Trainee IT Consulting w/m/d - Netzwerk | Computacenter AG & Co. oHG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln, Hamburg, Gütersloh, Düsseldorf, München, Frankfurt, Berlin | Microsoft 365 Consultant (m/w/d) | Reply | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mainz, Berlin, Stuttgart, Hannover | IT Consultant (m/w/d) - IT Berater | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart | SAP Berater FI/CO (*) - Stuttgart | Stolzberger GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | SAP Berater (w/m/d) Finanzen | Die Autobahn GmbH des Bundes | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | München, Stuttgart, Düsseldorf, Hamburg, Leipzig | SAP CS Berater (m/w/d) - SAP Service Consultant | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart, München, Düsseldorf, Hamburg, Berlin | Berater SAP Berechtigungen / Security (m/w/d) - SAP Berechtigungsexperte | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | SAP Berater Prozessindustrie - PP-PI / QM / S/4HANA (m/w/d) | KEK Anwendungssysteme GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Karlsruhe, Leipzig, Düsseldorf, Wiesbaden, Dortmund | SAP BW Berater (m/w/d) - SAP BW Consultant | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Inhouse SAP-Beraterin / Inhouse SAP-Berater Berechtigungsmanagement (w/m/d) | Berliner Verkehrsbetriebe (BVG) | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | SAP Berater Qualitätsmanagement (QM) (m/w/d) | Wilhelm Brandenburg - ein Unternehmen der REWE GROUP | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mannheim, Erfurt, Würzburg, Stuttgart, Dortmund | SAP FI CO Berater (m/w/d) - SAP FI CO Consultant | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Dortmund, Augsburg, Memmingen, Bonn, Karlsruhe | SAP HCM Berater (m/w/d) - SAP HCM Consultant | Ratbacher GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Münster | SAP-Inhouse-Berater SD (m/w/d) | AGRAVIS Raiffeisen AG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | SAP Inhouse Berater mit Schwerpunkt FI-CO (m/w/d) | Rail Power Systems GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | SAP Berater Produktion (PP, PP/DS/MES) (m/w/d) | Wilhelm Brandenburg - ein Unternehmen der REWE GROUP | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Leipzig, Bielefeld, Düsseldorf, Stuttgart | SAP Berater Berechtigungen (m/w/d) - SAP Security & Authorizations Consultant | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Dortmund | SAP Inhouse Berater (m/w/d) | Continentale Krankenversicherung a.G. | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Hannover, Bremen, Leipzig, Stuttgart | SAP S/4HANA Utilities Berater/Entwickler (m/w/d) - SAP IS-U/FI-CA Consultant | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Erfurt, Leipzig, Hamburg, Dortmund, Berlin | SAP PP Berater (m/w/d) - SAP PP Consultant | Ratbacher GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Neckarsulm | Inhouse SAP-Berater FI/CO (m/w/d) | Franz Binder GmbH & Co. Elektrische Bauelemente KG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ludwigsburg | SAP Finance Inhouse Berater (*) nördlich von Stuttgart | Stolzberger GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Oldenburg | Inhouse Berater SAP FI/CO (all genders) | CEWE Stiftung & Co. KGaA | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Dortmund, Köln, München, Leipzig, Walldorf | SAP Berater/Entwickler Datenmigration (m/w/d) - SAP Solution Architect Data Migration | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Dresden, Düsseldorf, Frankfurt, Hamburg, Karlsruhe, Kassel, Köln, Mannheim, München | SAP Consultant ERP / SAP Berater ERP (m/w/d) | PTA GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit | (Projekt-Manager) energiewirtschaftlicher SAP-Berater [m/w/d] | Mindmonopol GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Karlsruhe, Essen, Ulm, Wiesbaden, Dortmund | SAP Logistik Berater (m/w/d) – SAP Logistics Consultant | Ratbacher GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Osnabrück | SAP PP/MM Senior Berater (*) Osnabrück | Stolzberger GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Hamburg, Frankfurt, Heilbronn, Stuttgart | SAP SD Berater (m/w/d) - SAP SD Consultant | Ratbacher GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mannheim, Mannheim | SAP Berater - S/4HANA / ISU / Energie (m/w/d) | UTILIGENCE GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Senior SAP Berater - Integration Suite / CPI (m/w/d) | QUIBIQ Hamburg GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart, Köln, Berlin | Senior IT-Spezialist / SAP HCM Berater (m/w/d) | Deutsche Post AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg, Freiburg, Berlin, Bonn, Mannheim | SAP WM/EWM Berater (m/w/d) - SAP WM/EWM Consultant | Ratbacher GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Düsseldorf, Frankfurt/Main, Hamburg, Köln, Mannheim, München, Stuttgart | SAP Technology Berater (w/m/d) | EY Deutschland | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln, Karlsruhe, Berlin, Hamburg, München, Leipzig, Dresden, Hannover, Bremen, Stuttgart, Frankfurt | SAP Security Berater - Berechtigungen / SAP Basis (m/w/d) | Go Next Consulting GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Düsseldorf,Frankfurt/Main, Hamburg, Köln, Mannheim, Stuttgart, München | Berater SAP Transformation Public Sector (w/m/d) | EY Deutschland | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Espelkamp | SAP CX Inhouse Berater (m/w/d) | BEIT GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München, Köln, Stuttgart, Hamburg, Berlin | SAP SuccessFactors Berater (m/w/d) - SAP SuccessFactors Consultant | Ratbacher GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln, Hamburg, Münster ,Leipzig, München | SAP PSM/PSCD Berater (m/w/d) - SAP Senior/Lead Consultant Public | Ratbacher GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | Senior SAP Berater Logistik (IM / LE / EWM) (m/w/d) | Wilhelm Brandenburg - ein Unternehmen der REWE GROUP | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf, Leipzig, Hamburg, Frankfurt, München | SAP SD MM Berater (m/w/d) - SAP SD MM Consultant | Ratbacher GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bad Oldesloe | SAP FI/CO Inhouse-Berater (m/w/d) | Minimax GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ludwigshafen, Würzburg, Mannheim ,Köln, Nürnberg | SAP Basis Berater (m/w/d) - SAP Basis Administrator | Ratbacher GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Aachen | Chemiker/Biochemiker/Biotechnologe (w/m/d) für IP & Technology Transfer | RWTH Aachen Campus Innovation GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Biberach an der Riß | Biologe / Biotechnologe / Chemiker (m/w/d) | FERCHAU – Connecting People and Technologies | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Schwentinental | Elektrotechniker (m/w/d) für Biotechnologie Prozesse und Produktion | E-NEMA Gesellschaft für Biotechnologie und biologischen Pflanzenschutz mbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bad Homburg | Biotechnologe (m/w/d) | PPE GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stade | Ingenieur (m/w/d), Abfalltechnik (Umweltingenieurwesen, Biotechnologie, Chemieingenieurwesen, Bauingenieurwesen) | Landkreis Stade | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Selters (Taunus) | Vertriebsmitarbeitende Telesales Healthcare (m/w/d) | Sirowa Biotechnologies GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Saarbrücken | Mitarbeiter/in Operations Biotech (m/w/d) | BioKryo GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart,Munich,Hamburg,Berlin,Frankfurt am Main,München | (Senior) Consultant (all genders) Quality Control Efficiency  Pharma – Life Science | Porsche Consulting GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Jülich | Bioprocess Sales Specialist (w/m/d) | DASGIP GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | Chief Scientist – Synthetic Biology (f/m/d) | MatriX Innovation GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mannheim | Labormitarbeiter (m/w/d) Pharmaindustrie | FERCHAU – Connecting People and Technologies | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Gräfelfing bei München | Regulatory Affairs Specialist (m/w/d) – In-vitro-Diagnostik und internationale Zulassungen | Chromsystems Instruments + Chemicals GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hohen Neuendorf | Technische Assistenz (m/w/d) für Molekularbiologie, Proteinbiochemie und Virusdiagnostik | meinestadt.de | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Dresden, Meinsberg | PhD Position (m/w/d) Bioanalytical Instrumentation for Self-Driving Labs | Kurt-Schwabe-Institut für Meß- und Sensortechnik Meinsberg e.V. | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Pfaffenhofen an der Ilm | Teamlead (m/w/d) GMP Production Bioconjugation BioDS | Daiichi Sankyo Europe GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mannheim | Ingenieur (m/w/d) Anlagenqualifizierung Pharma | FERCHAU – Connecting People and Technologies | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mannheim | Ingenieur (m/w/d) Qualifizierung und Validierung | FERCHAU – Connecting People and Technologies | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Halle (Westf.) | Expert (m/w/d) Sterility Assurance – Sterilization Validation | Simtra Deutschland GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Münster, Dortmund, Essen, Bochum, Gelsenkirchen, Recklinghausen und Osnabrück | Projektmanager Pharma / GMP (m/w/d) | Hays – Working for your tomorrow | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Biberach an der Riß | Quality Specialist Pharma (m/w/d) | FERCHAU – Connecting People and Technologies | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit | Chief Scientific Officer / CSO Drug Discovery & Preclinical (m/f/d) | PRCSS GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart | Senior Projektmanager (m/w/d) - BioPharma & Life Science | Exyte Germany GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Saarbrücken | Business Development Manager (m/f/d) CRO & Life Sciences #0533 | Pharmacelsus GmbH - Saarbrücken | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg Eppendorf | Wissenschaftliche:r Angestellte:r (all genders) für Laborkoordination - Bereich Endokrinologie | Universitätsklinikum Hamburg-Eppendorf (UKE) | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ulm | Clinical Trial Manager (m/w/d) | FERCHAU – Connecting People and Technologies | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Duisburg | Biologe, Chemiker, PTA, MTA, BTA, CTA als Pharmareferent Innendienst – 80% Homeoffice | Sanvartis GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | München, Ulm, Stuttgart, Nürnberg, Bad Homburg | Team Lead Laboratory Engineering and Design - Biotech (m/f/d) | Exyte Germany GmbH | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Saarbrücken | Werkstudent/in (m/w/d) Biotech | BioKryo GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Gräfelfing, München | Regulatory Affairs & Product Compliance Specialist (m/w/d) | ibidi GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bergheim | Master of Science (Natur- oder Ingenieurwissenschaften) im Bereich der pharmazeutischen Analytik (m/w/d) | A&M STABTEST Labor für Analytik und Stabilitätsprüfung GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Eschenburg | Leitung Quality und Regulatory Affairs (m/w/d) (QMB, PRRC) | QUESTALPHA GmbH & Co. KG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Penzberg | Chemieingenieur Pharma (m/w/d) | FERCHAU – Connecting People and Technologies | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Compliance & Quality Manager (m/w/d) | BioGenes GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Heidelberg | Produktionsmitarbeiter / Laborant / CTA / BTA (w/m/d) - Reinraumproduktion in Filtration und Chromatographie (Downstream Processing, DSP) | Celonic Deutschland GmbH & Co. KG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | Senior Quality Assurance Manager (m/w/d) Pharma | FERCHAU – Connecting People and Technologies | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Principal Scientist Formulation Development (m/f/d) | ProBioGen AG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Pforzheim | FDA Quality & Validation Expert (f/m/d) | ACANDIS GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Halle (Westf.) | Spezialist/in (m/w/d) Bioconjugation Manufacturing | Simtra Deutschland GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | Leiter/in der Qualitätskontrolle (m/w/d) – Pharmazeutische Herstellung | Universitätsklinikum Köln (AöR) | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Freiburg im Breisgau, Dresden | Projektleiter - Bauvorhaben / Life Science / MS Project (m/w/d) | CRC Clean Room Consulting GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bernau bei Berlin | Ausbildung zum Biologielaboranten (m/w/d) 2027 | IFN Schönow GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | Leadership Traineeprogramm für Naturwissenschaftler (all genders) - befristet für 24 Monate | Sanofi-Aventis Deutschland GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Heidelberg | Equipment & Training Lead (w/m/d) | Celonic Deutschland GmbH & Co. KG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Baden-Baden | (Senior) Manager Regulatory Affairs Country (m/w/d) | Biologische Heilmittel Heel GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Dresden | Wissenschaftliche Mitarbeiterin/Wissenschaftlicher Mitarbeiter (m/w/d) / PhD Schneider Lab | Universitätsklinikum Carl Gustav Carus Dresden | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ingelheim | Quality Control Systems Specialist (m/w/d) LabVantage LIMS & Laboratory Applications | Midas Pharma GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Technische/r Mitarbeiter/in Enzymanalytik (m/w/d) | Biopract GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Wiesentheid | Laborfachkraft / MTL / BTA / PTA / Biologe (m/w/d) im PCR-Labor | Blutspendedienst des Bayerischen Roten Kreuzes gemeinnützige GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Buchloe | Verfahrensingenieur (m/w/d) | Karwendel-Werke Huber GmbH & Co. KG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | d) | Chemisch-technischer Assistent (CTA) / Biologisch-technischer Assistent (BTA) / Chemielaborant / Biologielaborant (m|w|d) | w | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit | Erfahrene Pharmaberater/Pharmareferenten (m/w/d) für den Bereich Rare Disease: bundesweit offene Gebiete | IQVIA CSMS GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Reinfeld | Produktspezialist in-vitro Diagnostik - Darmgesundheit / FIT (m/w/d) | Mast Diagnostica GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | bundesweit | Neueinsteiger / Absolventen Naturwissenschaften (Biologie / Chemie / Bio-Chemie / Medizin-Ökonomie / PTA / MT / CTA / BTA) als Pharmaberater / Pharmareferent (m/w/d) | Careforce GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Leiter der Herstellung klinische Prüfpräparate (m/w/d) | Bausch + Lomb | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ravensburg | QA Specialist Sterility Assurance Contamination Control (m/w/d) | Vetter Pharma-Fertigung GmbH & Co. KG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Leipzig | Junior Regulatory Affairs Manager (m/w/d) Eigenmarken Apotheke | ELAC Elysée Apotheken Consulting GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Einbeck | Scientist Quantitative Genetics ((m/w/d)d) Sugarbeet and Cereals | KWS Group | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Flensburg | Naturwissenschaftler (m/w/d) für das Medical Marketing International | Queisser Pharma GmbH & Co. KG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ravensburg | QA Specialist Sterility Assurance Mediafill (m/w/d) | Vetter Pharma-Fertigung GmbH & Co. KG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mainz | Biologe, Humanbiologe, Biomediziner, Bioinformatiker oder Informatiker für unser Befundsystem (m/w/d) | MVZ Ganzimmun GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Potsdam | Mediziner*in, Biolog*in, Chemiker*in, Pharmazeut*in | +49 med GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bochum | Technische Assistenz im Referat Humanbiomonitoring | Deutsche Gesetzliche Unfallversicherung e.V. (DGUV) | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Regulatory-Affairs-Manager (m/w/d) – Arzneimittel (Pharmazeut, Chemiker, Biologe o. ä.) | WR Group GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Biberach an der Riß | Produktionsmitarbeiter Pharma - Quereinstieg (m/w/d) | FERCHAU – Connecting People and Technologies | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | Biologisch-Technische/r Assistent/in (w/m/d) für massenspektrometrie-basierte Proteomanalysen | Max-Planck-Institut für Biologie des Alterns | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | Mitarbeiter Regulatory Affairs & Qualitätssicherung (m/w/d) - in Teilzeit | Jean & Len GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin und Brandenburg | Pharmaberater/Pharmareferenten (m/w/d) für den Fach- und Klinikaußendienst Dermatologie für Berlin/Brandenburg | IQVIA CSMS GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Gießen | Wissenschaftliche/r Mitarbeiter/in (m/w/d) Molekulare Mechanismen Inkretin-vermittelter Immunmodulation bei Psoriasis | Justus-Liebig-Universität Gießen | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main, München, Stuttgart, Bad Homburg vor der Höhe | Pharmareferent (m/w/d) | Berlin-Chemie AG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Wissenschaftliche/r Mitarbeiter/in
in der Toxikologie (w/m/d) | Bundesinstitut für Risikobewertung | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Velbert, Duisburg, Emmerich | Pharmareferent Immunologie (w/m/d) | Marvecs GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Puchheim | Manager Regulatory Affairs (m/f/d) - Medicinal Products | OmniVision GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Erfurt, Barnim, Uckermark, Riesa, Wittenberg, Erfurt, Weimar, Mühlheim, Leverkusen, Peine, Wolfsburg | Pharmaberater / Pharmareferent (m/w/d) | Marvecs GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Pfaffenhofen an der Ilm | Biologics Project Expert (m/f/d) Quality Control | Daiichi Sankyo Europe GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Greifswald | Produktionsmitarbeiter Biopharma - Aseptik / GMP (m/w/d) | Ceva Tiergesundheit (Riems) GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Süddeutschland, Region DACH | Account Manager im Bereich Life Science Industry (m/w/d) Großraum Freiburg | SMC Deutschland GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Halle | Pharmaberater / Pharmareferent (w/m/d) | Marvecs GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Rommerskirchen | Consultant im Bereich Life-Science cGxP (m/w/d) | J & K Consulting GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Holdorf | Auszubildender (m/w/d) zum Milchwirtschaftlichen Laboranten | DMK GROUP - DMK Deutsches Milchkontor GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bremen | Mitarbeiter*in im Labor (BTA / CTA / Chemikant*in / Laborant*in / Umwelttechnolog*in) | hanseWasser Bremen GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Laborant (m/w/d/x) für den Bereich der Mineralölanalytik | Intertek Holding Deutschland GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Oberhausen | Leiter Labor und Entwicklung (m/w/d) | Purmetall GmbH & Co. KG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Beeskow | Laborant/in / Lab Operator (m/w/d) | Sonae Arauco Beeskow GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | praxishafen vermittelt Fachkräfte im Gesundheitswesen in der Region Springe. Gesucht wird ein MTA (m/w/d) zur Patientenbetreuung und Teamorganisation in verschiedenen Einrichtungen. Eine abgeschlossene Ausbildung als MTA, zuverlässige Arbeitsweise und sichere Deutschkenntnisse werden vorausgesetzt. | Medizinische/r Technologe/in (Labor) (MTA) (m/w/d) in Springe | kanzleihafen | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Oldenburg | Außendienstmitarbeiter (m/w/d) Labordiagnostik | MVZ Medizinisches Labor Oldenburg GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | praxishafen vermittelt medizinische Fachkräfte an Arbeitgeber im Gesundheitswesen. Gesucht wird ein MTA (m/w/d) in Extertal für Patientenbetreuung und Teamabläufe. Eine abgeschlossene Ausbildung als MTA, zuverlässige Arbeitsweise und sichere Deutschkenntnisse werden vorausgesetzt. | Medizinische/r Technologe/in (Labor) (MTA) (m/w/d) in Extertal | kanzleihafen | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | praxishafen vermittelt Fachkräfte im Gesundheitswesen in Bad Pyrmont und Umgebung. Gesucht wird ein MTA (m/w/d) zur Patientenbetreuung und Teamorganisation in einer passenden Einrichtung. Eine abgeschlossene MTA-Ausbildung oder Berufserfahrung, freundlicher Umgang mit Menschen und sichere Deutschkenntnisse werden vorausgesetzt. | Medizinische/r Technologe/in (Labor) (MTA) (m/w/d) in Bad Pyrmont | kanzleihafen | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Technischer Laborant/in (m/w/d) | dopa Entwicklungsgesellschaft für Oberflächenbearbeitungstechnologie mbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | BTA / CBTA / LTA / Milchwirtschaftlicher Laborant - Mikrobiologie Lebensmittel (m/w/d) | ifp Privates Institut für Produktqualität GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Neukirchen-Vluyn | (Milchwirtschaftlicher) Laborant / Laboratory Analyst (m/w/d) | ORNUA Deutschland GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Schnittstellen Spezialist Labor (m/w/d) | Medicover GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Institut für Pathologie Dr. med. Georg Richter ist ein pathologisches Labor mit Schwerpunkt auf Histologie und Zytologie. Gesucht wird ein Medizinischer Technologe (Labor) (m/w/d) für klassische Laboraufgaben wie Histologie, Immunhistochemie und Zytologie. Eine abgeschlossene Ausbildung als Medizinischer Technologe (Labor), fließende Deutschkenntnisse und praktische Erfahrung in Histologie werden vorausgesetzt. | Medizinische/r Technologe/in (Labor) (MTA) (m/w/d) | kanzleihafen | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Gesucht wird ein MTA (m/w/d) in Hessisch Oldendorf zur Betreuung von Patienten und Organisation von Teamabläufen. Eine abgeschlossene Ausbildung als MTA, freundlicher Umgang mit Menschen und sichere Deutschkenntnisse werden vorausgesetzt. | Medizinische/r Technologe/in (Labor) (MTA) (m/w/d) in Hessisch Oldendorf | kanzleihafen | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Steinheim-Sandebeck | Mitarbeiter Qualitätssicherung / Labor (m/w/d) Laboratory assistant | KRONOSPAN GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Besigheim | Laborant Qualitätssicherung (m/w/d) | expertum GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Rostock | Medizinischer Technologe (m/w/d) oder vergleichbar qualifizierte Fachkraft im Labor | DRK-Blutspendedienst NSTOB gGmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Andechs | Milchwirtschaftlicher Laborant (m/w/d) | Andechser Molkerei Scheitz GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | praxishafen vermittelt Fachkräfte im Gesundheitswesen in der Region Bad Münder am Deister. Gesucht wird ein MTA (m/w/d) zur Patientenbetreuung und Teamorganisation in Kliniken oder Praxen. Eine abgeschlossene Ausbildung als MTA, sicherer Umgang mit Menschen und sichere Deutschkenntnisse werden vorausgesetzt. | Medizinische/r Technologe/in (Labor) (MTA) (m/w/d) in Bad Münder am Deister | kanzleihafen | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Abteilungsleitung Labor (m/w/d) | HOLBORN Europa Raffinerie GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hausham | Mitarbeiter Labor (m/w/d) | Krankenhaus Agatharied KU | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Magdeburg | Fachlaborant (m, w, d) | Medizinisches Labor Prof. Schenk / Dr. Ansorge & Kollegen GbR | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Gräfelfing | Assistant Data Evaluation (m/w/d) | Neovii Biotech GmbH | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Heidelberg | Projektkoordinator*in (m/w/d) | Universitätsklinikum Heidelberg | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Dresden | Postdoc / Wissenschaftliche Mitarbeiterin/Wissenschaftlicher Mitarbeiter (m/w/d) Schneider Lab | Universitätsklinikum Carl Gustav Carus Dresden | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Dresden | Informatiker als Senior Systemadministrator (Linux & Infrastruktur) (m/w/d) | DKMS Life Science Lab gGmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Klein-Winternheim | Bioinformatiker (m/w/d) | cube one GmbH | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | Consultant Automatisierung & Aktionssteuerung (BITMARCK 21c/ng) / GKV-Digitalisierung (m/w/d) | SBK Siemens-Betriebskrankenkasse | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bonn, Eschborn (bei Frankfurt / Main) | Teamlead Biometric Algorithms (m/w/d) | secunet Security Networks AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | 06120 Halle (Saale) | Informatiker / Medizininformatiker / Bioinformatiker (m/w/d) im Datenintegrationszentrum und Biobank der UMH | Universitätsklinikum Halle Saale Anstalt öffentl. Rechts | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | 89231 Neu-Ulm | Biostatistiker (m/w/d) | Nuvisan ICB GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | 93053 Regensburg | Naturwissenschaftler/Bioingenieur (m/w/d) Produkt- und Projektmanagement POCT-Geräte | nal von minden GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Münster | Bioinformatics & Data Assistant (m/f/d) | QIMA Testing (Germany) GmbH | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | 80336 München | (Senior) Naturwissenschaftler im Bereich humangenetische Diagnostik (m/w/d) für die Molekulargenetik | MGZ - Medizinisch Genetisches Zentrum | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Regensburg | Naturwissenschaftler/Bioingenieur (m/w/d) für Projektmanagement und technische Produktbetreuung | nal von minden GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Teltow | Molekularbiologe, Stellvertretende Leitung (m/w/d) der Qualitätskontrolle | co.don® AG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | Biologe (m/w/d) als stellvertretende Abteilungsleitung Pre-Analytics / Probeneingang | MGZ - Medizinisch Genetisches Zentrum | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | Senior Research Scientist Biochemistry/Biophysics with focus SPR (gn) | Proteros Biostructures GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Detmold, Deutschland | Wirtschaftsinformatiker/-in - Vollzeit (m/w/d) | SANOL MEDIA GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | 72636 Frickenhausen | Produktberater BioScience (m/w/d) für das Gebiet Nordrhein-Westfalen | Greiner | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Technical Application Scientist (m/f/d) | revvity (Germany) GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | 60528 Frankfurt am Main | Sales Specialist Biopharma(m/w/d) | Grifols Deutschland GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Freiburg | Application Scientist (m/f/d) Live Cell Imaging Product Development | cytena GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Langenselbold | Wir suchen eine Stadtbiologin / einen Stadtbiologe / oder eine Fachkraft für Natur- und Umweltschutz (d/m/w) | Stadt Langenselbold | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Erlenbach | Biology Teacher | Phorms Education SE | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Dresden | Account Manager Life Science Research (f/m/d) Germany East | Leica Microsystems GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | 80469 München | Softwareentwickler (m/w/d) mit Schwerpunkt Full-Stack-Web-Development in München | Bitcare GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Booni UG (haftungsbeschränkt) | Data Scientist / Machine Learning Engineer (m/w/d) | Healthcare & Life Science | Healthcare & Life Science | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Jena | Abschlussarbeit - Entwicklung | dotSource SE | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | 61476 Kronberg im Taunus | Abschlussarbeit (Bachelor, Master) (m/w/d) im Bereich Molekularbiologie | INNO-TRAIN Diagnostik GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | Referent (m/w/d) Compliance – Validierung BCBS 239 | Kreissparkasse Köln | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg, Hilden | Produktmanager:in Biometrie | HDI AG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Darmstadt | Infrastructure & Platform Engineer | Alnatura Produktions- und Handels GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mannheim | Pharmazeut (m/w/d) | FERCHAU – Connecting People and Technologies | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Pfaffenhofen an der Ilm | Pharmazeut (m/w/d) als Senior Manager Production Coordination & Projects (m/w/d) | Daiichi Sankyo Europe GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Starnberg | Pharmazeut im Praktikum (PhiP) (m/w/d) | Starnberger Kliniken GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Freiburg | Pharmazeut (m/w/d) im Praktikum | Pfizer Pharma GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Boppard | Pharmazeut im Praktikum (m/w/d) in der Forschung & Entwicklung | sebamed | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Paderborn | Pharmazeut im Praktikum (PhiP) (m/w/d) | Four 20 Pharma GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Apothekenaußendienstmitarbeiter (m/w/d) | Unifarco Deutschland GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg, Berlin, Rhein-Main, Baden-Württemberg | Mitarbeiter im Apothekenaußendienst OTC (m/w/d) | AVIA Pharma Germany GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Pharmakant (m/w/d) | Berlin-Chemie AG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Wilhelmshaven | Sachbearbeiter Honorarabrechnung im Gesundheitswesen (m/w/d) | Kassenärztliche Vereinigung Niedersachsen | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bundesweit | Mitarbeiter für den Apothekenaußendienst (m/w/d) - Diverse Indikationen | IQVIA CSMS GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | NOWEDA Apothekergenossenschaft eG | PTA / PKA (m/w/d) für die Konzeptberatung von Apotheken | Region Berlin, Brandenburg, Magdeburg & Cottbus | Region Berlin, Brandenburg, Magdeburg & Cottbus | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Villingen-Schwenningen | Pharmazeutisch-technische/r Assistent/in (m/w/d) | Heldmann's-Apotheke im City-Rondell Igor Kanevskiy e.K. | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Schwaikheim | Apotheker/in (m/w/d) | Friedensapotheke | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Steinbach | Apotheker/in oder Pharmazie-Ingenieur/in | Rennsteig-Apotheke | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mannheim | Fachkraft (m/w/d) Clinical Drug Supply | FERCHAU – Connecting People and Technologies | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mosbach (Baden), Baden-Württemberg | Produktmanager Pharma (m/w/d) | MPDV Mikrolab GmbH | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Parkstetten | Pharmazeutisch-technische/r Assistent/in (m/w/d) | Apotheke Sankt Georg Parkstetten Inh. Sonja Rothammer | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg, Flensburg | Medical Sales Representative (w/m/d)  Dermatology  / Prescription & Biologic - Hamburg - Flensburg | GALDERMA Laboratorium GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Schwaikheim | Pharmazeutisch-technische/r Assistent/in (m/w/d) | Friedensapotheke | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Furth im Wald | Apotheker/in (m/w/d) /PTA | Kerstin Piendl Apotheke St. Nepomuk | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Barleben | Pharmakant (gn) ab sofort! | Gi Group Deutschland GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | MEGGLE GmbH & Co. KG | Application Manager* | Pharmaceutical Excipients | Pharmaceutical Excipients | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Tübingen, Ulm, Augsburg, Kempten | Therapy Area Specialist / Pharmareferent (m/w/d) Onkologie (Breast Cancer) - Gebiet: Tübingen, Ulm, Augsburg, Kempten | AstraZeneca | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Freiburg im Breisgau | Produktionsapotheker (m/w/d) in der pharmazeutischen Abpackung | Pfizer Pharma GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Würzburg, Mannheim, Heidelberg | Pharmareferent (m/w/d) Springer - Apotheken- und Arztaußendienst - Region Süd-Deutschland | Alfasigma | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | verschiedene Standorte | Pharmaberater / Pharmareferent Apotheke Direktvermittlung (w/m/d) | Marvecs GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Pharmaberater/Pharmareferenten (m/w/d) für den wissenschaftlichen / pharmazeutischen Außendienst: Großraum Berlin | IQVIA CSMS GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mannheim | Verfahrenstechniker (m/w/d) Pharma | FERCHAU – Connecting People and Technologies | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Untergröningen | Chemielaborant m/w/d | Rommelag CDMO | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Würzburg, Erlangen, Fürth, Schweinfurt, Aschaffenburg, Bad Mergentheim Hamburg, weitere Standorte | Pharmaberater / Pharmareferent Arztaußendienst (w/m/d) | Marvecs GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin Neukölln | Pharmazeutisch-Kaufmännische*r Assistent*in - Apotheke | Vivantes Netzwerk für Gesundheit GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Dreieich | Chemikant / Pharmakant (m/w/d) Kleinflaschenabfüllung | Biotest GmbH & Co. KGaA | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt, Mainz, Wiesbaden | Vertriebspersönlichkeit im Ärzte-Außendienst m / w / d | INSTITUT ALLERGOSAN Deutschland (privat) GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Wiesbaden | Laborleitung Qualitätskontrolle & stellvertretende Sachkundige Person / Qualified Person (m/w/d) | Chemische Fabrik Kreussler & Co. GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Schiffweiler | Quality Assurance Specialist (m/w/d) | SW Pharma GmbH (ein Unternehmen der ESTEVE Gruppe) | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Pharmaberater Apotheken Außendienst OTC (m/w/d) | Marvecs GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Gehalt anzeigen | Apotheker/in (m/w/d) | kanzleihafen | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Marburg | Pharmareferent (m/w/d) | Randstad Deutschland GmbH & Co. KG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Haina | Apotheker/in (m/w/d) | Kloster Apotheke Peter Niemeyer e.K. | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Landshut | Pharmareferent Apotheke (m/w/d) Gebiet: Landshut | G. Pohl-Boskamp GmbH & Co. KG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Jena | Laboringenieur (m/w/d) Optik | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Oberhausen | Laboringenieur (m/w/d) im Labor | Lenord, Bauer & Co. GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Münster | Laboringenieur Filtermedien & Membranen (m/w/d) | Hengst SE | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Herborn | Projektingenieur (m/w/d) Entwicklungslabor | Rittal GmbH & Co. KG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mönchengladbach bei Düsseldorf | Prüfingenieur / Prüfingenieurin (m/w/d) für das Labor | Scheidt & Bachmann GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Ingenieur:in im Bereich Personenzertifizierung ZfP | TÜV NORD Systems GmbH & Co. KG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Weiden in der Oberpfalz | Professur Mechatronik (W2) (m/w/d) | Ostbayerische Technische Hochschule Amberg-Weiden (OTH) | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Region Allgäu | Projektleitung Laborbau (m/w/d) | BECKER + PARTNER Personalberatung u. Managementberatung für den Mittelstand | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Rheine | Versuchsingenieur (m/w/d) | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Lübeck | Testingenieur (m/w/d) | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Dresden | Senior Prozessingenieur Wafertest - Schwerpunkt Prober & Prüftechnik (w/m/div.) | Bosch Gruppe | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Herborn | Prüfingenieur (m/w/d) Dynamische Anwendungen und Betriebsschwingungen | Rittal GmbH & Co. KG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bad Krozingen, Emmendingen, Freiburg im Breisgau | Ingenieur Verfahrenstechnik mit Weiterentwicklung zum Sachverständigen (w/m/d) | TÜV SÜD AG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Hamburg, Mannheim | MSR Ingenieur (m/w/d) | MVV EnergySolutions GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | Lead Engineer Verfahrenstechnik (m/w/d) | plantIng GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Erlangen | Scientific Employee (m/f/d) in the field of Engineering Physics or Materials Science (or a related qualification) for research and process development of the drawing of specialty optical fibres | Max-Planck-Institut für die Physik des Lichts | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Aachen | Ingenieur / Berater (m/w/d) Nachhaltige Produktion | FERCHAU – Connecting People and Technologies | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | Testingenieur - Software / Hardware (m/w/d) | FERCHAU – Connecting People and Technologies | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Heilbronn | Versuchs- und Testingenieur (m/w/d) | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Braunschweig | Bahningenieur / Testingenieur Schienenfahrzeuge (m/w/d) | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Versuchsingenieur (w/m/d) | Pump Technology Solutions PS GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Karlsruhe | Versuchsingenieur (m/w/d) Automotive | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Großröhrsdorf | Mitarbeiter Labor - Produktentwicklung & Qualität (m/w/d) | Dortmunder Gußasphalt GmbH & Co. KG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Böblingen | Test- und Qualifizierungsingenieur (m/w/d) | Moog GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Augsburg | Versuchsingenieur / Testingenieur (m/w/d) | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Prozessingenieur (m/w/d) | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln, Berlin-Schöneberg, Wiesbaden | Ingenieur*in als Begutachter Funktionale Sicherheit und Cyber Security Bereich Rail (w/m/d) | TÜV Rheinland Group | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Landshut | ProjektingenieurIn Prozess- und Produktentwicklung (m/w/d)* | SCHOTT AG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Gelsenkirchen | Ingenieur (m/w/d) Test & Inbetriebnahme - Schienenfahrzeuge | CAF Deutschland GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Würzburg | Ingenieur als Sachverständiger Anlagensicherheit (m/w/d) | TÜV SÜD AG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Erlangen | Ingenieur Inbetriebnahme bei Siemens (m/w/d) | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Burbach | Verfahrensingenieur ATEX (m/w/d) | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Schweiz, bundesweit, Brugg, Waldshut-Tiengen | Ingenieur Physical Security 80–100 % (m/w/d) | Eidgenössisches Nuklearsicherheitsinspektorat ENSI | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Köln | Beratungsingenieur Schallimmissionsschutz (m/w/d) | Accon GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Simmern/Hunsrück | R&D Lab Technician / Labortechniker – Forschung & Entwicklung (m/w/d) | CompAir Drucklufttechnik GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hanau | Projektingenieur Kerntechnik (m/w/d) | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bad Krozingen, Emmendingen, Freiburg im Breisgau, Lörrach, Müllheim im Markgräflerland | Ingenieur als Sachverständiger für vorbeugenden Brand- und Explosionsschutz (w/m/d) | TÜV SÜD AG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Projektingenieur (m/w/d) Fokus Wärmeerzeugung & Energetische Quartiersversorgung | Gewobag Wohnungsbau-Aktiengesellschaft Berlin | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ulm | Projektingenieur*in – Abwasseranlagen (m/w/d) | Stadt Ulm | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Cuxhaven | Process Engineering Utilities & Facilities (m/w/d)- Pharma | Lohmann Animal Health/Elanco | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Erlangen | Qualitätsingenieur bei Siemens (m/w/d) | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Oberkochen | Technischer Projektleiter (m/w/d) | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Marburg | Qualifizierungsingenieur Pharma (m/w/d) | FERCHAU – Connecting People and Technologies | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bitterfeld-Wolfen | Qualitätsprüfer QS (m/w/d) | Edelmann GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Appenweier bei Straßburg | Mitarbeiter für das Qualitätsmanagement (m/w/d) in Vollzeit | Klocke Pharma-Service GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Neu-Isenburg (bei Frankfurt a. M.) | Qualitätsfachkraft / Qualitätsmitarbeiter im Bereich Customer Quality Assurance (CQA) | JOST-Werke Deutschland GmbH | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Werder (Havel) | Teamleitung Labor & Quality Control (m/w/d) | CONDIO GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ludwigshafen | Quality Assurance Specialist | SPI Pharma GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Teamleiter (m/w/d) Qualitätsplanung | KNDS Deutschland Steel Constructions GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Essen, Dresden | Team Lead Quality Assurance (m/w/d) | secunet Security Networks AG | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Enger | Mitarbeiter Qualitätssicherung / Qualitätsmanagement (m/w/d) | Betron Control Systems GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Essen | Specialist Quality Assurance International – Fresh Food (m/w/d) - in Teilzeit | ALDI Einkauf SE & Co. oHG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Enkenbach-Alsenborn | Qualitätsfachkraft (m/w/d) | Huissel GmbH Werkzeugbau und Umformtechnik/Produktion | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Krefeld | Qualitätsprüfer (m/w/d) | FERCHAU – Connecting People and Technologies | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Saarlouis | Mitarbeiter Qualitätsmanagement/ Supplier Quality Auditor (m/w/d) | Amphenol-Air LB GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Wildberg | QS / Qualitätsmanagement im Lebensmittelbereich | Biova GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Augsburg | Spezialist Qualitätsmanagement - APQP / Automotive (m/w/d) | Rosenberger-OSI GmbH & Co. OHG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Inning bei München | Mitarbeiter Wareneingang und Qualitätskontrolle (m/w/d) | TQ-Systems GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Kongsberg | Quality Assurance Manager (m/w/d) | kta naval systems AS | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Kirchheim bei München | Mitarbeiter Qualitätssicherung (m/w/d) | Aalberts Surface Technologies GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ingelheim am Rhein | Operativer QC Labor Manager (m/w/d) | Midas Pharma GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Igenhausen | Qualitätsprüfer (m/w/d) | Haimer GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Gräfelfing bei München | Mitarbeiter Qualitätskontrolle Wareneingang / QC Assistant (m/w/d) - klinische Diagnostik für die Quality Control | Chromsystems Instruments + Chemicals GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Eberbach | Quality Assurance Expert Germany & Netherlands  (alle Geschlechter) | GELITA AG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Pforzheim | Mitarbeiter Qualitätskontrolle (m/w/d) | binder galvanic surfaces GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Qualitätsprüfer (m/w/d) | NOVAPAX Kunststofftechnik Steiner GmbH & Co. KG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Eschau-Hobbach | Leiter/in Qualitätssicherung QC (m/w/d) | Exentec Germany GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hannover | Mitarbeiter Qualitätsmanagement / Qualitätsmanagementbeauftragter (QMB) QC (m/w/d) | GenMar Pharma GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Neuss | Quality Assurance Specialist - Product Quality (m/f/d) | Rheinmetall | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Essen | Quality Assurance Engineer (m/w/d) | HOCHTIEF PPP Solutions GmbH | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hannover | Qualitätskontrolleur (m/w/d) | Randstad Deutschland GmbH & Co. KG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Aachen | Teamleiter Qualitätssicherung (m/w/d) | Haugg Holding GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Marburg | QA Specialist (m/w/d) | FERCHAU – Connecting People and Technologies | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Uetersen | Quality Engineer (m/w/d) | Mirka GmbH | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Speyer | Mitarbeiter Qualitätskontrolle (m/w/d) | PM-International AG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Denkingen | Qualitätsprüfer/in (m/w/d) | Schwer Fittings GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Lichtenau | Team Lead Qualitätssicherung (m/w/d) | TUNAP GmbH & Co. KG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Karlsruhe | Quality Engineer - Schwerpunkt Testautomatisierung (all genders) | STARFACE GmbH | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Herzogenrath | Quality Assurance Expert (all genders) | AIXTRON SE | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Schwelm | Teamleitung (m/w/x) für die Qualitätsvorausplanung | PASS GmbH & Co. KG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Ingelheim am Rhein | Quality Assurance Manager (m/w/d) Computersystemvalidierung (CSV) | Midas Pharma GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Freiburg, Offenburg, Karlsruhe, Pforzheim | Teamleiter (w/m/d) Qualitätssicherung | KNAISCH CONSULTING GMBH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | SENIOR TEST COORDINATOR / QA ENGINEER (M/W/D) | Schmitt Engineering | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | PARSA Haar- und Modeartikel GmbH | Mitarbeiter Qualitätsmanagement (m/w/d) | Befristet auf 2 Jahre | Befristet auf 2 Jahre | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bad Homburg | Mitarbeiter Quality Control (m/w/d) | Takko Fashion GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Pfaffenhofen an der Ilm | Expert (m/w/d) Quality Control Systems SAP | Daiichi Sankyo Europe GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Radolfzell | Qualitätsprüfer (m/w/d) in 3-Schicht - Produktion Montage | Aptar Radolfzell GmbH | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Frankfurt am Main | QA ENGINEER / TEST ENGINEER (M/W/D) | Schmitt Engineering | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Karlsruhe, München, Berlin | QA Engineer (m/w/d) | Finanzen invest | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Halle | PFU Quality Assurance Specialist (m/f/d) | Hilti Deutschland AG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Magstadt | Naturwissenschaftler (m/w/d) mit ausgeprägter technischer Affinität | PCT Performance Chemicals GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Magstadt | Chemiker / Naturwissenschaftler (m/w/d) | PCT Performance Chemicals GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Überlingen am Bodensee | Naturwissenschaftler (m/w/d) technische Koordination von komplexen Software-Projekten | Diehl Defence GmbH & Co. KG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hamburg | Ingenieur*in oder Naturwissenschaftler*in (m/w/d) aus dem Bereich Biomechanik und Ergonomie | Berufsgenossenschaft Verkehrswirtschaft Post-Logistik Telekommunikation | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | München | Ingenieur / Naturwissenschaftler als Aufsichtsperson (m/w/d) | Verwaltungs-Berufsgenossenschaft (VBG) | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Bonn, Frankfurt, Hamburg, München, Nürnberg, Wien | Physiker/Mathematiker/Naturwissenschaftler als Berater (m/w/d) | Senacor Technologies AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin, Bonn, Frankfurt, Hamburg, München, Nürnberg, Wien | Physiker/ Mathematiker/ Naturwissenschaftler als Berater im Bereich Datenintegration (m/w/d) | Senacor Technologies AG | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | München, Düsseldorf | Physiker, Mathematiker, Informatiker, Naturwissenschaftler – Consultant, Unternehmensberater (m/w/d) | Basycon Unternehmensberatung GmbH | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Darmstadt, Germersheim, Landau/Pfalz, Neustadt/Weinstraße, Speyer | Ingenieurin / Ingenieur oder Naturwissenschaftlerin / Naturwissenschaftler (m/w/d) als Aufsichtsperson mit Schwerpunkt Chemie | meinestadt.de | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Detmold | Hydrogeologe / Geowissenschaftler (m/w/d) | Umweltbüro Lippe UBL GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Ingenieur Verfahrenstechnik / Umweltschutz (m/w/d) für die Projektleitung von Grundwassersanierungen | Kobert & Partner GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Düsseldorf | Senior Scientific Consultant (m/w/d) | Leyton Deutschland GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Senior Scientist (m/w/d) | Bausch + Lomb | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Buxtehude | Wissenschaftlicher Mitarbeiter im Forschungsprojekt DiversiOn (m/w/d) | Hochschule 21 gGmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Darmstadt | Field Sales Scientist (Field Sales) m/w/d | STOE & Cie GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Einbeck | Research Scientist (m/f/d) – Digital Phenotyping & Environmental Data | KWS Group | Interseção | não informado |  | StepStone (stepstone.de) |
| Alemanha | Northeim | Mitarbeiter*in (m, w, d) für die Sachbearbeitung im Bereich "Naturschutz" | Landkreis Northeim | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Berlin | Fachlehrkraft Naturwissenschaften/Physik (m/w/d) | Montessori & Friends Education gGmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Northeim | Sachbearbeitung für den Bereich "Naturschutz" | Landkreis Northeim | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hohenlockstedt (Großraum Hamburg) | Naturwissenschaftlicher Trainee (m/w/d) | G. Pohl-Boskamp GmbH & Co. KG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Oldenburg | Wissenschaftliche_r Mitarbeiter_in (m/w/d) im Fachbereich Bauwesen Geoinformation Gesundheits­technologie am Campus Oldenburg | Jade Hochschule Wilhelmshaven/Oldenburg/Elsfleth | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Nürnberg, Unna | Projektleiter/in Umweltkoordination und Naturschutz (m/w/d) | enpros Genehmigungsmanagement GmbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Itzehoe | Sachbearbeiter*in Naturschutz (m/w/d) | Kreis Steinburg | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Aschaffenburg | Geowissenschaftler/in (m/w/d) | GGC Gesellschaft für Geo und Umwelttechnik Consulting mbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Marburg | Wissenschaftliche*r Mitarbeiter*in (Doktorand*in) | Philipps-Universität Marburg | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Koblenz | Wissenschaftliche Mitarbeiterin / Wissenschaftlicher Mitarbeiter (Uni-Diplom/Master) (m/w/d) Fachrichtung Chemie, Umweltwissenschaften, Geoökologie | Bundesanstalt für Gewässerkunde | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Hohenlockstedt (Großraum Hamburg) | Fachreferent Klinische Forschung (m/w/d) | G. Pohl-Boskamp GmbH & Co. KG | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Karlsruhe | Master (w/m/d) mit Ausrichtung terrestrische Freilandökologie oder Naturschutz | LUBW - Landesanstalt für Umwelt Baden-Württemberg | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Rastatt | Kreisökologe*in (m/w/d) im Sachgebiet Naturschutz beim Amt für Baurecht, Naturschutz und Bußgeldverfahren | Landratsamt Rastatt | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart | Landschaftsplaner / Umweltplaner (m/w/d) | FICHTNER GmbH & Co. KG | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Erlangen | Teilprojektleiter*in Umweltbelange | Stadt Erlangen | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Bielefeld | Wissenschaftliche*r Mitarbeiter*in (m/w/d) | Universität Bielefeld | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Stuttgart, Freiburg, Wiesloch | Teamleitung Ökologische Baubegleitung (m/w/d) - Wiesloch, Freiburg oder Stuttgart | GefaÖ Gesellschaft für angewandte Ökologie und Umweltplanung mbH | Outros | não informado |  | StepStone (stepstone.de) |
| Alemanha | Mönchengladbach, Gladenbach, Berlin | Study Portfolio Lead / Teamlead Clinical Operations (m/w/d) | WSG - Women´s Cancer Study Group | Biotecnologia | não informado |  | StepStone (stepstone.de) |
| Alemanha | Baar-Ebenhausen | Junior-Referent (m/w/d) der Leitung Forschung & Entwicklung | Wack Group | Ciência da Computação | não informado |  | StepStone (stepstone.de) |
| Alemanha | Aulendorf, Ravensburg | Akademischer Mitarbeiter Nachhaltige Grünlandwirtschaft & Bodenphysik (m/w/d) im Projekt MindGrün | Duale Hochschule Baden-Württemberg Ravensburg | Outros | não informado |  | StepStone (stepstone.de) |
| Bélgica | Wielsbeke | ICT Applications Expert – Finance/Controlling | Agristo Nv | Outros | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Application Owner - Ops Engineer | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Senior .Net Developer | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Heverlee | Application & Project Engineer | FlexLink Systems nv | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | .Net & Blazor Software Developer | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Test Automation Engineer | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Fullstack Developer React/Java - Adobe AEM | Nationale Loterij | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | DevOps Engineer | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | .NET Integration Developer | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | System Engineer DevOps | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Wielsbeke | AI Solutions Engineer | Agristo Nv | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Antwerpen | Software Developer (.NET / Blazor / Low-Code) | Experis | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Windows System Engineer | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | .Net Developer | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Azure Architect | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Senior Java Developer | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Power Platform Expert | Smals | Outros | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Fullstack .Net & Blazor Developer | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Azure Engineer | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Backend .Net Developer | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Herentals | Senior automation engineer - Herentals | Actemium | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Temse | Continuous Improvement Engineer - Quality Assurance | Monitor HR Consulting | Interseção | não informado |  | StepStone (stepstone.be) |
| Bélgica | Neder-Over-Heembeek | PRODUCT APPLICATION ENGINEER | A&S Careers | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Sambreville | Business developer junior trilingue FR/NL/AN H/F/X | DaJobs | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | WIJNEGEM | Software developer & IT medewerker I Wijnegem I M/V/X | B-Morehr bv | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Berlin | Data Engineer (m/f/d) | Flink BVBA | Interseção | não informado |  | StepStone (stepstone.be) |
| Bélgica | HASSELT | Data Engineer - Data & AI | CEGEKA | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Antwerpen | Data engineer - Python | Homini nv | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | HASSELT | Snowflake Data Engineer | CEGEKA | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Machelen | Senior Data Scientist - ML Engineer | Devoteam | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Machelen | Cloud Data Engineer (Azure or AWS or GCP) – Databricks Upskilling Track | Devoteam | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Machelen | Google Senior Data Engineer | Devoteam | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Machelen | Data Scientist Engineer | Devoteam | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Machelen | Lead Data Engineer | Devoteam | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Bruxelles | Data Architect | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | HASSELT | System Engineer Data Centre Infrastructure | CEGEKA | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Machelen | AWS Medior Engineer | Devoteam | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Machelen | Projectmanager ICT | Devoteam | Outros | não informado |  | StepStone (stepstone.be) |
| Bélgica | Ixelles | Head of Operations | Inoopa | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Ixelles | Head of Customer Success and Data Quality Management | Inoopa | Interseção | não informado |  | StepStone (stepstone.be) |
| Bélgica | Roeselare | IT System Engineer | ZOUTMAN N.V. Hoofdzetel | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Senior Network Engineer | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | regio Geel | operational excellence / process improvement engineer (filling & assembly) | Randstad | Interseção | não informado |  | StepStone (stepstone.be) |
| Bélgica | Vilvoorde | Lead Contract Engineer - Homologation Operations (M/F/X) | Vinçotte | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Belgium | Business Process Engineer | Makita | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Antwerp | Process Engineer - Antwerpen - Manufacturing | Michael Page | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Overpelt | Process Engineer | Enginity | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Ninove | Service Engineer - Supply Chain | La Lorraine Bakery Group | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Schuilenburg NV | Software Engineer | Node.js, React, Typescript, Devops | Node.js, React, Typescript, Devops | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Diepenbeek | DevOps & Cloud Engineering Internship | SQLI | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Machelen | Java Tech Lead – Application Modernization | Devoteam | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Machelen | Azure Cloud Engineer | Devoteam | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | MORTSEL | DevSecOps Engineer | Agfa Healthcare NV | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussels | Consultant Data & Analytics SAP - Datasphere / BDC l Belgium | Talan Belgium | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Ieper | Senior ERP Application Analyst | Picanol Group | Outros | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Solution Architect Java | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | IT Architect .Net | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Bruxelles | Test Coordinator | Smals | Outros | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Test Manager | Smals | Outros | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Functional Analyst | Smals | Outros | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Functional Analyst Security | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Technical Delivery Lead & Team Lead | Nationale Loterij | Outros | não informado |  | StepStone (stepstone.be) |
| Bélgica | Willebroek | Stagiair/student Finance | Mazda Motor Logistics Europe | Outros | não informado |  | StepStone (stepstone.be) |
| Bélgica | Willebroek | Stagiair Facility Management | Mazda Motor Logistics Europe | Outros | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussels | Développeur Microsoft Dynamics 365 Business Central (Cloud) | Dodi Nv | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Anderlecht | IT System Engineer - Infrastructuur, Applicaties & Support | Profile Group | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | Cybersecurity Engineer | Smals | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Brussel | IT Infrastructure Coordinator | Smals | Outros | não informado |  | StepStone (stepstone.be) |
| Bélgica | Leuven | Presales Engineer Infra & Cloud | Easi SA | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Leuven | IT Project Manager - Infrastructure & Cloud | Easi SA | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Machelen | Google Cloud Lead Data Architect | Devoteam | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Machelen | Google Cloud Sales Executive | Devoteam | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | Oostkamp | Sales Hunter | Introduce | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | SINT-DENIJS-WESTREM | C++ System & Software Engineer | EnergyVision Bvba | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Bélgica | MERELBEKE-MELLE | IT Application Engineer MES/WMC/WCS | Actemium | Ciência da Computação | não informado |  | StepStone (stepstone.be) |
| Portugal | Porto | Senior Site Reliability Engineer | Capgemini Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Site Reliability Engineer - PSRE | Randstad Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Cloud & Data Platform Engineer | IT House - Global Business Solutions | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Senior Platform Engineer (Azure / UiPath) | Integer Consulting | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Senior Platform Engineer (Azure / AI Development) | Integer Consulting | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior DevOps Engineer – Automation and Platform Engineering | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Técnico de Sistemas IT  (Field) | Lisboa - Presencial | Outros | não informado |  | ITJobs.pt |
| Portugal | não informado | Junior Backend developer (Estágio +... | CustoJusto | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Outsystems Developer | HCCM Consulting | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Técnico de Informática | Celerbit | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Junior Systems Administrator | VTXRM Software Factory | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Helpdesk Support Specialist | Clan | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Senior Java Spring Boot Developer – Payments Microservices | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior Java Full Stack Developer | Neotalent Conclusion | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Senior Fullstack Developer - Java (French Speaker) | Neotalent Conclusion | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Java Developer | Olisipo | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Software Developer (Java) | Devoteam | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior Java Backend | Dellent | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Mid-Level Java & Angular Fullstack Developer – IT Risks Project | não informado | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Tech Lead Fullstack Java/Angular Developer (with GCP) | Dellent | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Senior Java Full Stack Developer – KYC Referential and Onboarding | não informado | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Senior Java Full Stack Developer – KYC Referential & Onboarding | não informado | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Java Back-End Developer | IT House - Global Business Solutions | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Full Stack Developer Java w/Angular - French Speaker | KCS IT | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | FullStack Developer (Java + React) | Integer Consulting | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior Data Engineer / Solutions Architect | HOT | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Solutions Architect for Data & Analytics | Neotalent Conclusion | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Data Engineer - SQL Server & Azure | HOT | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior Data Business Analyst – SQL & Architecture | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Data Architect | Integer Consulting | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Data Engineer - Senior Databricks Engineer | GRiT Solutions | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Data Engineer w/Databricks & PySpark | Aubay | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Robotics Platform - Cloud & Cybersecurity Consultant | YellowIpe | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior Cloud Automation Developer | YellowIpe | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Expert Cloud Automation Developer | YellowIpe | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Senior Cloud Architect - Azure Security | GRiT Solutions | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Application Support Engineer – Cloud & Kubernetes | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Senior Cloud & DevOps Engineer - AWS | GRiT Solutions | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Operations Integration Engineer – Cloud & Infrastructure | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Infrastructure Lead - Datacenter & Private Cloud | Dellent | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Senior Power BI Data Analyst – Enterprise Analytics | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Expert Power BI Data Scientist | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior Power BI / Data & Reporting Specialist (FMCG) | Smollan Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior Scrum Master – Agile Delivery | ITDS Portugal | Outros | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Data Analyst - Procurement Analytics | GRiT Solutions | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Senior Data Engineer | Yonderland | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Automation Developer (Power Platform) | Dellent | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Senior Tech Lead - Power Platform | GRiT Solutions | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior Python/GCP Data Engineer – Banking | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior SQL Server DBA & Architect | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Data Engineer | Winprovit - Soluções Inteligentes | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Mid-Level QA Automation Engineer – Insurance | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | QA Engineer | KWAN | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | QA Tester (Manual/Automation) | Dellent | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior QA Tester – Financial Instruments | ITDS Portugal | Outros | não informado |  | ITJobs.pt |
| Portugal | não informado | QA Testeur Fonctionnel / Automaticien | Dellent | Outros | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior QA Automation Engineer – DevOps & Test Automation | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Senior QA Engineer | IT House - Global Business Solutions | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | QA Salesforce | KCS IT | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | QA Engineer - Mobile Testing & Appium | GRiT Solutions | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Network/Security Engineer | HOT | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Senior Expert Information Security | Capgemini Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | AI Security Architect | ITSector - Sistemas de Informação, SA | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | OT Security Senior Consultant | Dellent | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Security Consultant | IT House - Global Business Solutions | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Senior Cloud Security Engineer – Banking Project | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Senior SIEM Security Architect – Splunk & SOAR | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Information Security Technician | Randstad Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Network Security Automation Engineer | Neotalent Conclusion | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Information Security & Risk Consultant | Neotalent Conclusion | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Front-End Developer (Angular) | HOT | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Frontend Developer | Devoteam | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior Angular Front-End Developer – Banking and Finance | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Mid-Level React/Next.js Front-End Developer – Digital Portal Optimization | não informado | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Frontend Developer - Angular | Growin - Know to grow | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior Angular Frontend Developer – Digital Modernization | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Desenvolvedor Blockchain – HealthTech, IA e IoT | HOT | Outros | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Angular Developer (mid/senior) | Integer Consulting | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Full-Stack Developer | HOT | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior Software Engineer Backend/Infrastructure | HOT | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Junior Backend developer (Estágio + Talento) | HOT | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Junior Backend Developer | HOT | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Engenheiro de Dados & Backend Júnior (SQL / AI Scraping) — Estágio +Talento | HOT | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Backend Developer - Java | Growin - Know to grow | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Python Developer | Neotalent Conclusion | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior Python/PySpark Developer - Credit Risk | KCS IT | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Senior Python Developer – Lead Infrastructure Projects | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Developer Scripting (Python) | Mind Source | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior Test Automation Tech Lead – Cypress & Python | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Faro | Generative AI Engineer | HOT | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Machine Learning Engineer | Neotalent Conclusion | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | não informado | Applied AI Expert | YellowIpe | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Porto | Senior Android Developer | Ebankit - Omnichannel Innovation | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Android Developer (Kotlin) | Integer Consulting | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Android Automation Tester | Integer Consulting | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Software Engineer – iOS Mobile Developer | GRiT Solutions | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior Mobile Developer – Agile Environment | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Senior Technical Support Analyst – Finance IT Systems | ITDS Portugal | Outros | não informado |  | ITJobs.pt |
| Portugal | Lisboa | Junior Application Support Engineer | ITDS Portugal | Ciência da Computação | não informado |  | ITJobs.pt |
| Espanha | não informado | Ingeniero/a DevOps AWS & Kubernetes | não informado | Ciência da Computação | não informado |  | Ticjob.es |
| Espanha | não informado | Fullstack IA & Microservicios ** Watson | não informado | Ciência da Computação | não informado |  | Ticjob.es |
| Espanha | não informado | DevOps & Unix/Linux SysAdmin  **  Remoto | não informado | Ciência da Computação | não informado |  | Ticjob.es |
| Espanha | não informado | Java Developer Inglés Alto (Remoto) | não informado | Ciência da Computação | não informado |  | Ticjob.es |
| Espanha | não informado | C++ Software Engineer (Híbrido) | não informado | Ciência da Computação | não informado |  | Ticjob.es |
| Espanha | não informado | Consultor/a SR SAP CO (100% Remoto) | não informado | Outros | não informado |  | Ticjob.es |
| Espanha | não informado | Programador/a Abap (7:30-15:30) | Remoto | Remoto | Outros | não informado |  | Ticjob.es |
| Espanha | não informado | Arquitecto/a Software (Temporal) | não informado | Ciência da Computação | não informado |  | Ticjob.es |
| Espanha | não informado | Senior Data & Frontend Developer | não informado | Ciência da Computação | não informado |  | Ticjob.es |
| Espanha | não informado | Científico/a de Datos | não informado | Outros | não informado |  | Ticjob.es |
| Espanha | não informado | Data Engineer & BI Developer | não informado | Ciência da Computação | não informado |  | Ticjob.es |
| Espanha | não informado | Business Analyst con inglés | não informado | Outros | não informado |  | Ticjob.es |
| Espanha | não informado | Desarrollador/a C++ (Híbrido) | não informado | Outros | não informado |  | Ticjob.es |
| Espanha | não informado | Desarrollador Fullstack Senior | não informado | Ciência da Computação | não informado |  | Ticjob.es |
| Espanha | não informado | Programador/a Abap (Inglés alto) Remoto | não informado | Outros | não informado |  | Ticjob.es |
| Espanha | não informado | SAP Basis ECC / S/4HANA (Remoto 100 %) | não informado | Outros | não informado |  | Ticjob.es |
| Espanha | não informado | Consultor SAP  FI + SAP DRC Remoto | não informado | Outros | não informado |  | Ticjob.es |
| Espanha | não informado | Consultor/a SAP SD / EDI - Remoto | não informado | Outros | não informado |  | Ticjob.es |
| Espanha | não informado | Consultor SAP  BRIM SOM  Remoto | não informado | Outros | não informado |  | Ticjob.es |
| Espanha | não informado | Consultor SAP PM Barcelona Remoto | não informado | Outros | não informado |  | Ticjob.es |
| Espanha | não informado | Jefatura de Unidad de Informatica | não informado | Outros | não informado |  | Ticjob.es |
| Espanha | não informado | Especialista Mainframe Fujitsu GS21 | não informado | Outros | não informado |  | Ticjob.es |

### 9.3 Base curada — vagas de referência por país

Complemento para países sem API pública acessível nesta execução.

| País | Cidade | Cargo | Empresa | Área | Modalidade |
|---|---|---|---|---|---|
| Portugal | Porto | Senior Software Engineer | Farfetch | Backend | Híbrido |
| Portugal | Lisboa | Data Scientist | Feedzai | Dados | Presencial |
| Portugal | Lisboa | Bioinformatics Analyst | Champalimaud Foundation | Bioinformática | Presencial |
| Portugal | Lisboa | DevOps Engineer | Talkdesk | Infraestrutura | Remoto |
| Portugal | Coimbra | Machine Learning Engineer | Critical Software | Inteligência Artificial | Híbrido |
| Espanha | Madrid | Full Stack Developer | Cabify | Backend | Híbrido |
| Espanha | Madrid | HealthTech Product Engineer | Sanitas | HealthTech | Presencial |
| Espanha | Barcelona | QA Automation Engineer | Glovo | Qualidade | Remoto |
| Espanha | Barcelona | Bioinformatician | Institut de Recerca Sant Joan de Déu | Bioinformática | Presencial |
| Espanha | Barcelona | Platform Engineer | Typeform | Infraestrutura | Remoto |
| Alemanha | Berlim | Backend Engineer | Zalando | Backend | Híbrido |
| Alemanha | Berlim | ML Engineer — Computational Biology | Bayer | Inteligência Artificial | Presencial |
| Alemanha | Erlangen | Data Engineer | Siemens Healthineers | Dados | Híbrido |
| Alemanha | Mannheim | Engenheiro de Automação em Biomanufatura | Roche Diagnostics | Bioprocessos | Presencial |
| Alemanha | Walldorf | Site Reliability Engineer | SAP | Infraestrutura | Híbrido |
| Países Baixos | Amesterdão | Senior Java Developer | Adyen | Backend | Híbrido |
| Países Baixos | Leiden | Bioinformatics Scientist | Leiden University Medical Center | Bioinformática | Presencial |
| Países Baixos | Amesterdão | Engineering Manager | Picnic | Gestão | Híbrido |
| Países Baixos | Eindhoven | MedTech Software Engineer | Philips | HealthTech | Híbrido |
| Países Baixos | Amesterdão | Data Platform Engineer | Booking.com | Dados | Remoto |
| Irlanda | Dublin | Software Engineer | Stripe | Backend | Híbrido |
| Irlanda | Galway | Clinical Data Scientist | Medtronic | Dados | Presencial |
| Irlanda | Dublin | Cybersecurity Analyst | Mastercard | Segurança | Híbrido |
| Irlanda | Dundalk | Process Development Scientist | WuXi Biologics | Bioprocessos | Presencial |
| Irlanda | Dublin | Frontend Engineer | Workhuman | Frontend | Remoto |
| França | Paris | Software Engineer | Sanofi | Backend | Híbrido |
| França | Paris | Bioinformatics Engineer | Institut Pasteur | Bioinformática | Presencial |
| França | Paris | DevSecOps Engineer | BNP Paribas | Segurança | Híbrido |
| França | Paris | AI Research Engineer | Owkin | Inteligência Artificial | Híbrido |
| França | Paris | Product Manager HealthTech | Doctolib | Produto | Híbrido |
| Suécia | Estocolmo | Backend Engineer | Spotify | Backend | Híbrido |
| Suécia | Uppsala | Bioinformatician | SciLifeLab | Bioinformática | Presencial |
| Suécia | Estocolmo | Site Reliability Engineer | Klarna | Infraestrutura | Remoto |
| Dinamarca | Copenhague | Software Engineer | Lunar | Backend | Híbrido |
| Dinamarca | Copenhague | Drug Discovery Data Scientist | Novo Nordisk | Dados | Presencial |
| Áustria | Viena | Software Engineer | Bitmovin | Backend | Híbrido |
| Áustria | Viena | Laboratory Analyst (Biotechnology) | Boehringer Ingelheim | Laboratório | Presencial |
| Áustria | Linz | Cloud Engineer | Dynatrace | Infraestrutura | Remoto |
| Bélgica | Bruxelas | RegTech Developer | Epidemic | Backend | Híbrido |
| Bélgica | Leuven | Bioinformatics Data Analyst | KU Leuven | Bioinformática | Presencial |
| Bélgica | Ghent | Data Engineer | NGDATA | Dados | Híbrido |
| Finlândia | Helsínquia | Software Engineer | Reaktor | Backend | Híbrido |
| Finlândia | Espoo | Biotech Researcher | VTT Technical Research Centre | Pesquisa | Presencial |
| Itália | Milão | Full Stack Developer | Bending Spoons | Backend | Híbrido |
| Itália | Gênova | Bioinformatics Specialist | Istituto Italiano di Tecnologia | Bioinformática | Presencial |
| Itália | Roma | Data Analyst | Reply | Dados | Híbrido |
| Grécia | Atenas | Software Engineer | Beat | Backend | Híbrido |
| Grécia | Atenas | Biotechnology Laboratory Technician | Hellenic Pasteur Institute | Laboratório | Presencial |
| Croácia | Zagreb | Backend Developer | Rimac Technology | Backend | Híbrido |
| Croácia | Zagreb | Clinical Data Coordinator | University Hospital Centre Zagreb | Dados | Presencial |
| Estônia | Tallinn | Software Engineer | Bolt | Backend | Remoto |
| Estônia | Tartu | Bioinformatics Analyst | University of Tartu | Bioinformática | Presencial |
| Estônia | Tallinn | Cloud Engineer | Veriff | Infraestrutura | Híbrido |
| Letônia | Riga | Full Stack Developer | Printful | Backend | Remoto |
| Letônia | Riga | Genomics Data Analyst | Latvian Biomedical Research Centre | Bioinformática | Presencial |
| Lituânia | Vilnius | Data Engineer | Vinted | Dados | Híbrido |
| Lituânia | Vilnius | Biotech Quality Analyst | Thermo Fisher Scientific Lithuania | Laboratório | Presencial |
| Lituânia | Vilnius | Backend Developer | Tesonet | Backend | Remoto |

---

## 10. SALÁRIOS E REFERÊNCIAS DE MERCADO

### 10.1 Faixas salariais por cargo e área

| Área | Cargo | Piso (€/mês) | Teto (€/mês) |
|---|---|---|---|
| Ciência da Computação | Desenvolvedor Full-Stack | € 2.000 | € 5.500 |
| Ciência da Computação | Engenheiro de Dados | € 2.500 | € 5.500 |
| Ciência da Computação | Machine Learning Engineer | € 3.500 | € 7.000 |
| Ciência da Computação | DevOps / SRE | € 2.500 | € 6.500 |
| Ciência da Computação | Engenheiro de Segurança | € 2.500 | € 6.000 |
| Ciência da Computação | Engenheiro de Plataforma | € 3.000 | € 7.000 |
| Biotecnologia | Técnico de Biotecnologia | € 1.200 | € 2.500 |
| Biotecnologia | Analista de Qualidade (QC) | € 2.000 | € 4.000 |
| Biotecnologia | Bioinformático | € 2.500 | € 5.000 |
| Biotecnologia | Cientista de Dados Clínicos | € 3.000 | € 4.500 |
| Biotecnologia | Engenheiro de Bioprocessos | € 3.000 | € 6.000 |
| Biotecnologia | Engenheiro de Software para Saúde | € 3.000 | € 6.500 |

---

## 11. EMPRESAS E INSTITUIÇÕES-ALVO

**Indústria farmacêutica:** Roche, Novartis, Sanofi, Bayer, AstraZeneca, Novo Nordisk, GSK, Pfizer, Merck (MSD), AbbVie, Janssen, Biogen, Amgen
**Diagnóstico e instrumentos:** Siemens Healthineers, Thermo Fisher Scientific, Danaher (Cytiva), Illumina, Agilent Technologies
**HealthTech / IA em saúde:** Philips Healthcare, Medtronic, DeepMind, Insilico Medicine, BenevolentAI, Owkin
**Investigação científica:** EMBL (Heidelberg), Francis Crick Institute (Londres), Max Planck Society, Institut Pasteur, Champalimaud Foundation (Lisboa), SciLifeLab (Suécia)

---

## 12. PLATAFORMAS DE BUSCA E PALAVRAS-CHAVE

| Plataforma | URL | Tipo | Filtro de visto | Áreas |
|---|---|---|---|---|
| EURES | https://ec.europa.eu/eures | Oficial UE | Sim | Tecnologia da Informação, Biotecnologia, Saúde |
| EuroJobs | https://eurojobs.eu | Privado UE | Não | Tecnologia da Informação, Saúde |
| LinkedIn Jobs | https://linkedin.com/jobs | Privado global | Sim | Tecnologia da Informação, Biotecnologia, Saúde, Dados |
| Indeed | https://indeed.com | Agregador | Não | Tecnologia da Informação, Saúde |
| Glassdoor | https://glassdoor.com | Agregador | Não | Tecnologia da Informação, Saúde |
| StepStone | https://stepstone.com | Privado (DE) | Sim | Tecnologia da Informação, Biotecnologia |
| Nature Jobs | https://nature.jobs | Privado científico | Sim | Biotecnologia, Pesquisa, Saúde |
| Adzuna | https://adzuna.com | Agregador | Não | Tecnologia da Informação, Saúde |
| InfoJobs | https://infojobs.net | Privado (ES) | Não | Tecnologia da Informação, Saúde |
| Arbetsförmedlingen | https://arbetsformedlingen.se | Oficial (SE) | Não | Tecnologia da Informação, Saúde |

| Perfil | Palavras-chave de busca |
|---|---|
| Ciência da Computação | EU Blue Card, Highly Skilled Migrant, Work permit sponsorship, Visa sponsorship, Software Engineer |
| Biotecnologia | EU Blue Card, Researcher visa, PhD position, Postdoc position, Bioinformatics job, Biotech |

---

## 13. SEGURANÇA: GOLPES E RED FLAGS

| # | Sinal de alerta | Severidade | Ação recomendada |
|---|---|---|---|
| 1 | Pagamento de taxa de visto solicitado por agência não oficial | Alta | Nunca pagar; vistos são pagos diretamente aos consulados |
| 2 | Solicitação de pagamento antes da assinatura do contrato | Alta | Interromper o processo imediatamente |
| 3 | Contato inicial apenas por WhatsApp ou e-mail pessoal | Média | Exigir canal corporativo e contrato formal |
| 4 | Salário muito acima da média de mercado sem justificativa | Alta | Verificar a empresa em fontes oficiais |
| 5 | Empresa sem endereço físico ou sem registro no país | Alta | Consultar registro nacional/KVK/Companies House |
| 6 | Falso recrutador cobrando 'taxa de processamento' | Alta | Reportar e bloquear o contato |
| 7 | Oferta sem descrição de cargo nem requisitos técnicos | Média | Desconfiar e solicitar detalhamento por escrito |
| 8 | Pedido de documentos pessoais (passaporte) por e-mail não seguro | Média | Não enviar documentos antes de validar a empresa |

### Verificações recomendadas

- Confirmar a empresa em EURES ou EuroJobs antes de qualquer contato
- Validar registro empresarial no país de destino (ex.: KVK na Holanda, Companies House no Reino Unido)
- Cruzar dados salariais em Glassdoor, Adzuna e StepStone
- Exigir contrato formal antes de pagar qualquer taxa
- Consultar advogado trabalhista ou escritório especializado antes de assinar

---

## 14. PLANO DE AÇÃO

### Fase 1 — Preparação (0 a 30 dias)

1. Definir o país-alvo com base nos salários oficiais do Capítulo 3 e no ranking de vagas do Capítulo 9.
2. Atualizar o currículo para o padrão europeu, em inglês.
3. Solicitar o reconhecimento ENIC-NARIC dos diplomas.
4. Criar/atualizar perfis no LinkedIn e GitHub (ou ResearchGate para o perfil científico).

### Fase 2 — Busca ativa (30 a 90 dias)

1. Aplicar filtrando vagas com "visa sponsorship" e "EU Blue Card".
2. Cadastrar alertas nas 10 plataformas mapeadas.
3. Monitorar os portais das empresas-alvo do Capítulo 11.
4. Acompanhar as APIs públicas listadas no item 2.1 para novas publicações.

### Fase 3 — Oferta e visto (90 a 180 dias)

1. Negociar contrato com patrocínio de visto.
2. Reunir a documentação do Capítulo 4.
3. Protocolar o pedido de visto e acompanhar o prazo indicado.
4. Planejar a mudança conforme a carga tributária (Capítulo 8) e os salários do Capítulo 10.

---

## 15. REFERÊNCIAS

EUROSTAT. **Monthly minimum wages — bi-annual data** (`earn_mw_cur`). União Europeia. Disponível em: https://ec.europa.eu/eurostat/databrowser/view/earn_mw_cur. Acesso em: 2026.

EUROSTAT. **Tax rate on labour** (`earn_nt_taxrate`). União Europeia. Disponível em: https://ec.europa.eu/eurostat/databrowser/view/earn_nt_taxrate. Acesso em: 2026.

EUROSTAT. **Median hourly earnings by economic activity** (`earn_ses_pub2n`). União Europeia. Disponível em: https://ec.europa.eu/eurostat/databrowser/view/earn_ses_pub2n. Acesso em: 2026.

ARBETSFÖRMEDLINGEN. **JobSearch API**. Disponível em: https://jobsearch.api.jobtechdev.se/search. Acesso em: 2026.

REMOTE OK. **Remote Jobs API**. Disponível em: https://remoteok.com/api. Acesso em: 2026.

JOBICY. **Remote Jobs API**. Disponível em: https://jobicy.com/api/v2/remote-jobs. Acesso em: 2026.

COMISSÃO EUROPEIA. **EURES — Portal Europeu de Mobilidade Laboral**. Disponível em: https://ec.europa.eu/eures. Acesso em: 2026.

---

*Documento gerado automaticamente pelo pipeline de bots do repositório `visto-trabalho-europa`. Os dados oficiais são coletados em tempo real; as bases curadas têm fonte declarada.*
