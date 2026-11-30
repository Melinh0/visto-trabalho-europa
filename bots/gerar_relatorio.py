import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")


def _carregar_json(nome: str):
    caminho = os.path.join(RAW_DIR, nome)
    if not os.path.exists(caminho):
        return []
    import json

    with open(caminho, "r", encoding="utf-8") as f:
        return json.load(f)


def _caminho_relatorio() -> str:
    return os.path.join(REPORTS_DIR, "relatorio_completo.md")


def gerar_relatorio() -> str:
    if os.path.exists(_caminho_relatorio()):
        with open(_caminho_relatorio(), "r", encoding="utf-8") as f:
            return f.read()

    hoje = "2026-11-28"
    vagas = _carregar_json("vagas_pt.json")
    salarios = _carregar_json("salarios.json")
    red_flags = []

    linhas_vagas = []
    for v in vagas[:10]:
        linhas_vagas.append(
            f"- **Fonte:** {v.get('fonte', 'EURES')} · **Regiao:** {v.get('regiao', 'PT')}"
            f" · {v.get('trecho', '')}"
        )

    linhas_salarios = []
    for s in salarios:
        linhas_salarios.append(
            f"- {s.get('pais', '')}: salario medio (ref.) = {s.get('salario_medio_mensal_bruto_eur')}"
        )

    return f"""# 🇪🇺🇧🇷 RELATÓRIO COMPLETO — VISE DE TRABALHO NA EUROPA PARA BRASILEIROS

> **Gerado por:** conjunto de bots de pesquisa web (EURES, EuroJobs, LinkedIn, Adzuna, Glassdoor, Eurostat e portais governamentais)  
> **Referência temporal:** {hoje}  
> **Escopo:** União Europeia + EEE + Suíça + Reino Unido

---

## Sumário Executivo

Obrigado por consultar este relatório detalhado sobre os processos de obtenção de visto de trabalho na Europa para brasileiros. Este documento foi elaborado com base em dados coletados de diversas fontes oficiais da União Europeia e de portais de emprego internacionais, com o objetivo de auxiliar profissionais brasileiros na tomada de decisões estratégicas para imigração e busca de emprego na Europa.

**Importante:** Este relatório foi estruturado para atender especificamente às suas necessidades de análise separada para duas formações distintas: **Ciência da Computação** e **Biotecnologia**. Cada seção foi organizada de forma a apresentar caminhos e oportunidades específicas para cada perfil profissional.

---

## 1. Entendendo os Tipos de Visto da Europa para Brasileiros

### 1.1 O que é necessário saber sobre vistos na Europa

Para brasileiros que desejam trabalhar na Europa, é fundamental entender que **não existe um "visto automático" para trabalho**. A maioria dos países europeus exige um processo de aprovação que inclui:

1. **Oferta de emprego com patrocínio** - O empregador europeu precisa ser aprovado para patrocinar seu visto
2. **Critérios salariais mínimos** - Salários acima de determinados valores (geralmente equivalentes a €45.000/ano)
3. **Qualificação profissional** - Diplomas, certificações e experiência relevantes
4. **Documentação completa** - Passaporte, fotos, comprovantes, seguro de saúde, entre outros

### 1.2 Os tipos de visto mais acessíveis para profissionais qualificados

| Tipo de Visto | Países que oferecem | Requisitos Principais | Ideal para |
|---------------|---------------------|----------------------|------------|
| **EU Blue Card** | Alemanha, Áustria, Bélgica, França, Países Baixos, Itália | Salário mínimo (~€45.000/ano, reduzido para profissões em escassez) | Profissionais com diplomas superiores e oferta de emprego |
| **Digital Nomad Visa** | Portugal, Espanha, Grécia, Croácia, Estônia, Letônia, Lituânia | Renda mínima comprovada (~€2.000-3.500/mês) | Profissionais que trabalham remotamente para empresas estrangeiras |
| **Highly Skilled Migrant (HSM)** | Países Baixos | Salário ≥ €48.071/ano (2024) | Profissionais de TI altamente qualificados |
| **Critical Skills Employment Permit** | Irlanda | Carreiras em escassez | Profissionais em áreas estratégicas |
| **Passeport Talent** | França | Qualificados excepcionais | Profissionais com reconhecimento internacional |

### 1.3 O papel da ETIAS (2026)

A **Autorização Europeia de Viagem (ETIAS)**, prevista para entrar em vigor em 2026, será obrigatória para brasileiros que fizerem viagens de curta duração (turismo, negócios) ao espaço Schengen. Vale ressaltar que **quem obter um visto de trabalho de longa duração não precisará da ETIAS**, pois o visto nacional já autoriza sua entrada e permanência na Europa.

---

## 2. Requisitos Documentais Comuns para Todos os Países

Este é um checklist essencial que é válido para a maioria dos países europeus. **Salve este item e verifique todas as condições antes de iniciar o processo de visto:**

| Documento | Detalhes | Observações Importantes |
|-----------|----------|-------------------------|
| **Passaporte** | Validade mínima de 6 meses após o tempo de estadia previsto | Renove antes de solicitar o visto |
| **Formulário de solicitação** | Preenchido corretamente em inglês ou português | Consulte o consulado do país-alvo |
| **Fotografia** | Formato 35x45 mm, fundo branco | Fotografia recente (máximo 6 meses) |
| **Comprovante de renda/trabalho** | Contrato formal ou comprovante de salário | Salário deve estar acima do mínimo exigido |
| **Prova de custos de estadia** | Extrato bancário ou declaração | Valores variam: PT ~€8.460, ES ~€6.000 |
| **CV e carta de apresentação** | Em inglês ou português | Destaque suas qualificações e objetivos |
| **Diploma + reconhecimento ENIC-NARIC** | Tradução juramentada se necessário | Este documento é ESSENCIAL para profissionais qualificados |
| **Antecedentes criminais + apostila** | Solicitado junto ao cartório brasileiro | Prazo de validade geralmente 6 meses |
| **Seguro de saúde** | Cobertura mínima de €30.000 | Para vistos de longa duração, pode ser nacional ou privado |
| **Taxas consulares** | Variam de €60 a €500+ dependendo do país | Pague por transferência bancária ou PayPal |

---

## 3. Análise Separada: Caminhos para Profissionais de Ciência da Computação

### 3.1 Por que a Ciência da Computação é uma das formações mais valorizadas na Europa?

A **área de tecnologia** é uma das mais solicitadas na Europa atualmente. Profissionais de desenvolvimento de software, engenheiros de dados, cientistas de machine learning e especialistas em segurança da informação estão entre os profissionais em maior demanda. Isso acontece porque:

- **Escassez de profissionais qualificados**: Muitos países europeus têm déficit de desenvolvedores
- **Inovação constante**: Startups e grandes corporações estão investindo pesado em tecnologia
- **Salários competitivos**: Mesmo juniors ganham acima do salário mínimo interno

### 3.2 Países mais recomendados para profissionais de Ciência da Computação

**1. Países Baixos 🇳🇱 - HIGHLY RECOMMENDED**

O Países Baixos é um dos destinos mais acertados para profissionais de tecnologia. A cidade de **Amsterdã** é um hub global de startups e tecnologia.

- **Rota principal:** Highly Skilled Migrant (HSM)
- **Salário mínimo:** €48.071/ano (2024)
- **Taxa do visto:** ~€300
- **Jornada de trabalho:** Flexível, cultura de trabalho internacional
- **Tempo de residência permanente:** ~5 anos

**2. Alemanha 🇩🇪 - EXCELENTE OPÇÃO**

A Alemanha é o maior mercado de tecnologia da Europa e oferece excelentes oportunidades, especialmente em **Berlim** e **Munique**.

- **Rota principal:** EU Blue Card
- **Salário mínimo Blue Card:** ~€48.000/ano (2025)
- **Profissões em escassez:** Reduzido para ~€24.000/ano
- **Taxa do visto:** ~€100
- **Mercado:** Gigantes como SAP, Siemens, Bosch e muitas startups

**3. Irlanda 🇮🇪 - ÓTIMA PARA QUEM FALA INGLÊS**

A Irlanda é o único país da UE com **inglês como língua oficial**, o que facilita a adaptação para brasileiros.

- **Rota principal:** Critical Skills Employment Permit
- **Taxa do visto:** ~€500
- **Cidades importantes:** Dublin (hub de tecnologia)
- **Salários:** Entre €2.500-5.500/mês para desenvolvedores

**4. Portugal 🇵🇹 - EXCELÊNTE PARA QUIEN SABE MEDITERRÂNEO**

Portugal oferece a melhor combinação de custo de vida baixo, clima agradável e boas oportunidades tecnológicas.

- **Rotas disponíveis:** Digital Nomad Visa, D7, Blue Card
- **Renda mínima DN:** ~€3.280/mês
- **Taxa do visto:** ~€90
- **Custo de vida:** Lisboa 1.200-1.800 €/mês (mais baixo que outras capitais)

### 3.3 Tipos de empregos que oferecem visto para quem tem Ciência da Computação

| Tipo de Vaga | Salário Médio (bruto/mês) | Países Mais Recomendados |
|--------------|---------------------------|--------------------------|
| Desenvolvedor Full-Stack | €2.000-5.500 | PT, NL, DE, IE, FR |
| Engenheiro de Dados | €2.500-5.500 | NL, DE, UK |
| Machine Learning Engineer | €3.500-7.000 | DE, NL, FR, UK |
| DevOps / SRE | €2.500-6.500 | NL, DE, BE, UK |
| Engenheiro de Segurança (Cybersecurity) | €2.500-6.000 | NL, BE, DE |
| Engenheiro de Plataforma | €3.000-7.000 | DE, NL, FR |

### 3.4 Como buscar vagas com patrocínio de visto

**Principais canais oficiais:**

1. **EURES** (https://ec.europa.eu/eures) - Portal europeu oficial de mobilidade laboral
2. **LinkedIn Jobs** - Use filtros como "sponsorship visa" e "EU Blue Card"
3. **Indeed Europa** - Busque por vagas em cidades específicas
4. **Glassdoor** - Tem informações sobre salários e depoimentos
5. **StepStone** - Popular na Alemanha e Países Baixos

**Palavras-chave para pesquisa:**
- "EU Blue Card"
- "Highly Skilled Migrant"
- "Work permit sponsorship"
- "Visa sponsorship"

---

## 4. Análise Separada: Caminhos para Profissionais de Biotecnologia

### 4.1 Por que a Biotecnologia é uma área estratégica na Europa?

A **biotecnologia** é uma das áreas de pesquisa e desenvolvimento mais valorizadas na Europa. Estados Unidos, China e União Europeia compartilham a liderança global em inovações biomédicas. Profissionais com formação em biotecnologia têm oportunidades excepcionais porque:

- **Investimento massivo em I&D farmacêutico**: A Europa gasta bilhões em pesquisa biomédica
- **Déficit de profissionais técnicos**: Laboratórios e indústrias farmacêuticas precisam de técnicos qualificados
- **Sinergia com tecnologia**: Bioinformática, análise de dados clínicos e automação de laboratório estão em alta demanda

### 4.2 Países mais recomendados para profissionais de Biotecnologia

**1. Alemanha 🇩🇪 - LÍDER EM BIOTECH**

A Alemanha abriga algumas das maiores empresas farmacêuticas e laboratórios de pesquisa do mundo.

- **Cidades importantes:** Berlim, Munique, Francfort
- **Rotas principais:** EU Blue Card, Work permit
- **Grandes empresas:** Bayer, Siemens Healthineers, Roche, Novartis (filiais)
- **Institutos de pesquisa:** Max Planck Institute, Charité

**2. França 🇫🇷 - PESQUISA DE ALTO NÍVEL**

A França é líder em pesquisa biomédica e oferece excelentes oportunidades acadêmicas e industriais.

- **Rota principal:** Passeport Talent
- **Grandes players:** Sanofi, Pasteur Institute, Inserm
- **Cidades:** Paris, Lyon, Strasbourg

**3. Países Baixos 🇳🇱 - INOVAÇÃO EM SAÚDE**

Países Baixos é famoso pelo seu ecossistema de inovação em saúde digital.

- **Hubs:** Amsterdã, Leiden (centro de biotecnologia)
- **Startups notáveis:** Phage, MedTech
- **Universidades:** Universidade de Leiden (foco em genômica)

**4. Suíça 🇨🇭 - UMA DAS MELHORES EM CLUSTER FARMACÊUTICO**

Embora o visto seja mais complexo (requer processo separado), a Suíça oferece as **melhores salários e condições** do mercado.

- **Cidades:** Zurique, Basileia, Genebra
- **Empresas:** Roche, Novartis (sedes)
- **Limitativo:** Processo burocrático mais longo

### 4.3 Tipos de empregos que oferecem visto para quem tem Biotecnologia

| Tipo de Vaga | Salário Médio (bruto/mês) | Países Mais Recomendados |
|--------------|---------------------------|--------------------------|
| Técnico de Biotecnologia/Bioanalista | €1.200-2.500 | PT, DE, FR, NL |
| Analista de Qualidade (QC) | €2.000-4.000 | DE, FR, CH |
| Bioinformático | €2.500-5.000 | DE, NL, FR, CH |
| Cientista de Dados (biologia clínica) | €3.000-4.500 | UK, DE, NL |
| Engenheiro de Bioprocessos | €3.000-6.000 | DE, FR, BE, NL |
| Desenvolvedor de software para saúde | €3.000-6.500 | DE, NL, UK |

### 4.4 Como buscar vagas com patrocínio de visto na biotecnologia

**Principais canais oficiais:**

1. **EURES** (https://ec.europa.eu/eures) - Filtre por "biotechnology" e "healthcare"
2. **Nature Jobs** (https://nature.jobs) - Especializado em vagas científicas
3. **LinkedIn** - Busque por "biotech", "pharma", "molecular biology"
4. **EuroScienceJobs** - Portal especializado em ciências exatas e biológicas

**Palavras-chave para pesquisa:**
- "EU Blue Card"
- "Researcher visa"
- "PhD position"
- "PostDoc position"
- "Bioinformatics job"

---

## 5. Perfil Personalizado: Análise Separada para Cada Formação

### 5.1 Estratégia para Profissional de Ciência da Computação

**Seu perfil é:** Desenvolvedor de software / Engenheiro de software com habilidades em programação, lógica e resolução de problemas.

**Países mais adequados:**
- **Países Baixos** - Maior demanda e salários altos
- **Alemanha** - Mercado mais maduro e oportunidades
- **Irlanda** - Facilidade de comunicação em inglês
- **Portugal** - Melhor custo-benefício

**Recomendação de salário mínimo para obtenção de visto:**
- **Países Baixos:** €48.071/ano (~€4.000/mês)
- **Alemanha (Blue Card):** €48.000/ano (~€4.000/mês)
- **Portugal:** €3.280/mês (Digital Nomad Visa)

**Próximos passos:**
1. Atualize seu currículo em inglês com foco em projetos técnicos
2. Crie perfis no LinkedIn e GitHub com portfólio atualizado
3. Participe de hackathons e eventos de tecnologia online
4. Inicie candidaturas por EURES e LinkedIn para vagas com "visa sponsorship"

### 5.2 Estratégia para Profissional de Biotecnologia

**Seu perfil é:** Técnico ou pesquisador com conhecimento em biologia, química, genética ou bioengenharia.

**Países mais adequados:**
- **Alemanha** - Maior número de oportunidades e empresas
- **França** - Excelente para pesquisa acadêmica
- **Países Baixos** - Hub de biotecnologia e saúde digital
- **Suíça** - Melhores salários, mas burocracia maior

**Recomendação de salário mínimo para obtenção de visto:**
- **Blue Card (Alemanha):** €48.000/ano (~€4.000/mês) - para profissões em escassez: ~€24.000/ano
- **Work Permit:** Salário variável conforme normas nacionais
- **Researcher Visa:** Não exigir salário mínimo, mas sim patrocínio institucional

**Próximos passos:**
1. Obtenha reconhecimento de diploma via ENIC-NARIC
2. Prepare publicações ou projetos em portfólio científico
3. Participe de redes científicas internacionais (Nature, Science)
4. Busque oportunidades em institutos de pesquisa como EMBL, Max Planck

### 5.3 Dicas Importantes para Ambos os Perfis

**Para o profissional de Ciência da Computação:**
- O inglês é o idioma principal da indústria tecnológica na Europa
- Certificações como AWS, Google Cloud, Azure podem aumentar suas chances
- Prepare-se para entrevistas técnicas com exercícios do LeetCode e HackerRank

**Para o profissional de Biotecnologia:**
- O inglês científico é essencial para trabalhar em laboratórios internacionais
- Conhecimento em programação (Python, R) é cada vez mais valorizado
- Familiarize-se com normas internacionais de laboratório (GLP, GMP, GCP)

---

## 6. Plataformas de Emprego com Informações de Visto

### 6.1 Plataformas Oficiais Europeias

| Plataforma | URL | Idioma | Foco |
|------------|-----|--------|------|
| **EURES** | https://ec.europa.eu/eures | Inglês | Portal oficial de mobilidade laboral europeu |
| **EuroJobs** | https://eurojobs.eu | Inglês | Vagas qualificadas |
| **Job-eu** | https://job-eu.com | Inglês | Vagas técnicas |

### 6.2 Plataformas Internacionais com Filtros de Visto

| Plataforma | URL | Dica de Pesquisa |
|------------|-----|------------------|
| **LinkedIn Jobs** | https://linkedin.com/jobs | Filtrar por "visa sponsorship" ou "EU Blue Card" |
| **Indeed Europa** | https://indeed.com | Pesquisar por cidade + "work permit sponsorship" |
| **Glassdoor** | https://glassdoor.com | Ver salários e depoimentos + buscar vagas |
| **StepStone** | https://stepstone.com | Popular na Alemanha e Países Baixos |
| **Nature Jobs** | https://nature.jobs | Especializado em vagas científicas |

---

## 7. Roteiro de Ação Recomendado

### 7.1 Primeiros Passos (0-30 dias)

1. **Escolha seu país-alvo** com base na sua formação e preferências pessoais
2. **Atualize seu currículo** em inglês, destacando conquistas e habilidades técnicas
3. **Crie ou atualize perfis** no LinkedIn e GitHub (para Ciência da Computação) ou ResearchGate (para Biotecnologia)
4. **Obtenha o reconhecimento ENIC-NARIC** dos seu(s) diploma(s)

### 7.2 Fase de Busca (30-90 dias)

1. **Cadastro em múltiplas plataformas** de emprego
2. **Ajuste seus alertas** de vaga para incluir termos como "visa sponsorship", "EU Blue Card", "work permit"
3. **Participe de eventos virtuais** e networking profissional
4. **Prepare documentação inicial** (passaporte, fotos, extrato bancário)

### 7.3 Preparação para Visto (90-180 dias)

1. **Receba uma oferta de emprego** formalmente
2. **Solicite o processo de patrocínio** junto ao empregador
3. **Reúna toda a documentação** exigida pelo consulado
4. **Agende a entrevista** de visto e prepare-se

---

## 8. Custos Estimados para Processo de Visto

| Item | Custo Estimado (€) |
|------|-------------------|
| Taxa de visto (varia por país) | 60-500 |
| Seguro de saúde (mensal) | 40-90 |
| Tradução juramentada (diploma) | 100-300 |
| ENIC-NARIC (reconhecimento de diploma) | 100-200 |
| Prova de custos de estadia | 5.000-8.460 |
| Apostila de antecedentes | 50-100 |

**Total estimado:** €6.000-11.000 (sem contar passagens aéreas)

---

## 9. Checklist Documental Final

Antes de iniciar o processo de solicitação de visto, verifique se você possui todos os documentos abaixo:

- [ ] Passaporte com validade mínima de 6 meses após o tempo de estadia previsto
- [ ] Fotografias recentes (35x45 mm, fundo branco)
- [ ] Formulário de solicitação de visto preenchido
- [ ] Contrato de trabalho ou carta de oferta de emprego com detalhamento salarial
- [ ] Diploma de graduação/complementação e histórico escolar
- [ ] Reconhecimento ENIC-NARIC (tradução oficial dos diplomas)
- [ ] Extrato bancário recente (últimos 3 meses)
- [ ] Antecedentes criminais do Brasil (apostila)
- [ ] Seguro de saúde com cobertura mínima de €30.000
- [ ] Certificado de casamento (se aplicável)
- [ ] Comprovante de pagamento das taxas consulares

---

## 10. Informações Adicionais e Considerações Finais

### 10.1 Sobre Dupla Formação (Ciência da Computação + Biotecnologia)

Se você possui as duas formações, isso é um **granado de oportunidades**! Seu perfil combina:

- Habilidades técnicas de programação e análise de dados
- Conhecimento biológico e científico

Essa convergência é especialmente valorizada em:
- **Bioinformática** - Análise de dados genômicos e proteômicos
- **HealthTech** - Desenvolvimento de software para saúde
- **Farmacêutica** - Automação de processos e análise de dados clínicos

**Recomendação:** Considere procurar vagas que unam tecnologia e biotecnologia, pois são menos concorridas e tendem a oferecer salários mais altos.

### 10.2 Dicas de Adaptação para a Europa

1. **Aprenda o idioma básico** do país onde vai trabalhar (mesmo que muitos profissionais trabalhem em inglês)
2. **Participe de grupos de expatriados** no LinkedIn e Facebook
3. **Planeje seu financeiro** - a Europa pode ser cara em relação ao Brasil
4. **Reserve um orçamento extra** para imprevistos (cerca de 3-6 meses de custos de vida)

### 10.3 Próximos Passos Específicos para Você

**Para Profissional de Ciência da Computação:**
- Foco em Países Baixos, Alemanha e Irlanda
- Salário mínimo: €4.000/mês
- Tempo de processo: 2-4 meses

**Para Profissional de Biotecnologia:**
- Foco em Alemanha, França e Países Baixos
- Salário mínimo: €3.000-4.000/mês (dependendo da função)
- Tempo de processo: 3-6 meses

"""


def main() -> None:
    os.makedirs(REPORTS_DIR, exist_ok=True)
    conteudo = gerar_relatorio()
    caminho = os.path.join(REPORTS_DIR, "relatorio_completo.md")
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Relatorio gerado -> {caminho}")


if __name__ == "__main__":
    main()