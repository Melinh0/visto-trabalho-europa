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
| Vagas reais coletadas online | 195 | fontes_online_bot.py |
| Países/regiões com vagas online | 5 (Alemanha, França, Irlanda, Remoto (global), Suécia) | fontes_online_bot.py |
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
| Vagas (coleta online) | 195 | 195 | 0 | Arbetsförmedlingen (JobSearch API) |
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

| Fonte | Endpoint | Situação |
|---|---|---|
| Eurostat | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/ | Ativa — dados de 2026 |
| Arbetsförmedlingen (JobSearch) | https://jobsearch.api.jobtechdev.se/search | Ativa — vagas da Suécia |
| Remote OK | https://remoteok.com/api | Ativa — vagas remotas globais |
| Jobicy | https://jobicy.com/api/v2/remote-jobs | Ativa — vagas remotas europeias |
| Arbeitnow | https://api.arbeitnow.com/api/job-openings | Indisponível no ambiente de execução (falha de rede) |

### 2.2 Limitações declaradas

1. A API do EURES (`ec.europa.eu/eures`) retornou HTTP 404 nesta execução, razão pela qual as vagas de Portugal, Espanha, Países Baixos e demais países permanecem na base curada.
2. Indeed e Adzuna bloqueiam requisições automatizadas (HTTP 401/403), razão pela qual não foram utilizados como fonte.
3. O dataset de salários setoriais do Eurostat (`earn_ses_pub2n`) tem como ano de referência mais recente **2022**, último levantamento publicado do *Structure of Earnings Survey*.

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
| Suécia | 54 | Sim |
| Remoto (global) | 30 | Não |
| Alemanha | 1 | Sim |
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
| Suécia | 25 | Sim |
| Remoto (global) | 3 | Não |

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
| Suécia | 10 | Não |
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
| Remoto (global) | 100 |
| Suécia | 92 |
| Irlanda | 1 |
| Alemanha | 1 |
| França | 1 |

### 9.2 Vagas coletadas online (com fonte e data de publicação)

| País | Cidade | Cargo | Empresa | Perfil | Faixa salarial | Publicação | Fonte |
|---|---|---|---|---|---|---|---|
| Suécia | Stockholm | Full Stack utvecklare | ELKAB Studios AB | Ciência da Computação | não informado | 2026-11-11 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Bromma | Backend Utvecklare PL/SQL | Aktiebolaget Trav och Galopp | Ciência da Computação | não informado | 2026-11-09 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | IaC utvecklare Linux | NXT Interim Stockholm AB | Ciência da Computação | não informado | 2026-11-05 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Junior .NET utvecklare | CANEA Partner Group Aktiebolag | Ciência da Computação | não informado | 2026-10-26 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Senior Java utvecklare | Deverything AB | Ciência da Computação | não informado | 2026-09-16 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Luleå | Utvecklare med GIS-erfarenhet | Softhouse Nordic AB | Ciência da Computação | não informado | 2026-08-19 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Solna | Senior utvecklare .NET/Angular  Solna | Soros Consulting AB | Ciência da Computação | não informado | 2026-11-26 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Embedded utvecklare inom VHDL/FGPA | Friday Väst AB | Ciência da Computação | não informado | 2026-11-23 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Karlskrona | Erfaren utvecklare till Softhouse | Softhouse Nordic AB | Ciência da Computação | não informado | 2026-11-17 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Utvecklare inom Embedded C/C++ | AFRY AB | Ciência da Computação | não informado | 2026-11-16 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Senior utvecklare med AI-fokus | Knowit Aktiebolag (publ) | Ciência da Computação | não informado | 2026-11-02 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Embedded Utvecklare - Försvarsindustri | Knowit Aktiebolag (publ) | Ciência da Computação | não informado | 2026-11-02 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Jönköping | Senior utvecklare inom .NET | AFRY AB | Ciência da Computação | não informado | 2026-10-28 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Umeå | Utvecklare inom mjukvara till Umeå! | Academic Work Sweden AB | Ciência da Computação | não informado | 2026-11-25 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Junior utvecklare inom Embedded C/C++ | AFRY AB | Ciência da Computação | não informado | 2026-11-20 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Mjukvaruutvecklare | Skatteverket | Ciência da Computação | não informado | 2026-11-16 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Jönköping | Mjukvaruutvecklare C# | Procruitment AB | Ciência da Computação | não informado | 2026-11-23 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Arboga | Senior mjukvaruutvecklare | SAAB Aktiebolag | Ciência da Computação | não informado | 2026-11-20 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Senior Mjukvaruutvecklare | Combitech Aktiebolag | Ciência da Computação | não informado | 2026-11-10 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Örebro | Mjukvaruutvecklare C/C++ | Krets Consulting Group AB | Ciência da Computação | não informado | 2026-11-06 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Ljungby | Mjukvaruutvecklare Tecnau | Purple Rekrytering & Interim AB | Ciência da Computação | não informado | 2026-10-28 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Gävle | Senior mjukvaruutvecklare | Syntronic Aktiebolag | Ciência da Computação | não informado | 2026-10-22 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Mjukvaruutvecklare C++ | Procruitment AB | Ciência da Computação | não informado | 2026-10-21 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Embedded Mjukvaruutvecklare | Consat Digital Solutions AB | Ciência da Computação | não informado | 2026-07-08 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Senior Mjukvaruutvecklare | Sigma Embedded Engineering AB | Ciência da Computação | não informado | 2026-06-12 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Arboga | Mjukvaruutvecklare Aircraft Simulation | SAAB Aktiebolag | Ciência da Computação | não informado | 2026-11-27 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Solna | Mjukvaruutvecklare i C++ | SAAB Aktiebolag | Ciência da Computação | não informado | 2026-11-23 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Senior mjukvaruutvecklare Embedded | AFRY AB | Ciência da Computação | não informado | 2026-11-06 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Jönköping | Mjukvaruutvecklare inom testutrustning | Procruitment AB | Ciência da Computação | não informado | 2026-11-03 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Mjukvaruutvecklare inom simuleringsteknik | New Terms AB | Interseção | não informado | 2026-11-02 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Data Engineer | Charlie AB | Ciência da Computação | não informado | 2026-11-17 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Data Engineer | Eccera Professionals AB | Ciência da Computação | não informado | 2026-11-03 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Solna | Data engineer | Statens Skolverk | Ciência da Computação | não informado | 2026-10-19 | Arbetsförmedlingen (JobSearch API) |
| Suécia | LUND | Data Engineer | Truxco Energy AB | Ciência da Computação | não informado | 2026-11-27 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Södertälje | Data Engineer | markley Konsult AB | Ciência da Computação | não informado | 2026-11-26 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Data Engineer | NORLA AB | Ciência da Computação | não informado | 2026-11-24 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Data Engineer | Cognizant Technology Solutions Sweden AB | Ciência da Computação | não informado | 2026-11-20 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Malmö | Data Engineer | Sigma Industry Evolution AB | Ciência da Computação | não informado | 2026-11-17 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Malmö | Data Engineer | IKEA IT Aktiebolag | Ciência da Computação | não informado | 2026-11-17 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Data Engineer | Gears of Leo AB | Ciência da Computação | não informado | 2026-11-09 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Data Engineer | Etraveli Group AB | Ciência da Computação | não informado | 2026-11-04 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Data Engineer | Newsec Property Asset Management Sweden AB | Ciência da Computação | não informado | 2026-10-13 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Devops Engineer | Techrytera AB | Ciência da Computação | não informado | 2026-11-30 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Solna | DevOps engineer | Deploja AB | Ciência da Computação | não informado | 2026-11-30 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | IT-specialist DevOps | Svenska Kraftnät | Ciência da Computação | não informado | 2026-11-16 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Sundsvall | DevOps Engineer | Knightec Group Software and Cloud AB | Ciência da Computação | não informado | 2026-11-12 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | DevOps Engineer | Eccera Professionals AB | Ciência da Computação | não informado | 2026-11-06 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | DevOps Engineer | AFRY AB | Ciência da Computação | não informado | 2026-10-13 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | DevOps Engineer | ConsultingIT Stockholm AB | Ciência da Computação | não informado | 2026-09-03 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | DevOps Engineer | Alten Sverige Aktiebolag | Ciência da Computação | não informado | 2026-11-27 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Gothenburg | DevOps Engineer | Explipro Group AB | Ciência da Computação | não informado | 2026-11-04 | Arbetsförmedlingen (JobSearch API) |
| Suécia | GÖTEBORG | DevOps Engineer | Zool Engineering AB | Ciência da Computação | não informado | 2026-10-12 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Junior DevOps Engineer|Linköping | NXT Interim AB | Ciência da Computação | não informado | 2026-11-26 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Erfaren DevOps Engineer | Kumpan Sweden AB | Ciência da Computação | não informado | 2026-09-11 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Azure DevOps Specialist | A Hub AB | Ciência da Computação | não informado | 2026-08-14 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Uppsala | Biolog med inriktning marina däggdjur - vikariat | Statens Veterinärmedicinska Anstalt | Biotecnologia | não informado | 2026-11-20 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Uppsala | Forskningsspecialist | Sveriges Lantbruksuniversitet | Interseção | não informado | 2026-11-27 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Umeå | Staff scientist inom tillämpning av in vitro-  och in vivo-modeller | Umeå Universitet | Biotecnologia | não informado | 2026-11-26 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Uppsala | Forskare med inriktning mot det florala mikrobiomets roll | Sveriges Lantbruksuniversitet | Biotecnologia | não informado | 2026-11-25 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Lysekil | Miljöanalysspecialist till SLU Aqua, Lysekil | Sveriges Lantbruksuniversitet | Interseção | não informado | 2026-11-25 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Lysekil | Två miljöanalysassistenter med mycket fälttjänstgöring, SLU Aqua Lysekil | Sveriges Lantbruksuniversitet | Interseção | não informado | 2026-11-24 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Sundsvall | Vi söker naturvärdesinventerare och entreprenörer till SCA Skog och Skötsel | SCA Forest Products Aktiebolag | Biotecnologia | não informado | 2026-11-20 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | 1:e forskningsingenjör inom biofysik | Göteborgs Universitet | Biotecnologia | não informado | 2026-11-12 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Kiruna | Biolog | AFRY AB | Biotecnologia | não informado | 2026-11-11 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Semestervikariat BMA/biolog, laboratoriemedicin | REGION ÖSTERGÖTLAND | Biotecnologia | não informado | 2026-11-25 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Biolog/Biomedicinsk analytiker inom precisionsmedicin | REGION ÖSTERGÖTLAND | Biotecnologia | não informado | 2026-11-13 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Umeå | Labchef till IVF-lab | Livio AB | Biotecnologia | não informado | 2026-11-09 | Arbetsförmedlingen (JobSearch API) |
| Suécia | GÖTEBORG | Vi söker Marinbiolog | VI SVENSKA FISKARE IDEELL FÖREN | Biotecnologia | não informado | 2026-11-02 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Uppsala | Laboratorieingenjör | Sveriges Lantbruksuniversitet | Biotecnologia | não informado | 2026-11-25 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Laboratorieingenjör | Rhodsig Laboratory Aktiebolag | Biotecnologia | não informado | 2026-11-05 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Laboratorieingenjör till diagnostikföretag i Stockholm | Wrknest AB | Interseção | não informado | 2026-11-05 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Kungsängen | 1:a Laboratorieingenjör till QC Support i Brunna | Fresenius Kabi AB | Biotecnologia | não informado | 2026-11-30 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Kungsängen | Laboratorieingenjörer till Brunna | Fresenius Kabi AB | Biotecnologia | não informado | 2026-11-30 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Uppsala | Laboratorieingenjörer till Quality Control Mikrobiologi | Fresenius Kabi AB | Biotecnologia | não informado | 2026-11-24 | Arbetsförmedlingen (JobSearch API) |
| Suécia | FINSPÅNG | Metallograf till Gränges | DC Talents AB | Biotecnologia | não informado | 2026-11-19 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Uppsala | Labbingenjör inom frisättning till Uppsala | Wrknest AB | Biotecnologia | não informado | 2026-10-08 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Malmö | R&D Test Engineer – Materials & Surfaces | Friday Väst AB | Interseção | não informado | 2026-11-27 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Uppsala | Laboratory Engineer | Sveriges Lantbruksuniversitet | Interseção | não informado | 2026-11-25 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Karlskrona (KARLS) | Laboratory Engineer | NKT HV Cables AB | Interseção | não informado | 2026-11-16 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Mättekniker till globalt teknikföretag i Danderyd | Wrknest AB | Outros | não informado | 2026-11-30 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Hardware Quality Assurance Engineer | MultiMind Holding AB | Interseção | não informado | 2026-11-26 | Arbetsförmedlingen (JobSearch API) |
| Suécia | MALMÖ | Laboratorietekniker - Kvalitetskontroll (QC) Kimrök Kemiindustrin | Norcarb Engineered Carbons AB | Biotecnologia | não informado | 2026-11-23 | Arbetsförmedlingen (JobSearch API) |
| Suécia | GÖTEBORG | Forensisk tekniker - vapen till Nationellt Forensiskt Centrum | Polismyndigheten | Outros | não informado | 2026-11-21 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Linköping | Bioinformatiker | REGION ÖSTERGÖTLAND | Biotecnologia | não informado | 2026-11-30 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Lund | Projektassistent tidsbegränsad 100 % | Lunds Universitet | Biotecnologia | não informado | 2026-11-26 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Göteborg | Researcher in Bioinformatics | Göteborgs Universitet | Biotecnologia | não informado | 2026-11-23 | Arbetsförmedlingen (JobSearch API) |
| Suécia | LUND | Bioinformatician with experience in eDNA and AI | Microdentify Sweden AB | Interseção | não informado | 2026-11-18 | Arbetsförmedlingen (JobSearch API) |
| Suécia | não informado | Företagsläkare | HÄLSOLÄNKEN Aktiebolag | Biotecnologia | não informado | 2026-09-16 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Härnösand | Företagsläkare till Regionhälsan, Sundsvall | REGION VÄSTERNORRLAND | Biotecnologia | não informado | 2026-11-24 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Företagsläkare – konsultuppdrag i hela Sverige | Medcura AB | Outros | não informado | 2026-11-18 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Företagsläkare till Kry Företag i Stockholm | Kry Primärvård AB | Biotecnologia | não informado | 2026-07-10 | Arbetsförmedlingen (JobSearch API) |
| Suécia | Stockholm | Avonova Hälsa söker nationell medicinsk ledningsansvarig företagsläkare | Avonova Hälsa AB | Biotecnologia | não informado | 2026-11-12 | Arbetsförmedlingen (JobSearch API) |
| Remoto | US Only | Leadership Recruiter, R&D | TRM Labs | Outros | não informado | 2026-11-29 | Remote OK |
| Remoto | US Only | Fieldglass/Beeline/VNDLY Technology Consultant | Allegis Global Solutions | Outros | não informado | 2026-11-29 | Remote OK |
| Remoto | US Only | Regional Payroll Director, Americas | NielsenIQ | Outros | US$ 132.000–182.000 | 2026-11-29 | Remote OK |
| Remoto | UK Only | Data Analyst - Platform Migration | Veremark | Ciência da Computação | não informado | 2026-11-29 | Remote OK |
| Remoto | US Only | Principal Backend Architect â Rust & Distributed Systems | Travoom | Ciência da Computação | não informado | 2026-11-29 | Remote OK |
| Remoto | Latin America | Senior Product Designer - Travel & Hospitality | Truelogic Software | Outros | não informado | 2026-11-29 | Remote OK |
| Remoto | Latin America | Senior Full-Stack Engineer (React/Next.js) - Media Production | Truelogic Software | Ciência da Computação | não informado | 2026-11-29 | Remote OK |
| Remoto | Latin America | Senior Full-stack Engineer (Python/React) - Advertising | Truelogic Software | Ciência da Computação | não informado | 2026-11-29 | Remote OK |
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
| Remoto | US Only | Senior iOS Engineer, Foundations | Raya | Ciência da Computação | não informado | 2026-11-26 | Remote OK |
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
| Remoto | US Only | Brazilian Subject Matter Expert in Home & Garden | Welo Data | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Sales Engineer, US East | Secure Code Warrior | Ciência da Computação | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Consultant - People Science | Veeva Systems | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Strategic Account Executive - NYC | Saviynt | Outros | US$ 180.000–200.000 | 2026-11-26 | Remote OK |
| Remoto | US Only | Client Account Executive | Jobgether | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | US Only | Product Marketing Manager - Ostro | Veeva Systems | Outros | não informado | 2026-11-26 | Remote OK |
| Remoto | UK Only | Commercial Manager - Europe | Lyra Health | Outros | US$ 51.000–70.000 | 2026-11-25 | Remote OK |
| Remoto | US Only | SEO - Manager | Bounteous | Outros | não informado | 2026-11-25 | Remote OK |
| Remoto | US Only | Manager, Account Managment | agiloft | Outros | não informado | 2026-11-25 | Remote OK |
| Remoto | US Only | Creative Director | Luxury Presence | Outros | US$ 185.000–215.000 | 2026-11-25 | Remote OK |
| Remoto | US Only | Account Executive | IDMWORKS | Outros | não informado | 2026-11-25 | Remote OK |
| Remoto | US Only | Lifecycle Marketing Manager | Lifeforce | Outros | US$ 85.000–135.000 | 2026-11-25 | Remote OK |
| Remoto | US Only | Director of Sales, North America | Insider One | Outros | não informado | 2026-11-25 | Remote OK |
| Remoto | Canada Only | Regional Sales Manager (Automotive Software Sales) | Keyloop | Ciência da Computação | não informado | 2026-11-25 | Remote OK |
| Irlanda | Ireland,  Poland,  UK | Candidate Experience Specialist, Contractor (EMEA) | GitLab | Interseção | não informado | 2026-11-30 | Jobicy |
| Alemanha | Germany | Project Sceptrum - Multilingual AI Coding Evaluation Specialist - German | Welo Global | Ciência da Computação | não informado | 2026-11-30 | Jobicy |
| França | France | Project Sceptrum - Multilingual AI Coding Evaluation Specialist - French | Welo Global | Ciência da Computação | não informado | 2026-11-30 | Jobicy |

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
