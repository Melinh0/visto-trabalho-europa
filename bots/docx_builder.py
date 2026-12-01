import os
import re

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

MARGEM_CM = 2.0
FONTE_TABELA_PT = 8.5
FONTE_CORPO_PT = 12
LIMITE_COLUNAS_RETRATO = 6
LARGURA_MIN_COLUNA_CM = 1.4

CAB = {"IN": "Introdução", "DP": "Procedência"}


def _definir_orientacao(secao, paisagem: bool) -> None:
    if paisagem:
        secao.orientation = WD_ORIENT.LANDSCAPE
        secao.page_width = Cm(29.7)
        secao.page_height = Cm(21.0)
    else:
        secao.orientation = WD_ORIENT.PORTRAIT
        secao.page_width = Cm(21.0)
        secao.page_height = Cm(29.7)
    secao.left_margin = Cm(MARGEM_CM)
    secao.right_margin = Cm(MARGEM_CM)
    secao.top_margin = Cm(MARGEM_CM)
    secao.bottom_margin = Cm(MARGEM_CM)


def _largura_util_cm(secao) -> float:
    return (secao.page_width - secao.left_margin - secao.right_margin) / 360000.0


PISO_COLUNA_CM = 2.0


def _larguras_colunas(dados: list, total_cm: float) -> list:
    n_col = len(dados[0])
    pesos = []
    for j in range(n_col):
        comp = len(str(dados[0][j]))
        amostras = [len(str(l[j])) for l in dados[:80] if j < len(l)]
        media = sum(amostras) / len(amostras) if amostras else comp
        pesos.append(max(comp * 1.3, media, 7))

    total = sum(pesos)
    larguras = [total_cm * p / total for p in pesos]

    if n_col * PISO_COLUNA_CM > total_cm:
        return [_garantir_minimo(l, LARGURA_MIN_COLUNA_CM) for l in larguras]

    for _ in range(4):
        deficit = sum(PISO_COLUNA_CM - w for w in larguras if w < PISO_COLUNA_CM)
        if deficit <= 0.01:
            break
        folga = sum(w - PISO_COLUNA_CM for w in larguras if w > PISO_COLUNA_CM)
        if folga <= 0:
            break
        fator = 1 - deficit / folga
        larguras = [
            w * fator if w > PISO_COLUNA_CM else max(w, PISO_COLUNA_CM)
            for w in larguras
        ]

    return larguras


def _garantir_minimo(l: float, minimo: float) -> float:
    return max(l, minimo)


def _celula_formatar(celula, negrito: bool = False, tamanho: float = FONTE_TABELA_PT) -> None:
    for p in celula.paragraphs:
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        for run in p.runs:
            run.font.size = Pt(tamanho)
            run.font.name = "Times New Roman"
            run.bold = negrito


def _quebrar_celulas_texto(celula, texto: str) -> None:
    celula.text = ""
    par = celula.paragraphs[0]
    run = par.add_run(str(texto))
    run.font.size = Pt(FONTE_TABELA_PT)
    run.font.name = "Times New Roman"


def _criar_tabela(doc, secao_atual: str, dados: list):
    n_col = len(dados[0])
    paisagem = n_col > LIMITE_COLUNAS_RETRATO

    if paisagem != (secao_atual == "paisagem"):
        doc.add_section(WD_SECTION.NEW_PAGE)
        _definir_orientacao(doc.sections[-1], paisagem)
        secao_atual = "paisagem" if paisagem else "retrato"

    largura_total = _largura_util_cm(doc.sections[-1])
    larguras = _larguras_colunas(dados, largura_total)

    cabecalho = dados[0]
    corpo = dados[1:]

    if not corpo:
        _escrever_bloco(doc, [cabecalho], larguras)
    else:
        for inicio in range(0, len(corpo), MAX_LINHAS_BLOCO):
            bloco = [cabecalho] + corpo[inicio : inicio + MAX_LINHAS_BLOCO]
            _escrever_bloco(doc, bloco, larguras)

    return secao_atual


def _elemento_sombreado():
    from docx.oxml import OxmlElement

    el = OxmlElement("w:shd")
    el.set(qn("w:val"), "clear")
    el.set(qn("w:color"), "auto")
    el.set(qn("w:fill"), "EDEDED")
    return el


def _marcar_cabecalho_repetido(tabela) -> None:
    from docx.oxml import OxmlElement

    for celula in tabela.rows[0].cells:
        tr_pr = tabela.rows[0]._tr.get_or_add_trPr()
        el = OxmlElement("w:tblHeader")
        el.set(qn("w:val"), "true")
        tr_pr.append(el)
        break


MAX_LINHAS_BLOCO = 120


def _escrever_bloco(doc, bloco: list, larguras: list) -> None:
    n_col = len(bloco[0])
    tabela = doc.add_table(rows=len(bloco), cols=n_col)
    tabela.style = "Table Grid"
    tabela.alignment = WD_TABLE_ALIGNMENT.LEFT
    tabela.autofit = False

    for i, linha in enumerate(bloco):
        for j in range(n_col):
            valor = str(linha[j]) if j < len(linha) else ""
            celula = tabela.rows[i].cells[j]
            _quebrar_celulas_texto(celula, valor)
            celula.width = Cm(larguras[j])
            if i == 0:
                for p in celula.paragraphs:
                    for run in p.runs:
                        run.bold = True
                celula._tc.get_or_add_tcPr().append(_elemento_sombreado())

    _marcar_cabecalho_repetido(tabela)
    doc.add_paragraph("")


def _adicionar_formatado(paragrafo, texto: str, tamanho: float = FONTE_CORPO_PT) -> None:
    partes = re.split(r"(\*\*.+?\*\*|\*.+?\*)", texto)
    for parte in partes:
        if not parte:
            continue
        if parte.startswith("**") and parte.endswith("**") and len(parte) > 4:
            run = paragrafo.add_run(parte[2:-2])
            run.bold = True
        elif parte.startswith("*") and parte.endswith("*") and len(parte) > 2:
            run = paragrafo.add_run(parte[1:-1])
            run.italic = True
        else:
            run = paragrafo.add_run(parte)
        run.font.size = Pt(tamanho)
        run.font.name = "Times New Roman"


def _nova_pagina(doc, primeiro: bool) -> None:
    if primeiro:
        return
    doc.add_page_break()


def converter_md_para_docx(md_texto: str, caminho: str) -> None:
    doc = Document()

    estilo = doc.styles["Normal"]
    estilo.font.name = "Times New Roman"
    estilo.font.size = Pt(FONTE_CORPO_PT)

    _definir_orientacao(doc.sections[0], False)
    secao_atual = "retrato"

    linhas = md_texto.split("\n")
    tabela_atual = []
    dentro_tabela = False
    primeiro_conteudo = True

    def fechar_tabela():
        nonlocal secao_atual, dentro_tabela, tabela_atual
        if dentro_tabela and tabela_atual:
            n_col = len(tabela_atual[0])
            dados = [l + [""] * (n_col - len(l)) for l in tabela_atual]
            secao_atual = _criar_tabela(doc, secao_atual, dados)
        dentro_tabela = False
        tabela_atual = []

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
            fechar_tabela()

        if not limpa or limpa.startswith("---"):
            continue

        if limpa.startswith("# "):
            _nova_pagina(doc, primeiro_conteudo)
            doc.add_heading(limpa[2:].strip(), level=0).alignment = WD_ALIGN_PARAGRAPH.CENTER
            primeiro_conteudo = False
        elif limpa.startswith("## "):
            _nova_pagina(doc, primeiro_conteudo)
            doc.add_heading(limpa[3:].strip(), level=1)
            primeiro_conteudo = False
        elif limpa.startswith("### "):
            _nova_pagina(doc, primeiro_conteudo)
            doc.add_heading(limpa[4:].strip(), level=2)
            primeiro_conteudo = False
        elif limpa.startswith("#### "):
            _nova_pagina(doc, primeiro_conteudo)
            doc.add_heading(limpa[5:].strip(), level=3)
            primeiro_conteudo = False
        elif re.match(r"^\d+\.\s", limpa):
            par = doc.add_paragraph(style="List Number")
            _adicionar_formatado(par, re.sub(r"^\d+\.\s*", "", limpa))
        elif limpa.startswith("- "):
            par = doc.add_paragraph(style="List Bullet")
            _adicionar_formatado(par, limpa[2:].strip())
        else:
            par = doc.add_paragraph()
            _adicionar_formatado(par, limpa)

    if dentro_tabela:
        fechar_tabela()

    doc.save(caminho)


def gerar_docx(md_texto: str, caminho: str) -> None:
    converter_md_para_docx(md_texto, caminho)