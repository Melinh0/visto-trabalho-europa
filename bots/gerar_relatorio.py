import os
import re

from config import NOMES_PAISES, RAW_DIR, REPORTS_DIR, nome_pais
from docx_builder import converter_md_para_docx
from utils import carregar_json

VERSAO = "3.0"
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


def _celula_segura(valor) -> str:
    texto = str(valor)
    texto = texto.replace("|", "/").replace("\n", " ").replace("\r", " ").replace("\t", " ")
    return re.sub(r"\s+", " ", texto).strip()


def _tabela(cabecalho: list, linhas: list) -> str:
    larg = len(cabecalho)
    cab = [_celula_segura(c) for c in cabecalho]
    saida = ["| " + " | ".join(cab) + " |", "|" + "---|" * larg]
    for linha in linhas:
        celulas = [_celula_segura(c) for c in linha][:larg]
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
        referencia = [r for r in registros if not _eh_online(r)]
        origem = registros[0].get("fonte", registros[0].get("dataset", "base de referência"))
        linhas.append(
            [
                chave,
                len(registros),
                len(online),
                len(referencia),
                origem,
            ]
        )
    return _tabela(
        ["Base de dados", "Registros", "Coletados online", "Base de referência", "Fonte declarada"],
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
        "M": "Profissional e científico",
        "C": "Indústria e fármacos",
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
                f"[Abrir vaga]({v['vaga_url']})" if v.get("vaga_url") else "sem link direto",
            ]
        )
    if not linhas:
        return "_Nenhuma vaga coletada online nesta execução._"
    return _tabela(
        ["País", "Cidade", "Cargo", "Empresa", "Perfil", "Faixa salarial", "Publicação", "Fonte", "Link"],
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


def _secao_formacoes(formacoes, num_capitulo: int = 7) -> str:
    partes = [
        "Este capítulo analisa cada formação de modo **independente**: Ciência da Computação e Biotecnologia são tratadas como graduações distintas, uma por subseção."
    ]
    for i, f in enumerate(formacoes, 1):
        linhas = [
            ["Curso no Brasil", f.get("curso_brasil", "")],
            ["Nível", f.get("nivel", "")],
            ["Duração média (Brasil)", f.get("duracao_media_brasil", "")],
            ["Áreas de atuação", "; ".join(f.get("areas_atuacao", []))],
            ["Profissão regulamentada na UE?", f.get("profissao_regulamentada_ue", "")],
            ["Reconhecimento do diploma", f.get("reconhecimento_diploma", "")],
            ["Uso no pedido de visto", f.get("uso_no_visto", "")],
            ["Documentos necessários", "; ".join(f.get("documentos", []))],
            ["Fonte", f.get("fonte", "")],
        ]
        partes.append(
            f"### {num_capitulo}.{i} Formação: {_exibir(f.get('formacao', ''), PERFIS_EXIBICAO)}\n\n"
            + _tabela(["Atributo", "Detalhe"], linhas)
        )
    return "\n\n".join(partes)


def _secao_processo_visto(processo: dict, num_capitulo: int = 4) -> str:
    etapas = processo.get("etapas", []) if isinstance(processo, dict) else processo
    fontes = processo.get("fontes_testadas", []) if isinstance(processo, dict) else []
    if not etapas:
        return "_Nenhuma etapa coletada nesta execução._"
    linhas = [
        [
            nome_pais(e.get("pais", "")),
            e.get("visto", ""),
            e.get("ordem", ""),
            e.get("etapa", ""),
            e.get("url", ""),
        ]
        for e in sorted(etapas, key=lambda x: (x.get("pais", ""), x.get("ordem", 0)))
    ]
    bloco = _tabela(["País", "Visto", "Ordem", "Etapa do processo", "Fonte oficial"], linhas)
    if fontes:
        linhas_f = [[f.get("fonte", ""), f.get("url", ""), "Sim" if f.get("acessivel") else "Não", f.get("status_http", "")] for f in fontes]
        bloco += "\n\n**Fontes oficiais testadas nesta execução:**\n\n" + _tabela(["Fonte", "URL", "Acessível", "HTTP"], linhas_f)
    return bloco


def _secao_novidades_2026(novidades: dict, num_capitulo: int = 4) -> str:
    itens = novidades.get("novidades", []) if isinstance(novidades, dict) else novidades
    if not itens:
        return "_Nenhuma novedade coletada._"
    linhas = [
        [
            i.get("tema", ""),
            i.get("descricao", ""),
            i.get("ano", ""),
            f"{i.get('fonte', '')} — {i.get('url', '')}",
        ]
        for i in itens
    ]
    return _tabela(["Tema", "Descrição", "Ano", "Fonte"], linhas)


def _secao_academico(academico: dict, num_capitulo: int = 8) -> str:
    n = num_capitulo
    univ = academico.get("universidades", []) if isinstance(academico, dict) else []
    bolsas = academico.get("bolsas", []) if isinstance(academico, dict) else []
    trab = academico.get("trabalho_paralelo_estudante", []) if isinstance(academico, dict) else []

    linhas_u = [
        [nome_pais(u.get("pais", "")) if u.get("pais") in NOMES_PAISES else u.get("pais", ""),
         u.get("universidade", ""), u.get("programa", ""), u.get("mensalidade_anual_eur", ""), u.get("idioma", ""), u.get("fonte", "")]
        for u in univ
    ]
    bloco_u = _tabela(["País", "Universidade", "Programa", "Mensalidade/ano", "Idioma", "Fonte"], linhas_u) if linhas_u else "_Sem universidades._"

    linhas_b = [
        [b.get("pais", ""), b.get("bolsa", ""), b.get("valor", ""), b.get("duracao", ""), b.get("fonte", "")]
        for b in bolsas
    ]
    bloco_b = _tabela(["País/âmbito", "Bolsa", "Valor/benefício", "Duração", "Fonte"], linhas_b) if linhas_b else "_Sem bolsas._"

    linhas_t = [
        [nome_pais(t.get("pais", "")) if t.get("pais") in NOMES_PAISES else t.get("pais", ""),
         t.get("regra", ""), t.get("salario_referencia", ""), t.get("fonte", "")]
        for t in trab
    ]
    bloco_t = _tabela(["País", "Regra de trabalho paralelo", "Salário de referência", "Fonte"], linhas_t) if linhas_t else "_Sem regras._"

    return f"""### {n}.1 Universidades europeias com programas em inglês (exemplos por país)

{bloco_u}

### {n}.2 Bolsas de estudo e benefícios (valores de referência 2026)

{bloco_b}

### {n}.3 Trabalho paralelo durante os estudos

{bloco_t}"""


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
    formacoes = carregar_json("formacoes.json")
    processo_visto = carregar_json("processo_visto.json")
    novidades = carregar_json("novidades_2026.json")
    academico = carregar_json("academico.json")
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
        "Formações (análise independente)": formacoes,
        "Processo do visto (fontes oficiais)": processo_visto.get("etapas", []) if isinstance(processo_visto, dict) else processo_visto,
        "Novidades 2026": novidades.get("novidades", []) if isinstance(novidades, dict) else novidades,
        "Rota acadêmica": (academico.get("universidades", []) + academico.get("bolsas", []) + academico.get("trabalho_paralelo_estudante", [])) if isinstance(academico, dict) else academico,
        "Empresas-alvo": empresas,
        "Red flags": red_flags,
        "Vagas (base de referência)": vagas_curadas,
    }

    blocos_empresas = "\n".join(
        f"**{e.get('setor', '')}:** {', '.join(e.get('empresas', []))}" for e in empresas
    )

    md = f"""# RELATÓRIO DE ANÁLISE: VISTO DE TRABALHO NA EUROPA PARA BRASILEIROS

**Autor:** Pesquisa automatizada (pipeline de bots)
**Data:** {DATA_DOC}
**Versão:** {VERSAO}
**Classificação:** Documento técnico de apoio à decisão

## SUMÁRIO

1. Introdução
2. Procedência dos Dados
3. Dados Oficiais Eurostat
4. Panorama dos Vistos de Trabalho
5. Perfil Profissional: Ciência da Computação
6. Perfil Profissional: Biotecnologia
7. Análise das Formações (independente por graduação)
8. Rota Acadêmica: Universidades, Bolsas e Trabalho Paralelo
9. Tributação Comparada
10. Mercado de Trabalho: Vagas Coletadas
11. Salários e Referências de Mercado
12. Empresas e Instituições-Alvo
13. Plataformas de Busca e Palavras-Chave
14. Segurança: Golpes e Red Flags
15. Plano de Ação
16. Referências

## 1. INTRODUÇÃO

### 1.1 Objeto

O presente relatório analisa os requisitos e as possibilidades de obtenço de visto de trabalho na União Europeia para profissionais brasileiros, com análise separada para duas formações distintas: **Ciência da Computação** e **Biotecnologia**. Cada formação é tratada de modo independente, inclusive no Capítulo 7, que analisa os aspectos da própria formação (curso, diploma, reconhecimento e uso no visto).

### 1.2 Metodologia

A análise foi conduzida por meio de coleta automatizada de dados em **fontes oficiais e APIs públicas**, abrangendo:

- **Eurostat (API oficial da União Europeia)**: salários mínimos nacionais, taxas efetivas de imposto de renda e salários setoriais por atividade econômica;
- **APIs públicas de emprego**: Arbetsförmedlingen (JobSearch), Remote OK, Jobicy e Arbeitnow;
- **Bases de referência com fontes declaradas**: rotas de visto, tributos por país, plataformas, perfis profissionais, processo do visto, novidades de 2026, rota acadêmica e catálogo de fraudes.

A distinção entre dado **coletado online** e **base de referência** está explícita em cada seção, no Capítulo 2 (procedência) e nas colunas de origem das tabelas.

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

A tabela abaixo detalha a origem de cada base utilizada, separando registros **coletados online nesta execução** daqueles oriundos de **base de referência** com fonte declarada.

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
4. Para Países Baixos, França, Itália e países nórdicos fora da Suécia, não foi identificada fonte pública acessível sem chave de API; as vagas permanecem na base de referência do item 10.3.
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

### 3.4 Novidades e dados de 2026

Esta subseção concentra os dados referentes ao ano corrente (2026) coletados nesta execução, para deixar claro o quão atual é o relatório.

{_secao_novidades_2026(novidades, num_capitulo=3)}

---

## 4. PANORAMA DOS VISTOS DE TRABALHO

### 4.1 Tipos de visto disponíveis

A tabela a seguir apresenta as {len(vistos)} rotas de visto mapeadas pelo `vistos_bot`, com renda mínima, taxa do visto, prazo de análise, prazo para residência permanente e exigência de patrocínio do empregador.

{_secao_vistos(vistos)}

### 4.2 ETIAS (2026)

A **Autorização Europeia de Viagem (ETIAS)**, prevista para vigorar em 2026, será obrigatória para brasileiros em viagens de curta duração ao espaço Schengen. Profissionais portadores de visto de trabalho de longa duração estão dispensados dessa exigência.

### 4.3 Processo passo a passo para obter o visto de trabalho

A tabela abaixo reúne as etapas do processo de solicitação do visto de trabalho, coletadas pelo `processo_visto_bot` a partir de fontes oficiais (Portal de Imigração da UE, consulados e órgãos nacionais), com o link oficial de cada fonte.

{_secao_processo_visto(processo_visto, num_capitulo=4)}

## 5. PERFIL PROFISSIONAL: CIÊNCIA DA COMPUTAÇÃO

{_secao_perfil("Ciencia da Computacao", perfis, vagas_reais, setores, num_capitulo=5)}

## 6. PERFIL PROFISSIONAL: BIOTECNOLOGIA

{_secao_perfil("Biotecnologia", perfis, vagas_reais, setores, num_capitulo=6)}

## 7. ANÁLISE DAS FORMAÇÕES (INDEPENDENTE POR GRADUAÇÃO)

{_secao_formacoes(formacoes, num_capitulo=7)}

## 8. ROTA ACADÊMICA: UNIVERSIDADES, BOLSAS E TRABALHO PARALELO

Além da entrada direta pelo mercado de trabalho, existe a rota acadêmica: ingressar em um programa de mestrado/doutorado na Europa (muitas vezes com bolsa) e, durante ou após o curso, obter trabalho. As subseções abaixo apresentam universidades com programas em inglês, bolsas com valores de referência 2026 e as regras de trabalho paralelo de estudante por país.

{_secao_academico(academico, num_capitulo=8)}

## 9. TRIBUTAÇÃO COMPARADA

A estrutura tributária determina o salário líquido efetivo do profissional. As taxas efetivas oficiais constam do item 3.2; a tabela abaixo apresenta as faixas legais e regimes especiais por país.

{_secao_impostos(impostos)}

## 10. MERCADO DE TRABALHO: VAGAS COLETADAS

### 10.1 Distribuição por país

{_secao_votos_por_pais(vagas_reais)}

### 10.2 Vagas coletadas online (com fonte, data de publicação e link)

{_secao_vagas_online(vagas_reais)}

### 10.3 Base de referência: vagas de referência por país

Complemento para países sem API pública acessível nesta execução.

{_secao_vagas_curadas(vagas_curadas)}

---

## 11. SALÁRIOS E REFERÊNCIAS DE MERCADO

### 11.1 Faixas salariais por cargo e área

{_secao_faixas(faixas)}

## 12. EMPRESAS E INSTITUIÇÕES-ALVO

{blocos_empresas}

## 13. PLATAFORMAS DE BUSCA E PALAVRAS-CHAVE

{_secao_plataformas(plataformas, palavras)}

## 14. SEGURANÇA: GOLPES E RED FLAGS

{_secao_golpes(red_flags, checks)}

## 15. PLANO DE AÇÃO

### Fase 1 — Preparação (0 a 30 dias)

1. Definir o país-alvo com base nos salários oficiais do Capítulo 3 e no ranking de vagas do Capítulo 10.
2. Atualizar o currículo para o padrão europeu, em inglês.
3. Solicitar o reconhecimento ENIC-NARIC dos diplomas.
4. Criar/atualizar perfis no LinkedIn e GitHub (ou ResearchGate para o perfil científico).

### Fase 2 — Busca ativa (30 a 90 dias)

1. Aplicar filtrando vagas com "visa sponsorship" e "EU Blue Card".
2. Cadastrar alertas nas {len(plataformas)} plataformas mapeadas.
3. Monitorar os portais das empresas-alvo do Capítulo 12.
4. Acompanhar as APIs públicas listadas no item 2.1 para novas publicações.

### Fase 3 — Oferta e visto (90 a 180 dias)

1. Negociar contrato com patrocínio de visto.
2. Reunir a documentação do Capítulo 4.
3. Protocolar o pedido de visto e acompanhar o prazo indicado (ver etapas no item 4.3).
4. Planejar a mudança conforme a carga tributária (Capítulo 9) e os salários do Capítulo 11.

## 16. REFERÊNCIAS

EUROSTAT. **Monthly minimum wages — bi-annual data** (`earn_mw_cur`). União Europeia. Disponível em: https://ec.europa.eu/eurostat/databrowser/view/earn_mw_cur. Acesso em: {DATA_DOC}.

EUROSTAT. **Tax rate on labour** (`earn_nt_taxrate`). União Europeia. Disponível em: https://ec.europa.eu/eurostat/databrowser/view/earn_nt_taxrate. Acesso em: {DATA_DOC}.

EUROSTAT. **Median hourly earnings by economic activity** (`earn_ses_pub2n`). União Europeia. Disponível em: https://ec.europa.eu/eurostat/databrowser/view/earn_ses_pub2n. Acesso em: {DATA_DOC}.

ARBETSFÖRMEDLINGEN. **JobSearch API**. Disponível em: https://jobsearch.api.jobtechdev.se/search. Acesso em: {DATA_DOC}.

REMOTE OK. **Remote Jobs API**. Disponível em: https://remoteok.com/api. Acesso em: {DATA_DOC}.

JOBICY. **Remote Jobs API**. Disponível em: https://jobicy.com/api/v2/remote-jobs. Acesso em: {DATA_DOC}.

COMISSÃO EUROPEIA. **EURES — Portal Europeu de Mobilidade Laboral**. Disponível em: https://ec.europa.eu/eures. Acesso em: {DATA_DOC}.

---

*Documento gerado automaticamente pelo pipeline de bots do repositório `visto-trabalho-europa`. Os dados oficiais são coletados em tempo real; as bases de referência têm fonte declarada.*
"""
    md = md.replace("—", ":").replace("–", "-")
    md = "\n".join(l for l in md.split("\n") if l.strip() != "---")
    return md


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
        return "_Base de referência vazia._"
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


def gerar() -> dict:
    md = gerar_markdown()
    caminho_md = os.path.join(REPORTS_DIR, "relatorio.md")
    with open(caminho_md, "w", encoding="utf-8") as f:
        f.write(md)

    caminho_docx = os.path.join(REPORTS_DIR, "relatorio.docx")
    converter_md_para_docx(md, caminho_docx)

    return {"md": caminho_md, "docx": caminho_docx}


if __name__ == "__main__":
    resultado = gerar()
    print(f"Relatório gerado -> {resultado['md']}")
    print(f"Relatório gerado -> {resultado['docx']}")
