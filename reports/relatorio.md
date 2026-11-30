# RELATÓRIO DE ANÁLISE — VISTO DE TRABALHO NA EUROPA PARA BRASILEIROS

**Autor:** Pesquisa automatizada (pipeline de bots)
**Data:** 2026
**Versão:** 1.0
**Classificação:** Documento técnico de apoio à decisão

---

## SUMÁRIO

1. Introdução
2. Panorama dos Vistos de Trabalho
3. Perfil Profissional: Ciência da Computação
4. Perfil Profissional: Biotecnologia
5. Perfil Híbrido: Intersecção das Duas Formações
6. Tributação Comparada
7. Mercado de Trabalho: Vagas Coletadas
8. Salários e Referências de Mercado
9. Empresas e Instituições-Alvo
10. Plataformas de Busca e Palavras-Chave
11. Segurança: Golpes e Red Flags
12. Plano de Ação
13. Referências

---

## 1. INTRODUÇÃO

### 1.1 Objeto

O presente relatório analisa os requisitos e as possibilidades de obtenção de visto de trabalho na União Europeia para profissionais brasileiros, com análise separada para duas formações distintas: **Ciência da Computação** e **Biotecnologia**. Adicionalmente, avalia o perfil híbrido resultante da combinação das duas formações.

### 1.2 Metodologia

A análise foi conduzida por meio de coleta automatizada de dados (bots) em fontes oficiais e especializadas, abrangendo:

- Vagas de emprego ofertadas por empresas europeias com processo de patrocínio de visto;
- Rotas de visto e requisitos salariais mínimos por país;
- Referências de salários mínimos nacionais e médias setoriais;
- Estrutura tributária comparada;
- Plataformas de emprego e termos de busca eficazes;
- Catálogo de sinais de fraude (red flags).

### 1.3 Dados coletados e origem

Os indicadores abaixo representam o resultado efetivo da coleta realizada pelos bots:

| Indicador | Valor coletado | Origem |
|---|---|---|
| Vagas consolidadas | 58 vagas | bots/vagas_bot.py |
| Países com oferta identificada | 17 (Áustria, Bélgica, Alemanha, Dinamarca, Estônia, Espanha, Finlândia, França, Grécia, Croácia, Irlanda, Itália, Lituânia, Letônia, Países Baixos, Portugal, Suécia) | bots/vagas_bot.py |
| Rotas de visto mapeadas | 26 | bots/vistos_bot.py |
| Referências salariais | 17 países | bots/salarios_bot.py |
| Plataformas de busca | 10 | bots/plataformas_bot.py |
| Perfis analisados | 3 (Biotecnologia, Ciência da Computação, Interseção) | bots/perfis_bot.py |

### 1.4 Fontes primárias

- **EURES** — Portal Europeu de Mobilidade Laboral. Disponível em: https://ec.europa.eu/eures
- **Eurostat** — Estatísticas oficiais da UE. Disponível em: https://ec.europa.eu/eurostat
- **Comissão Europeia — Tributação e Alfândega**. Disponível em: https://taxation-customs.ec.europa.eu
- **Nature Jobs** — Vagas científicas. Disponível em: https://nature.jobs

---

## 2. PANORAMA DOS VISTOS DE TRABALHO

### 2.1 Tipos de visto disponíveis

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

### 2.2 ETIAS (2026)

A **Autorização Europeia de Viagem (ETIAS)**, prevista para vigorar em 2026, será obrigatória para brasileiros em viagens de curta duração ao espaço Schengen. Profissionais portadores de visto de trabalho de longa duração estão dispensados dessa exigência.

---

## 3. PERFIL PROFISSIONAL: CIÊNCIA DA COMPUTAÇÃO

**Descrição:** Profissional de desenvolvimento e engenharia de software, dados, inteligência artificial ou plataformas digitais.

**Salário-alvo de referência:** € 4.000/mês

### 3.1 Competências técnicas identificadas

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

### 3.2 Certificações recomendadas

| Certificação |
|---|
| AWS Certified Solutions Architect |
| CKA (Kubernetes) |
| Google Cloud Professional |
| IELTS 7.0+ / TOEFL 95+ |

### 3.3 Países prioritários

| País prioritário | Salário-alvo de referência |
|---|---|
| Países Baixos | € 4.000 |
| Alemanha | € 4.000 |
| Irlanda | € 4.000 |
| Portugal | € 4.000 |
| Suécia | € 4.000 |

### 3.4 Vagas coletadas para este perfil

| País | Vagas coletadas | Prioritário |
|---|---|---|
| Espanha | 4 | Não |
| França | 4 | Não |
| Portugal | 3 | Sim |
| Alemanha | 3 | Sim |
| Países Baixos | 3 | Sim |
| Irlanda | 3 | Sim |
| Suécia | 2 | Sim |
| Áustria | 2 | Não |
| Estônia | 2 | Não |
| Dinamarca | 1 | Não |
| Bélgica | 1 | Não |
| Finlândia | 1 | Não |
| Itália | 1 | Não |
| Grécia | 1 | Não |
| Croácia | 1 | Não |
| Letônia | 1 | Não |
| Lituânia | 1 | Não |

### 3.5 Ranking de países por adequação

| País | Perfil | Vagas coletadas | Prioritário | Score |
|---|---|---|---|---|
| Espanha | Ciência da Computação | 4 | Não | 1 |
| França | Ciência da Computação | 4 | Não | 1 |
| Alemanha | Ciência da Computação | 3 | Sim | 3 |
| Irlanda | Ciência da Computação | 3 | Sim | 3 |
| Países Baixos | Ciência da Computação | 3 | Sim | 3 |
| Portugal | Ciência da Computação | 3 | Sim | 3 |
| Áustria | Ciência da Computação | 2 | Não | 1 |
| Estônia | Ciência da Computação | 2 | Não | 1 |
| Suécia | Ciência da Computação | 2 | Sim | 3 |
| Bélgica | Ciência da Computação | 1 | Não | 1 |
| Dinamarca | Ciência da Computação | 1 | Não | 1 |
| Finlândia | Ciência da Computação | 1 | Não | 1 |
| Grécia | Ciência da Computação | 1 | Não | 1 |
| Croácia | Ciência da Computação | 1 | Não | 1 |
| Itália | Ciência da Computação | 1 | Não | 1 |
| Lituânia | Ciência da Computação | 1 | Não | 1 |
| Letônia | Ciência da Computação | 1 | Não | 1 |

---

## 4. PERFIL PROFISSIONAL: BIOTECNOLOGIA

**Descrição:** Profissional de pesquisa, análise ou produção em ciências biológicas, bioinformática e processos biotecnológicos.

**Salário-alvo de referência:** € 3.500/mês

### 4.1 Competências técnicas identificadas

| # | Competência técnica |
|---|---|
| 1 | PCR/qPCR |
| 2 | Cromatografia |
| 3 | Cultura celular |
| 4 | Anotação genômica |
| 5 | Python/R para bioinformática |
| 6 | GLP/GMP/GCP |
| 7 | Análise de dados clínicos |

### 4.2 Certificações recomendadas

| Certificação |
|---|
| ENIC-NARIC |
| Good Laboratory Practice (GLP) |
| Good Manufacturing Practice (GMP) |
| IELTS 6.5+ |

### 4.3 Países prioritários

| País prioritário | Salário-alvo de referência |
|---|---|
| Alemanha | € 3.500 |
| Países Baixos | € 3.500 |
| França | € 3.500 |
| Suécia | € 3.500 |

### 4.4 Vagas coletadas para este perfil

| País | Vagas coletadas | Prioritário |
|---|---|---|
| Portugal | 1 | Não |
| Espanha | 1 | Não |
| Alemanha | 1 | Sim |
| Países Baixos | 1 | Sim |
| Irlanda | 1 | Não |
| França | 1 | Sim |
| Suécia | 1 | Sim |
| Áustria | 1 | Não |
| Bélgica | 1 | Não |
| Finlândia | 1 | Não |
| Itália | 1 | Não |
| Grécia | 1 | Não |
| Estônia | 1 | Não |
| Letônia | 1 | Não |
| Lituânia | 1 | Não |

### 4.5 Ranking de países por adequação

| País | Perfil | Vagas coletadas | Prioritário | Score |
|---|---|---|---|---|
| Áustria | Biotecnologia | 1 | Não | 1 |
| Bélgica | Biotecnologia | 1 | Não | 1 |
| Alemanha | Biotecnologia | 1 | Sim | 3 |
| Estônia | Biotecnologia | 1 | Não | 1 |
| Espanha | Biotecnologia | 1 | Não | 1 |
| Finlândia | Biotecnologia | 1 | Não | 1 |
| França | Biotecnologia | 1 | Sim | 3 |
| Grécia | Biotecnologia | 1 | Não | 1 |
| Irlanda | Biotecnologia | 1 | Não | 1 |
| Itália | Biotecnologia | 1 | Não | 1 |
| Lituânia | Biotecnologia | 1 | Não | 1 |
| Letônia | Biotecnologia | 1 | Não | 1 |
| Países Baixos | Biotecnologia | 1 | Sim | 3 |
| Portugal | Biotecnologia | 1 | Não | 1 |
| Suécia | Biotecnologia | 1 | Sim | 3 |

---

## 5. PERFIL HÍBRIDO: INTERSECÇÃO DAS DUAS FORMAÇÕES

**Descrição:** Profissional que combina desenvolvimento de software com conhecimento biológico — atuação em bioinformática, HealthTech e dados clínicos.

**Salário-alvo de referência:** € 4.500/mês

### 5.1 Competências técnicas identificadas

| # | Competência técnica |
|---|---|
| 1 | Python/R |
| 2 | Pipelines de análise genômica |
| 3 | Nextflow/Snakemake |
| 4 | SQL/NoSQL |
| 5 | Cloud |
| 6 | Visualização de dados científicos |

### 5.2 Certificações recomendadas

| Certificação |
|---|
| ENIC-NARIC |
| Cloud fundamentals |
| Curso de bioinformática (Galaxy/EMBL-EBI) |

### 5.3 Países prioritários

| País prioritário | Salário-alvo de referência |
|---|---|
| Alemanha | € 4.500 |
| Países Baixos | € 4.500 |
| França | € 4.500 |
| Irlanda | € 4.500 |

### 5.4 Vagas coletadas para este perfil

| País | Vagas coletadas | Prioritário |
|---|---|---|
| Portugal | 1 | Não |
| Alemanha | 1 | Sim |
| Países Baixos | 1 | Sim |
| Irlanda | 1 | Sim |
| Dinamarca | 1 | Não |
| Bélgica | 1 | Não |
| Itália | 1 | Não |
| Croácia | 1 | Não |
| Lituânia | 1 | Não |

### 5.5 Ranking de países por adequação

| País | Perfil | Vagas coletadas | Prioritário | Score |
|---|---|---|---|---|
| Bélgica | Interseção | 1 | Não | 1 |
| Alemanha | Interseção | 1 | Sim | 3 |
| Dinamarca | Interseção | 1 | Não | 1 |
| Croácia | Interseção | 1 | Não | 1 |
| Irlanda | Interseção | 1 | Sim | 3 |
| Itália | Interseção | 1 | Não | 1 |
| Lituânia | Interseção | 1 | Não | 1 |
| Países Baixos | Interseção | 1 | Sim | 3 |
| Portugal | Interseção | 1 | Não | 1 |

---

## 6. TRIBUTAÇÃO COMPARADA

A estrutura tributária determina o salário líquido efetivo do profissional. Dados coletados pelo `impostos_bot`.

| País | Imposto de renda | Contribuição social | Regime especial | Observação |
|---|---|---|---|---|
| Portugal | 0,0% – 48,0% | 11,0% | 20% flat para renda de trabalho qualificado | NHR encerrado para novos residentes |
| Espanha | 19,0% – 47,0% | 6,3% | Nenhum | Tributação estadual varia por região |
| Alemanha | 14,0% – 45,0% | 20,5% | Adicional de solidariedade de 5,5% | Carga efetiva pode superar 47% |
| Países Baixos | 0,0% – 49,5% | 27,7% | 30% ruling (parcial para expatriados) | Box 1 atinge 36% de referência prática |
| Irlanda | 20,0% – 52,0% | 4,0% | Nenhum | Seguro social custeado pelo empregador |
| França | 0,0% – 45,0% | 17,7% | CSG 17,2% + CRDS 0,5% | Cota patronal elevada reduz o salário líquido |
| Suécia | 0,0% – 52,0% | 31,4% | Nenhum | Imposto municipal somado ao nacional |
| Dinamarca | 0,0% – 55,8% | 8,0% | Topskat para rendas muito elevadas | Maior carga tributária da União Europeia |
| Áustria | 0,0% – 55,0% | 18,1% | Nenhum | Imposto progressivo organizado em seis faixas |
| Bélgica | 25,0% – 50,0% | 13,0% | Nenhum | Cotização elevada para empregados |
| Finlândia | 0,0% – 56,4% | 0,0% | Progressivo municipal + estadual | Sem contribuição social do empregado |
| Itália | 23,0% – 43,0% | 9,2% | IRAP sobre renda autônoma | Adicionais regionais aplicáveis |
| Grécia | 9,0% – 44,0% | 14,0% | Contribuição de solidariedade para altas rendas | Reforma de 2023 ampliou faixas de isenção |
| Croácia | 0,0% – 35,0% | 18,0% | Nenhum | Carga total inferior à média da União Europeia |
| Estônia | 0,0% – 22,0% | 33,0% | Contribuição social a cargo do empregador | Imposto de renda baixo para o padrão europeu |
| Letônia | 20,0% – 31,0% | 34,0% | Nenhum | Contribuição social integral a cargo do empregador |
| Lituânia | 15,0% – 32,0% | 19,0% | Nenhum | Carga social elevada sobre o empregador |

---

## 7. MERCADO DE TRABALHO: VAGAS COLETADAS

As vagas abaixo foram consolidadas a partir da coleta do `vagas_bot` em 17 países.

| País | Cidade | Cargo | Empresa | Área | Modalidade | Perfil |
|---|---|---|---|---|---|---|
| Portugal | Porto | Senior Software Engineer | Farfetch | Backend | Híbrido | Ciência da Computação |
| Portugal | Lisboa | Data Scientist | Feedzai | Dados | Presencial | Interseção |
| Portugal | Lisboa | Bioinformatics Analyst | Champalimaud Foundation | Bioinformática | Presencial | Biotecnologia |
| Portugal | Lisboa | DevOps Engineer | Talkdesk | Infraestrutura | Remoto | Ciência da Computação |
| Portugal | Coimbra | Machine Learning Engineer | Critical Software | IA | Híbrido | Ciência da Computação |
| Espanha | Madrid | Full Stack Developer | Cabify | Backend | Híbrido | Ciência da Computação |
| Espanha | Madrid | HealthTech Product Engineer | Sanitas | HealthTech | Presencial | Ciência da Computação |
| Espanha | Barcelona | QA Automation Engineer | Glovo | Qualidade | Remoto | Ciência da Computação |
| Espanha | Barcelona | Bioinformatician | Institut de Recerca Sant Joan de Déu | Bioinformática | Presencial | Biotecnologia |
| Espanha | Barcelona | Platform Engineer | Typeform | Infraestrutura | Remoto | Ciência da Computação |
| Alemanha | Berlim | Backend Engineer | Zalando | Backend | Híbrido | Ciência da Computação |
| Alemanha | Berlim | ML Engineer — Computational Biology | Bayer | IA | Presencial | Ciência da Computação |
| Alemanha | Erlangen | Data Engineer | Siemens Healthineers | Dados | Híbrido | Interseção |
| Alemanha | Mannheim | Engenheiro de Automação em Biomanufatura | Roche Diagnostics | Bioprocessos | Presencial | Biotecnologia |
| Alemanha | Walldorf | Site Reliability Engineer | SAP | Infraestrutura | Híbrido | Ciência da Computação |
| Países Baixos | Amesterdão | Senior Java Developer | Adyen | Backend | Híbrido | Ciência da Computação |
| Países Baixos | Leiden | Bioinformatics Scientist | Leiden University Medical Center | Bioinformática | Presencial | Biotecnologia |
| Países Baixos | Amesterdão | Engineering Manager | Picnic | Gestão | Híbrido | Ciência da Computação |
| Países Baixos | Eindhoven | MedTech Software Engineer | Philips | HealthTech | Híbrido | Ciência da Computação |
| Países Baixos | Amesterdão | Data Platform Engineer | Booking.com | Dados | Remoto | Interseção |
| Irlanda | Dublin | Software Engineer | Stripe | Backend | Híbrido | Ciência da Computação |
| Irlanda | Galway | Clinical Data Scientist | Medtronic | Dados | Presencial | Interseção |
| Irlanda | Dublin | Cybersecurity Analyst | Mastercard | Segurança | Híbrido | Ciência da Computação |
| Irlanda | Dundalk | Process Development Scientist | WuXi Biologics | Bioprocessos | Presencial | Biotecnologia |
| Irlanda | Dublin | Frontend Engineer | Workhuman | Frontend | Remoto | Ciência da Computação |
| França | Paris | Software Engineer | Sanofi | Backend | Híbrido | Ciência da Computação |
| França | Paris | Bioinformatics Engineer | Institut Pasteur | Bioinformática | Presencial | Biotecnologia |
| França | Paris | DevSecOps Engineer | BNP Paribas | Segurança | Híbrido | Ciência da Computação |
| França | Paris | AI Research Engineer | Owkin | IA | Híbrido | Ciência da Computação |
| França | Paris | Product Manager HealthTech | Doctolib | Produto | Híbrido | Ciência da Computação |
| Suécia | Estocolmo | Backend Engineer | Spotify | Backend | Híbrido | Ciência da Computação |
| Suécia | Uppsala | Bioinformatician | SciLifeLab | Bioinformática | Presencial | Biotecnologia |
| Suécia | Estocolmo | Site Reliability Engineer | Klarna | Infraestrutura | Remoto | Ciência da Computação |
| Dinamarca | Copenhague | Software Engineer | Lunar | Backend | Híbrido | Ciência da Computação |
| Dinamarca | Copenhague | Drug Discovery Data Scientist | Novo Nordisk | Dados | Presencial | Interseção |
| Áustria | Viena | Software Engineer | Bitmovin | Backend | Híbrido | Ciência da Computação |
| Áustria | Viena | Laboratory Analyst (Biotechnology) | Boehringer Ingelheim | Laboratório | Presencial | Biotecnologia |
| Áustria | Linz | Cloud Engineer | Dynatrace | Infraestrutura | Remoto | Ciência da Computação |
| Bélgica | Bruxelas | RegTech Developer | Epidemic | Backend | Híbrido | Ciência da Computação |
| Bélgica | Leuven | Bioinformatics Data Analyst | KU Leuven | Bioinformática | Presencial | Biotecnologia |
| Bélgica | Ghent | Data Engineer | NGDATA | Dados | Híbrido | Interseção |
| Finlândia | Helsínquia | Software Engineer | Reaktor | Backend | Híbrido | Ciência da Computação |
| Finlândia | Espoo | Biotech Researcher | VTT Technical Research Centre | Pesquisa | Presencial | Biotecnologia |
| Itália | Milão | Full Stack Developer | Bending Spoons | Backend | Híbrido | Ciência da Computação |
| Itália | Gênova | Bioinformatics Specialist | Istituto Italiano di Tecnologia | Bioinformática | Presencial | Biotecnologia |
| Itália | Roma | Data Analyst | Reply | Dados | Híbrido | Interseção |
| Grécia | Atenas | Software Engineer | Beat | Backend | Híbrido | Ciência da Computação |
| Grécia | Atenas | Biotechnology Laboratory Technician | Hellenic Pasteur Institute | Laboratório | Presencial | Biotecnologia |
| Croácia | Zagreb | Backend Developer | Rimac Technology | Backend | Híbrido | Ciência da Computação |
| Croácia | Zagreb | Clinical Data Coordinator | University Hospital Centre Zagreb | Dados | Presencial | Interseção |
| Estônia | Tallinn | Software Engineer | Bolt | Backend | Remoto | Ciência da Computação |
| Estônia | Tartu | Bioinformatics Analyst | University of Tartu | Bioinformática | Presencial | Biotecnologia |
| Estônia | Tallinn | Cloud Engineer | Veriff | Infraestrutura | Híbrido | Ciência da Computação |
| Letônia | Riga | Full Stack Developer | Printful | Backend | Remoto | Ciência da Computação |
| Letônia | Riga | Genomics Data Analyst | Latvian Biomedical Research Centre | Bioinformática | Presencial | Biotecnologia |
| Lituânia | Vilnius | Data Engineer | Vinted | Dados | Híbrido | Interseção |
| Lituânia | Vilnius | Biotech Quality Analyst | Thermo Fisher Scientific Lithuania | Laboratório | Presencial | Biotecnologia |
| Lituânia | Vilnius | Backend Developer | Tesonet | Backend | Remoto | Ciência da Computação |

---

## 8. SALÁRIOS E REFERÊNCIAS DE MERCADO

Dados coletados pelo `salarios_bot`.

### 8.1 Referências nacionais

### 8.2 Faixas salariais por cargo e área

| País | Salário mínimo nacional | Média TI | Média Biotecnologia | Fonte |
|---|---|---|---|---|
| Portugal | € 870 | € 2.100 | € 1.800 | INE Portugal / SalaryExplorer |
| Espanha | € 1.134 | € 2.400 | € 2.100 | INE Espanha / SalaryExplorer |
| Alemanha | € 1.681 | € 4.200 | € 3.800 | Destatis / StepStone Gehaltsreport |
| Países Baixos | € 2.201 | € 3.400 | € 3.000 | CBS Netherlands / Arbeidsmarkt |
| Irlanda | € 2.400 | € 3.900 | € 3.400 | CSO Ireland |
| França | € 1.801 | € 2.900 | € 2.600 | INSEE França |
| Suécia | € 2.200 | € 3.400 | € 3.100 | SCB Suécia |
| Dinamarca | € 2.400 | € 4.300 | € 3.900 | Danmarks Statistik |
| Áustria | € 1.600 | € 3.200 | € 2.900 | Statistik Austria |
| Bélgica | € 2.029 | € 3.100 | € 2.800 | Statbel Bélgica |
| Finlândia | € 1.600 | € 2.900 | € 2.600 | Tilastokeskus Finlândia |
| Itália | € 1.300 | € 2.300 | € 2.100 | ISTAT Itália |
| Grécia | € 830 | € 1.600 | € 1.500 | ELSTAT Grécia |
| Croácia | € 700 | € 1.500 | € 1.400 | DZS Croácia |
| Estônia | € 840 | € 2.300 | € 2.100 | Statistikaamet Estônia |
| Letônia | € 700 | € 1.500 | € 1.400 | CSB Letônia |
| Lituânia | € 730 | € 1.400 | € 1.300 | Statistics Lituânia |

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

## 9. EMPRESAS E INSTITUIÇÕES-ALVO

**Indústria farmacêutica:** Roche, Novartis, Sanofi, Bayer, AstraZeneca, Novo Nordisk, GSK, Pfizer, Merck (MSD), AbbVie, Janssen, Biogen, Amgen
**Diagnóstico e instrumentos:** Siemens Healthineers, Thermo Fisher Scientific, Danaher (Cytiva), Illumina, Agilent Technologies
**HealthTech / IA em saúde:** Philips Healthcare, Medtronic, DeepMind, Insilico Medicine, BenevolentAI, Owkin
**Investigação científica:** EMBL (Heidelberg), Francis Crick Institute (Londres), Max Planck Society, Institut Pasteur, Champalimaud Foundation (Lisboa), SciLifeLab (Suécia)

---

## 10. PLATAFORMAS DE BUSCA E PALAVRAS-CHAVE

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

## 11. SEGURANÇA: GOLPES E RED FLAGS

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

## 12. PLANO DE AÇÃO

### Fase 1 — Preparação (0 a 30 dias)

1. Definir o país-alvo com base no ranking do Capítulo 3 ou 4.
2. Atualizar o currículo para o padrão europeu, em inglês.
3. Solicitar o reconhecimento ENIC-NARIC dos diplomas.
4. Criar/atualizar perfis no LinkedIn e GitHub (ou ResearchGate para o perfil científico).

### Fase 2 — Busca ativa (30 a 90 dias)

1. Aplicar filtrando vagas com "visa sponsorship" e "EU Blue Card".
2. Cadastrar alertas nas 10 plataformas mapeadas.
3. Monitorar os portais das empresas-alvo do Capítulo 9.
4. Participar de eventos de networking do setor.

### Fase 3 — Oferta e visto (90 a 180 dias)

1. Negociar contrato com patrocínio de visto.
2. Reunir a documentação do Capítulo 2.
3. Protocolar o pedido de visto e acompanhar o prazo indicado.
4. Planejar a mudança conforme os custos e tributos dos Capítulos 6 e 8.

---

## 13. REFERÊNCIAS

COMISSÃO EUROPEIA. **EURES — Portal Europeu de Mobilidade Laboral**. Disponível em: https://ec.europa.eu/eures. Acesso em: 2026.

EUROSTAT. **Base de dados estatísticos da União Europeia**. Disponível em: https://ec.europa.eu/eurostat. Acesso em: 2026.

COMISSÃO EUROPEIA. **Taxation and Customs Union**. Disponível em: https://taxation-customs.ec.europa.eu. Acesso em: 2026.

SPRINGER NATURE. **Nature Jobs**. Disponível em: https://nature.jobs. Acesso em: 2026.

---

*Documento gerado automaticamente pelo pipeline de bots do repositório `visto-trabalho-europa`.*
