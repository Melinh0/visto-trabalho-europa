import os
import re

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

MARGEM_CM = 2.0
FONTE_TABELA_PT = 8.5
FONTE_CORPO_PT = 12
LIMITE_COLUNAS_RETRATO = 6
LARGURA_MIN_COLUNA_CM = 1.4
PRETO = RGBColor(0, 0, 0)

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


def _larguras_colunas(dados: list, total_cm: float, minimo_cm: float) -> list:
    n_col = len(dados[0])
    pesos = []
    for j in range(n_col):
        cab = len(str(dados[0][j]))
        amostras = [len(str(l[j])) for l in dados[1:] if j < len(l)]
        media = sum(amostras) / len(amostras) if amostras else cab
        pesos.append(max(cab * 1.2, media, 6))

    soma = sum(pesos)
    larguras = [total_cm * p / soma for p in pesos]

    minimo = min(minimo_cm, total_cm / n_col)
    for _ in range(8):
        deficit = sum(minimo - w for w in larguras if w < minimo)
        if deficit <= 0.01:
            break
        folga = sum(w - minimo for w in larguras if w > minimo)
        if folga <= 0:
            break
        fator = 1 - deficit / folga
        larguras = [w * fator if w > minimo else minimo for w in larguras]

    soma_final = sum(larguras)
    if soma_final > 0:
        larguras = [w * total_cm / soma_final for w in larguras]
    return larguras


def _garantir_minimo(l: float, minimo: float) -> float:
    return max(l, minimo)


def _quebrar_tokens_longo(texto: str, maximo: int = 20) -> str:
    def _parte(m):
        t = m.group(0)
        return "\u200b".join(t[i : i + maximo] for i in range(0, len(t), maximo))

    return re.sub(r"\S{%d,}" % (maximo + 1), _parte, texto)


def _sem_bordas_branco() -> "OxmlElement":
    from docx.oxml import OxmlElement

    pBdr = OxmlElement("w:pBdr")
    for lado in ("top", "left", "bottom", "right", "between", "bar"):
        b = OxmlElement("w:" + lado)
        b.set(qn("w:val"), "none")
        b.set(qn("w:sz"), "0")
        b.set(qn("w:space"), "0")
        b.set(qn("w:color"), "auto")
        pBdr.append(b)
    return pBdr


def _remover_azul_estilo(estilo) -> None:
    el = estilo.element
    rpr = el.find(qn("w:rPr"))
    if rpr is not None:
        cor = rpr.find(qn("w:color"))
        if cor is not None:
            cor.set(qn("w:val"), "000000")
            for attr in ("w:themeColor", "w:themeShade", "w:themeTint"):
                if cor.get(qn(attr)) is not None:
                    del cor.attrib[qn(attr)]
    ppr = el.find(qn("w:pPr"))
    if ppr is not None:
        for borda in ppr.findall(qn("w:pBdr")):
            ppr.remove(borda)


def _titulo_preto(par) -> None:
    pPr = par._p.get_or_add_pPr()
    for borda in pPr.findall(qn("w:pBdr")):
        pPr.remove(borda)
    pPr.append(_sem_bordas_branco())
    for run in par.runs:
        run.font.color.rgb = PRETO
        run.font.name = "Times New Roman"


def _aplicar_layout_tabela(tabela, larguras_cm: list) -> None:
    from docx.oxml import OxmlElement

    tbl = tabela._tbl
    tblPr = tbl.tblPr

    for w in tblPr.findall(qn("w:tblW")):
        tblPr.remove(w)
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(int(round(sum(larguras_cm) * 567))))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)

    for lay in tblPr.findall(qn("w:tblLayout")):
        tblPr.remove(lay)
    lay = OxmlElement("w:tblLayout")
    lay.set(qn("w:type"), "fixed")
    tblPr.append(lay)

    for ind in tblPr.findall(qn("w:tblInd")):
        tblPr.remove(ind)
    ind = OxmlElement("w:tblInd")
    ind.set(qn("w:w"), "0")
    ind.set(qn("w:type"), "dxa")
    tblPr.append(ind)

    for grid in tbl.findall(qn("w:tblGrid")):
        tbl.remove(grid)
    grid = OxmlElement("w:tblGrid")
    for largura in larguras_cm:
        coluna = OxmlElement("w:gridCol")
        coluna.set(qn("w:w"), str(int(round(largura * 567))))
        grid.append(coluna)
    tblPr.addnext(grid)


def _celula_formatar(celula, negrito: bool = False, tamanho: float = FONTE_TABELA_PT) -> None:
    for p in celula.paragraphs:
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        for run in p.runs:
            run.font.size = Pt(tamanho)
            run.font.name = "Times New Roman"
            run.font.color.rgb = PRETO
            run.bold = negrito


def _add_hyperlink(paragraph, url: str, texto: str, tamanho: float = FONTE_CORPO_PT) -> None:
    from docx.oxml import OxmlElement

    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), r_id)
    run = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    rf = OxmlElement("w:rFonts")
    rf.set(qn("w:ascii"), "Times New Roman")
    rf.set(qn("w:hAnsi"), "Times New Roman")
    rpr.append(rf)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(tamanho * 2)))
    rpr.append(sz)
    cor = OxmlElement("w:color")
    cor.set(qn("w:val"), "000000")
    rpr.append(cor)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rpr.append(u)
    run.append(rpr)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = texto
    run.append(t)
    h.append(run)
    paragraph._p.append(h)


def _slug_titulo(titulo: str) -> str:
    t = titulo.strip().lower()
    t = re.sub(r"[^\w\s-]", "", t, flags=re.UNICODE)
    t = re.sub(r"\s+", "-", t)
    return t


def _sem_acentos(texto: str) -> str:
    import unicodedata

    return "".join(c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c))


def _nome_marcador(anchor: str) -> str:
    return "sec_" + _sem_acentos(anchor)


def _adicionar_marcador(par, nome: str, identificador: int) -> None:
    from docx.oxml import OxmlElement

    inicio = OxmlElement("w:bookmarkStart")
    inicio.set(qn("w:id"), str(identificador))
    inicio.set(qn("w:name"), nome)
    fim = OxmlElement("w:bookmarkEnd")
    fim.set(qn("w:id"), str(identificador))
    pPr = par._p.find(qn("w:pPr"))
    if pPr is not None:
        pPr.addnext(inicio)
    else:
        par._p.insert(0, inicio)
    par._p.append(fim)


def _add_internal_hyperlink(paragraph, anchor: str, texto: str, tamanho: float = FONTE_CORPO_PT) -> None:
    from docx.oxml import OxmlElement

    h = OxmlElement("w:hyperlink")
    h.set(qn("w:anchor"), _nome_marcador(anchor))
    run = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    rf = OxmlElement("w:rFonts")
    rf.set(qn("w:ascii"), "Times New Roman")
    rf.set(qn("w:hAnsi"), "Times New Roman")
    rpr.append(rf)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(tamanho * 2)))
    rpr.append(sz)
    cor = OxmlElement("w:color")
    cor.set(qn("w:val"), "000000")
    rpr.append(cor)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rpr.append(u)
    run.append(rpr)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = texto
    run.append(t)
    h.append(run)
    paragraph._p.append(h)


def _quebrar_celulas_texto(celula, texto: str) -> None:
    celula.text = ""
    par = celula.paragraphs[0]
    bruto = str(texto).strip()
    padrao_link = r"\[[^\]]+\]\((?:https?://|#)[^)]+\)"
    for parte in re.split(r"(" + padrao_link + r")", bruto):
        if not parte:
            continue
        m = re.fullmatch(r"\[(.+?)\]\((#[^)]+)\)", parte)
        if m:
            _add_internal_hyperlink(par, m.group(2)[1:], m.group(1), FONTE_TABELA_PT)
            continue
        m = re.fullmatch(r"\[(.+?)\]\((https?://[^)]+)\)", parte)
        if m:
            _add_hyperlink(par, m.group(2), m.group(1), FONTE_TABELA_PT)
            continue
        run = par.add_run(_quebrar_tokens_longo(parte))
        run.font.size = Pt(FONTE_TABELA_PT)
        run.font.name = "Times New Roman"
        run.font.color.rgb = PRETO


def _criar_tabela(doc, secao_atual: str, dados: list):
    n_col = len(dados[0])
    paisagem = n_col > LIMITE_COLUNAS_RETRATO

    if paisagem != (secao_atual == "paisagem"):
        doc.add_section(WD_SECTION.NEW_PAGE)
        _definir_orientacao(doc.sections[-1], paisagem)
        secao_atual = "paisagem" if paisagem else "retrato"

    largura_total = _largura_util_cm(doc.sections[-1])
    minimo_cm = PISO_COLUNA_CM if n_col * PISO_COLUNA_CM <= largura_total else largura_total / n_col
    larguras = _larguras_colunas(dados, largura_total, minimo_cm)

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
    _aplicar_layout_tabela(tabela, larguras)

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
                        run.font.color.rgb = PRETO
                celula._tc.get_or_add_tcPr().append(_elemento_sombreado())

    _marcar_cabecalho_repetido(tabela)


def _limpar_realce(texto: str):
    negrito = False
    italico = False
    t = texto
    if t.startswith("**"):
        negrito = True
        t = t[2:]
    elif t.startswith("*"):
        italico = True
        t = t[1:]
    if t.endswith("**"):
        negrito = True
        t = t[:-2]
    elif t.endswith("*"):
        italico = True
        t = t[:-1]
    return t, negrito, italico


def _adicionar_formatado(paragrafo, texto: str, tamanho: float = FONTE_CORPO_PT) -> None:
    padrao_link = r"\[[^\]]+\]\((?:https?://|#)[^)]+\)"
    for parte in re.split(r"(" + padrao_link + r")", texto):
        if not parte or parte in ("*", "**"):
            continue
        m = re.fullmatch(r"\[(.+?)\]\((#[^)]+)\)", parte)
        if m:
            _add_internal_hyperlink(paragrafo, m.group(2)[1:], m.group(1), tamanho)
            continue
        m = re.fullmatch(r"\[(.+?)\]\((https?://[^)]+)\)", parte)
        if m:
            _add_hyperlink(paragrafo, m.group(2), m.group(1), tamanho)
            continue

        limpo, negrito, italico = _limpar_realce(parte)
        for pedaco in re.split(r"(\*\*.+?\*\*|\*[^*]+?\*)", limpo):
            if not pedaco:
                continue
            b, i = negrito, italico
            if pedaco.startswith("**") and pedaco.endswith("**") and len(pedaco) > 4:
                pedaco = pedaco[2:-2]
                b = True
            elif pedaco.startswith("*") and pedaco.endswith("*") and len(pedaco) > 2:
                pedaco = pedaco[1:-1]
                i = True
            pedaco = pedaco.replace("**", "").replace("*", "")
            if not pedaco.strip():
                continue
            run = paragrafo.add_run(_quebrar_tokens_longo(pedaco))
            run.font.size = Pt(tamanho)
            run.font.name = "Times New Roman"
            run.font.color.rgb = PRETO
            run.bold = b
            run.italic = i


def _blocos_md(linhas: list) -> list:
    blocos = []
    i = 0
    while i < len(linhas):
        limpa = linhas[i].strip()

        if limpa.startswith("|"):
            linhas_tabela = []
            while i < len(linhas) and linhas[i].strip().startswith("|"):
                celulas = [c.strip() for c in linhas[i].strip().strip("|").split("|")]
                if celulas and all(set(c) <= set("-: ") and c for c in celulas):
                    i += 1
                    continue
                linhas_tabela.append(celulas)
                i += 1
            if linhas_tabela:
                n_col = len(linhas_tabela[0])
                dados = [l + [""] * (n_col - len(l)) for l in linhas_tabela]
                blocos.append(("tabela", dados))
            continue

        if not limpa or limpa.startswith("---"):
            i += 1
            continue

        m_sum = re.match(r"^(\d+(?:\.\d+)?[.\s].+?)\s*\.{3,}\s*(\d+)$", limpa)
        if m_sum:
            blocos.append(("sumario", m_sum.group(1), m_sum.group(2)))
            i += 1
            continue

        if limpa.startswith("#### "):
            blocos.append(("titulo", 3, limpa[5:].strip()))
        elif limpa.startswith("### "):
            blocos.append(("titulo", 2, limpa[4:].strip()))
        elif limpa.startswith("## "):
            blocos.append(("titulo", 1, limpa[3:].strip()))
        elif limpa.startswith("# "):
            blocos.append(("titulo", 0, limpa[2:].strip()))
        elif re.match(r"^\d+\.\s", limpa):
            blocos.append(("lista", "num", limpa))
        elif limpa.startswith("- "):
            blocos.append(("lista", "bullet", limpa[2:].strip()))
        else:
            blocos.append(("paragrafo", limpa))
        i += 1
    return blocos


def _proxima_secao(blocos: list, indice: int):
    for j in range(indice + 1, len(blocos)):
        if blocos[j][0] != "titulo":
            return blocos[j]
    return None


def converter_md_para_docx(md_texto: str, caminho: str) -> None:
    doc = Document()

    for estilo in doc.styles:
        try:
            estilo.font.color.rgb = PRETO
        except Exception:
            pass
        try:
            _remover_azul_estilo(estilo)
        except Exception:
            pass

    estilo = doc.styles["Normal"]
    estilo.font.name = "Times New Roman"
    estilo.font.size = Pt(FONTE_CORPO_PT)
    estilo.font.color.rgb = PRETO

    _definir_orientacao(doc.sections[0], False)
    secao_atual = "retrato"
    pagina_com_conteudo = False
    na_capa = False
    linhas_capa = 0

    blocos = _blocos_md(md_texto.split("\n"))

    id_marcador = 1000
    marcadores = set()
    pendente = []

    def _emitir(bloco):
        nonlocal secao_atual, pagina_com_conteudo, na_capa, linhas_capa, id_marcador

        tipo = bloco[0]
        bloco_anterior = _ultimo_emitido[0] if _ultimo_emitido[0] else None

        if tipo == "titulo":
            quebrar_antes = pagina_com_conteudo
            pagina_com_conteudo = False

            nivel = bloco[1]
            na_capa = nivel == 0
            par = doc.add_heading(bloco[2], level=nivel)
            _titulo_preto(par)
            par.paragraph_format.keep_with_next = True
            par.paragraph_format.space_before = Pt(14 if nivel > 1 else 20)
            par.paragraph_format.space_after = Pt(6)
            if nivel == 0:
                par.paragraph_format.space_before = Pt(0)
                par.paragraph_format.space_after = Pt(40)
                par.paragraph_format.line_spacing = 1.5
            if quebrar_antes:
                par.paragraph_format.page_break_before = True
            if nivel == 0:
                par.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if re.match(r"^\d+(\.\d+)?[.\s]", bloco[2]):
                nome = _nome_marcador(_slug_titulo(bloco[2]))
                if nome not in marcadores:
                    id_marcador += 1
                    _adicionar_marcador(par, nome, id_marcador)
                    marcadores.add(nome)

        elif tipo == "tabela":
            if bloco_anterior == "tabela":
                espaco = doc.add_paragraph()
                espaco.paragraph_format.space_before = Pt(0)
                espaco.paragraph_format.space_after = Pt(0)
                espaco_run = espaco.add_run("")
                espaco_run.font.size = Pt(2)
                espaco_run.font.color.rgb = PRETO
            secao_atual = _criar_tabela(doc, secao_atual, bloco[1])
            if _ultimo_emitido[0] == "tabela":
                espaco_final = doc.add_paragraph()
                espaco_final.paragraph_format.space_before = Pt(0)
                espaco_final.paragraph_format.space_after = Pt(0)
                run_espaco = espaco_final.add_run("")
                run_espaco.font.size = Pt(2)
                run_espaco.font.color.rgb = PRETO
            pagina_com_conteudo = True

        elif tipo == "sumario":
            texto_titulo, pagina = bloco[1], bloco[2]
            subsessao = re.match(r"^\d+\.\d+\s", texto_titulo)
            par = doc.add_paragraph()
            par.paragraph_format.space_before = Pt(6 if not subsessao else 0)
            par.paragraph_format.space_after = Pt(2)
            par.paragraph_format.left_indent = Cm(0 if not subsessao else 0.8)
            largura = _largura_util_cm(doc.sections[-1])
            par.paragraph_format.tab_stops.add_tab_stop(Cm(largura), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
            _add_internal_hyperlink(par, _slug_titulo(texto_titulo), texto_titulo, FONTE_CORPO_PT)
            run = par.add_run("\t" + str(pagina))
            run.font.size = Pt(FONTE_CORPO_PT)
            run.font.name = "Times New Roman"
            run.font.color.rgb = PRETO
            if not subsessao:
                run.bold = True
            na_capa = False
            pagina_com_conteudo = True

        elif tipo == "lista":
            if bloco[1] == "num":
                par = doc.add_paragraph(style="List Number")
                _adicionar_formatado(par, re.sub(r"^\d+\.\s*", "", bloco[2]))
            else:
                par = doc.add_paragraph(style="List Bullet")
                _adicionar_formatado(par, bloco[2])
            par.paragraph_format.space_before = Pt(2)
            par.paragraph_format.space_after = Pt(4)
            par.paragraph_format.left_indent = Cm(0.6)
            pagina_com_conteudo = True

        else:
            par = doc.add_paragraph()
            _adicionar_formatado(par, bloco[1])
            if na_capa:
                par.alignment = WD_ALIGN_PARAGRAPH.CENTER
                linhas_capa += 1
                par.paragraph_format.space_before = Pt(30 if linhas_capa == 1 else 12)
                par.paragraph_format.space_after = Pt(12)
                par.paragraph_format.line_spacing = 1.5
                if linhas_capa == 1:
                    for run in par.runs:
                        run.bold = True
                        run.font.size = Pt(16)
                else:
                    for run in par.runs:
                        run.font.size = Pt(13)
            else:
                par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                par.paragraph_format.space_before = Pt(4)
                par.paragraph_format.space_after = Pt(8)
                par.paragraph_format.line_spacing = 1.15
            pagina_com_conteudo = True

        _ultimo_emitido[0] = tipo

    _ultimo_emitido = [None]

    def _flush():
        nonlocal pendente
        for bloco in pendente:
            _emitir(bloco)
        pendente = []

    for bloco in blocos:
        tipo = bloco[0]

        if tipo == "tabela":
            n_col = len(bloco[1][0])
            alvo = "paisagem" if n_col > LIMITE_COLUNAS_RETRATO else "retrato"
            if alvo != secao_atual:
                doc.add_section(WD_SECTION.NEW_PAGE)
                _definir_orientacao(doc.sections[-1], alvo == "paisagem")
                secao_atual = alvo
                pagina_com_conteudo = False
            _flush()
            _emitir(bloco)
            continue

        if tipo == "titulo":
            if pendente and pendente[-1][0] != "titulo":
                _flush()
            pendente.append(bloco)
            continue

        pendente.append(bloco)

    _flush()

    for posicao, secao in enumerate(doc.sections):
        if posicao > 0:
            try:
                secao.footer.is_linked_to_previous = True
            except Exception:
                pass
    _adicionar_numero_pagina(doc.sections[0])

    doc.save(caminho)


def _adicionar_numero_pagina(secao) -> None:
    from docx.oxml import OxmlElement

    rodape = secao.footer
    par = rodape.paragraphs[0] if rodape.paragraphs else rodape.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = par.add_run()
    inicio = OxmlElement("w:fldChar")
    inicio.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    fim = OxmlElement("w:fldChar")
    fim.set(qn("w:fldCharType"), "end")
    run._r.append(inicio)
    run._r.append(instr)
    run._r.append(fim)
    run.font.size = Pt(10)
    run.font.name = "Times New Roman"
    run.font.color.rgb = PRETO


def gerar_docx(md_texto: str, caminho: str) -> None:
    converter_md_para_docx(md_texto, caminho)