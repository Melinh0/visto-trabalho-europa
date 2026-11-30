import os

from config import RAW_DIR, REPORTS_DIR, nome_pais
from utils import carregar_json

VERSAO = "1.0"
DATA_DOC = "2026"

PERFIS_EXIBICAO = {
    "Ciencia da Computacao": "Ciência da Computação",
    "Biotecnologia": "Biotecnologia",
    "Interseccao": "Interseção",
    "Interseccao das areas": "Interseção das áreas",
    "Outros": "Outros",
}

AREAS_EXIBICAO = {
    "Backend": "Backend",
    "Frontend": "Frontend",
    "Dados": "Dados",
    "IA": "IA",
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


def _nome_pais(codigo: str) -> str:
    return nome_pais(codigo)


def _exibir(chave: str, mapa: dict) -> str:
    return mapa.get(chave, chave)


def _fmt_eur(valor) -> str:
    if valor is None:
        return "não informado"
    return f"€ {valor:,.0f}".replace(",", "X").replace(".", ",").replace("X", ".")


def _fmt_pct(valor) -> str:
    if valor is None:
        return "não informado"
    return f"{valor * 100:.1f}%".replace(".", ",")


def _tabela(cabecalho: list, linhas: list) -> str:
    larg = len(cabecalho)
    saida = ["| " + " | ".join(cabecalho) + " |", "|" + "---|" * larg]
    for linha in linhas:
        celulas = [str(c) for c in linha][:larg]
        celulas += [""] * (larg - len(celulas))
        saida.append("| " + " | ".join(celulas) + " |")
    return "\n".join(saida)


def _secao_resumo_indicadores(vagas, salarios, vistos, plataformas, perfis) -> str:
    paises_vagas = sorted({v.get("pais") for v in vagas if v.get("pais")})
    perfis_encontrados = sorted({_exibir(v.get("perfil"), PERFIS_EXIBICAO) for v in vagas if v.get("perfil")})
    linhas = [
        ["Vagas consolidadas", f"{len(vagas)} vagas", "bots/vagas_bot.py"],
        ["Países com oferta identificada", f"{len(paises_vagas)} ({', '.join(_nome_pais(p) for p in paises_vagas)})", "bots/vagas_bot.py"],
        ["Rotas de visto mapeadas", f"{len(vistos)}", "bots/vistos_bot.py"],
        ["Referências salariais", f"{len(salarios)} países", "bots/salarios_bot.py"],
        ["Plataformas de busca", f"{len(plataformas)}", "bots/plataformas_bot.py"],
        ["Perfis analisados", f"{len(perfis)} ({', '.join(perfis_encontrados)})", "bots/perfis_bot.py"],
    ]
    return _tabela(["Indicador", "Valor coletado", "Origem"], linhas)


def _secao_vagas_por_pais(vagas) -> str:
    linhas = [
        [
            _nome_pais(v.get("pais", "")),
            v.get("cidade", ""),
            v.get("cargo", ""),
            v.get("empresa", ""),
            _exibir(v.get("area", ""), AREAS_EXIBICAO),
            _exibir(v.get("modalidade", ""), MODALIDADE_EXIBICAO),
            _exibir(v.get("perfil", ""), PERFIS_EXIBICAO),
        ]
        for v in vagas
    ]
    if not linhas:
        return "_Nenhuma vaga coletada._"
    return _tabela(["País", "Cidade", "Cargo", "Empresa", "Área", "Modalidade", "Perfil"], linhas)


def _secao_adequacao(adequacao) -> str:
    linhas = [
        [
            _nome_pais(a.get("pais", "")),
            _exibir(a.get("perfil", ""), PERFIS_EXIBICAO),
            a.get("vagas_coletadas", 0),
            "Sim" if a.get("prioritario") else "Não",
            a.get("score", 0),
        ]
        for a in adequacao
    ]
    if not linhas:
        return "_Ranking indisponível._"
    return _tabela(["País", "Perfil", "Vagas coletadas", "Prioritário", "Score"], linhas)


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
                _nome_pais(v.get("pais", "")),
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


def _secao_salarios(salarios, faixas) -> str:
    linhas = [
        [
            _nome_pais(s.get("pais", "")),
            _fmt_eur(s.get("minimo_nacional_eur_mes")),
            _fmt_eur(s.get("media_ti_eur_mes")),
            _fmt_eur(s.get("media_bio_eur_mes")),
            s.get("fonte", ""),
        ]
        for s in salarios
    ]
    bloco1 = _tabela(
        ["País", "Salário mínimo nacional", "Média TI", "Média Biotecnologia", "Fonte"],
        linhas,
    )

    linhas2 = [
        [_exibir(f.get("area", ""), PERFIS_EXIBICAO), f.get("cargo", ""), _fmt_eur(f.get("salario_minimo_eur_mes")), _fmt_eur(f.get("salario_maximo_eur_mes"))]
        for f in faixas
    ]
    bloco2 = _tabela(["Área", "Cargo", "Piso (€/mês)", "Teto (€/mês)"], linhas2)
    return bloco1 + "\n\n" + bloco2


def _secao_perfil(perfil_nome: str, perfis, vagas, num_capitulo: int = 3) -> str:
    p = next((x for x in perfis if x.get("perfil") == perfil_nome), None)
    if not p:
        return f"_Perfil {perfil_nome} não encontrado nos dados coletados._"

    n = num_capitulo

    linhas_skills = [[i + 1, s] for i, s in enumerate(p.get("skills_tecnicas", []))]
    bloco_skills = _tabela(["#", "Competência técnica"], linhas_skills)

    linhas_cert = [[c] for c in p.get("certificacoes_recomendadas", [])]
    bloco_cert = _tabela(["Certificação"], linhas_cert)

    vagas_perfil = [v for v in vagas if v.get("perfil") == perfil_nome]
    por_pais = {}
    for v in vagas_perfil:
        por_pais.setdefault(v.get("pais"), 0)
        por_pais[v.get("pais")] += 1
    linhas_vagas = [
        [_nome_pais(pais), total, "Sim" if pais in p.get("paises_prioritarios", []) else "Não"]
        for pais, total in sorted(por_pais.items(), key=lambda x: -x[1])
    ]
    bloco_vagas = _tabela(["País", "Vagas coletadas", "Prioritário"], linhas_vagas)

    linhas_prior = [
        [_nome_pais(c), _fmt_eur(p.get("salario_alvo_eur_mes"))]
        for c in p.get("paises_prioritarios", [])
    ]
    bloco_prior = _tabela(["País prioritário", "Salário-alvo de referência"], linhas_prior) if linhas_prior else "_Sem países prioritários definidos._"

    texto = f"""**Descrição:** {p.get('descricao', '')}

**Salário-alvo de referência:** {_fmt_eur(p.get('salario_alvo_eur_mes'))}/mês

### {n}.1 Competências técnicas identificadas

{bloco_skills}

### {n}.2 Certificações recomendadas

{bloco_cert}

### {n}.3 Países prioritários

{bloco_prior}

### {n}.4 Vagas coletadas para este perfil

{bloco_vagas}

### {n}.5 Ranking de países por adequação

{_secao_adequacao([a for a in _adequacao_cache if a.get("perfil") == perfil_nome])}"""
    return texto


def _secao_impostos(impostos) -> str:
    linhas = [
        [
            _nome_pais(i.get("pais", "")),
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
        [
            i + 1,
            r.get("sinal", ""),
            str(r.get("severidade", "")).capitalize(),
            r.get("acao", ""),
        ]
        for i, r in enumerate(red_flags)
    ]
    bloco1 = _tabela(["#", "Sinal de alerta", "Severidade", "Ação recomendada"], linhas)
    bloco2 = "\n".join(f"- {c}" for c in checks)
    return f"{bloco1}\n\n### Verificações recomendadas\n\n{bloco2}"


_adequacao_cache: list = []


def gerar_markdown() -> str:
    global _adequacao_cache

    vagas = carregar_json("vagas_consolidadas.json")
    salarios = carregar_json("salarios.json")
    faixas = carregar_json("faixas_salariais.json")
    vistos = carregar_json("vistos.json")
    impostos = carregar_json("impostos.json")
    plataformas = carregar_json("plataformas.json")
    palavras = carregar_json("palavras_chave.json")
    perfis = carregar_json("perfis.json")
    empresas = carregar_json("empresas_alvo.json")
    adequacao = carregar_json("adequacao_pais_perfil.json")
    _adequacao_cache = adequacao
    red_flags = carregar_json("red_flags.json")
    checks = carregar_json("verificacoes_recomendadas.json")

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

{_secao_resumo_indicadores(vagas, salarios, vistos, plataformas, perfis)}

### 1.4 Fontes primárias

- **EURES** — Portal Europeu de Mobilidade Laboral. Disponível em: https://ec.europa.eu/eures
- **Eurostat** — Estatísticas oficiais da UE. Disponível em: https://ec.europa.eu/eurostat
- **Comissão Europeia — Tributação e Alfândega**. Disponível em: https://taxation-customs.ec.europa.eu
- **Nature Jobs** — Vagas científicas. Disponível em: https://nature.jobs

---

## 2. PANORAMA DOS VISTOS DE TRABALHO

### 2.1 Tipos de visto disponíveis

A tabela a seguir apresenta as {len(vistos)} rotas de visto mapeadas pelo `vistos_bot`, com renda mínima, taxa do visto, prazo de análise, prazo para residência permanente e exigência de patrocínio do empregador.

{_secao_vistos(vistos)}

### 2.2 ETIAS (2026)

A **Autorização Europeia de Viagem (ETIAS)**, prevista para vigorar em 2026, será obrigatória para brasileiros em viagens de curta duração ao espaço Schengen. Profissionais portadores de visto de trabalho de longa duração estão dispensados dessa exigência.

---

## 3. PERFIL PROFISSIONAL: CIÊNCIA DA COMPUTAÇÃO

{_secao_perfil("Ciencia da Computacao", perfis, vagas, num_capitulo=3)}

---

## 4. PERFIL PROFISSIONAL: BIOTECNOLOGIA

{_secao_perfil("Biotecnologia", perfis, vagas, num_capitulo=4)}

---

## 5. PERFIL HÍBRIDO: INTERSECÇÃO DAS DUAS FORMAÇÕES

{_secao_perfil("Interseccao", perfis, vagas, num_capitulo=5)}

---

## 6. TRIBUTAÇÃO COMPARADA

A estrutura tributária determina o salário líquido efetivo do profissional. Dados coletados pelo `impostos_bot`.

{_secao_impostos(impostos)}

---

## 7. MERCADO DE TRABALHO: VAGAS COLETADAS

As vagas abaixo foram consolidadas a partir da coleta do `vagas_bot` em {len(sorted({v.get('pais') for v in vagas if v.get('pais')}))} países.

{_secao_vagas_por_pais(vagas)}

---

## 8. SALÁRIOS E REFERÊNCIAS DE MERCADO

Dados coletados pelo `salarios_bot`.

### 8.1 Referências nacionais

### 8.2 Faixas salariais por cargo e área

{_secao_salarios(salarios, faixas)}

---

## 9. EMPRESAS E INSTITUIÇÕES-ALVO

{blocos_empresas}

---

## 10. PLATAFORMAS DE BUSCA E PALAVRAS-CHAVE

{_secao_plataformas(plataformas, palavras)}

---

## 11. SEGURANÇA: GOLPES E RED FLAGS

{_secao_golpes(red_flags, checks)}

---

## 12. PLANO DE AÇÃO

### Fase 1 — Preparação (0 a 30 dias)

1. Definir o país-alvo com base no ranking do Capítulo 3 ou 4.
2. Atualizar o currículo para o padrão europeu, em inglês.
3. Solicitar o reconhecimento ENIC-NARIC dos diplomas.
4. Criar/atualizar perfis no LinkedIn e GitHub (ou ResearchGate para o perfil científico).

### Fase 2 — Busca ativa (30 a 90 dias)

1. Aplicar filtrando vagas com "visa sponsorship" e "EU Blue Card".
2. Cadastrar alertas nas {len(plataformas)} plataformas mapeadas.
3. Monitorar os portais das empresas-alvo do Capítulo 9.
4. Participar de eventos de networking do setor.

### Fase 3 — Oferta e visto (90 a 180 dias)

1. Negociar contrato com patrocínio de visto.
2. Reunir a documentação do Capítulo 2.
3. Protocolar o pedido de visto e acompanhar o prazo indicado.
4. Planejar a mudança conforme os custos e tributos dos Capítulos 6 e 8.

---

## 13. REFERÊNCIAS

COMISSÃO EUROPEIA. **EURES — Portal Europeu de Mobilidade Laboral**. Disponível em: https://ec.europa.eu/eures. Acesso em: {DATA_DOC}.

EUROSTAT. **Base de dados estatísticos da União Europeia**. Disponível em: https://ec.europa.eu/eurostat. Acesso em: {DATA_DOC}.

COMISSÃO EUROPEIA. **Taxation and Customs Union**. Disponível em: https://taxation-customs.ec.europa.eu. Acesso em: {DATA_DOC}.

SPRINGER NATURE. **Nature Jobs**. Disponível em: https://nature.jobs. Acesso em: {DATA_DOC}.

---

*Documento gerado automaticamente pelo pipeline de bots do repositório `visto-trabalho-europa`.*
"""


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