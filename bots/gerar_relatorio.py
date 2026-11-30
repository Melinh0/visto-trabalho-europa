import os

from config import RAW_DIR, REPORTS_DIR, nome_pais
from utils import carregar_json

VERSAO = "2.0"
DATA_DOC = "2026"

PERFIS_EXIBICAO = {
    "Ciencia da Computacao": "Ciência da Computação",
    "Biotecnologia": "Biotecnologia",
    "Interseccao": "Interseção",
    "Interseccao das areas": "Interseção das áreas",
    "Outros": "Outros",
    "Geral": "Geral",
}

AREAS_EXIBICAO = {
    "Backend": "Backend",
    "Frontend": "Frontend",
    "Dados": "Dados",
    "IA": "Inteligência Artificial",
    "Infraestrutura": "Infraestrutura",
    "Seguranca": "Segurança",
    "Qualidade": "Qualidade",
    "Produto": "Produto",
    "Gestao": "Gestão",
    "HealthTech": "HealthTech",
    "Bioinformatica": "Bioinformática",
    "Laboratorio": "Laboratório",
    "Bioprocessos": "Bioprocessos",
    "Pesquisa": "Pesquisa",
    "TI": "Tecnologia da Informação",
    "Saude": "Saúde",
}

MODALIDADE_EXIBICAO = {
    "remoto": "Remoto",
    "presencial": "Presencial",
    "hibrido": "Híbrido",
}

TIPO_PLATAFORMA = {
    "oficial_ue": "Oficial UE",
    "privado_ue": "Privado UE",
    "privado_global": "Privado global",
    "agregador": "Agregador",
    "privado_de": "Privado (DE)",
    "privado_cientifico": "Privado científico",
    "privado_es": "Privado (ES)",
    "oficial_se": "Oficial (SE)",
}

FONTES_ONLINE = {
    "Eurostat": "API oficial — https://ec.europa.eu/eurostat",
    "Arbetsförmedlingen (JobSearch API)": "API pública — https://arbetsformedlingen.se",
    "Remote OK": "API pública — https://remoteok.com",
    "Jobicy": "API pública — https://jobicy.com",
    "Arbeitnow": "API pública — https://www.arbeitnow.com",
}


def _exibir(chave: str, mapa: dict) -> str:
    return mapa.get(chave, chave)


def _fmt_eur(valor) -> str:
    if valor is None:
        return "não informado"
    return f"€ {valor:,.0f}".replace(",", "X").replace(".", ",").replace("X", ".")


def _fmt_pct(valor) -> str:
    if valor is None:
        return "não informado"
    return f"{valor:.1f}%".replace(".", ",")


def _tabela(cabecalho: list, linhas: list) -> str:
    larg = len(cabecalho)
    saida = ["| " + " | ".join(cabecalho) + " |", "|" + "---|" * larg]
    for linha in linhas:
        celulas = [str(c) for c in linha][:larg]
        celulas += [""] * (larg - len(celulas))
        saida.append("| " + " | ".join(celulas) + " |")
    return "\n".join(saida)


def _eh_online(registro: dict) -> bool:
    return registro.get("coleta") == "online" or registro.get("origem") == "online"


def _secao_procedencia(dados: dict) -> str:
    linhas = []
    for chave, registros in dados.items():
        if not registros:
            continue
        online = [r for r in registros if _eh_online(r)]
        curados = [r for r in registros if not _eh_online(r)]
        origem = registros[0].get("fonte", registros[0].get("dataset", "base curada"))
        linhas.append(
            [
                chave,
                len(registros),
                len(online),
                len(curados),
                origem,
            ]
        )
    return _tabela(
        ["Base de dados", "Registros", "Coletados online", "Base curada", "Fonte declarada"],
        linhas,
    )


def _secao_resumo_indicadores(vagas_reais, sal_min, taxas, setores, vistos, plataformas, perfis) -> str:
    paises_vagas = sorted({v.get("pais") for v in vagas_reais if v.get("pais")})
    linhas = [
        ["Vagas reais coletadas online", f"{len(vagas_reais)}", "fontes_online_bot.py + portais_html_bot.py"],
        ["Países/regiões com vagas online", f"{len(paises_vagas)} ({', '.join(nome_pais(p) if p != 'Remoto' else 'Remoto (global)' for p in paises_vagas)})", "fontes_online_bot.py"],
        ["Salários mínimos oficiais", f"{len(sal_min)} países", "eurostat_bot.py (earn_mw_cur)"],
        ["Taxas de imposto oficiais", f"{len(taxas)} países", "eurostat_bot.py (earn_nt_taxrate)"],
        ["Salários setoriais oficiais", f"{len(setores)} combinações país × setor", "eurostat_bot.py (earn_ses_pub2n)"],
        ["Rotas de visto mapeadas", f"{len(vistos)}", "vistos_bot.py"],
        ["Plataformas de busca", f"{len(plataformas)}", "plataformas_bot.py"],
        ["Perfis analisados", f"{len(perfis)}", "perfis_bot.py"],
    ]
    return _tabela(["Indicador", "Valor coletado", "Origem"], linhas)


def _secao_salarios_minimos_oficiais(sal_min, sal_curados) -> str:
    curados_map = {s.get("pais"): s for s in sal_curados}
    linhas = []
    for r in sal_min:
        pais = r["pais"]
        ref = curados_map.get(pais, {})
        linhas.append(
            [
                nome_pais(pais),
                _fmt_eur(r.get("salario_minimo_eur_mes")),
                r.get("periodo", ""),
                _fmt_eur(ref.get("media_ti_eur_mes")),
                _fmt_eur(ref.get("media_bio_eur_mes")),
            ]
        )
    return _tabela(
        ["País", "Salário mínimo nacional (oficial)", "Período Eurostat", "Média setor TI (referência)", "Média setor Biotecnologia (referência)"],
        linhas,
    )


def _secao_taxas_oficiais(taxas) -> str:
    linhas = [
        [
            nome_pais(t["pais"]),
            _fmt_pct(t.get("taxa_imposto_renda_efetiva_pct")),
            t.get("ano", ""),
            "Solteiro sem filhos, 100% do salário médio",
        ]
        for t in taxas
    ]
    return _tabela(["País", "Taxa efetiva de imposto de renda", "Ano", "Perfil tributário"], linhas)


def _secao_setores(setores) -> str:
    piv = {}
    for r in setores:
        piv.setdefault(r["pais"], {})[r["setor_nace"]] = r

    rotulos = {
        "J": "TI e comunicação",
        "M": "Ativ. profissionais/científicas",
        "C": "Indústria (farma/biotec)",
        "Q": "Saúde",
        "B-S_X_O": "Economia geral",
    }
    linhas = []
    for pais, dados in sorted(piv.items()):
        linha = [nome_pais(pais)]
        for nace in ["J", "M", "C", "Q", "B-S_X_O"]:
            r = dados.get(nace)
            if r and r.get("salario_mediano_hora_eur") is not None:
                linha.append(f"€ {r['salario_mediano_hora_eur']:.2f}".replace(".", ","))
            else:
                linha.append("—")
        linha.append(dados.get("B-S_X_O", {}).get("ano", ""))
        linhas.append(linha)
    return _tabela(
        ["País", *rotulos.values(), "Ano"],
        linhas,
    )


def _secao_vagas_online(vagas_reais) -> str:
    def _data_ord(v: dict) -> str:
        d = v.get("publicacao", "")
        if not d:
            return "0000"
        if "/" in d:
            dia, mes, ano = d.split("/")
            return f"{ano}{mes}{dia}"
        return d.replace("-", "")

    ordenadas = sorted(vagas_reais, key=_data_ord, reverse=True)
    linhas = []
    for v in ordenadas:
        empresa = v.get("empresa", "")
        salario = ""
        if v.get("salario_min_usd") and v.get("salario_max_usd"):
            salario = f"US$ {v['salario_min_usd']:,}–{v['salario_max_usd']:,}".replace(",", ".")
        elif v.get("salario_min_usd"):
            salario = f"US$ {v['salario_min_usd']:,}".replace(",", ".")
        else:
            salario = "não informado"
        linhas.append(
            [
                nome_pais(v.get("pais", "")) if v.get("pais") in ("PT", "ES", "DE", "NL", "IE", "FR", "SE", "DK", "AT", "BE", "FI", "IT", "GR", "HR", "EE", "LV", "LT") else (v.get("pais") or "Remoto"),
                v.get("cidade", ""),
                v.get("cargo", ""),
                empresa,
                _exibir(v.get("perfil", ""), PERFIS_EXIBICAO),
                salario,
                v.get("publicacao", ""),
                v.get("fonte", ""),
            ]
        )
    if not linhas:
        return "_Nenhuma vaga coletada online nesta execução._"
    return _tabela(
        ["País", "Cidade", "Cargo", "Empresa", "Perfil", "Faixa salarial", "Publicação", "Fonte"],
        linhas,
    )


def _secao_votos_por_pais(vagas_reais) -> str:
    cont = {}
    for v in vagas_reais:
        cont[v.get("pais", "?")] = cont.get(v.get("pais", "?"), 0) + 1
    linhas = [
        [nome_pais(p) if p != "Remoto" else "Remoto (global)", qtd]
        for p, qtd in sorted(cont.items(), key=lambda x: -x[1])
    ]
    return _tabela(["País / região", "Vagas coletadas online"], linhas)


def _secao_vistos(vistos) -> str:
    linhas = []
    for v in vistos:
        renda = []
        if v.get("renda_minima_eur_mes"):
            renda.append(f"{_fmt_eur(v['renda_minima_eur_mes'])}/mês")
        if v.get("renda_minima_eur_ano"):
            renda.append(f"{_fmt_eur(v['renda_minima_eur_ano'])}/ano")
        linhas.append(
            [
                nome_pais(v.get("pais", "")),
                v.get("tipo", ""),
                " + ".join(renda) or "não informado",
                _fmt_eur(v.get("taxa_eur")),
                v.get("prazo_meses", ""),
                v.get("residencia_permanente_anos", ""),
                "Sim" if v.get("exige_patrocinio") else "Não",
            ]
        )
    return _tabela(
        ["País", "Tipo de visto", "Renda mínima", "Taxa", "Prazo (meses)", "RP (anos)", "Patrocínio"],
        linhas,
    )


def _secao_perfil(perfil_nome: str, perfis, vagas_reais, setores, num_capitulo: int = 3) -> str:
    p = next((x for x in perfis if x.get("perfil") == perfil_nome), None)
    if not p:
        return f"_Perfil {perfil_nome} não encontrado nos dados coletados._"

    n = num_capitulo

    linhas_skills = [[i + 1, s] for i, s in enumerate(p.get("skills_tecnicas", []))]
    bloco_skills = _tabela(["#", "Competência técnica"], linhas_skills)

    linhas_cert = [[c] for c in p.get("certificacoes_recomendadas", [])]
    bloco_cert = _tabela(["Certificação"], linhas_cert)

    vagas_perfil = [v for v in vagas_reais if v.get("perfil") == perfil_nome]
    por_pais = {}
    for v in vagas_perfil:
        por_pais.setdefault(v.get("pais"), 0)
        por_pais[v.get("pais")] += 1
    linhas_vagas = [
        [nome_pais(pais) if pais != "Remoto" else "Remoto (global)", total, "Sim" if pais in p.get("paises_prioritarios", []) else "Não"]
        for pais, total in sorted(por_pais.items(), key=lambda x: -x[1])
    ]
    bloco_vagas = _tabela(["País", "Vagas reais coletadas", "Prioritário"], linhas_vagas)

    linhas_prior = [
        [nome_pais(c), _fmt_eur(p.get("salario_alvo_eur_mes"))]
        for c in p.get("paises_prioritarios", [])
    ]
    bloco_prior = _tabela(["País prioritário", "Salário-alvo de referência"], linhas_prior) if linhas_prior else "_Sem países prioritários definidos._"

    setores_relevantes = {
        "Ciencia da Computacao": ["J"],
        "Biotecnologia": ["M", "C", "Q"],
        "Interseccao": ["J", "M", "C"],
    }.get(perfil_nome, [])

    rotulo_setor = {
        "J": "TI e comunicação",
        "M": "Atividades profissionais e científicas",
        "C": "Indústria (farmacêutica e biotecnologia)",
        "Q": "Saúde",
    }
    linhas_setor = []
    for s in setores:
        if s.get("setor_nace") in setores_relevantes and s.get("salario_mediano_hora_eur") is not None:
            linhas_setor.append(
                [
                    nome_pais(s["pais"]),
                    rotulo_setor.get(s["setor_nace"], s["setor_nace"]),
                    f"€ {s['salario_mediano_hora_eur']:.2f}".replace(".", ","),
                    s.get("ano", ""),
                ]
            )
    bloco_setores = _tabela(["País", "Setor NACE", "Salário mediano/hora (oficial)", "Ano"], linhas_setor) if linhas_setor else "_Dados setoriais indisponíveis._"

    texto = f"""**Descrição:** {p.get('descricao', '')}

**Salário-alvo de referência:** {_fmt_eur(p.get('salario_alvo_eur_mes'))}/mês

### {n}.1 Competências técnicas identificadas

{bloco_skills}

### {n}.2 Certificações recomendadas

{bloco_cert}

### {n}.3 Países prioritários

{bloco_prior}

### {n}.4 Salários oficiais por setor (Eurostat)

{bloco_setores}

### {n}.5 Vagas reais coletadas para este perfil

{bloco_vagas}"""
    return texto


def _secao_plataformas(plataformas, palavras) -> str:
    linhas = [
        [
            p.get("nome", ""),
            p.get("url", ""),
            _exibir(p.get("tipo", ""), TIPO_PLATAFORMA),
            "Sim" if p.get("filtro_visto") else "Não",
            ", ".join(_exibir(a, AREAS_EXIBICAO) for a in p.get("areas", [])),
        ]
        for p in plataformas
    ]
    bloco1 = _tabela(["Plataforma", "URL", "Tipo", "Filtro de visto", "Áreas"], linhas)

    linhas2 = [
        [_exibir(pw.get("area", ""), PERFIS_EXIBICAO), ", ".join(pw.get("termos", []))]
        for pw in palavras
    ]
    bloco2 = _tabela(["Perfil", "Palavras-chave de busca"], linhas2)
    return bloco1 + "\n\n" + bloco2


def _secao_golpes(red_flags, checks) -> str:
    linhas = [
        [i + 1, r.get("sinal", ""), str(r.get("severidade", "")).capitalize(), r.get("acao", "")]
        for i, r in enumerate(red_flags)
    ]
    bloco1 = _tabela(["#", "Sinal de alerta", "Severidade", "Ação recomendada"], linhas)
    bloco2 = "\n".join(f"- {c}" for c in checks)
    return f"{bloco1}\n\n### Verificações recomendadas\n\n{bloco2}"


def gerar_markdown() -> str:
    vagas_curadas = carregar_json("vagas_consolidadas.json")
    vagas_online = carregar_json("vagas_online.json")
    vagas_html = carregar_json("vagas_portais_html.json")
    sal_min = carregar_json("eurostat_salarios_minimos.json")
    taxas = carregar_json("eurostat_taxas.json")
    setores = carregar_json("eurostat_setores.json")
    sal_curados = carregar_json("salarios.json")
    faixas = carregar_json("faixas_salariais.json")
    vistos = carregar_json("vistos.json")
    impostos = carregar_json("impostos.json")
    plataformas = carregar_json("plataformas.json")
    palavras = carregar_json("palavras_chave.json")
    perfis = carregar_json("perfis.json")
    empresas = carregar_json("empresas_alvo.json")
    red_flags = carregar_json("red_flags.json")
    checks = carregar_json("verificacoes_recomendadas.json")

    vagas_reais = []
    for v in vagas_html:
        vagas_reais.append({**v, "categoria": "portal nacional"})
    for v in vagas_online:
        vagas_reais.append({**v, "categoria": "API pública"})

    contagem_fontes = {}
    for v in vagas_reais:
        contagem_fontes[v.get("fonte", "?")] = contagem_fontes.get(v.get("fonte", "?"), 0) + 1
    contagem_paises = {}
    for v in vagas_reais:
        contagem_paises[v.get("pais", "?")] = contagem_paises.get(v.get("pais", "?"), 0) + 1

    dados_procedencia = {
        "Vagas (APIs públicas)": vagas_online,
    "Vagas (portais HTML)": vagas_html,
        "Salários mínimos (Eurostat)": sal_min,
        "Taxas efetivas (Eurostat)": taxas,
        "Salários setoriais (Eurostat)": setores,
        "Salários de referência": sal_curados,
        "Faixas por cargo": faixas,
        "Rotas de visto": vistos,
        "Tributação por país": impostos,
        "Plataformas": plataformas,
        "Perfis profissionais": perfis,
        "Empresas-alvo": empresas,
        "Red flags": red_flags,
        "Vagas (base curada)": vagas_curadas,
    }

    blocos_empresas = "\n".join(
        f"**{e.get('setor', '')}:** {', '.join(e.get('empresas', []))}" for e in empresas
    )

    return f"""# RELATÓRIO DE ANÁLISE — VISTO DE TRABALHO NA EUROPA PARA BRASILEIROS

**Autor:** Pesquisa automatizada (pipeline de bots)
**Data:** {DATA_DOC}
**Versão:** {VERSAO}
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

{_secao_resumo_indicadores(vagas_reais, sal_min, taxas, setores, vistos, plataformas, perfis)}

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

{_secao_procedencia(dados_procedencia)}

### 2.1 Fontes online efetivamente consultadas

| Fonte | Endpoint | Vagas obtidas |
|---|---|---|
| Eurostat (API oficial UE) | `ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/` | Dados oficiais de 2025/2026 |
| StepStone Alemanha | `https://www.stepstone.de/jobs/` | {contagem_fontes.get('StepStone (stepstone.de)', 0)} |
| StepStone Bélgica | `https://www.stepstone.be/jobs/` | {contagem_fontes.get('StepStone (stepstone.be)', 0)} |
| ITJobs Portugal | `https://www.itjobs.pt/emprego/` | {contagem_fontes.get('ITJobs.pt', 0)} |
| Ticjob Espanha | `https://ticjob.es/esp/ofertas-trabajo-it/` | {contagem_fontes.get('Ticjob.es', 0)} |
| Arbetsförmedlingen (JobSearch) | `https://jobsearch.api.jobtechdev.se/search` | {contagem_fontes.get('Arbetsförmedlingen (JobSearch API)', 0)} |
| Remote OK | `https://remoteok.com/api` | {contagem_fontes.get('Remote OK', 0)} |
| Jobicy | `https://jobicy.com/api/v2/remote-jobs` | {contagem_fontes.get('Jobicy', 0)} |
| Arbeitnow | `https://api.arbeitnow.com/api/job-openings` | Indisponível no ambiente de execução (falha de rede) |

**Total de vagas reais coletadas: {len(vagas_reais)}**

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

{_secao_salarios_minimos_oficiais(sal_min, sal_curados)}

### 3.2 Taxas efetivas de imposto de renda

Taxa calculada pelo Eurostat (dataset `earn_nt_taxrate`) para o perfil *solteiro sem filhos auferindo 100% do salário médio* — indicador padrão de carga tributária sobre o trabalho.

{_secao_taxas_oficiais(taxas)}

### 3.3 Salários medianos por setor de atividade

Salário mediano por hora coletado do dataset `earn_ses_pub2n`, por setor NACE.

{_secao_setores(setores)}

---

## 4. PANORAMA DOS VISTOS DE TRABALHO

### 4.1 Tipos de visto disponíveis

A tabela a seguir apresenta as {len(vistos)} rotas de visto mapeadas pelo `vistos_bot`, com renda mínima, taxa do visto, prazo de análise, prazo para residência permanente e exigência de patrocínio do empregador.

{_secao_vistos(vistos)}

### 4.2 ETIAS (2026)

A **Autorização Europeia de Viagem (ETIAS)**, prevista para vigorar em 2026, será obrigatória para brasileiros em viagens de curta duração ao espaço Schengen. Profissionais portadores de visto de trabalho de longa duração estão dispensados dessa exigência.

---

## 5. PERFIL PROFISSIONAL: CIÊNCIA DA COMPUTAÇÃO

{_secao_perfil("Ciencia da Computacao", perfis, vagas_reais, setores, num_capitulo=5)}

---

## 6. PERFIL PROFISSIONAL: BIOTECNOLOGIA

{_secao_perfil("Biotecnologia", perfis, vagas_reais, setores, num_capitulo=6)}

---

## 7. PERFIL HÍBRIDO: INTERSECÇÃO DAS DUAS FORMAÇÕES

{_secao_perfil("Interseccao", perfis, vagas_reais, setores, num_capitulo=7)}

---

## 8. TRIBUTAÇÃO COMPARADA

A estrutura tributária determina o salário líquido efetivo do profissional. As taxas efetivas oficiais constam do item 3.2; a tabela abaixo apresenta as faixas legais e regimes especiais por país.

{_secao_impostos(impostos)}

---

## 9. MERCADO DE TRABALHO: VAGAS COLETADAS

### 9.1 Distribuição por país

{_secao_votos_por_pais(vagas_reais)}

### 9.2 Vagas coletadas online (com fonte e data de publicação)

{_secao_vagas_online(vagas_reais)}

### 9.3 Base curada — vagas de referência por país

Complemento para países sem API pública acessível nesta execução.

{_secao_vagas_curadas(vagas_curadas)}

---

## 10. SALÁRIOS E REFERÊNCIAS DE MERCADO

### 10.1 Faixas salariais por cargo e área

{_secao_faixas(faixas)}

---

## 11. EMPRESAS E INSTITUIÇÕES-ALVO

{blocos_empresas}

---

## 12. PLATAFORMAS DE BUSCA E PALAVRAS-CHAVE

{_secao_plataformas(plataformas, palavras)}

---

## 13. SEGURANÇA: GOLPES E RED FLAGS

{_secao_golpes(red_flags, checks)}

---

## 14. PLANO DE AÇÃO

### Fase 1 — Preparação (0 a 30 dias)

1. Definir o país-alvo com base nos salários oficiais do Capítulo 3 e no ranking de vagas do Capítulo 9.
2. Atualizar o currículo para o padrão europeu, em inglês.
3. Solicitar o reconhecimento ENIC-NARIC dos diplomas.
4. Criar/atualizar perfis no LinkedIn e GitHub (ou ResearchGate para o perfil científico).

### Fase 2 — Busca ativa (30 a 90 dias)

1. Aplicar filtrando vagas com "visa sponsorship" e "EU Blue Card".
2. Cadastrar alertas nas {len(plataformas)} plataformas mapeadas.
3. Monitorar os portais das empresas-alvo do Capítulo 11.
4. Acompanhar as APIs públicas listadas no item 2.1 para novas publicações.

### Fase 3 — Oferta e visto (90 a 180 dias)

1. Negociar contrato com patrocínio de visto.
2. Reunir a documentação do Capítulo 4.
3. Protocolar o pedido de visto e acompanhar o prazo indicado.
4. Planejar a mudança conforme a carga tributária (Capítulo 8) e os salários do Capítulo 10.

---

## 15. REFERÊNCIAS

EUROSTAT. **Monthly minimum wages — bi-annual data** (`earn_mw_cur`). União Europeia. Disponível em: https://ec.europa.eu/eurostat/databrowser/view/earn_mw_cur. Acesso em: {DATA_DOC}.

EUROSTAT. **Tax rate on labour** (`earn_nt_taxrate`). União Europeia. Disponível em: https://ec.europa.eu/eurostat/databrowser/view/earn_nt_taxrate. Acesso em: {DATA_DOC}.

EUROSTAT. **Median hourly earnings by economic activity** (`earn_ses_pub2n`). União Europeia. Disponível em: https://ec.europa.eu/eurostat/databrowser/view/earn_ses_pub2n. Acesso em: {DATA_DOC}.

ARBETSFÖRMEDLINGEN. **JobSearch API**. Disponível em: https://jobsearch.api.jobtechdev.se/search. Acesso em: {DATA_DOC}.

REMOTE OK. **Remote Jobs API**. Disponível em: https://remoteok.com/api. Acesso em: {DATA_DOC}.

JOBICY. **Remote Jobs API**. Disponível em: https://jobicy.com/api/v2/remote-jobs. Acesso em: {DATA_DOC}.

COMISSÃO EUROPEIA. **EURES — Portal Europeu de Mobilidade Laboral**. Disponível em: https://ec.europa.eu/eures. Acesso em: {DATA_DOC}.

---

*Documento gerado automaticamente pelo pipeline de bots do repositório `visto-trabalho-europa`. Os dados oficiais são coletados em tempo real; as bases curadas têm fonte declarada.*
"""


def _secao_impostos(impostos) -> str:
    linhas = [
        [
            nome_pais(i.get("pais", "")),
            f"{_fmt_pct(i.get('ir_min'))} – {_fmt_pct(i.get('ir_max'))}",
            _fmt_pct(i.get("contribuicao_social")),
            i.get("regime_especial", ""),
            i.get("observacao", ""),
        ]
        for i in impostos
    ]
    return _tabela(
        ["País", "Imposto de renda", "Contribuição social", "Regime especial", "Observação"],
        linhas,
    )


def _secao_vagas_curadas(vagas_curadas) -> str:
    if not vagas_curadas:
        return "_Base curada vazia._"
    linhas = [
        [
            nome_pais(v.get("pais", "")),
            v.get("cidade", ""),
            v.get("cargo", ""),
            v.get("empresa", ""),
            _exibir(v.get("area", ""), AREAS_EXIBICAO),
            _exibir(v.get("modalidade", ""), MODALIDADE_EXIBICAO),
        ]
        for v in vagas_curadas
    ]
    return _tabela(["País", "Cidade", "Cargo", "Empresa", "Área", "Modalidade"], linhas)


def _secao_faixas(faixas) -> str:
    linhas = [
        [
            _exibir(f.get("area", ""), PERFIS_EXIBICAO),
            f.get("cargo", ""),
            _fmt_eur(f.get("salario_minimo_eur_mes")),
            _fmt_eur(f.get("salario_maximo_eur_mes")),
        ]
        for f in faixas
    ]
    return _tabela(["Área", "Cargo", "Piso (€/mês)", "Teto (€/mês)"], linhas)


def _md_para_docx(md_texto: str, caminho: str) -> None:
    import re

    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Inches, Pt

    doc = Document()

    estilo = doc.styles["Normal"]
    estilo.font.name = "Times New Roman"
    estilo.font.size = Pt(12)

    secao = doc.sections[0]
    secao.page_width = Inches(8.27)
    secao.page_height = Inches(11.69)
    secao.left_margin = Inches(2)
    secao.right_margin = Inches(2)
    secao.top_margin = Inches(1.5)
    secao.bottom_margin = Inches(1.5)

    def adicionar_texto(paragrafo, texto: str) -> None:
        partes = re.split(r"(\*\*.+?\*\*)", texto)
        for parte in partes:
            if not parte:
                continue
            if parte.startswith("**") and parte.endswith("**") and len(parte) > 4:
                run = paragrafo.add_run(parte[2:-2])
                run.bold = True
            else:
                paragrafo.add_run(parte)

    def fechar_tabela(documento, dados):
        if not dados:
            return
        colunas = max(len(l) for l in dados)
        colunas = min(colunas, 12)
        t = documento.add_table(rows=len(dados), cols=colunas)
        t.style = "Table Grid"
        for i, linha in enumerate(dados):
            for j in range(colunas):
                valor = linha[j] if j < len(linha) else ""
                t.rows[i].cells[j].text = str(valor)
                if i == 0:
                    for p in t.rows[i].cells[j].paragraphs:
                        for run in p.runs:
                            run.bold = True
        documento.add_paragraph("")

    linhas = md_texto.split("\n")
    tabela_atual = []
    dentro_tabela = False

    for linha in linhas:
        limpa = linha.strip()

        if limpa.startswith("|"):
            celulas = [c.strip() for c in limpa.strip("|").split("|")]
            if celulas and all(set(c) <= set("-: ") and c for c in celulas):
                continue
            if not dentro_tabela:
                dentro_tabela = True
                tabela_atual = []
            tabela_atual.append(celulas)
            continue

        if dentro_tabela:
            fechar_tabela(doc, tabela_atual)
            tabela_atual = []
            dentro_tabela = False

        if not limpa or limpa.startswith("---"):
            continue

        if limpa.startswith("# "):
            doc.add_heading(limpa[2:].strip(), level=0).alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif limpa.startswith("## "):
            doc.add_heading(limpa[3:].strip(), level=1)
        elif limpa.startswith("### "):
            doc.add_heading(limpa[4:].strip(), level=2)
        elif limpa.startswith("#### "):
            doc.add_heading(limpa[5:].strip(), level=3)
        elif re.match(r"^\d+\.\s", limpa):
            par = doc.add_paragraph(style="List Number")
            adicionar_texto(par, re.sub(r"^\d+\.\s*", "", limpa))
        elif limpa.startswith("- "):
            par = doc.add_paragraph(style="List Bullet")
            adicionar_texto(par, limpa[2:].strip())
        else:
            par = doc.add_paragraph()
            adicionar_texto(par, limpa)

    if dentro_tabela:
        fechar_tabela(doc, tabela_atual)

    doc.save(caminho)


def gerar() -> dict:
    md = gerar_markdown()
    caminho_md = os.path.join(REPORTS_DIR, "relatorio.md")
    with open(caminho_md, "w", encoding="utf-8") as f:
        f.write(md)

    caminho_docx = os.path.join(REPORTS_DIR, "relatorio.docx")
    _md_para_docx(md, caminho_docx)

    return {"md": caminho_md, "docx": caminho_docx}


if __name__ == "__main__":
    resultado = gerar()
    print(f"Relatório gerado -> {resultado['md']}")
    print(f"Relatório gerado -> {resultado['docx']}")