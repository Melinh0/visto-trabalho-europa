import os
import re

from config import NOMES_PAISES, RAW_DIR, REPORTS_DIR, nome_pais
from docx_builder import converter_md_para_docx
from utils import carregar_json, salvar_json

VERSAO = "3.0"
DATA_DOC = "2026"

MESES_PT = {
    1: "janeiro", 2: "fevereiro", 3: "março", 4: "abril", 5: "maio", 6: "junho",
    7: "julho", 8: "agosto", 9: "setembro", 10: "outubro", 11: "novembro", 12: "dezembro",
}


def _data_completa() -> str:
    from datetime import date

    hoje = date.today()
    return f"{hoje.day} de {MESES_PT[hoje.month]} de {hoje.year}"


DATA_COMPLETA = _data_completa()

TITULOS_CAPITULOS = {
    1: "1. INTRODUÇÃO",
    2: "2. PROCEDÊNCIA DOS DADOS",
    3: "3. DADOS OFICIAIS EUROSTAT",
    4: "4. PANORAMA DOS VISTOS DE TRABALHO",
    5: "5. PERFIL PROFISSIONAL: CIÊNCIA DA COMPUTAÇÃO",
    6: "6. PERFIL PROFISSIONAL: BIOTECNOLOGIA",
    7: "7. ANÁLISE DAS FORMAÇÕES (INDEPENDENTE POR GRADUAÇÃO)",
    8: "8. ROTA ACADÊMICA: UNIVERSIDADES, BOLSAS E TRABALHO PARALELO",
    9: "9. TRANSFERÊNCIA DE CURSO E MUDANÇA DE UNIVERSIDADE",
    10: "10. INGRESSO DE GRADUADOS DE OUTROS CURSOS E VISTO DE ESTUDANTE",
    11: "11. CARGA HORÁRIA, TRABALHO DE ESTUDANTE E SALÁRIOS",
    12: "12. CURSOS DE CIÊNCIA DA COMPUTAÇÃO E BIOTECNOLOGIA",
    13: "13. TRIBUTAÇÃO COMPARADA",
    14: "14. MERCADO DE TRABALHO: VAGAS COLETADAS",
    15: "15. SALÁRIOS E REFERÊNCIAS DE MERCADO",
    16: "16. EMPRESAS E INSTITUIÇÕES-ALVO",
    17: "17. PLATAFORMAS DE BUSCA E PALAVRAS-CHAVE",
    18: "18. SEGURANÇA: GOLPES E RED FLAGS",
    19: "19. PLANO DE AÇÃO",
    20: "20. REFERÊNCIAS",
    21: "21. TRABALHO REMOTO: MICROTAREFAS E FREELANCE EM EURO, LIBRA E DÓLAR",
    22: "22. CHEGAR E SE MANTER COM QUASE NENHUM DINHEIRO",
    23: "23. CURSOS GRATUITOS E DE BAIXO CUSTO",
}

TITULOS_SUBSECOES = {
    "2.1": "2.1 Fontes online efetivamente consultadas",
    "4.3": "4.3 Processo passo a passo para obter o visto de trabalho",
    "8.1": "8.1 Universidades europeias com programas em inglês (exemplos por país)",
    "8.2": "8.2 Bolsas de estudo e benefícios (valores de referência 2026)",
    "8.3": "8.3 Trabalho paralelo durante os estudos",
    "8.4": "8.4 Bolsas de pós-graduação por universidade em toda a Europa",
    "8.5": "8.5 Modalidades da bolsa: dedicação exclusiva, projeto com empresa e trabalho paralelo",
    "8.6": "8.6 Portais oficiais de bolsas com resposta HTTP 200 nesta edição",
    "8.7": "8.7 Como concorrer às bolsas e requisitos",
    "8.8": "8.8 Rota pela escola de idiomas: visto de estudante e conversão para visto de trabalho",
    "8.9": "8.9 Catálogo de bolsas financiadas por país",
    "8.10": "8.10 Universidades públicas europeias sem propina ou com propina baixa",
    "9.4": "9.4 Calendário de editais: transferência, mudança de universidade e reconhecimento",
    "10.4": "10.4 Calendário de editais: ingresso de graduados, estudantes estrangeiros e vistos",
    "10.5": "10.5 Mês a mês: o que abre durante o ano",
    "9.1": "9.1 Processo oficial de transferência de curso na UPV",
    "9.2": "9.2 Transferência de curso em outros países",
    "9.3": "9.3 Etapas e checklist de documentos",
    "10.1": "10.1 Rotas de ingresso de graduados de outros cursos",
    "10.2": "10.2 Universidades que aceitam graduados de outras áreas",
    "10.3": "10.3 Visto de estudante após a mudança de curso",
    "11.1": "11.1 Sistemas de créditos e carga horária",
    "11.2": "11.2 Limite de trabalho por país",
    "11.3": "11.3 Vagas para estudantes e tipos de trabalho",
    "11.4": "11.4 Salários de estudantes e renda com 15 horas por semana",
    "12.1": "12.1 Graus de Ciência da Computação e Biotecnologia na UPV",
    "12.2": "12.2 Mestrados oficiais de computação e biotecnologia",
    "12.3": "12.3 Rotas de conversão de graduação para esses cursos",
    "12.4": "12.4 Requisitos, prazos e custos de admissão",
    "9.5": "9.5 Processo oficial de transferência em outras universidades",
    "12.5": "12.5 Grade curricular dos graus da UPV (Ciência da Computação e Biotecnologia)",
    "12.6": "12.6 Grade curricular em outras universidades sem propina",
    "14.1": "14.1 Distribuição por país",
    "14.2": "14.2 Vagas coletadas online (com fonte, data de publicação e link)",
    "14.3": "14.3 Base de referência: vagas de referência por país",
    "14.4": "14.4 Vagas coletadas em portais de emprego (cargo original e em português)",
    "14.5": "14.5 Vagas de perfil técnico e vocacional nas duas áreas",
    "21.1": "21.1 Microtarefas e tarefas de pesquisa: revisão, análise, tradução e classificação",
    "21.2": "21.2 Tradução, transcrição e revisão de textos",
    "21.3": "21.3 Freelance de tecnologia da informação em euro, libra e dólar",
    "21.4": "21.4 Freelance para biotecnologia, alimentos e ciências",
    "21.5": "21.5 Como escolher a plataforma e cuidados",
    "22.1": "22.1 Quanto dinheiro o consulado exige para o visto de estudante",
    "22.2": "22.2 Comprovar meios sem ter o dinheiro: alternativas aceitas",
    "22.3": "22.3 Custos fixos que sobram mesmo em universidade sem propina",
    "22.4": "22.4 Moradia, alimentação e transporte baratos",
    "22.5": "22.5 Rotas de entrada que não exigem dinheiro e chegam a remunerar",
    "22.6": "22.6 Economia no dia a dia",
    "22.7": "22.7 Plano de contingência: o que fazer se o dinheiro acabar",
    "23.1": "23.1 Critérios e como usar os cursos",
    "23.2": "23.2 Cursos gratuitos",
    "23.3": "23.3 Cursos de baixo custo",
    "23.4": "23.4 Roteiro de estudo: Ciência da Computação",
    "23.5": "23.5 Roteiro de estudo: Biotecnologia",
}


SUMARIO_TITULOS = []

_SEM_PROPINA = ("sem propina", "gratuit", "isenção de propina", "isento de propina", "sem cobrança de propina", "0 (pública", "0 (universidade", "0 (estatal")
_PROPINA_COBRADA = (
    "propina para não-ue", "propina para não-ue", "propina para estrangeiros", "propina para internacionais",
    "propina para internacional", "preço público", "preco publico", "€/ano", "por ano", "/ano", "por año",
    "anual", "mensalidade", "propina integral", "matrícula", "por semestre", "/semestre", "semestre para",
)
_PROPINA_SO_ESTRANGEIROS = ("não-ue", "nao-ue", "não ue", "nao ue", "cidadãos da ue", "ue/eee", "em tcheco", "em sueco")


def _taxa_info(texto) -> tuple:
    texto = (texto or "").strip().lower()
    if not texto:
        return ("com_propina", None)
    cobra_estrangeiro = any(p in texto for p in _PROPINA_SO_ESTRANGEIROS)
    gratuita = any(p in texto for p in _SEM_PROPINA) and not cobra_estrangeiro
    if gratuita:
        valor = _extrair_valor_eur(texto)
        return ("gratuita", valor)
    cobra = any(p in texto for p in _PROPINA_COBRADA) or cobra_estrangeiro
    if cobra:
        return ("com_propina", _extrair_valor_eur(texto))
    valor = _extrair_valor_eur(texto)
    if valor is not None:
        return ("taxa_unica", valor)
    return ("com_propina", None)


def _rotulo_taxa(valor) -> str:
    grupo, _ = _taxa_info(valor)
    return {
        "gratuita": "Sem propina (contribuição administrativa)",
        "taxa_unica": "Taxa única",
        "com_propina": "Propina anual/mensal (fora do relatório)",
    }[grupo]


def _extrair_valor_eur(texto: str):
    import re as _re

    texto = texto.replace("€ ", "€").replace("€ ", "€")
    numeros = [float(n.replace(".", "").replace(",", ".")) for n in _re.findall(r"€\s?([\d.,]+)", texto)]
    if not numeros:
        numeros = [float(n.replace(".", "").replace(",", ".")) for n in _re.findall(r"(\d[\d.,]{2,})\s?€", texto)]
    if not numeros:
        return None
    if len(numeros) >= 2 and ("a " in texto or " até " in texto or " a " in texto):
        return max(numeros)
    return max(numeros)


def _ordenar_por_taxa(itens: list, campo: str) -> list:
    def grupo(item):
        return _taxa_info(item.get(campo, "") if isinstance(item, dict) else item)
    gratuitos = [i for i in itens if grupo(i)[0] == "gratuita"]
    unicas = [i for i in itens if grupo(i)[0] == "taxa_unica"]
    gratuitos.sort(key=lambda i: (grupo(i)[1] is not None, grupo(i)[1] or 0), reverse=True)
    unicas.sort(key=lambda i: (grupo(i)[1] or 0), reverse=True)
    return gratuitos + unicas


def _filtrar_gratuitas(itens: list, campo: str) -> list:
    return [i for i in itens if _taxa_info(i.get(campo, "") if isinstance(i, dict) else i)[0] in ("gratuita", "taxa_unica")]


_LINK_STATUS_CACHE = None


def _links_status() -> dict:
    global _LINK_STATUS_CACHE
    if _LINK_STATUS_CACHE is None:
        dados = carregar_json("status_links.json") or {}
        _LINK_STATUS_CACHE = dados.get("links", {}) if isinstance(dados, dict) else {}
    return _LINK_STATUS_CACHE


def _link_ok(url: str) -> bool:
    url = (url or "").strip()
    if not url:
        return False
    links = _links_status()
    if not links:
        return True
    info = links.get(url)
    if not info:
        return False
    return bool(info.get("ok"))


def _url_200(itens: list, chave_url: str = "url") -> list:
    return [i for i in itens if _link_ok(i.get(chave_url, ""))]


def _so_200(campo_itens, chave_url: str = "url") -> list:
    if not isinstance(campo_itens, list):
        return []
    return _url_200(campo_itens, chave_url)


def _bloco_sumario(titulos: list) -> str:
    paginas = carregar_json("paginas_sumario.json") or {}
    linhas = ["## SUMÁRIO", ""]
    for t in titulos:
        if not re.match(r"^\d+(\.\d+)?[.\s]", t):
            continue
        pagina = paginas.get(t, "00")
        linhas.append(f"{t} .......... {pagina}")
    return "\n".join(linhas)


def _exportar_pdf(caminho_docx: str, caminho_pdf: str) -> bool:
    import shutil
    import subprocess
    import tempfile

    script = (
        "$word = New-Object -ComObject Word.Application; "
        "$word.Visible = $false; "
        f"$doc = $word.Documents.Open('{caminho_docx}', $false, $true); "
        f"$doc.ExportAsFixedFormat('{caminho_pdf}', 17); "
        "$doc.Close($false); $word.Quit()"
    )
    try:
        subprocess.run(
            ["powershell", "-ExecutionPolicy", "Bypass", "-Command", script],
            check=True,
            capture_output=True,
            timeout=900,
        )
        return os.path.exists(caminho_pdf)
    except Exception:
        pass
    if not shutil.which("soffice"):
        return False
    saida_dir = tempfile.mkdtemp(prefix="relatorio_pdf_")
    try:
        subprocess.run(
            [
                "soffice",
                "--headless",
                "--norestore",
                "-env:UserInstallation=file://" + os.path.join(saida_dir, "perfil"),
                "--convert-to",
                "pdf",
                "--outdir",
                saida_dir,
                caminho_docx,
            ],
            check=True,
            capture_output=True,
            timeout=900,
        )
        base = os.path.splitext(os.path.basename(caminho_docx))[0] + ".pdf"
        gerado = os.path.join(saida_dir, base)
        if not os.path.exists(gerado):
            return False
        shutil.move(gerado, caminho_pdf)
        return os.path.exists(caminho_pdf)
    except Exception:
        return False
    finally:
        shutil.rmtree(saida_dir, ignore_errors=True)


def _medir_paginas(caminho_pdf: str) -> dict:
    import pymupdf

    medidas = {}
    doc = pymupdf.open(caminho_pdf)
    textos = [re.sub(r"\s+", " ", p.get_text()) for p in doc]
    for titulo in SUMARIO_TITULOS:
        alvo = re.sub(r"\s+", " ", titulo)
        for numero, texto in enumerate(textos, 1):
            if alvo in texto:
                medidas[titulo] = numero
    return medidas


def gerar_com_paginacao(max_tentativas: int = 4) -> dict:
    import tempfile

    caminho_pdf = os.path.join(tempfile.gettempdir(), "relatorio_sumar.pdf")
    medidas_anteriores = None
    resultado = {}
    for _ in range(max_tentativas):
        resultado = gerar()
        if not _exportar_pdf(resultado["docx"], caminho_pdf):
            break
        medidas = _medir_paginas(caminho_pdf)
        if not medidas or medidas == medidas_anteriores:
            break
        salvar_json("paginas_sumario.json", medidas)
        medidas_anteriores = medidas
    return gerar()


def _slug(titulo: str) -> str:
    t = titulo.strip().lower()
    t = re.sub(r"[^\w\s-]", "", t, flags=re.UNICODE)
    t = re.sub(r"\s+", "-", t)
    return t


def _lc(n: int) -> str:
    return f"[Capítulo {n}](#{_slug(TITULOS_CAPITULOS[n])})"


def _li(num: str) -> str:
    return f"[item {num}](#{_slug(TITULOS_SUBSECOES[num])})"


def _ls(num: str) -> str:
    return f"[{num}](#{_slug(TITULOS_SUBSECOES[num])})"


def _linkificar_itens(texto: str) -> str:
    def _repl(m):
        num = m.group(1)
        if num in TITULOS_SUBSECOES:
            return _li(num)
        return m.group(0)

    return re.sub(r"item (\d+\.\d+)", _repl, str(texto))


def _linkificar_urls(texto: str) -> str:
    partes = re.split(r"(`[^`]*`)", texto)
    saida = []
    for parte in partes:
        if len(parte) > 1 and parte.startswith("`") and parte.endswith("`"):
            saida.append(parte)
            continue

        def _repl(m):
            url = m.group(0)
            depois = parte[m.end() : m.end() + 2]
            if depois == "](":
                return m.group(0)
            sobra = ""
            while url and url[-1] in ".,;:":
                sobra = url[-1] + sobra
                url = url[:-1]
            return f"[{url}]({url}){sobra}"

        saida.append(re.sub(r"(?<!\]\()https?://[^\s)\]]+", _repl, parte))
    return "".join(saida)

PERFIS_EXIBICAO = {
    "Ciencia da Computacao": "Ciência da Computação",
    "Biotecnologia": "Biotecnologia",
    "Interseccao": "Interseção",
    "Interseccao das areas": "Interseção das áreas",
    "Outros": "Outros",
    "Geral": "Geral (qualquer formação)",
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
    "Geral": "Geral (qualquer formação)",
    "Alimentos": "Alimentos",
    "Microbiologia": "Microbiologia",
    "Qualidade": "Qualidade (controle de qualidade)",
}

CIDADES_EXIBICAO = {
    "Berlin": "Berlim", "Munich": "Munique", "München": "Munique", "München": "Munique",
    "Koln": "Colônia", "Köln": "Colônia", "Cologne": "Colônia", "Frankfurt": "Frankfurt",
    "Hamburg": "Hamburgo", "Leipzig": "Leipzig", "Dresden": "Dresden", "Stuttgart": "Estugarda",
    "Erlangen": "Erlangen", "Jena": "Jena", "Heidelberg": "Heidelberg", "Karlsruhe": "Karlsruhe",
    "Darmstadt": "Darmstadt", "Mannheim": "Mannheim", "Aachen": "Aachen", "Bonn": "Bonn",
    "Freiburg": "Friburgo", "Göttingen": "Göttingen", "Mainz": "Mainz", "Munich ": "Munique",
    "Amsterdam": "Amesterdão", "Rotterdam": "Roterdã", "The Hague": "Haia", "Den Haag": "Haia",
    "Eindhoven": "Eindhoven", "Utrecht": "Utrecht", "Delft": "Delft", "Enschede": "Enschede",
    "Groningen": "Groningen", "Leiden": "Lovaina", "Nijmegen": "Nimega", "Wageningen": "Wageningen",
    "Maastricht": "Maastricht", "Tilburg": "Tilburg", "Breda": "Breda", "Arnhem": "Arnhem",
    "Lisbon": "Lisboa", "Porto": "Porto", "Braga": "Braga", "Coimbra": "Coimbra",
    "Aveiro": "Aveiro", "Évora": "Évora", "Faro": "Faro", "Bragança": "Bragança",
    "Covilhã": "Covilhã", "Guimarães": "Guimarães", "Viseu": "Viseu",
    "Madrid": "Madri", "Barcelona": "Barcelona", "Valencia": "Valência", "València": "Valência",
    "Sevilla": "Sevilha", "Seville": "Sevilha", "Zaragoza": "Saragoça", "Bilbao": "Bilbau",
    "Málaga": "Málaga", "Málaga": "Málaga", "Murcia": "Múrcia", "Granada": "Granada",
    "Salamanca": "Salamanca", "Santiago": "Santiago", "Castellón": "Castelló",
    "L'Hospitalet": "Hospitalet de Llobregat", "Hospitalet": "Hospitalet de Llobregat",
    "Paris": "Paris", "Lyon": "Lyon", "Marseille": "Marselha", "Toulouse": "Toulouse",
    "Grenoble": "Grenoble", "Nantes": "Nantes", "Bordeaux": "Bordéus", "Lille": "Lille",
    "Montpellier": "Montpellier", "Rennes": "Rennes", "Nice": "Nice", "Sophia": "Sofia (Antípolis)",
    "Brussels": "Bruxelas", "Brussel": "Bruxelas", "Ghent": "Gante", "Gent": "Gante",
    "Leuven": "Lovaina", "Louvain": "Lovaina", "Louvain-la-Neuve": "Lovaina-a-Nova", "Leiden": "Leida",
    "Antwerp": "Antuérpia", "Antwerpen": "Antuérpia", "Liège": "Liège", "Luik": "Liège",
    "Namur": "Namur", "Mons": "Mons", "Hasselt": "Hasselt", "Mechelen": "Malinas",
    "Dublin": "Dublin", "Cork": "Cork", "Galway": "Galway", "Limerick": "Limerick",
    "Waterford": "Waterford", "Dundalk": "Dundalk",
    "Stockholm": "Estocolmo", "Gothenburg": "Gotemburgo", "Göteborg": "Gotemburgo",
    "Malmo": "Malmö", "Malmö": "Malmö", "Uppsala": "Upsália", "Lund": "Lund",
    "Umeå": "Umeå", "Linköping": "Linköping", "Luleå": "Luleå", "Örebro": "Örebro",
    "Copenhagen": "Copenhague", "Aarhus": "Aarhus", "Odense": "Odense", "Aalborg": "Aalborg",
    "Vienna": "Viena", "Wien": "Viena", "Graz": "Graz", "Linz": "Linz",
    "Innsbruck": "Innsbruck", "Salzburg": "Salzburgo", "Klagenfurt": "Klagenfurt",
    "Zurich": "Zurique", "Zürich": "Zurique", "Geneva": "Genebra", "Genève": "Genebra",
    "Basel": "Basileia", "Bern": "Berna", "Lausanne": "Lausanne", "Lugano": "Lugano",
    "London": "Londres", "Manchester": "Manchester", "Birmingham": "Birmingham",
    "Bristol": "Bristol", "Leeds": "Leeds", "Sheffield": "Sheffield",
    "Nottingham": "Nottingham", "Southampton": "Southampton", "Glasgow": "Glasgow",
    "Edinburgh": "Edimburgo", "Newcastle": "Newcastle", "Liverpool": "Liverpool",
    "Cambridge": "Cambridge", "Oxford": "Oxford", "Cardiff": "Cardiff", "Belfast": "Belfast",
    "Rome": "Roma", "Milan": "Milão", "Milano": "Milão", "Turin": "Turim", "Torino": "Turim",
    "Bologna": "Bolonha", "Genoa": "Gênova", "Genova": "Gênova", "Naples": "Nápoles",
    "Padua": "Pádua", "Padova": "Pádua", "Pisa": "Pisa", "Trieste": "Trieste",
    "Athens": "Atenas", "Thessaloniki": "Salônica", "Patras": "Patras",
    "Zagreb": "Zagreb", "Split": "Split", "Rijeka": "Rijeka",
    "Tallinn": "Tallinn", "Tartu": "Tartu", "Riga": "Riga", "Vilnius": "Vilnius",
    "Kaunas": "Kaunas", "Helsinki": "Helsínquia", "Espoo": "Espoo", "Tampere": "Tampere",
    "Oulu": "Oulu", "Turku": "Turku", "Vantaa": "Vantaa",
    "Luxembourg": "Luxemburgo", "Luxemburg": "Luxemburgo", "Belval": "Belval",
    "Oslo": "Oslo", "Bergen": "Bergen", "Trondheim": "Trondheim",
    "Kundl": "Kundl", "Parma": "Parma", "Kortrijk": "Cortrique",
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
    "Remotive": "API pública — https://remotive.com",
    "Himalayas": "API pública — https://himalayas.app",
    "Arbeitnow": "API pública — https://www.arbeitnow.com",
    "We Work Remotely": "Feed RSS — https://weworkremotely.com",
}


def _exibir(chave: str, mapa: dict) -> str:
    return mapa.get(chave, chave)


def _exibir_cidade(cidade: str) -> str:
    texto = (cidade or "").strip()
    if not texto:
        return ""
    if texto.lower() in ("não informado", "nao informado"):
        return "não informada"
    return CIDADES_EXIBICAO.get(texto, texto)


TRADUCOES_CARGO = {
    "software engineer": "Engenheiro de software",
    "senior software engineer": "Engenheiro de software sênior",
    "software developer": "Desenvolvedor de software",
    "senior software developer": "Desenvolvedor de software sênior",
    "full stack developer": "Desenvolvedor full stack",
    "fullstack developer": "Desenvolvedor full stack",
    "frontend developer": "Desenvolvedor frontend",
    "front-end developer": "Desenvolvedor frontend",
    "backend developer": "Desenvolvedor backend",
    "back-end developer": "Desenvolvedor backend",
    "java developer": "Desenvolvedor Java",
    "python developer": "Desenvolvedor Python",
    "javascript developer": "Desenvolvedor JavaScript",
    "php developer": "Desenvolvedor PHP",
    ".net developer": "Desenvolvedor .NET",
    "android developer": "Desenvolvedor Android",
    "ios developer": "Desenvolvedor iOS",
    "mobile developer": "Desenvolvedor mobile",
    "etl developer": "Desenvolvedor ETL",
    "bi developer": "Desenvolvedor de BI",
    "big data engineer": "Engenheiro de big data",
    "data scientist": "Cientista de dados",
    "data engineer": "Engenheiro de dados",
    "data analyst": "Analista de dados",
    "machine learning engineer": "Engenheiro de aprendizado de máquina",
    "ml engineer": "Engenheiro de aprendizado de máquina",
    "ai engineer": "Engenheiro de inteligência artificial",
    "devops engineer": "Engenheiro de DevOps",
    "devsecops engineer": "Engenheiro de DevSecOps",
    "cloud engineer": "Engenheiro de nuvem",
    "cloud architect": "Arquiteto de nuvem",
    "platform engineer": "Engenheiro de plataformas",
    "data platform engineer": "Engenheiro de plataformas de dados",
    "site reliability engineer": "Engenheiro de confiabilidade de sistemas",
    "backend engineer": "Engenheiro de backend",
    "frontend engineer": "Engenheiro de frontend",
    "full stack engineer": "Engenheiro full stack",
    "qa engineer": "Engenheiro de qualidade",
    "qa automation engineer": "Engenheiro de automação de qualidade",
    "test engineer": "Engenheiro de testes",
    "quality analyst": "Analista de qualidade",
    "qa analyst": "Analista de garantia da qualidade",
    "qc analyst": "Analista de controle de qualidade",
    "security engineer": "Engenheiro de segurança",
    "cybersecurity analyst": "Analista de segurança cibernética",
    "information security analyst": "Analista de segurança da informação",
    "ict security engineer": "Engenheiro de segurança de TIC",
    "network engineer": "Engenheiro de redes",
    "systems administrator": "Administrador de sistemas",
    "system administrator": "Administrador de sistemas",
    "database administrator": "Administrador de banco de dados",
    "product manager": "Gerente de produto",
    "product owner": "Dono de produto",
    "project manager": "Gerente de projetos",
    "program manager": "Gerente de programas",
    "engineering manager": "Gerente de engenharia",
    "operations manager": "Gerente de operações",
    "operations analyst": "Analista de operações",
    "business analyst": "Analista de negócios",
    "systems analyst": "Analista de sistemas",
    "financial analyst": "Analista financeiro",
    "solutions architect": "Arquiteto de soluções",
    "software architect": "Arquiteto de software",
    "biologist": "Biólogo",
    "bioinformatician": "Bioinformata",
    "bioinformatics analyst": "Analista de bioinformática",
    "bioinformatics scientist": "Cientista de bioinformática",
    "bioinformatics engineer": "Engenheiro de bioinformática",
    "bioinformatics data analyst": "Analista de dados de bioinformática",
    "bioinformatics specialist": "Especialista em bioinformática",
    "genomics data analyst": "Analista de dados genômicos",
    "biotechnologist": "Biotecnólogo",
    "biotechnology researcher": "Pesquisador em biotecnologia",
    "biotechnology laboratory technician": "Técnico de laboratório de biotecnologia",
    "research scientist": "Cientista de pesquisa",
    "laboratory analyst": "Analista de laboratório",
    "laboratory technician": "Técnico de laboratório",
    "clinical data scientist": "Cientista de dados clínicos",
    "clinical data coordinator": "Coordenador de dados clínicos",
    "clinical research associate": "Associado de pesquisa clínica",
    "process development scientist": "Cientista de desenvolvimento de processos",
    "drug discovery data scientist": "Cientista de dados em descoberta de fármacos",
    "medtech software engineer": "Engenheiro de software para saúde digital",
    "healthtech product engineer": "Engenheiro de produto HealthTech",
    "regtech developer": "Desenvolvedor RegTech",
    "bioprocess engineer": "Engenheiro de bioprocessos",
    "customer success manager": "Gerente de sucesso do cliente",
    "account manager": "Gerente de contas",
    "sales development representative": "Representante de desenvolvimento de vendas",
    "hr business partner": "Parceiro de recursos humanos",
    "people partner": "Parceiro de pessoas",
    "technical writer": "Redator técnico",
    "recruiter": "Recrutador",
    "scrum master": "Scrum Master",
    "marketing manager": "Gerente de marketing",
    "growth manager": "Gerente de crescimento",
    "graphic designer": "Designer gráfico",
    "ux designer": "Designer de experiência do usuário",
    "product designer": "Designer de produto",
    "software engineer in test": "Engenheiro de software em testes",
    "embedded engineer": "Engenheiro de sistemas embarcados",
    "firmware engineer": "Engenheiro de firmware",
    "cloud specialist": "Especialista em nuvem",
    "cloud support analyst": "Analista de suporte em nuvem",
    "cloud & identity engineer": "Engenheiro de nuvem e identidade",
    "network security engineer": "Engenheiro de segurança de redes",
    "integration platform engineer": "Engenheiro de plataformas de integração",
    "data engineer aws": "Engenheiro de dados AWS",
    "candidate experience specialist": "Especialista em experiência do candidato",
    "logistics analyst": "Analista de logística",
    "threat intelligence analyst": "Analista de inteligência de ameaças",
    "solution engineer": "Engenheiro de soluções",
    "sales representative": "Representante de vendas",
    "virtual sales representative": "Representante de vendas virtual",
    "appointment setter": "Profissional de agendamento comercial",
    "leadership recruiter": "Recrutador de lideranças",
    "regional payroll director": "Diretor regional de folha de pagamento",
    "pricing & monetization strategist": "Estrategista de precificação e monetização",
    "principal ai translation architect": "Arquiteto principal de tradução com IA",
    "principal backend architect": "Arquiteto principal de backend",
    "technology consultant": "Consultor de tecnologia",
    "talent operations specialist": "Especialista em operações de talentos",
    "especialista en gitlab enterprise": "Especialista em GitLab Enterprise",
    "especialista observabilidad y monitorización it": "Especialista em observabilidade e monitoramento de TI",
    "demo specialist": "Especialista em demonstrações de produto",
    "diagnostic specialist": "Especialista em diagnóstico",
    "genomics analyst": "Analista genômico",
    "marketing manager healthtech": "Gerente de marketing HealthTech",
    "candidate experience specialist contractor emea": "Especialista em experiência do candidato (contrato EMEA)",
    "project sceptrum multilingual ai coding evaluation specialist german": "Especialista multilíngue em avaliação de código com IA (alemão)",
    "project sceptrum multilingual ai coding evaluation specialist french": "Especialista multilíngue em avaliação de código com IA (francês)",
}

SUBSTITUICOES_CARGO = [
    (r"\bsoftware engineer\b", "engenheiro de software"),
    (r"\bsoftware developer\b", "desenvolvedor de software"),
    (r"\bengineers\b", "engenheiros"),
    (r"\bdevelopers\b", "desenvolvedores"),
    (r"\bmanagers\b", "gerentes"),
    (r"\banalysts\b", "analistas"),
    (r"\bscientists\b", "cientistas"),
    (r"\bengineer\b", "engenheiro"),
    (r"\bdeveloper\b", "desenvolvedor"),
    (r"\bscientist\b", "cientista"),
    (r"\banalyst\b", "analista"),
    (r"\bmanager\b", "gerente"),
    (r"\barchitect\b", "arquiteto"),
    (r"\bconsultant\b", "consultor"),
    (r"\bspecialist\b", "especialista"),
    (r"\bassistant\b", "assistente"),
    (r"\btechnician\b", "técnico"),
    (r"\bresearcher\b", "pesquisador"),
    (r"\bbiologist\b", "biólogo"),
    (r"\bdesigner\b", "designer"),
    (r"\blead\b", "líder"),
    (r"\bsenior\b", "sênior"),
    (r"\bjunior\b", "júnior"),
]

TERMOS_ESTRANGEIROS = [
    ("site reliability engineer", "Engenheiro de confiabilidade de sistemas (SRE)"),
    ("product marketing manager", "Gerente de produto e marketing"),
    ("managing director", "Diretor executivo"),
    ("program manager", "Gerente de programa"),
    ("product manager", "Gerente de produto"),
    ("project manager", "Gerente de projetos"),
    ("account manager", "Gerente de contas"),
    ("engineering manager", "Gerente de engenharia"),
    ("marketing manager", "Gerente de marketing"),
    ("sales manager", "Gerente de vendas"),
    ("account executive", "Executivo de contas"),
    ("business analyst", "Analista de negócios"),
    ("data analyst", "Analista de dados"),
    ("data scientist", "Cientista de dados"),
    ("research scientist", "Cientista pesquisador"),
    ("food scientist", "Cientista de alimentos"),
    ("security analyst", "Analista de segurança"),
    ("quality assurance", "garantia de qualidade"),
    ("quality control", "controle de qualidade"),
    ("technical support", "suporte técnico"),
    ("support engineer", "Engenheiro de suporte"),
    ("platform engineer", "Engenheiro de plataforma"),
    ("backend engineer", "Engenheiro backend"),
    ("frontend engineer", "Engenheiro frontend"),
    ("full-stack engineer", "Engenheiro full stack"),
    ("data engineer", "Engenheiro de dados"),
    ("network engineer", "Engenheiro de redes"),
    ("security engineer", "Engenheiro de segurança"),
    ("cloud engineer", "Engenheiro de nuvem"),
    ("systems engineer", "Engenheiro de sistemas"),
    ("infrastructure engineer", "Engenheiro de infraestrutura"),
    ("reliability engineer", "Engenheiro de confiabilidade"),
    ("laboratory engineer", "Engenheiro de laboratório"),
    ("process engineer", "Engenheiro de processos"),
    ("test engineer", "Engenheiro de testes"),
    ("automation engineer", "Engenheiro de automação"),
    ("embedded engineer", "Engenheiro embarcado"),
    ("quality engineer", "Engenheiro de qualidade"),
    ("graduate engineer", "Engenheiro recém-formado"),
    ("systems administrator", "Administrador de sistemas"),
    ("database administrator", "Administrador de banco de dados"),
    ("web developer", "Desenvolvedor web"),
    ("mobile developer", "Desenvolvedor mobile"),
    ("business development", "desenvolvimento de negócios"),
    ("customer success", "sucesso do cliente"),
    ("executive assistant", "Assistente executivo"),
    ("technical assistant", "Assistente técnico"),
    ("office assistant", "Assistente administrativo"),
    ("laboratory technician", "Técnico de laboratório"),
    ("lab technician", "Técnico de laboratório"),
    ("head of ", "líder de "),
    ("director", "diretor"),
    ("vice president", "vice-presidente"),
    ("representative", "representante"),
    ("mjukvaruutvecklare", "Desenvolvedor de software"),
    ("systemutvecklare", "Desenvolvedor de sistemas"),
    ("laboratorieingenjörer", "Engenheiros de laboratório"),
    ("laboratorieingenjör", "Engenheiro de laboratório"),
    ("labbingenjör", "Engenheiro de laboratório"),
    ("laboratorietekniker", "Técnico de laboratório"),
    ("bioinformatiker", "Bioinformata"),
    ("semestervikariat", "vaga temporária de verão"),
    ("vikariat", "vaga temporária"),
    ("mättekniker", "Técnico de medição"),
    ("teknisk chef", "Chefe técnico"),
    ("sjuksköterska", "Enfermeiro"),
    ("undersköterska", "Auxiliar de enfermagem"),
    ("civilingenjör", "Engenheiro"),
    ("doktorand", "Doutorando"),
    ("kvalitetssäkring", "Garantia da qualidade"),
    ("kvalitetsingenjör", "Engenheiro de qualidade"),
    ("livsmedelstekniker", "Técnico de alimentos"),
    ("processledare", "Líder de processo"),
    ("programmerare", "Programador"),
    ("ingeniero de software", "Engenheiro de software"),
    ("ingeniero", "Engenheiro"),
    ("desarrollador", "Desenvolvedor"),
    ("jefe de proyecto", "Gerente de projetos"),
    ("responsable", "Responsável"),
    ("becario", "Bolsista"),
    ("softwareentwickler", "Desenvolvedor de software"),
    ("datenbankentwickler", "Desenvolvedor de banco de dados"),
    ("webentwickler", "Desenvolvedor web"),
    ("it-berater", "Consultor de TI"),
    ("berater", "Consultor"),
    ("entwickler", "Desenvolvedor"),
    ("ingenieur", "Engenheiro"),
    ("laborant", "Técnico de laboratório"),
    ("fachkraft", "Profissional especializado"),
    ("projektleiter", "Gerente de projetos"),
    ("vertriebsmitarbeiter", "Profissional de vendas"),
    ("sachbearbeiter", "Assistente administrativo"),
    ("wissenschaftlicher", "Cientista"),
    ("mitarbeiter", "Colaborador"),
    ("consultant", "Consultor"),
    ("staff ai engineer", "Engenheiro sênior de inteligência artificial (staff)"),
    ("ai engineer", "Engenheiro de inteligência artificial"),
    ("mainframe systems programmer", "Programador de sistemas mainframe"),
    ("systems programmer", "Programador de sistemas"),
    ("machine learning engineer", "Engenheiro de aprendizado de máquina"),
    ("software engineer", "Engenheiro de software"),
    ("software developer", "Desenvolvedor de software"),
    ("observabilidad", "observabilidade"),
    ("monitorización", "monitoramento"),
    ("especialista senior", "especialista sênior"),
    ("till ", "para "),
    (" och ", " e "),
    ("utvecklare", "Desenvolvedor"),
    ("ingenjör", " Engenheiro"),
]


def _traduzir_cargo(cargo: str) -> str:
    original = _reparar_mojibake((cargo or "").strip())
    if not original:
        return "não informado"
    if original.lower().startswith(
        (
            "engenheiro", "desenvolvedor", "analista", "cientista", "gerente",
            "técnico", "especialista", "biólogo", "bioinformata", "pesquisador",
            "coordenador", "arquiteto", "designer", "recrutador", "redator",
            "contador", "assessor", "representante", "parceiro", "líder", "dono",
            "enfermeiro", "auxiliar", "chefe", "doutorando", "consultor",
            "profissional", "colaborador", "assistente", "bolsista",
        )
    ):
        return original
    chave = original.lower()
    chave = re.sub(r"\(.*?\)", "", chave)
    chave = re.sub(r"[^a-z0-9\s+#./]", " ", chave)
    chave = re.sub(r"\s+", " ", chave).strip()
    if chave in TRADUCOES_CARGO:
        return TRADUCOES_CARGO[chave]

    baixo = original.lower()
    texto = original
    for _ in range(3):
        alterou = False
        for termo, traducao in TERMOS_ESTRANGEIROS:
            if termo in texto.lower():
                novo_texto = re.sub(re.escape(termo), traducao, texto, flags=re.IGNORECASE)
                if novo_texto != texto:
                    texto = novo_texto
                    alterou = True
        if not alterou:
            break

    for padrao, substituicao in SUBSTITUICOES_CARGO:
        texto = re.sub(padrao, substituicao, texto, flags=re.IGNORECASE)
    texto = re.sub(r"\s{2,}", " ", texto).strip(" ,:-")
    if not texto:
        return original
    return texto[0].upper() + texto[1:]


def _link_fonte(fonte: str, url: str = "") -> str:
    fonte = (fonte or "").strip()
    url = (url or "").strip()
    if not url and fonte and " " not in fonte and "." in fonte:
        url = "https://" + fonte
    if fonte and url and _link_ok(url):
        return f"[{fonte}]({url})"
    return fonte


def _fmt_eur(valor, vazio: str = "não divulgado") -> str:
    if valor is None:
        return vazio
    return f"€ {valor:,.0f}".replace(",", "X").replace(".", ",").replace("X", ".")


def _fmt_pct(valor) -> str:
    if valor is None:
        return "não divulgado"
    return f"{valor:.1f}%".replace(".", ",")


def _celula_segura(valor) -> str:
    texto = str(valor)
    texto = texto.replace("|", "/").replace("\n", " ").replace("\r", " ").replace("\t", " ")
    texto = texto.replace("**", "-")
    texto = _reparar_mojibake(texto)
    texto = re.sub(r"\s+,", ",", texto)
    texto = re.sub(r",([^\d\s])", r", \1", texto)
    return re.sub(r"\s+", " ", texto).strip()


def _reparar_mojibake(texto: str) -> str:
    if "Ã" in texto or "â" in texto:
        try:
            consertado = texto.encode("latin-1").decode("utf-8")
            restos = sum(1 for c in consertado if c in "Ã¢")
            if consertado != texto and restos == 0:
                return consertado
        except (UnicodeEncodeError, UnicodeDecodeError):
            pass
    return texto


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


def _secao_resumo_indicadores(vagas_reais, sal_min, taxas, setores, vistos, plataformas, perfis, bolsas_pos, upv, transferencia, ingresso, carga, cursos, univ, curriculos_upv, curriculos_outras, transferencia_univ, status, cursos_gratuitos) -> str:
    paises_vagas = sorted({v.get("pais") for v in vagas_reais if v.get("pais")})
    programas = bolsas_pos.get("programas", []) if isinstance(bolsas_pos, dict) else bolsas_pos
    paises_bolsas = sorted({p.get("pais") for p in programas if p.get("pais")})
    bolsas_catalogo_indic = bolsas_pos.get("programas_bolsa", []) if isinstance(bolsas_pos, dict) else []
    paises_transferencia = transferencia.get("paises", []) if isinstance(transferencia, dict) else []
    universidades_ingresso = ingresso.get("universidades", []) if isinstance(ingresso, dict) else []
    paises_ingresso = sorted({u.get("pais") for u in universidades_ingresso if u.get("pais")})
    limite_trabalho = carga.get("trabalho_estudante", []) if isinstance(carga, dict) else []
    cursos_upv = cursos.get("cursos", []) if isinstance(cursos, dict) else []
    universidades_publicas = univ.get("universidades_publicas", []) if isinstance(univ, dict) else []
    paises_publicas = sorted({u.get("pais") for u in universidades_publicas if u.get("pais")})
    calendario = univ.get("calendario_editais", []) if isinstance(univ, dict) else []
    grades_upv = curriculos_upv.get("cursos", []) if isinstance(curriculos_upv, dict) else []
    grades_outras = curriculos_outras.get("cursos", []) if isinstance(curriculos_outras, dict) else []
    processos_univ = transferencia_univ.get("universidades", []) if isinstance(transferencia_univ, dict) else []
    links_ok = status.get("total_ok", 0) if isinstance(status, dict) else 0
    links_total = status.get("total_urls", 0) if isinstance(status, dict) else 0
    cursos_bc = cursos_gratuitos.get("cursos", []) if isinstance(cursos_gratuitos, dict) else []
    plataformas_ensino = sorted({c.get("plataforma") for c in cursos_bc if c.get("plataforma")})
    linhas = [
        ["Vagas reais coletadas online", f"{len(vagas_reais)}", "APIs públicas e portais nacionais de emprego"],
        ["Países/regiões com vagas online", f"{len(paises_vagas)} ({', '.join(nome_pais(p) if p in NOMES_PAISES else 'Remoto (global)' for p in paises_vagas)})", "APIs públicas de emprego"],
        ["Salários mínimos oficiais", f"{len(sal_min)} países", "Eurostat (earn_mw_cur)"],
        ["Taxas de imposto oficiais", f"{len(taxas)} países", "Eurostat (earn_nt_taxrate)"],
        ["Salários setoriais oficiais", f"{len(setores)} combinações país × setor", "Eurostat (earn_ses_pub2n)"],
        ["Rotas de visto mapeadas", f"{len(vistos)}", "órgãos oficiais de imigração"],
        ["Plataformas de busca", f"{len(plataformas)}", "portais de emprego"],
        ["Perfis analisados", f"{len(perfis)}", "análise de perfis profissionais"],
        ["Programas de pós-graduação com bolsa", f"{len(programas)} programas em {len(paises_bolsas)} países", "portais oficiais de bolsas e universidades"],
        ["Bolsas financiadas mapeadas", f"{len(bolsas_catalogo_indic)} programas de bolsa", "órgãos financiadores oficiais"],
        ["Documento oficial de transferência da UPV", f"1 documento de {upv.get('curso_academico', '2026-2027')} com {upv.get('min_creditos_ects', 30)} ECTS mínimos", "Servicio de Estudiantes da UPV"],
        ["Transferência de curso por país", f"{len(paises_transferencia)} procedimentos nacionais", "portais oficiais de universidades e imigração"],
        ["Universidades que aceitam graduados de outras áreas", f"{len(universidades_ingresso)} programas em {len(paises_ingresso)} países", "portais de admissão das próprias universidades"],
        ["Países com regra de trabalho de estudante", f"{len(limite_trabalho)}", "órgãos de imigração e universidades"],
        ["Cursos de computação e biotecnologia mapeados", f"{len(cursos_upv)} titulações na UPV", "catálogo oficial de estudos da UPV"],
        ["Universidades públicas mapeadas", f"{len(universidades_publicas)} instituições em {len(paises_publicas)} países", "portais oficiais de admissão das universidades"],
        ["Prazos de edital mapeados", f"{len(calendario)} rotas de candidatura com mês de abertura", "calendários acadêmicos e portais de admissão oficiais"],
        ["Grades curriculares mapeadas", f"{len(grades_upv)} graus da UPV e {len(grades_outras)} cursos em outras universidades", "planos de estudos oficiais das próprias universidades"],
        ["Transferência em outras universidades", f"{len(processos_univ)} processos oficiais com etapas, documentos e prazos", "portais de admissão das universidades"],
        ["Cursos gratuitos e de baixo custo mapeados", f"{len(cursos_bc)} cursos em {len(plataformas_ensino)} plataformas", "páginas oficiais das plataformas de ensino"],
        ["Endereços verificados com resposta HTTP 200", f"{links_ok} de {links_total} testados", "requisição direta a cada endereço nesta edição"],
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
        "C": "Indústria (alimentos e fármacos)",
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
                linha.append("sem dado oficial")
        linha.append(dados.get("B-S_X_O", {}).get("ano", ""))
        linhas.append(linha)
    return _tabela(
        ["País", *rotulos.values(), "Ano"],
        linhas,
    )


def _link_vaga(v: dict) -> str:
    if _link_ok(v.get("vaga_url", "")):
        return f"[Abrir vaga]({v['vaga_url']})"
    fonte = v.get("fonte", "")
    fonte_url = v.get("fonte_url", "")
    if "stepstone" in (fonte + fonte_url).lower():
        fonte_url = "https://stepstone.com"
    if fonte_url and _link_ok(fonte_url):
        return f"[Abrir portal]({fonte_url})"
    return "sem link direto"


def _empresa_exibir(v: dict) -> str:
    empresa = (v.get("empresa") or "").strip()
    if empresa.lower() in ("não informado", "nao informado", ""):
        return "não informada"
    return empresa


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
        empresa = _empresa_exibir(v)
        salario = ""
        if v.get("salario_min_usd") and v.get("salario_max_usd"):
            salario = f"US$ {v['salario_min_usd']:,}–{v['salario_max_usd']:,}".replace(",", ".")
        elif v.get("salario_min_usd"):
            salario = f"US$ {v['salario_min_usd']:,}".replace(",", ".")
        else:
            salario = "não divulgado"
        linhas.append(
            [
                nome_pais(v.get("pais", "")) if v.get("pais") in NOMES_PAISES else (v.get("pais") or "Remoto"),
                _exibir_cidade(v.get("cidade", "")),
                v.get("cargo", ""),
                _traduzir_cargo(v.get("cargo", "")),
                empresa,
                _exibir(v.get("perfil", ""), PERFIS_EXIBICAO),
                salario,
                v.get("publicacao", ""),
                v.get("fonte", ""),
                _link_vaga(v),
            ]
        )
    if not linhas:
        return "_Nenhuma vaga coletada online nesta edição._"
    return _tabela(
        ["País", "Cidade", "Cargo (original)", "Cargo em português", "Empresa", "Perfil", "Faixa salarial", "Publicação", "Fonte", "Link"],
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
                " + ".join(renda) or "não especificado",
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
        "C": "Indústria (alimentos, fármacos e biotecnologia)",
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

{bloco_vagas}

Contagem por país das vagas coletadas para este perfil; o detalhamento de cada vaga, com cargo original e em português, empresa, data de publicação e link direto, está no {_lc(14)}."""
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
    fontes = _so_200(processo.get("fontes_testadas", []) if isinstance(processo, dict) else [])
    if not etapas:
        return "_Nenhuma etapa coletada nesta execução._"
    linhas = [
        [
            nome_pais(e.get("pais", "")),
            e.get("visto", ""),
            e.get("ordem", ""),
            e.get("etapa", ""),
            f"[Fonte oficial]({e['url']})" if _link_ok(e.get("url", "")) else (e.get("url", "").replace("https://www.", "").replace("https://", "").rstrip("/") or "não informado"),
        ]
        for e in sorted(etapas, key=lambda x: (x.get("pais", ""), x.get("ordem", 0)))
    ]
    bloco = _tabela(["País", "Visto", "Ordem", "Etapa do processo", "Fonte oficial"], linhas)
    if fontes:
        linhas_f = [
            [_link_fonte(f.get("fonte", ""), f.get("url", ""))]
            for f in fontes
        ]
        bloco += "\n\n**Fontes oficiais testadas nesta edição (resposta HTTP 200):**\n\n" + _tabela(["Fonte"], linhas_f)
    return bloco


def _secao_novidades_2026(novidades: dict, num_capitulo: int = 4) -> str:
    itens = novidades.get("novidades", []) if isinstance(novidades, dict) else novidades
    if not itens:
        return "_Nenhuma novidade coletada._"
    linhas = [
        [
            i.get("tema", ""),
            i.get("descricao", ""),
            i.get("ano", ""),
            _link_fonte(i.get("fonte", ""), i.get("url", "")),
        ]
        for i in itens
    ]
    return _tabela(["Tema", "Descrição", "Ano", "Fonte"], linhas)


def _secao_academico(academico: dict, bolsas_pos: dict, num_capitulo: int = 8) -> str:
    n = num_capitulo
    t1 = TITULOS_SUBSECOES.get(f"{n}.1", f"{n}.1 Universidades europeias com programas em inglês (exemplos por país)")
    t2 = TITULOS_SUBSECOES.get(f"{n}.2", f"{n}.2 Bolsas de estudo e benefícios (valores de referência 2026)")
    t3 = TITULOS_SUBSECOES.get(f"{n}.3", f"{n}.3 Trabalho paralelo durante os estudos")
    univ = _ordenar_por_taxa(_filtrar_gratuitas(academico.get("universidades", []) if isinstance(academico, dict) else [], "mensalidade_anual_eur"), "mensalidade_anual_eur")
    bolsas = academico.get("bolsas", []) if isinstance(academico, dict) else []
    trab = academico.get("trabalho_paralelo_estudante", []) if isinstance(academico, dict) else []

    linhas_u = [
        [nome_pais(u.get("pais", "")) if u.get("pais") in NOMES_PAISES else u.get("pais", ""),
         u.get("universidade", ""), u.get("programa", ""), u.get("programa_pt", ""), u.get("mensalidade_anual_eur", ""), _rotulo_taxa(u.get("mensalidade_anual_eur", "")), u.get("idioma", ""), _link_fonte(u.get("fonte", ""))]
        for u in univ
    ]
    bloco_u = _tabela(["País", "Universidade", "Programa (original)", "Programa em português", "Mensalidade/ano", "Classificação da taxa", "Idioma", "Fonte"], linhas_u) if linhas_u else "_Sem universidades._"

    linhas_b = [
        [b.get("pais", ""), b.get("bolsa", ""), b.get("valor", ""), b.get("duracao", ""), _link_fonte(b.get("fonte", ""))]
        for b in bolsas
    ]
    bloco_b = _tabela(["País/âmbito", "Bolsa", "Valor/benefício", "Duração", "Fonte"], linhas_b) if linhas_b else "_Sem bolsas._"

    linhas_t = [
        [nome_pais(t.get("pais", "")) if t.get("pais") in NOMES_PAISES else t.get("pais", ""),
         t.get("regra", ""), t.get("salario_referencia", ""), _link_fonte(t.get("fonte", ""))]
        for t in trab
    ]
    bloco_t = _tabela(["País", "Regra de trabalho paralelo", "Salário de referência", "Fonte"], linhas_t) if linhas_t else "_Sem regras._"

    return f"""### {t1}

Critério desta edição: apenas universidades sem propina para estudantes estrangeiros (com contribuição administrativa, quando houver) ou com taxa única de processo. Universidades com propina anual ou mensalidade ficam de fora. A ordem vai das sem propina para as de taxa única, sempre do maior valor de contribuição para o menor.

{bloco_u}

### {t2}

{bloco_b}

### {t3}

{bloco_t}"""


def _secao_bolsas_pos(bolsas_pos: dict, univ: dict, num_capitulo: int = 8) -> str:
    n = num_capitulo
    t4 = TITULOS_SUBSECOES.get(f"{n}.4", f"{n}.4 Bolsas de pós-graduação por universidade em toda a Europa")
    t5 = TITULOS_SUBSECOES.get(f"{n}.5", f"{n}.5 Modalidades da bolsa: dedicação exclusiva, projeto com empresa e trabalho paralelo")
    t6 = TITULOS_SUBSECOES.get(f"{n}.6", f"{n}.6 Portais oficiais de bolsas testados nesta edição")
    t7 = TITULOS_SUBSECOES.get(f"{n}.7", f"{n}.7 Como concorrer às bolsas e requisitos")
    t8 = TITULOS_SUBSECOES.get(f"{n}.8", f"{n}.8 Rota pela escola de idiomas: visto de estudante e conversão para visto de trabalho")
    t9 = TITULOS_SUBSECOES.get(f"{n}.9", f"{n}.9 Catálogo de bolsas financiadas por país")
    t10 = TITULOS_SUBSECOES.get(f"{n}.10", f"{n}.10 Universidades públicas europeias sem propina ou com propina baixa")
    universidades = _ordenar_por_taxa(_filtrar_gratuitas(univ.get("universidades_publicas", []) if isinstance(univ, dict) else [], "propina"), "propina")
    bolsas_catalogo = bolsas_pos.get("programas_bolsa", []) if isinstance(bolsas_pos, dict) else []
    rota_idiomas = bolsas_pos.get("rota_idiomas", []) if isinstance(bolsas_pos, dict) else []
    rota_etapas = bolsas_pos.get("rota_idiomas_etapas", []) if isinstance(bolsas_pos, dict) else []
    programas = _ordenar_por_taxa(_filtrar_gratuitas(bolsas_pos.get("programas", []) if isinstance(bolsas_pos, dict) else [], "mensalidade"), "mensalidade")
    portais = _so_200(bolsas_pos.get("portais_testados", []) if isinstance(bolsas_pos, dict) else [])
    modalidades = bolsas_pos.get("modalidades", []) if isinstance(bolsas_pos, dict) else []
    processo = bolsas_pos.get("processo_geral", []) if isinstance(bolsas_pos, dict) else []
    requisitos = bolsas_pos.get("requisitos_gerais", []) if isinstance(bolsas_pos, dict) else []

    linhas_p = [
        [
            nome_pais(p.get("pais", "")) if p.get("pais") in NOMES_PAISES else p.get("pais", ""),
            p.get("cidade", ""),
            p.get("universidade", ""),
            f"{p.get('programa', '')} ({p.get('nivel', '')})",
            p.get("programa_pt", ""),
            _rotulo_taxa(p.get("mensalidade", "")),
            p.get("aceita_estrangeiros", "Sim"),
            p.get("visto_academico", ""),
            p.get("bolsa", ""),
            f"{p.get('valor_bolsa_2026', '')}. {p.get('duracao', '')}",
            p.get("modalidade_bolsa", ""),
            _link_fonte(p.get("fonte", ""), p.get("url", "")),
        ]
        for p in programas
    ]
    bloco_p = _tabela(
        ["País", "Cidade", "Universidade", "Programa (nível)", "Programa em português", "Classificação da taxa", "Aceita estrangeiros", "Visto acadêmico", "Bolsa", "Valor 2026 e duração", "Modalidade da bolsa", "Fonte"],
        linhas_p,
    ) if linhas_p else "_Sem programas mapeados._"

    contagem = {}
    for p in programas:
        modal = p.get("modalidade_bolsa", "não informado")
        contagem[modal] = contagem.get(modal, 0) + 1

    linhas_m = [
        [
            m.get("modalidade", ""),
            str(contagem.get(m.get("modalidade", ""), 0)) + " programas",
            m.get("descricao", ""),
            m.get("exemplos", ""),
            m.get("permite_trabalho", "conforme programa"),
        ]
        for m in modalidades
    ]
    bloco_m = _tabela(["Modalidade da bolsa", "Programas mapeados", "Como funciona", "Exemplos", "Trabalho externo permitido"], linhas_m) if linhas_m else "_Sem modalidades._"

    linhas_f = [
        [portal.get("fonte", ""), _link_fonte(portal.get("fonte", ""), portal.get("url", "")), portal.get("observacao", "")]
        for portal in portais
    ]
    bloco_f = _tabela(["Portal oficial de bolsas", "Link", "Observação"], linhas_f) if linhas_f else "_Sem portais testados._"

    processo_txt = "\n".join(f"{i}. {_linkificar_itens(etapa)}" for i, etapa in enumerate(processo, 1)) if processo else "_Processo indisponível._"
    requisitos_txt = "\n".join(f"- {_linkificar_itens(r)}" for r in requisitos) if requisitos else "_Requisitos indisponíveis._"

    linhas_rota = [
        [
            nome_pais(r.get("pais", "")) if r.get("pais") in NOMES_PAISES else r.get("pais", ""),
            r.get("tipo_escola", ""),
            r.get("visto_estudante", ""),
            r.get("trabalho_durante_curso", ""),
            r.get("conversao_visto_trabalho", ""),
            _link_fonte(r.get("fonte", ""), r.get("url", "")),
        ]
        for r in rota_idiomas
    ]
    bloco_rota = _tabela(
        ["País", "Escola/curso de idioma", "Visto de estudante", "Trabalho durante o curso", "Conversão para visto de trabalho", "Fonte"],
        linhas_rota,
    ) if linhas_rota else "_Nenhum país mapeado nesta edição._"

    rota_txt = " ".join(rota_etapas) if rota_etapas else (
        "Uma rota alternativa à bolsa é a escola de idiomas: matricular-se em um curso do idioma local, "
        "obter o visto de estudante, trabalhar dentro do limite permitido durante o curso e, com a "
        "proficiência e a rede locais, converter para visto de trabalho. O quadro abaixo lista os países "
        "que permitem essa rota e as condições de cada um."
    )

    linhas_cat = [
        [
            nome_pais(c.get("pais", "")) if c.get("pais") in NOMES_PAISES else c.get("pais", ""),
            c.get("bolsa", ""),
            c.get("financiador", ""),
            c.get("elegivel_brasileiros", ""),
            f"{c.get('valor_2026', '')}. {c.get('duracao', '')}",
            c.get("modalidade", ""),
            _link_fonte(c.get("fonte", ""), c.get("url", "")),
        ]
        for c in bolsas_catalogo
    ]
    bloco_catalogo = _tabela(
        ["País/âmbito", "Bolsa financiada", "Financiador", "Elegível para brasileiros", "Valor 2026 e duração", "Modalidade", "Fonte"],
        linhas_cat,
    ) if linhas_cat else "_Nenhuma bolsa mapeada nesta edição._"

    linhas_pub = [
        [
            nome_pais(u.get("pais", "")) if u.get("pais") in NOMES_PAISES else u.get("pais", ""),
            u.get("cidade", ""),
            u.get("universidade", ""),
            u.get("propina", ""),
            _rotulo_taxa(u.get("propina", "")),
            u.get("aceita_estrangeiros", "Sim"),
            u.get("visto", ""),
            _link_fonte(u.get("fonte", ""), u.get("url", "")),
        ]
        for u in universidades
    ]
    bloco_pub = _tabela(
        ["País", "Cidade", "Universidade pública", "Propina para estrangeiros", "Classificação da taxa", "Aceita estrangeiros", "Visto de estudante", "Fonte"],
        linhas_pub,
    ) if linhas_pub else "_Nenhuma universidade mapeada nesta edição._"

    return f"""### {t4}

Critério de seleção desta edição: apenas universidades sem propina (gratuitas para estudantes estrangeiros, admitida apenas contribuição administrativa como taxa semestral ou nacional) e universidades que cobram uma taxa única de processo. As instituições com propina anual, mensalidade ou preço público por crédito ficam fora do relatório. A tabela reúne os programas de pós-graduação dessas universidades, incluindo cidades do interior, que aceitam alunos estrangeiros no visto de estudante, com o valor da bolsa de referência 2026 e a modalidade de dedicação exigida; a coluna Fonte traz o link oficial. A ordem vai das instituições sem propina para as de taxa única, sempre do maior valor de contribuição para o menor.

{bloco_p}

### {t5}

As bolsas europeias não seguem um modelo único. O resumo abaixo explica as três modalidades mapeadas e quantos programas as adotam.

{bloco_m}

### {t6}

A acessibilidade de cada portal foi verificada no momento da coleta; portais bloqueados ficam registrados como limitação declarada.

{bloco_f}

### {t7}

{processo_txt}

**Requisitos mais comuns:**

{requisitos_txt}

### {t8}

{rota_txt}

{bloco_rota}

### {t9}

O catálogo abaixo reúne bolsas financiadas (mestrado, doutorado e mobilidade) de organismos oficiais, governos, regiões e universidades. Para cada uma consta o financiador, a elegibilidade para brasileiros, o valor de referência 2026, a duração e a modalidade de dedicação. A coluna Fonte traz o link oficial do edital.

{bloco_catalogo}

### {t10}

Critério de seleção desta edição: apenas universidades sem propina para estudantes estrangeiros, admitida apenas contribuição administrativa (taxa semestral de estudante, taxa nacional de matrícula ou contribuição universitária), e universidades que cobram taxa única de processo. Instituições com propina anual, mensalidade ou preço público por crédito (inclusive Portugal, Espanha, Áustria, Países Baixos, Reino Unido, Irlanda, Suécia, Dinamarca, Finlândia, Países Bálticos, Polônia, Chéquia, Hungria, Eslováquia e outras) ficam fora da tabela. A ordem vai das sem propina para as de taxa única, sempre do maior valor de contribuição para o menor.

{bloco_pub}"""


def _secao_transferencia(upv: dict, transferencia: dict, univ: dict, num_capitulo: int = 9) -> str:
    n = num_capitulo
    t1 = TITULOS_SUBSECOES[f"{n}.1"]
    t2 = TITULOS_SUBSECOES[f"{n}.2"]
    t3 = TITULOS_SUBSECOES[f"{n}.3"]
    t4_cal = TITULOS_SUBSECOES[f"{n}.4"]
    calendario = univ.get("calendario_editais", []) if isinstance(univ, dict) else []
    rotas_transf = ("transferência", "Transferência", "mudança", "reconhecimento", "expediente", "Studienkolleg")
    linhas_cal_transf = [
        [
            nome_pais(c.get("pais", "")) if c.get("pais") in NOMES_PAISES else c.get("pais", ""),
            c.get("rota", ""),
            c.get("quando_abre", ""),
            c.get("prazo_tipico", ""),
            c.get("inicio_aulas", ""),
            _link_fonte(c.get("fonte", ""), c.get("url", "")),
        ]
        for c in calendario
        if any(p.lower() in (c.get("rota", "").lower() + " " + c.get("quando_abre", "").lower()) for p in rotas_transf)
    ]
    bloco_cal_transf = _tabela(
        ["País", "Rota de transferência ou mudança", "Quando abrem as candidaturas", "Prazo típico", "Início das aulas", "Fonte"],
        linhas_cal_transf,
    ) if linhas_cal_transf else "_Nenhum prazo mapeado nesta edição._"
    campos = upv.get("campos_extraidos", {}) if isinstance(upv, dict) else {}
    paises = transferencia.get("paises", []) if isinstance(transferencia, dict) else []
    etapas = transferencia.get("etapas_processo", []) if isinstance(transferencia, dict) else []
    checklist = transferencia.get("checklist_documentos", []) if isinstance(transferencia, dict) else []
    fontes_upv = _so_200(upv.get("fontes_complementares", []) if isinstance(upv, dict) else [])
    fontes_paises = _so_200(transferencia.get("fontes_testadas", []) if isinstance(transferencia, dict) else [])

    linhas_upv = [
        ["Documento oficial", upv.get("documento", "")],
        ["Unidade responsável", upv.get("unidade", "")],
        ["Curso acadêmico", upv.get("curso_academico", "")],
        ["Prazo de solicitação", upv.get("prazo_solicitacao", "")],
        ["Prazo de resolução", upv.get("prazo_resolucao", "")],
        ["Matrícula", upv.get("data_matricula", "")],
        ["Taxa de reconhecimento de estudos estrangeiros", f"{upv.get('taxa_reconhecimento_eur', '')} € por titulação"],
        ["Créditos mínimos a reconhecer", f"{upv.get('min_creditos_ects', '')} ECTS"],
        ["Pagamento dos créditos reconhecidos", f"{upv.get('pagamento_creditos_reconhecidos_pct', '')}% do valor do crédito"],
        ["Requisito linguístico", upv.get("requisito_linguistico", "")],
        ["Condição de não residente", upv.get("estudante_nao_residente", "")],
        ["Requisito mínimo", upv.get("requisito_minimo", "")],
        ["Contato", campos.get("contato", upv.get("contato", ""))],
        ["Fonte oficial", _link_fonte(upv.get("fonte", ""), upv.get("url", ""))],
    ]
    bloco_upv = _tabela(["Campo", "Valor oficial (2026-2027)"], linhas_upv)

    etapas_upv = upv.get("etapas_solicitacao", []) if isinstance(upv, dict) else []
    bloco_etapas_upv = "\n".join(f"{i}. {e}" for i, e in enumerate(etapas_upv, 1)) if etapas_upv else "_Etapas indisponíveis._"

    docs_ext = upv.get("documentos_estrangeiros", []) if isinstance(upv, dict) else []
    docs_esp = upv.get("documentos_espanha", []) if isinstance(upv, dict) else []
    trad = upv.get("traducao_e_legalizacao", []) if isinstance(upv, dict) else []
    normativa = upv.get("normativa", []) if isinstance(upv, dict) else []
    bloco_docs = "\n".join(
        [f"- {d}" for d in docs_ext]
        + ["", "**Documentos complementares para estudos realizados em Espanha:**"]
        + [f"- {d}" for d in docs_esp]
        + ["", "**Tradução e legalização:**"]
        + [f"- {d}" for d in trad]
    ) if docs_ext else "_Documentos indisponíveis._"

    bloco_normativa = "\n".join(f"- {x}" for x in normativa) if normativa else ""

    linhas_fonte_upv = [
        [_link_fonte(f.get("nome", ""), f.get("url", "")), f.get("observacao", "")]
        for f in fontes_upv
    ]
    bloco_fontes_upv = _tabela(["Fonte oficial consultada", "Observação"], linhas_fonte_upv) if linhas_fonte_upv else ""

    linhas_paises = [
        [
            nome_pais(p.get("pais", "")) if p.get("pais") in NOMES_PAISES else p.get("pais", ""),
            p.get("procedimento", ""),
            p.get("nome_local", ""),
            p.get("quem_pode", ""),
            p.get("requisito_minimo", ""),
            p.get("prazo", ""),
            p.get("taxa", ""),
            p.get("efeito_creditos", ""),
            p.get("visto", ""),
            _link_fonte(p.get("fonte", ""), p.get("url", "")),
        ]
        for p in paises
    ]
    bloco_paises = _tabela(
        [
            "País", "Procedimento", "Nome local", "Quem pode solicitar", "Requisito mínimo",
            "Prazo", "Taxa", "Efeito dos créditos", "Visto", "Fonte",
        ],
        linhas_paises,
    ) if linhas_paises else "_Sem procedimentos mapeados._"

    bloco_etapas = "\n".join(f"{i}. {_linkificar_itens(e)}" for i, e in enumerate(etapas, 1)) if etapas else "_Etapas indisponíveis._"
    bloco_checklist = "\n".join(f"- {_linkificar_itens(c)}" for c in checklist) if checklist else "_Checklist indisponível._"

    linhas_fonte_paises = [
        [f.get("fonte", ""), _link_fonte(f.get("fonte", ""), f.get("url", ""))]
        for f in fontes_paises
    ]
    bloco_fontes_paises = _tabela(["Fonte", "Link"], linhas_fonte_paises) if linhas_fonte_paises else ""

    return f"""### {t1}

A Universitat Politècnica de València publica documento oficial próprio para quem quer mudar de universidade ou de estudos e continuar a graduação, com prazos, taxas e exigências do curso 2026-2027. Os valores abaixo foram extraídos diretamente do PDF oficial do Servicio de Estudiantes.

{bloco_upv}

**Etapas da solicitação na UPV:**

{bloco_etapas_upv}

**Documentação para estudantes de universidades estrangeiras:**

{bloco_docs}

{bloco_normativa}

{bloco_fontes_upv}

### {t2}

Procedimentos de transferência de curso e de mudança de universidade mapeados em portais oficiais. Cada linha indica o que a legislação nacional exige, o prazo, a taxa e o efeito sobre os créditos já cursados.

{bloco_paises}

### {t3}

Sequência geral aplicável a qualquer país, seguida do checklist de documentos que costuma ser exigido.

{bloco_etapas}

**Checklist de documentos:**

{bloco_checklist}

{bloco_fontes_paises}

### {t4_cal}

A tabela abaixo indica quando abrem as candidaturas de transferência, mudança de universidade e reconhecimento de créditos em cada país, com o prazo típico e o mês de início das aulas. Os meses são recorrentes a cada ano letivo, sempre com confirmação no calendário acadêmico da instituição de destino.

{bloco_cal_transf}"""


def _secao_ingresso_graduados(ingresso: dict, univ: dict, num_capitulo: int = 10) -> str:
    n = num_capitulo
    t1 = TITULOS_SUBSECOES[f"{n}.1"]
    t2 = TITULOS_SUBSECOES[f"{n}.2"]
    t3 = TITULOS_SUBSECOES[f"{n}.3"]
    t4_cal = TITULOS_SUBSECOES[f"{n}.4"]
    t5_mes = TITULOS_SUBSECOES[f"{n}.5"]
    calendario = univ.get("calendario_editais", []) if isinstance(univ, dict) else []
    mes_a_mes = univ.get("mes_a_mes", []) if isinstance(univ, dict) else []
    termos_ingresso = ("estrangeiro", "graduado", "ingresso", "visto", "licenciatura", "gradua", "mestrado", "conversão", "pre-master", "pós-gradua", "chevening", "parcoursup", "mon master", "ucas", "cao", "universitaly", "quota", "numerus", "optagelse", "admissão", "admitere", "upisi", "candidatura conjunta", "stipendium", "daad", "eiffel", "fct", "erasmus mundus", "skłodowska")
    linhas_cal_ing = [
        [
            nome_pais(c.get("pais", "")) if c.get("pais") in NOMES_PAISES else c.get("pais", ""),
            c.get("rota", ""),
            c.get("quando_abre", ""),
            c.get("prazo_tipico", ""),
            c.get("inicio_aulas", ""),
            _link_fonte(c.get("fonte", ""), c.get("url", "")),
        ]
        for c in calendario
        if any(p in (c.get("rota", "").lower() + " " + c.get("quando_abre", "").lower()) for p in termos_ingresso)
    ]
    bloco_cal_ing = _tabela(
        ["País", "Rota de ingresso", "Quando abrem as candidaturas", "Prazo típico", "Início das aulas", "Fonte"],
        linhas_cal_ing,
    ) if linhas_cal_ing else "_Nenhum prazo mapeado nesta edição._"
    linhas_mes = []
    for m in mes_a_mes:
        eventos = m.get("eventos", [])
        if isinstance(eventos, str):
            eventos = [{"evento": eventos}]
        for e in eventos:
            linhas_mes.append(
                [
                    m.get("mes", ""),
                    e.get("evento", ""),
                    e.get("prazo", ""),
                    _link_fonte(e.get("onde", ""), e.get("url", "")),
                    e.get("acao", ""),
                ]
            )
    bloco_mes = _tabela(["Mês", "O que abre", "Prazo oficial", "Onde se candidatar (link HTTP 200)", "O que fazer"], linhas_mes) if linhas_mes else "_Calendário indisponível._"
    rotas = ingresso.get("rotas_conversao", []) if isinstance(ingresso, dict) else []
    universidades = _ordenar_por_taxa(_filtrar_gratuitas(ingresso.get("universidades", []) if isinstance(ingresso, dict) else [], "mensalidade"), "mensalidade")
    etapas = ingresso.get("etapas", []) if isinstance(ingresso, dict) else []
    portais = _so_200(ingresso.get("portais_testados", []) if isinstance(ingresso, dict) else [])

    linhas_rotas = [
        [
            r.get("rota", ""),
            r.get("como_funciona", ""),
            r.get("exemplos", ""),
            r.get("duracao", ""),
            r.get("visto", ""),
            _link_fonte(r.get("fonte", ""), r.get("url", "")),
        ]
        for r in rotas
    ]
    bloco_rotas = _tabela(
        ["Rota de conversão", "Como funciona", "Exemplos de destino", "Duração", "Visto", "Fonte"],
        linhas_rotas,
    ) if linhas_rotas else "_Sem rotas mapeadas._"

    linhas_univ = [
        [
            nome_pais(u.get("pais", "")) if u.get("pais") in NOMES_PAISES else u.get("pais", ""),
            u.get("universidade", ""),
            u.get("programa", ""),
            u.get("programa_pt", ""),
            u.get("nivel", ""),
            u.get("area_origem_aceita", ""),
            u.get("condicao_ingresso", ""),
            u.get("prazo", ""),
            u.get("idioma", ""),
            u.get("mensalidade", ""),
            _rotulo_taxa(u.get("mensalidade", "")),
            u.get("visto_estudante", ""),
            _link_fonte(u.get("fonte", ""), u.get("url", "")),
        ]
        for u in universidades
    ]
    bloco_univ = _tabela(
        [
            "País", "Universidade", "Programa (original)", "Programa em português", "Nível", "Área de origem aceita",
            "Condição de ingresso", "Prazo", "Idioma", "Mensalidade", "Classificação da taxa", "Visto de estudante", "Fonte",
        ],
        linhas_univ,
    ) if linhas_univ else "_Sem universidades mapeadas._"

    bloco_etapas = "\n".join(f"{i}. {_linkificar_itens(e)}" for i, e in enumerate(etapas, 1)) if etapas else "_Etapas indisponíveis._"

    linhas_portais = [
        [p.get("portal", ""), _link_fonte(p.get("portal", ""), p.get("url", ""))]
        for p in portais
    ]
    bloco_portais = _tabela(["Portal de admissão", "Link"], linhas_portais) if linhas_portais else ""

    return f"""### {t1}

Rotas pelas quais um graduado de uma área entra em um curso de outra área, com o visto de estudante correspondente. São as opções mais usadas por quem já tem diploma e quer mudar de campo sem refazer a graduação inteira.

{bloco_rotas}

### {t2}

Universidades que aceitam explicitamente graduados de outras áreas, com a condição de ingresso, o prazo, o idioma do curso e o visto de estudante correspondente. Critério desta edição: apenas instituições sem propina (com contribuição administrativa) ou com taxa única de processo; as que cobram propina anual ou mensalidade ficam de fora. A ordem vai das sem propina para as de taxa única, do maior valor para o menor. A coluna Fonte traz o portal oficial de admissão.

{bloco_univ}

### {t3}

Sequência prática para converter a própria formação em uma nova graduação ou mestrado com visto de estudante.

{bloco_etapas}

**Portais de admissão testados nesta edição (resposta HTTP 200):**

{bloco_portais}

### {t4_cal}

A tabela abaixo indica quando abrem as candidaturas de ingresso de graduados, de estudantes estrangeiros e de vistos de estudante em cada país, com o prazo típico e o mês de início das aulas. Os meses são recorrentes a cada ano letivo, sempre com confirmação no calendário da instituição.

{bloco_cal_ing}

### {t5_mes}

Resumo mês a mês do que abre ao longo do ano para estudantes estrangeiros, para que se saiba em que período do ano concentrar as candidaturas.

{bloco_mes}"""


def _secao_carga_horaria(carga: dict, num_capitulo: int = 11) -> str:
    n = num_capitulo
    t1 = TITULOS_SUBSECOES[f"{n}.1"]
    t2 = TITULOS_SUBSECOES[f"{n}.2"]
    t3 = TITULOS_SUBSECOES[f"{n}.3"]
    t4 = TITULOS_SUBSECOES[f"{n}.4"]
    sistemas = carga.get("sistema_creditos", []) if isinstance(carga, dict) else []
    trabalho = carga.get("trabalho_estudante", []) if isinstance(carga, dict) else []
    tipos = carga.get("tipos_vaga", []) if isinstance(carga, dict) else []
    salarios = carga.get("salarios_estudante", []) if isinstance(carga, dict) else []
    portais = _so_200(carga.get("portais_testados", []) if isinstance(carga, dict) else [])
    regra = carga.get("regra_ects", "") if isinstance(carga, dict) else ""

    linhas_sistemas = [
        [
            nome_pais(s.get("pais", "")) if s.get("pais") in NOMES_PAISES else s.get("pais", ""),
            s.get("sistema", ""),
            s.get("unidade", ""),
            s.get("ano_integral", ""),
            s.get("graduacao", ""),
            s.get("mestrado", ""),
            s.get("parcial", ""),
            s.get("carga_horaria_aula", ""),
            _link_fonte(s.get("fonte", ""), s.get("url", "")),
        ]
        for s in sistemas
    ]
    bloco_sistemas = _tabela(
        [
            "País", "Sistema", "Unidade", "Ano integral", "Graduação", "Mestrado",
            "Período parcial", "Carga horária de aula", "Fonte",
        ],
        linhas_sistemas,
    ) if linhas_sistemas else "_Sem sistemas mapeados._"

    linhas_trabalho = [
        [
            nome_pais(t.get("pais", "")) if t.get("pais") in NOMES_PAISES else t.get("pais", ""),
            t.get("limite_horas", ""),
            t.get("ferias", ""),
            t.get("autorizacao", ""),
            t.get("progresso_minimo", ""),
            _link_fonte(t.get("fonte", ""), t.get("url", "")),
        ]
        for t in trabalho
    ]
    bloco_trabalho = _tabela(
        ["País", "Limite de horas", "Férias", "Autorização", "Progresso acadêmico mínimo", "Fonte"],
        linhas_trabalho,
    ) if linhas_trabalho else "_Sem regras mapeadas._"

    linhas_tipos = [
        [t.get("tipo", ""), t.get("onde", ""), t.get("remuneracao", ""), t.get("requisitos", ""), t.get("horas", "")]
        for t in tipos
    ]
    bloco_tipos = _tabela(["Tipo de vaga", "Onde", "Remuneração", "Requisitos", "Horas"], linhas_tipos) if linhas_tipos else "_Sem tipos mapeados._"

    linhas_salarios = [
        [
            nome_pais(s.get("pais", "")) if s.get("pais") in NOMES_PAISES else s.get("pais", ""),
            _fmt_eur(s.get("salario_minimo_mes_eur"), "sem piso nacional"),
            s.get("periodo", ""),
            _fmt_eur(s.get("salario_minimo_hora_eur"), "sem piso nacional"),
            s.get("faixa_hora_trabalho_estudante", ""),
            _fmt_eur(s.get("renda_estimada_15h_semana_eur"), "não aplicável"),
            _link_fonte(s.get("fonte", ""), s.get("url", "")),
        ]
        for s in salarios
    ]
    bloco_salarios = _tabela(
        [
            "País", "Salário mínimo mensal", "Período", "Salário mínimo por hora",
            "Faixa de hora do trabalho de estudante", "Renda estimada com 15 h/semana", "Fonte",
        ],
        linhas_salarios,
    ) if linhas_salarios else "_Sem salários mapeados._"

    linhas_portais = [
        [p.get("portal", ""), _link_fonte(p.get("portal", ""), p.get("url", ""))]
        for p in portais
    ]
    bloco_portais = _tabela(["Portal oficial", "Link"], linhas_portais) if linhas_portais else ""

    return f"""### {t1}

{regra}

{bloco_sistemas}

### {t2}

Limite legal de trabalho durante o curso em cada país, com a exigência de autorização, o período de férias e o progresso acadêmico mínimo mantido para o visto continuar válido.

{bloco_trabalho}

### {t3}

Tipos de vaga mais comuns para estudante, com a remuneração habitual e a carga horária compatível com a rotina de aulas.

{bloco_tipos}

### {t4}

Salário mínimo nacional por hora e renda estimada de quem trabalha 15 horas por semana, o limite mais comum no período letivo. Os valores por hora derivam do salário mínimo oficial do Eurostat.

{bloco_salarios}

**Portais oficiais de trabalho de estudante testados nesta edição (resposta HTTP 200):**

{bloco_portais}"""


def _secao_cursos_stem(cursos: dict, num_capitulo: int = 12) -> str:
    n = num_capitulo
    t1 = TITULOS_SUBSECOES[f"{n}.1"]
    t2 = TITULOS_SUBSECOES[f"{n}.2"]
    t3 = TITULOS_SUBSECOES[f"{n}.3"]
    t4 = TITULOS_SUBSECOES[f"{n}.4"]
    lista = cursos.get("cursos", []) if isinstance(cursos, dict) else []
    rotas = cursos.get("rotas", []) if isinstance(cursos, dict) else []
    requisitos = cursos.get("requisitos", []) if isinstance(cursos, dict) else []
    etapas = cursos.get("etapas", []) if isinstance(cursos, dict) else []
    portais = _so_200(cursos.get("portais_testados", []) if isinstance(cursos, dict) else [])

    graus = [c for c in lista if c.get("tipo") == "Grau"]
    mestrados = [c for c in lista if c.get("tipo") != "Grau"]

    def _linha(c: dict) -> list:
        return [
            c.get("sigla", ""),
            c.get("curso", ""),
            c.get("curso_pt", ""),
            c.get("area", ""),
            c.get("centro", ""),
            c.get("ects", ""),
            c.get("duracao", ""),
            c.get("plazas", ""),
            c.get("nota_corte", ""),
            c.get("preco_credito", ""),
            c.get("idioma", ""),
            _link_fonte("Página oficial", c.get("url", "")),
        ]

    cabecalho = [
        "Sigla", "Curso (original)", "Curso em português", "Área", "Centro", "Carga horária", "Duração",
        "Vagas", "Nota de corte", "Preço por crédito", "Idioma de instrução", "Fonte",
    ]
    bloco_graus = _tabela(cabecalho, [_linha(c) for c in graus]) if graus else "_Sem graus mapeados._"
    bloco_mestrados = _tabela(cabecalho, [_linha(c) for c in mestrados]) if mestrados else "_Sem mestrados mapeados._"

    linhas_rotas = [
        [
            r.get("area", ""),
            r.get("origem", ""),
            r.get("destino", ""),
            r.get("como", ""),
            r.get("requisitos", ""),
            r.get("visto", ""),
            r.get("tempo", ""),
        ]
        for r in rotas
    ]
    bloco_rotas = _tabela(
        ["Área", "Formação de origem", "Curso de destino", "Como funciona", "Requisitos", "Visto", "Prazo"],
        linhas_rotas,
    ) if linhas_rotas else "_Sem rotas mapeadas._"

    bloco_requisitos = "\n".join(f"- {r}" for r in requisitos) if requisitos else "_Requisitos indisponíveis._"
    bloco_etapas = "\n".join(f"{i}. {e}" for i, e in enumerate(etapas, 1)) if etapas else "_Etapas indisponíveis._"

    linhas_portais = [
        [p.get("nome", ""), _link_fonte(p.get("nome", ""), p.get("url", "")), p.get("verificado", "")]
        for p in portais
    ]
    bloco_portais = _tabela(["Fonte oficial", "Link", "Verificado em"], linhas_portais) if linhas_portais else ""

    return f"""### {t1}

Graus oficiais da Universitat Politècnica de València nas áreas de Ciência da Computação e Biotecnologia, com carga horária em ECTS, vagas, nota de corte do último acesso, preço por crédito e idioma de instrução. Todos aceitam graduados de outras áreas mediante reconhecimento de créditos.

{bloco_graus}

### {t2}

Mestrados oficiais da UPV nas duas áreas, com o número de créditos, a duração em meses, as vagas oferecidas no curso 2026-2027 e o preço por crédito para residente e não residente.

{bloco_mestrados}

### {t3}

Rotas de conversão para quem já tem diploma em outra área e quer ingressar em um curso de computação ou biotecnologia, com o visto e o prazo correspondentes.

{bloco_rotas}

### {t4}

**Requisitos da admissão:**

{bloco_requisitos}

**Etapas:**

{bloco_etapas}

{cursos.get("observacao", "")}

**Portais oficiais testados nesta edição (resposta HTTP 200):**

{bloco_portais}"""


def _ficha_curso(campos: list, titulo: str) -> str:
    linhas = [[rotulo, valor] for rotulo, valor in campos if valor]
    if not linhas:
        return f"**{titulo}**"
    return f"**{titulo}**\n\n" + _tabela(["Item", "Detalhe"], linhas)


def _tabela_ano_grade(ano: dict) -> str:
    disciplinas = [
        d
        for d in (ano.get("disciplinas") or [])
        if isinstance(d, dict)
    ]
    if not disciplinas:
        return "_Ano sem disciplinas publicadas._"
    linhas = [
        [d.get("nome", ""), str(d.get("ects", "")), str(d.get("tipo", ""))]
        for d in disciplinas
    ]
    total = sum(d.get("ects", 0) or 0 for d in disciplinas if isinstance(d.get("ects"), int))
    linhas.append([f"Total do {ano.get('ano', '')}º ano", str(total), "ECTS"])
    return _tabela(["Disciplina", "Créditos ECTS", "Tipo"], linhas)


def _bloco_grade_por_curso(anos: list, titulo_curso: str = "") -> str:
    partes = []
    for ano in anos or []:
        partes.append(
            f"**{ano.get('ano', '')}º ano**\n\n" + _tabela_ano_grade(ano)
        )
    if not partes:
        return "_Grade não publicada._"
    return "\n\n".join(partes)


def _secao_grade_upv(curriculos: dict, num_capitulo: int = 12) -> str:
    n = num_capitulo
    t5 = TITULOS_SUBSECOES.get(f"{n}.5", f"{n}.5 Grade curricular dos graus da UPV (Ciência da Computação e Biotecnologia)")
    cursos = curriculos.get("cursos", []) if isinstance(curriculos, dict) else []
    if not cursos:
        return ""
    linhas = [
        [
            c.get("sigla", ""),
            c.get("curso", ""),
            c.get("curso_pt", ""),
            c.get("area", ""),
            c.get("centro", ""),
            f"{c.get('carga_total_ects', '')} ECTS",
            c.get("duracao", ""),
            str(sum(len(a.get("disciplinas", [])) for a in c.get("anos", []))),
            c.get("idioma", ""),
            _link_fonte("Página oficial", c.get("url", "")),
        ]
        for c in cursos
    ]
    bloco_resumo = _tabela(
        ["Sigla", "Curso (original)", "Curso em português", "Área", "Centro", "Carga total", "Duração", "Disciplinas", "Idioma", "Fonte"],
        linhas,
    )

    blocos = []
    for c in cursos:
        ficha = _ficha_curso(
            [
                ("Curso em português", c.get("curso_pt", "")),
                ("Curso original", c.get("curso", "")),
                ("Sigla", c.get("sigla", "")),
                ("Área", c.get("area", "")),
                ("Centro", c.get("centro", "")),
                ("Duração", c.get("duracao", "")),
                ("Carga total", f"{c.get('carga_total_ects', '')} ECTS" if c.get("carga_total_ects") else ""),
                ("Itinerários e menções", c.get("mencao_ou_itinerarios", "")),
                ("Idioma de instrução", c.get("idioma", "")),
                ("Fonte oficial", _link_fonte("Página oficial do plano", c.get("url", ""))),
            ],
            f"Curso {c.get('sigla', '')}",
        )
        blocos.append(ficha + "\n\n" + _bloco_grade_por_curso(c.get("anos", [])))
    if cursos and cursos[0].get("lacunas"):
        blocos.append("**Lacunas declaradas:** " + "; ".join(f"{c.get('sigla', '')}: {c.get('lacunas', '')}" for c in cursos if c.get("lacunas")))

    return f"""### {t5}

Grades curriculares oficiais dos graus da Universitat Politècnica de Valência nas duas áreas, extraídas do plano de estudos publicado para 2026-2027. Cada célula de disciplina traz o nome (no idioma original), os créditos ECTS e o tipo (formação básica, obrigatória ou optativa); o trabalho final de graduação fecha o plano. Todos os cursos totalizam 240 ECTS.

{bloco_resumo}

""" + "\n\n".join(blocos) + "\n"


def _secao_grade_outras(curriculos: dict, num_capitulo: int = 12) -> str:
    n = num_capitulo
    t6 = TITULOS_SUBSECOES.get(f"{n}.6", f"{n}.6 Grade curricular em outras universidades sem propina")
    cursos = curriculos.get("cursos", []) if isinstance(curriculos, dict) else []
    if not cursos:
        return ""
    linhas = [
        [
            nome_pais(c.get("pais", "")) if c.get("pais", "") in NOMES_PAISES else c.get("pais", ""),
            c.get("universidade", ""),
            c.get("curso", ""),
            c.get("curso_pt", ""),
            c.get("area", ""),
            c.get("duracao", ""),
            c.get("carga_total", ""),
            c.get("propina", ""),
            c.get("idioma", ""),
            _link_fonte("Página oficial", c.get("url", "")),
        ]
        for c in cursos
    ]
    bloco_resumo = _tabela(
        ["País", "Universidade", "Curso (original)", "Curso em português", "Área", "Duração", "Carga", "Propina", "Idioma", "Fonte"],
        linhas,
    )

    blocos = []
    for c in cursos:
        ficha = _ficha_curso(
            [
                ("Curso em português", c.get("curso_pt", "")),
                ("Curso original", c.get("curso", "")),
                ("Universidade", f"{c.get('universidade', '')}, {c.get('cidade', '')}, {c.get('pais', '')}".strip(", ") if c.get("cidade") else c.get("universidade", "")),
                ("Nível e duração", f"{c.get('nivel', '')}, {c.get('duracao', '')}".strip(", ")),
                ("Carga total", f"{c.get('carga_total', '')} {c.get('sistema_creditos', 'ECTS')}" if c.get("carga_total") else ""),
                ("Área", c.get("area", "")),
                ("Propina e taxa", c.get("propina", "")),
                ("Classificação da taxa", c.get("classificacao_taxa", "")),
                ("Idioma", c.get("idioma", "")),
                ("Fonte oficial", _link_fonte("Página oficial do plano", c.get("url", ""))),
                ("Lacunas da fonte", c.get("lacunas", "")),
            ],
            f"{c.get('universidade', '')}: {c.get('curso_pt', '') or c.get('curso', '')}",
        )
        blocos.append(ficha + "\n\n" + _bloco_grade_por_curso(c.get("anos", [])))

    return f"""### {t6}

Grades curriculares de cursos correlatos (ciência de dados, informática, inteligência artificial, biotecnologia e ciência e tecnologia de alimentos) em universidades públicas europeias sem propina para estudantes estrangeiros, admitida apenas contribuição administrativa. As listas seguem a nomenclatura original de cada instituição, com os créditos de cada disciplina.

{bloco_resumo}

""" + "\n\n".join(blocos) + "\n"


def _secao_transferencia_universidades(dados: dict, num_capitulo: int = 9) -> str:
    n = num_capitulo
    t5 = TITULOS_SUBSECOES.get(f"{n}.5", f"{n}.5 Processo oficial de transferência em outras universidades")
    universidades = dados.get("universidades", []) if isinstance(dados, dict) else []
    if not universidades:
        return ""
    linhas = [
        [
            nome_pais(u.get("pais", "")) if u.get("pais", "") in NOMES_PAISES else u.get("pais", ""),
            u.get("universidade", ""),
            u.get("cidade", ""),
            u.get("propina", ""),
            u.get("classificacao_taxa", ""),
            u.get("processo_local", ""),
            u.get("custo_processo", ""),
            _link_fonte("Procedimento oficial", u.get("url", "")),
        ]
        for u in universidades
    ]
    bloco_resumo = _tabela(
        ["País", "Universidade", "Cidade", "Propina", "Classificação da taxa", "Processo local", "Taxa do processo", "Fonte"],
        linhas,
    )

    blocos = []
    for u in universidades:
        corpo = [f"**{u.get('universidade', '')} ({nome_pais(u.get('pais', '')) if u.get('pais', '') in NOMES_PAISES else u.get('pais', '')})**:"]
        if u.get("escopo"):
            corpo.append("Escopo: " + u.get("escopo", ""))
        if u.get("etapas"):
            corpo.append("\n".join(f"{i}. {e}" for i, e in enumerate(u.get("etapas", []), 1)))
        if u.get("documentos"):
            corpo.append("Documentos: " + "; ".join(u.get("documentos", [])))
        if u.get("prazos_2026"):
            corpo.append("Prazos: " + "; ".join(u.get("prazos_2026", [])))
        if u.get("reconhecimento_creditos"):
            corpo.append("Reconhecimento de créditos: " + u.get("reconhecimento_creditos", ""))
        if u.get("custo_processo"):
            corpo.append("Taxa do processo: " + u.get("custo_processo", ""))
        if u.get("observacoes"):
            corpo.append("Observações: " + u.get("observacoes", ""))
        if u.get("url_formulario"):
            corpo.append("Formulário de candidatura: " + _link_fonte(u.get("url_formulario", ""), u.get("url_formulario", "")))
        if u.get("lacunas"):
            corpo.append("Lacunas declaradas: " + u.get("lacunas", ""))
        blocos.append("\n\n".join(corpo))

    return f"""### {t5}

O mesmo tratamento dado à UPV no {_li('9.1')} aplicado a outras universidades públicas europeias: procedimento local de mudança de universidade ou de curso, etapas oficiais, documentos, prazos do ano letivo corrente, regra de reconhecimento de créditos e taxa do processo. A coluna de classificação da taxa deixa explícito o regime de cada instituição: sem propina (com contribuição administrativa semestral), taxa anual única de inscrição ou propina pública por crédito; as universidades alemãs, italianas, francesas e espanholas aparecem lado a lado para permitir a comparação direta antes da escolha.

{bloco_resumo}

""" + "\n\n".join(blocos) + "\n"


def _secao_trabalho_remoto(dados: dict, num_capitulo: int = 21) -> str:
    n = num_capitulo
    categorias = dados.get("categorias", {}) if isinstance(dados, dict) else {}
    plataformas = dados.get("plataformas", []) if isinstance(dados, dict) else {}
    plataformas = dados.get("plataformas", []) if isinstance(dados, dict) else []
    cuidados = dados.get("cuidados", []) if isinstance(dados, dict) else []
    if not plataformas:
        return ""

    t1 = TITULOS_SUBSECOES.get(f"{n}.1", f"{n}.1 Microtarefas e tarefas de pesquisa: revisão, análise, tradução e classificação")
    t2 = TITULOS_SUBSECOES.get(f"{n}.2", f"{n}.2 Tradução, transcrição e revisão de textos")
    t3 = TITULOS_SUBSECOES.get(f"{n}.3", f"{n}.3 Freelance de tecnologia da informação em euro, libra e dólar")
    t4 = TITULOS_SUBSECOES.get(f"{n}.4", f"{n}.4 Freelance para biotecnologia, alimentos e ciências")
    t5 = TITULOS_SUBSECOES.get(f"{n}.5", f"{n}.5 Como escolher a plataforma e cuidados")

    def _tabela_categoria(categoria: str) -> str:
        itens = [p for p in plataformas if p.get("categoria") == categoria]
        if not itens:
            return "_Nenhuma plataforma mapeada nesta edição._"
        linhas = [
            [
                p.get("plataforma", ""),
                f"{p.get('pais', '')} ({p.get('sede', '')})" if p.get("sede") else p.get("pais", ""),
                p.get("tarefas", ""),
                p.get("moeda", ""),
                p.get("pagamento", ""),
                p.get("requisitos", ""),
                _link_fonte("Página oficial", p.get("url", "")),
            ]
            for p in itens
        ]
        return _tabela(
            [
                "Plataforma", "País e sede", "Tarefas oferecidas", "Moeda",
                "Forma e periodicidade do pagamento", "Requisitos de entrada", "Fonte",
            ],
            linhas,
        )

    descricao = {
        "microtarefas": "Tarefas curtas e pagas de pesquisa, classificação, análise e tradução, acessíveis sem diploma superior e com cadastro gratuito. São a porta de entrada mais rápida para gerar renda em EUR, GBP ou USD enquanto a rota principal (estudo ou trabalho) se consolida.",
        "textos": "Plataformas de tradução, transcrição e revisão, em que a remuneração acompanha o volume produzido e a qualificação em testes da própria plataforma. Textos técnicos e científicos têm boa demanda.",
        "ti": "Projetos e vagas remotas de tecnologia, com pagamento em euro, libra ou dólar. O idioma e a comprovação de portfólio contam mais que o diploma na maioria dos anúncios.",
        "ciencias": "Plataformas dedicadas a consultoria e projetos científicos, incluindo biotecnologia, dispositivos médicos, saúde e alimentos, em que a formação acadêmica é o diferencial de entrada.",
    }

    blocos = []
    for chave, titulo in (("microtarefas", t1), ("textos", t2), ("ti", t3), ("ciencias", t4)):
        if not any(p.get("categoria") == chave for p in plataformas):
            continue
        blocos.append(f"### {titulo}\n\n{descricao.get(chave, '')}\n\n{_tabela_categoria(chave)}")

    linhas_cuidados = "\n".join(f"- {c}" for c in cuidados) if cuidados else ""
    if linhas_cuidados:
        blocos.append(f"### {t5}\n\n{linhas_cuidados}")

    if not blocos:
        return ""

    return "\n\n".join(blocos) + "\n"


def _secao_baixo_orcamento(dados: dict, num_capitulo: int = 22) -> str:
    n = num_capitulo
    if not isinstance(dados, dict) or not dados:
        return ""
    verificacao = dados.get("verificacao_meios", [])
    alternativas = dados.get("meios_alternativos", [])
    custos = dados.get("custos_fixos", [])
    vida = dados.get("custo_vida", [])
    moradia = dados.get("moradia_alimentacao", [])
    rotas = dados.get("rotas_sem_dinheiro", [])
    economia = dados.get("economia_dia_a_dia", [])
    contingencia = dados.get("contingencia", [])

    t1 = TITULOS_SUBSECOES.get(f"{n}.1", f"{n}.1 Quanto dinheiro o consulado exige para o visto de estudante")
    t2 = TITULOS_SUBSECOES.get(f"{n}.2", f"{n}.2 Comprovar meios sem ter o dinheiro: alternativas aceitas")
    t3 = TITULOS_SUBSECOES.get(f"{n}.3", f"{n}.3 Custos fixos que sobra mesmo em universidade sem propina")
    t4 = TITULOS_SUBSECOES.get(f"{n}.4", f"{n}.4 Moradia, alimentação e transporte baratos")
    t5 = TITULOS_SUBSECOES.get(f"{n}.5", f"{n}.5 Rotas de entrada que não exigem dinheiro e chegam a remunerar")
    t6 = TITULOS_SUBSECOES.get(f"{n}.6", f"{n}.6 Economia no dia a dia")
    t7 = TITULOS_SUBSECOES.get(f"{n}.7", f"{n}.7 Plano de contingência: o que fazer se o dinheiro acabar")

    def _tabela_meios(itens: list, chave_valor: str, rotulo_valor: str) -> str:
        linhas = [
            [
                i.get("pais", ""),
                i.get("item", i.get("opcao", "")),
                i.get(chave_valor, ""),
                i.get("observacao", i.get("como_funciona", "")),
                _link_fonte(i.get("fonte", ""), i.get("url", "")),
            ]
            for i in itens
        ]
        return _tabela(["País", "Item", rotulo_valor, "Observação", "Fonte"], linhas)

    blocos = []

    if verificacao:
        linhas = [
            [
                v.get("pais", ""),
                v.get("regra", ""),
                v.get("detalhe", ""),
                _link_fonte(v.get("fonte", ""), v.get("url", "")),
            ]
            for v in verificacao
        ]
        blocos.append(f"### {t1}\n\nA única regra quantificada localizada em página oficial nesta edição é a da Alemanha. Para os demais países, a exigência aparece no edital do curso e na página do consulado, e o valor deve ser conferido no momento da candidatura.\n\n" + _tabela(["País", "Regra oficial", "Quando é exigida", "Fonte"], linhas))

    if alternativas:
        linhas = [
            [
                a.get("opcao", ""),
                a.get("como_funciona", ""),
                a.get("custo_proprio", ""),
                _link_fonte(a.get("fonte", ""), a.get("url", "")),
            ]
            for a in alternativas
        ]
        blocos.append(f"### {t2}\n\nA página oficial da Universidade de Bonn lista cinco formas de comprovação de meios aceitas. A conta bloqueada é a mais conhecida, mas a garantia bancária e a carta de bolsa exigem muito menos dinheiro próprio.\n\n" + _tabela(["Forma de comprovação", "Como funciona", "Quanto do próprio dinheiro exige", "Fonte"], linhas))

    if custos:
        blocos.append(f"### {t3}\n\nUniversidade sem propina não significa custo zero. Estes são os valores oficiais publicados pelas instituições mapeadas nesta edição.\n\n" + _tabela_meios(custos, "valor", "Valor oficial"))

    if vida or moradia:
        linhas_vida = [
            [v.get("pais", ""), v.get("cidade", ""), v.get("valor", ""), _link_fonte(v.get("fonte", ""), v.get("url", ""))]
            for v in vida
        ]
        linhas_moradia = [
            [m.get("pais", ""), m.get("opcao", ""), m.get("detalhe", ""), _link_fonte("Página oficial", m.get("url", ""))]
            for m in moradia
        ]
        blocos.append(
            f"### {t4}\n\nReferência oficial de custo de vida localizada nesta edição e as reduções publicadas pelas universidades para alojamento, alimentação e transporte.\n\n"
            + _tabela(["País", "Cidade", "Custo de vida oficial", "Fonte"], linhas_vida)
            + "\n\n" + _tabela(["País", "Benefício publicado", "O que a página oficial informa", "Fonte"], linhas_moradia)
        )

    if rotas:
        linhas_rotas = [
            [
                r.get("rota", ""),
                r.get("como_funciona", ""),
                r.get("exigencia", ""),
                r.get("remuneracao", ""),
                _link_fonte(r.get("fonte", ""), r.get("url", "")),
            ]
            for r in rotas
        ]
        blocos.append(f"### {t5}\n\nRotas que resolvem o problema do dinheiro pela própria lógica: a formação profissionalizante alemã remunera desde o início, o au pair troca trabalho por moradia e mesada, o voluntariado europeu cobre despesas básicas e as microtarefas geram renda antes mesmo da partida.\n\n" + _tabela(["Rota", "Como funciona", "Exigência típica", "Remuneração", "Fonte"], linhas_rotas))

    if economia:
        blocos.append(f"### {t6}\n\n" + "\n".join(f"- {e}" for e in economia))

    if contingencia:
        blocos.append(f"### {t7}\n\n" + "\n".join(f"- {c}" for c in contingencia))

    if not blocos:
        return ""
    return "\n\n".join(blocos) + "\n"


def _secao_cursos_gratuitos(dados: dict, num_capitulo: int = 23) -> str:
    n = num_capitulo
    if not isinstance(dados, dict) or not dados:
        return ""
    cursos = dados.get("cursos", [])
    categorias = dados.get("categorias", {})
    roteiro_cc = dados.get("roteiro_ciencia_da_computacao", [])
    roteiro_bio = dados.get("roteiro_biotecnologia", [])
    if not cursos:
        return ""

    t1 = TITULOS_SUBSECOES.get(f"{n}.1", f"{n}.1 Critérios e como usar os cursos")
    t2 = TITULOS_SUBSECOES.get(f"{n}.2", f"{n}.2 Cursos gratuitos")
    t3 = TITULOS_SUBSECOES.get(f"{n}.3", f"{n}.3 Cursos de baixo custo")
    t4 = TITULOS_SUBSECOES.get(f"{n}.4", f"{n}.4 Roteiro de estudo: Ciência da Computação")
    t5 = TITULOS_SUBSECOES.get(f"{n}.5", f"{n}.5 Roteiro de estudo: Biotecnologia")

    def _tabela_categoria(cat: str) -> str:
        itens = [c for c in cursos if c.get("categoria") == cat]
        linhas = [
            [
                c.get("curso", ""),
                c.get("curso_pt", ""),
                c.get("plataforma", ""),
                c.get("custo", ""),
                _exibir(c.get("perfil", ""), PERFIS_EXIBICAO),
                _link_fonte("Página oficial", c.get("url", "")),
            ]
            for c in itens
        ]
        return _tabela(["Curso", "Curso em português", "Plataforma", "Custo", "Perfil", "Link"], linhas)

    secao_baixo_custo = _li(f"{n}.3")
    intro = (
        "Os cursos deste capítulo foram selecionados por três critérios: acesso gratuito ao conteúdo ou certificado de baixo custo, "
        "relevância direta para os dois perfis do relatório (Ciência da Computação e Biotecnologia) e endereço oficial verificado com "
        "resposta HTTP 200 nesta edição. A maioria dos cursos está em inglês, com legendas em português; OpenWHO e a FAO eLearning "
        "Academy também oferecem cursos em francês, espanhol, árabe, chinês e russo. Os certificados gratuitos valem como evidência "
        "de atualização no currículo e na entrevista, mas não substituem diploma; em vagas que exigem certificação formal, os cursos "
        f"de baixo custo (seção {secao_baixo_custo}) cobrem essa lacuna por uma fração do valor de uma pós-graduação."
    )

    blocos = [
        f"### {t1}\n\n{intro}",
        f"### {t2}\n\n{categorias.get('gratuito', '')}\n\n{_tabela_categoria('gratuito')}",
        f"### {t3}\n\n{categorias.get('baixo_custo', '')}\n\n{_tabela_categoria('baixo_custo')}",
        f"### {t4}\n\n" + "\n".join(f"{i}. {p}" for i, p in enumerate(roteiro_cc, 1)),
        f"### {t5}\n\n" + "\n".join(f"{i}. {p}" for i, p in enumerate(roteiro_bio, 1)),
    ]
    return "\n\n".join(blocos) + "\n"


def _secao_plataformas(plataformas, palavras) -> str:
    linhas = [
        [
            p.get("nome", ""),
            f"[Abrir plataforma]({p['url']})" if _link_ok(p.get("url", "")) else (p.get("url", "").replace("https://www.", "").replace("https://", "").rstrip("/") or "não informado"),
            _exibir(p.get("tipo", ""), TIPO_PLATAFORMA),
            "Sim" if p.get("filtro_visto") else "Não",
            ", ".join(_exibir(a, AREAS_EXIBICAO) for a in p.get("areas", [])),
        ]
        for p in plataformas
    ]
    bloco1 = _tabela(["Plataforma", "Acesso", "Tipo", "Filtro de visto", "Áreas"], linhas)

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
    bolsas_pos = carregar_json("bolsas_pos.json")
    empresas = carregar_json("empresas_alvo.json")
    red_flags = carregar_json("red_flags.json")
    checks = carregar_json("verificacoes_recomendadas.json")
    upv = carregar_json("upv_admissao.json") or {}
    transferencia = carregar_json("transferencia_curso.json") or {}
    ingresso = carregar_json("ingresso_graduados.json") or {}
    carga = carregar_json("carga_horaria.json") or {}
    cursos = carregar_json("cursos_stem.json") or {}
    trabalho_remoto = carregar_json("trabalho_remoto.json") or {}
    baixo_orcamento = carregar_json("baixo_orcamento.json") or {}
    cursos_gratuitos = carregar_json("cursos_gratuitos.json") or {}
    univ = carregar_json("universidades_publicas.json") or {}
    curriculos_upv = carregar_json("upv_curriculos.json") or {}
    curriculos_outras = carregar_json("curriculos_outras.json") or {}
    transferencia_univ = carregar_json("transferencia_universidades.json") or {}
    status_links = carregar_json("status_links.json") or {}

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
        "Bolsas de pós-graduação": bolsas_pos.get("programas", []) if isinstance(bolsas_pos, dict) else bolsas_pos,
        "Admissão e transferência na UPV": [upv] if upv else [],
        "Transferência de curso (países)": transferencia.get("paises", []) if isinstance(transferencia, dict) else transferencia,
        "Ingresso de graduados": ingresso.get("universidades", []) if isinstance(ingresso, dict) else ingresso,
        "Carga horária e trabalho de estudante": carga.get("trabalho_estudante", []) if isinstance(carga, dict) else carga,
        "Salários de estudantes": carga.get("salarios_estudante", []) if isinstance(carga, dict) else [],
        "Cursos de computação e biotecnologia": cursos.get("cursos", []) if isinstance(cursos, dict) else cursos,
        "Universidades públicas e calendário de editais": (univ.get("universidades_publicas", []) + univ.get("calendario_editais", []) + univ.get("mes_a_mes", [])) if isinstance(univ, dict) else univ,
        "Grades curriculares": (curriculos_upv.get("cursos", []) + curriculos_outras.get("cursos", [])) if isinstance(curriculos_upv, dict) and isinstance(curriculos_outras, dict) else [],
        "Transferência em outras universidades": transferencia_univ.get("universidades", []) if isinstance(transferencia_univ, dict) else transferencia_univ,
        "Cursos gratuitos e de baixo custo": cursos_gratuitos.get("cursos", []) if isinstance(cursos_gratuitos, dict) else cursos_gratuitos,
        "Empresas-alvo": empresas,
        "Red flags": red_flags,
        "Vagas (base de referência)": vagas_curadas,
    }

    blocos_empresas = "\n".join(
        f"**{e.get('setor', '')}:** {', '.join(e.get('empresas', []))}" for e in empresas
    )

    H = TITULOS_CAPITULOS
    I = TITULOS_SUBSECOES

    corpo = f"""## {H[1]}

### 1.1 Objeto

O presente relatório analisa os requisitos e as possibilidades de obtenção de visto de trabalho na União Europeia para profissionais brasileiros, com análise separada para duas formações distintas: **Ciência da Computação** e **Biotecnologia**. Cada formação é tratada de modo independente, inclusive no {_lc(7)}, que analisa os aspectos da própria formação (curso, diploma, reconhecimento e uso no visto), e no {_lc(8)}, que trata da entrada pela rota acadêmica. Os capítulos {_lc(9)} (transferência de curso), {_lc(10)} (ingresso de graduados de outras áreas), {_lc(11)} (carga horária, trabalho de estudante e salários) e {_lc(12)} (cursos de computação e biotecnologia) detalham as rotas de mudança de curso com visto de estudante.

### 1.2 Metodologia

A análise foi conduzida a partir de dados coletados em **fontes oficiais e APIs públicas**, abrangendo:

- **Eurostat (API oficial da União Europeia)**: salários mínimos nacionais, taxas efetivas de imposto de renda e salários setoriais por atividade econômica;
- **APIs públicas de emprego**: Arbetsförmedlingen (JobSearch), Remote OK, Jobicy, Remotive, Himalayas, Arbeitnow e We Work Remotely;
- **Bases de referência com fontes declaradas**: rotas de visto, tributos por país, plataformas, perfis profissionais, processo do visto, novidades de 2026, rota acadêmica, bolsas de pós-graduação e catálogo de fraudes.
- **Fontes oficiais de universidades e de imigração**: documento de admissão da UPV, catálogos oficiais de cursos, portais de transferência de curso e de trabalho de estudante, utilizados nos capítulos 9 a 12.

A distinção entre dado **coletado online** e **base de referência** está explícita em cada seção, no {_lc(2)} (procedência) e nas colunas de origem das tabelas.

Todos os endereços citados no relatório foram verificados individualmente nesta edição com requisição direta ao site oficial: apenas os que responderam **HTTP 200** permanecem no texto. Portais, universidades e formulários que não devolveram 200 (por bloqueio automatizado, mudança de endereço ou indisponibilidade) foram substituídos por fonte oficial equivalente ou desconsiderados, de modo que nenhum link do documento leva a uma página sem resposta positiva.

### 1.3 Dados coletados e origem

{_secao_resumo_indicadores(vagas_reais, sal_min, taxas, setores, vistos, plataformas, perfis, bolsas_pos, upv, transferencia, ingresso, carga, cursos, univ, curriculos_upv, curriculos_outras, transferencia_univ, status_links, cursos_gratuitos)}

### 1.4 Fontes primárias

- **Eurostat**: API oficial da União Europeia. Disponível em: [https://ec.europa.eu/eurostat](https://ec.europa.eu/eurostat)
- **Arbetsförmedlingen**: Agência pública de emprego da Suécia (JobSearch API). Disponível em: [https://arbetsformedlingen.se](https://arbetsformedlingen.se)
- **Remote OK**: Agregador de vagas remotas (API pública). Disponível em: [https://remoteok.com](https://remoteok.com)
- **Jobicy**: Agregador de vagas remotas (API pública). Disponível em: [https://jobicy.com](https://jobicy.com)
- **Remotive**: Agregador de vagas remotas globais (API pública). Disponível em: [https://remotive.com](https://remotive.com)
- **Himalayas**: Agregador de vagas remotas com filtro por país (API pública). Disponível em: [https://himalayas.app](https://himalayas.app)
- **Arbeitnow**: Vagas de tecnologia na Alemanha (API pública). Disponível em: [https://www.arbeitnow.com](https://www.arbeitnow.com)
- **We Work Remotely**: Vagas remotas de programação (feed RSS). Disponível em: [https://weworkremotely.com](https://weworkremotely.com)
- **Comissão Europeia**: Tributação e Alfândega. Disponível em: [https://taxation-customs.ec.europa.eu](https://taxation-customs.ec.europa.eu)
- **Portais oficiais de bolsas e universidades**: Erasmus Mundus, DAAD, FCT, Campus France, Nuffic e demais listados no {_li('8.6')}
- **Universitat Politècnica de València**: documento de admissão por mudança de universidade ou de estudos e catálogos oficiais de graus e mestrados. Disponível em: [https://www.upv.es/entidades/SESTU/](https://www.upv.es/entidades/SESTU/). Acesso em: {DATA_DOC}.

---

## {H[2]}

A tabela abaixo detalha a origem de cada base utilizada, separando registros **coletados online nesta edição** daqueles oriundos de **base de referência** com fonte declarada.

{_secao_procedencia(dados_procedencia)}

### {I['2.1']}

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
| Remotive | `https://remotive.com/api/remote-jobs` | {contagem_fontes.get('Remotive', 0)} |
| Himalayas | `https://himalayas.app/jobs/api` | {contagem_fontes.get('Himalayas', 0)} |
| Arbeitnow | `https://www.arbeitnow.com/api/job-board-api` | {contagem_fontes.get('Arbeitnow', 0)} |
| We Work Remotely | `https://weworkremotely.com/categories/remote-programming-jobs.rss` | {contagem_fontes.get('We Work Remotely', 0)} |

**Total de vagas reais coletadas: {len(vagas_reais)}**

### 2.2 Limitações declaradas

1. A cobertura de vagas por país é desigual: Portugal e Espanha têm coleta dedicada em portais nacionais (ITJobs.pt e Ticjob.es), Suécia pela agência pública de emprego e demais países pelas APIs públicas do item 2.1; a complementação por país fica na base de referência do {_li('14.3')}.
2. O dataset de salários setoriais do Eurostat (`earn_ses_pub2n`) tem como ano de referência mais recente **2022**, último levantamento publicado do *Structure of Earnings Survey*.
3. Aproximadamente 2% dos registros de vagas obtidos nos portais de listagem não expõem o nome da empresa na página, e 5% não expõem a cidade.
4. Plataformas de busca ampla (Indeed, Adzuna) operam com chave de acesso e ficam fora do escopo desta coleta, que prioriza fontes abertas e verificáveis.
5. Endereços de portais, universidades e formulários foram testados um a um nesta edição; somente os que responderam HTTP 200 permanecem citados, o que reduz a lista de portais em relação a edições anteriores e garante que toda referência do relatório esteja acessível.

---

## {H[3]}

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

Esta subseção concentra os dados referentes ao ano corrente (2026) coletados nesta edição, para deixar claro o quão atual é o relatório.

{_secao_novidades_2026(novidades, num_capitulo=3)}

---

## {H[4]}

### 4.1 Tipos de visto disponíveis

A tabela a seguir apresenta as {len(vistos)} rotas de visto mapeadas a partir de fontes oficiais, com renda mínima, taxa do visto, prazo de análise, prazo para residência permanente e exigência de patrocínio do empregador.

{_secao_vistos(vistos)}

### 4.2 ETIAS (2026)

A **Autorização Europeia de Viagem (ETIAS)**, prevista para vigorar em 2026, será obrigatória para brasileiros em viagens de curta duração ao espaço Schengen. Profissionais portadores de visto de trabalho de longa duração estão dispensados dessa exigência.

### {I['4.3']}

A tabela abaixo reúne as etapas do processo de solicitação do visto de trabalho, obtidas a partir de fontes oficiais (Portal de Imigração da UE, consulados e órgãos nacionais), com o link oficial de cada fonte.

{_secao_processo_visto(processo_visto, num_capitulo=4)}

## {H[5]}

{_secao_perfil("Ciencia da Computacao", perfis, vagas_reais, setores, num_capitulo=5)}

## {H[6]}

{_secao_perfil("Biotecnologia", perfis, vagas_reais, setores, num_capitulo=6)}

## {H[7]}

{_secao_formacoes(formacoes, num_capitulo=7)}

## {H[8]}

Além da entrada direta pelo mercado de trabalho, existe a rota acadêmica: ingressar em um programa de pós-graduação na Europa (muitas vezes com bolsa) e, durante ou após o curso, obter trabalho. O capítulo apresenta universidades com programas em inglês ({_ls('8.1')}), bolsas com valores de referência 2026 ({_ls('8.2')}), regras de trabalho paralelo de estudante por país ({_ls('8.3')}), bolsas de pós-graduação por universidade em toda a Europa ({_ls('8.4')}), as modalidades de dedicação ({_ls('8.5')}), os portais oficiais verificados ({_ls('8.6')}), o processo de candidatura com requisitos ({_ls('8.7')}), a rota pela escola de idiomas com conversão do visto ({_ls('8.8')}) e o catálogo de bolsas financiadas por país ({_ls('8.9')}). Os capítulos seguintes completam a rota acadêmica com a transferência de curso ({_lc(9)}), o ingresso de graduados de outras áreas ({_lc(10)}), a carga horária e o trabalho de estudante ({_lc(11)}) e os cursos de computação e biotecnologia ({_lc(12)}).

{_secao_academico(academico, bolsas_pos, num_capitulo=8)}

{_secao_bolsas_pos(bolsas_pos, univ, num_capitulo=8)}

## {H[9]}

{_secao_transferencia(upv, transferencia, univ, num_capitulo=9)}

{_secao_transferencia_universidades(transferencia_univ, num_capitulo=9)}

## {H[10]}

{_secao_ingresso_graduados(ingresso, univ, num_capitulo=10)}

## {H[11]}

{_secao_carga_horaria(carga, num_capitulo=11)}

## {H[12]}

{_secao_cursos_stem(cursos, num_capitulo=12)}

{_secao_grade_upv(curriculos_upv, num_capitulo=12)}

{_secao_grade_outras(curriculos_outras, num_capitulo=12)}

## {H[13]}

A estrutura tributária determina o salário líquido efetivo do profissional. As taxas efetivas oficiais constam do item 3.2; a tabela abaixo apresenta as faixas legais e regimes especiais por país.

{_secao_impostos(impostos)}

## {H[14]}

### {I['14.1']}

{_secao_votos_por_pais(vagas_reais)}

### {I['14.2']}

{_secao_vagas_online(vagas_reais)}

### {I['14.3']}

Complemento para países sem API pública acessível nesta edição.

{_secao_vagas_curadas(vagas_curadas)}

### {I['14.4']}

Coleção desta edição nos portais de emprego da Alemanha, Portugal, Bélgica e Espanha, com o cargo no idioma original e a tradução para português, o perfil do cargo (técnico e vocacional, nível superior ou intermediário) e a exigência de formação declarada no anúncio. As duas áreas de interesse aparecem primeiro, ordenadas por fonte e país; o link leva ao anúncio no portal de origem.

{_secao_vagas_portais(vagas_html)}

### {I['14.5']}

Seleção das vagas das duas áreas cujo perfil do cargo é técnico ou vocacional (técnico de laboratório, assistente, operador, suporte, trainees e equivalentes) e das vagas que declaram não exigir diploma superior. Estes cargos costumam aceitar formação profissionalizante (Ausbildung na Alemanha, assistentes CTA, BTA, MTA e PTA, ciclos formativos em Portugal e Espanha) em lugar do diploma universitário, o que abre a rota de trabalho sem graduação.

{_secao_vagas_vocacionais([_ for _ in vagas_reais] + vagas_html)}

---

## {H[15]}

### 15.1 Faixas salariais por cargo e área

{_secao_faixas(faixas)}

## {H[16]}

Empresas e instituições de referência para busca direta de vagas por setor, organizadas pelos dois perfis analisados neste relatório. Use os nomes como termo de busca nos portais do {_lc(17)} e nas palavras-chave do {_lc(5)} e do {_lc(6)}.

{blocos_empresas}

## {H[17]}

{_secao_plataformas(plataformas, palavras)}

## {H[18]}

{_secao_golpes(red_flags, checks)}

## {H[19]}

### Fase 0 — Chegar com quase nenhum dinheiro

1. Conferir no {_lc(22)} a comprovação de meios aceita, os custos fixos e as rotas que remuneram desde o início.
2. Escolher a forma mais barata de comprovar meios (garantia bancária ou carta de bolsa em vez de conta bloqueada integral, quando aceita).
3. Começar a render com microtarefas e freelance do {_lc(21)} antes de viajar.
4. Reservar um mês de custo de vida como fundo de emergência e usar as rotas que incluem moradia e alimentação.

### Fase 1 — Preparação (0 a 30 dias)

1. Definir o país-alvo com base nos salários oficiais do {_lc(3)}, no ranking de vagas do {_lc(14)} e no custo de vida do {_lc(22)}.
2. Atualizar o currículo para o padrão europeu, em inglês.
3. Solicitar o reconhecimento ENIC-NARIC dos diplomas.
4. Criar/atualizar perfis no LinkedIn e GitHub (ou ResearchGate para o perfil científico).
5. Matricular-se em pelo menos um curso gratuito do {_lc(23)} e seguir o roteiro de estudo do seu perfil.

### Fase 2 — Busca ativa (30 a 90 dias)

1. Aplicar filtrando vagas com "visa sponsorship" e "EU Blue Card".
2. Cadastrar alertas nas {len(plataformas)} plataformas mapeadas.
3. Monitorar os portais das empresas-alvo do {_lc(16)}.
4. Acompanhar as APIs públicas listadas no {_li('2.1')} para novas publicações.

### Fase 3 — Oferta e visto (90 a 180 dias)

1. Negociar contrato com patrocínio de visto.
2. Reunir a documentação do {_lc(4)}.
3. Protocolar o pedido de visto e acompanhar o prazo indicado (ver etapas no {_li('4.3')}).
4. Planejar a mudança conforme a carga tributária ({_lc(13)}) e os salários do {_lc(15)}.

### Fase 4 — Rota acadêmica e mudança de curso

1. Escolher o curso de destino conferindo a carga horária e os prazos do {_lc(11)} e do {_lc(12)}.
2. Enviar a solicitação de transferência ou de ingresso de graduado dentro do prazo do {_lc(9)} e do {_lc(10)}.
3. Reunir certificado de notas, ementas, carga horária e comprovante de idioma exigido.
4. Solicitar o visto de estudante com a carta de admissão e planejar o limite legal de trabalho durante o curso.

## {H[20]}


EUROSTAT. **Monthly minimum wages - bi-annual data** (`earn_mw_cur`). União Europeia. Disponível em: [https://ec.europa.eu/eurostat/databrowser/view/earn_mw_cur](https://ec.europa.eu/eurostat/databrowser/view/earn_mw_cur). Acesso em: {DATA_DOC}.

EUROSTAT. **Tax rate on labour** (`earn_nt_taxrate`). União Europeia. Disponível em: [https://ec.europa.eu/eurostat/databrowser/view/earn_nt_taxrate](https://ec.europa.eu/eurostat/databrowser/view/earn_nt_taxrate). Acesso em: {DATA_DOC}.

EUROSTAT. **Median hourly earnings by economic activity** (`earn_ses_pub2n`). União Europeia. Disponível em: [https://ec.europa.eu/eurostat/databrowser/view/earn_ses_pub2n](https://ec.europa.eu/eurostat/databrowser/view/earn_ses_pub2n). Acesso em: {DATA_DOC}.

ARBETSFÖRMEDLINGEN. **JobSearch API**. Disponível em: [https://jobsearch.api.jobtechdev.se/search](https://jobsearch.api.jobtechdev.se/search). Acesso em: {DATA_DOC}.

REMOTE OK. **Remote Jobs API**. Disponível em: [https://remoteok.com/api](https://remoteok.com/api). Acesso em: {DATA_DOC}.

JOBICY. **Remote Jobs API**. Disponível em: [https://jobicy.com/api/v2/remote-jobs](https://jobicy.com/api/v2/remote-jobs). Acesso em: {DATA_DOC}.

REMOTIVE. **Remote Jobs API**. Disponível em: [https://remotive.com/api/remote-jobs](https://remotive.com/api/remote-jobs). Acesso em: {DATA_DOC}.

COMISSÃO EUROPEIA. **EURES - Portal Europeu de Mobilidade Laboral**. Disponível em: [https://europa.eu/eures](https://europa.eu/eures). Acesso em: {DATA_DOC}.

STEPSTONE. **StepStone: vagas na Alemanha e na Europa**. Disponível em: [https://www.stepstone.com](https://www.stepstone.com). Acesso em: {DATA_DOC}.

ALMA MATER STUDIORUM - UNIVERSITÀ DI BOLOGNA. **Corso di Laurea in Informatica / in Biotecnologie: piano degli insegnamenti**. Disponível em: [https://corsi.unibo.it](https://corsi.unibo.it). Acesso em: {DATA_DOC}.

UNIVERSIDAD DE GRANADA. **Plan de estudios: Grado en Ingeniería Informática y Grado en Biotecnología**. Disponível em: [https://grados.ugr.es](https://grados.ugr.es). Acesso em: {DATA_DOC}.

RWTH AACHEN. **B.Sc. Informatik: Aufbau und Ablauf (PO 2022)**. Disponível em: [https://sc.informatik.rwth-aachen.de](https://sc.informatik.rwth-aachen.de). Acesso em: {DATA_DOC}.

UNIVERSITÉ PARIS-SACLAY. **Licence Informatique / Licence Sciences de la Vie**. Disponível em: [https://www.universite-paris-saclay.fr](https://www.universite-paris-saclay.fr). Acesso em: {DATA_DOC}.

UNIVERSITAT POLITÈCNICA DE VALÈNCIA. **Admisión por cambio de universidad o de estudios** (`U0985513.pdf`). Servicio de Estudiantes. Disponível em: [https://www.upv.es/entidades/SESTU/ciclos/U0985513.pdf](https://www.upv.es/entidades/SESTU/ciclos/U0985513.pdf). Acesso em: {DATA_DOC}.

UNIVERSITAT POLITÈCNICA DE VALÈNCIA. **Catálogo de grados y másteres**. Disponível em: [https://www.upv.es/courses/grados-es.json](https://www.upv.es/courses/grados-es.json) e [https://www.upv.es/courses/masteres-es.json](https://www.upv.es/courses/masteres-es.json). Acesso em: {DATA_DOC}.

HIMALAYAS. **Jobs API**. Disponível em: [https://himalayas.app/jobs/api](https://himalayas.app/jobs/api). Acesso em: {DATA_DOC}.

ARBEITNOW. **Job Board API**. Disponível em: [https://www.arbeitnow.com/api/job-board-api](https://www.arbeitnow.com/api/job-board-api). Acesso em: {DATA_DOC}.

WE WORK REMOTELY. **Remote Programming Jobs RSS**. Disponível em: [https://weworkremotely.com/categories/remote-programming-jobs.rss](https://weworkremotely.com/categories/remote-programming-jobs.rss). Acesso em: {DATA_DOC}.

HARVARD UNIVERSITY. **CS50x: Introduction to Computer Science**. Disponível em: [https://cs50.harvard.edu/x](https://cs50.harvard.edu/x). Acesso em: {DATA_DOC}.

FREECODECAMP. **Certificações gratuitas**. Disponível em: [https://www.freecodecamp.org](https://www.freecodecamp.org). Acesso em: {DATA_DOC}.

MICROSOFT. **Microsoft Learn: trilhas de treinamento**. Disponível em: [https://learn.microsoft.com/en-us/training](https://learn.microsoft.com/en-us/training). Acesso em: {DATA_DOC}.

ORGANIZAÇÃO MUNDIAL DA SAÚDE. **OpenWHO: cursos de saúde pública**. Disponível em: [https://openwho.org](https://openwho.org). Acesso em: {DATA_DOC}.

ORGANIZAÇÃO DAS NAÇÕES UNIDAS PARA A ALIMENTAÇÃO E A AGRICULTURA. **FAO eLearning Academy**. Disponível em: [https://elearning.fao.org](https://elearning.fao.org). Acesso em: {DATA_DOC}.

---

*As fontes de cada dado estão declaradas nas tabelas, no {_lc(2)} (procedência) e no {_lc(20)} (referências).*

## {H[21]}



Enquanto a rota principal (estudo ou trabalho presencial na Europa) se consolida, existe renda imediata pelo trabalho remoto: microtarefas de revisão, análise, tradução e classificação, além de projetos de freelance nas duas áreas. Todas as plataformas abaixo foram verificadas nesta edição e pagam em euro, libra ou dólar, conforme a moeda declarada na página oficial.

{_secao_trabalho_remoto(trabalho_remoto)}

## {H[22]}

Quase nenhum dinheiro no bolso não impede a rota, mas exige escolher o caminho certo: universidade pública sem propina em cidade de custo médio, comprovação de meios pela forma mais barata aceita, trabalho paralelo dentro do limite legal e uma rota de entrada que remunere desde o início. Este capítulo reúne o que foi verificado em fontes oficiais nesta edição.

{_secao_baixo_orcamento(baixo_orcamento)}

## {H[23]}

Manter o perfil técnico atualizado é a parte da rota que depende menos de dinheiro: a maior parte dos cursos abaixo é gratuita, com certificado sem custo em vários casos, e os certificados de baixo custo ficam muito abaixo do valor de uma pós-graduação. Este capítulo reúne as plataformas verificadas nesta edição e um roteiro de estudo sugerido para cada perfil.

{_secao_cursos_gratuitos(cursos_gratuitos)}"""

    corpo = corpo.replace("—", ":").replace("–", "-")
    corpo = "\n".join(l for l in corpo.split("\n") if l.strip() != "---")
    corpo = re.sub(
        r"(?<!\[)item (\d+\.\d+)",
        lambda m: _li(m.group(1)) if m.group(1) in TITULOS_SUBSECOES else m.group(0),
        corpo,
    )
    corpo = _linkificar_urls(corpo)

    titulos = [t for t in re.findall(r"^#{2,3} (.+)$", corpo, re.M) if re.match(r"^\d+(\.\d+)?[.\s]", t)]
    SUMARIO_TITULOS.clear()
    SUMARIO_TITULOS.extend(titulos)

    md = f"""# RELATÓRIO DE ANÁLISE: VISTO DE TRABALHO NA EUROPA PARA BRASILEIROS

Yago Melo da Costa

Data: {DATA_COMPLETA}
Classificação: Documento técnico de apoio à decisão

{_bloco_sumario(titulos)}

{corpo}"""
    md = md.replace("—", ":").replace("–", "-")
    md = "\n".join(l for l in md.split("\n") if l.strip() != "---")

    ancoras = set(re.findall(r"\]\(#([^)]+)\)", md))
    destinos = {_slug(c) for c in re.findall(r"^#{2,3} (.+)$", md, re.M)}
    faltando = sorted(a for a in ancoras if a not in destinos)
    if faltando:
        print(f"[aviso] ancoras internas sem destino no MD: {faltando}")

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


def _secao_vagas_portais(vagas_html) -> str:
    ordenadas = sorted(
        vagas_html,
        key=lambda v: (
            0 if v.get("area") in ("Ciencia da Computacao", "Biotecnologia", "Interseccao") else 1,
            v.get("fonte", ""),
        ),
    )
    linhas = []
    for v in ordenadas:
        if v.get("area") not in ("Ciencia da Computacao", "Biotecnologia", "Interseccao"):
            continue
        cargo = v.get("cargo", "")
        linhas.append(
            [
                nome_pais(v.get("pais", "")) if v.get("pais", "") in NOMES_PAISES else (v.get("pais") or ""),
                _exibir_cidade(v.get("cidade", "")),
                cargo,
                v.get("cargo_pt") or _traduzir_cargo(cargo),
                _empresa_exibir(v),
                _exibir(v.get("area", ""), AREAS_EXIBICAO),
                _exibir(v.get("perfil_cargo", ""), {"técnico ou vocacional": "Técnico/vocacional", "nível superior": "Nível superior", "intermediário ou não especificado": "Intermediário ou não especificado"}),
                _exibir(v.get("exigencia_formacao", ""), {"superior declarado": "Diploma superior declarado", "sem diploma superior declarado": "Sem diploma declarado", "requisitos não citam diploma": "Requisitos sem citar diploma", "técnica ou experiência profissional": "Técnica ou experiência", "estágio": "Estágio", "indisponível na leitura": "Não analisado", "não informado no anúncio": "Não declarada no anúncio"}),
                v.get("publicacao", "") or "não informada",
                v.get("fonte", ""),
                _link_vaga(v),
            ]
        )
    if not linhas:
        return "_Nenhuma vaga coletada nos portais de emprego nesta edição._"
    return _tabela(
        [
            "País", "Cidade", "Cargo (original)", "Cargo em português", "Empresa",
            "Área", "Perfil do cargo", "Exigência de formação", "Publicação", "Fonte", "Link",
        ],
        linhas,
    )


def _secao_vagas_vocacionais(vagas_todas) -> str:
    alvo = [
        v
        for v in vagas_todas
        if v.get("area") in ("Ciencia da Computacao", "Biotecnologia", "Interseccao")
        and (
            v.get("perfil_cargo") == "técnico ou vocacional"
            or v.get("exigencia_formacao") == "sem diploma superior declarado"
        )
    ]
    if not alvo:
        return "_Nenhuma vaga de perfil técnico localizada nesta edição._"
    linhas = []
    for v in alvo:
        cargo = v.get("cargo", "")
        linhas.append(
            [
                nome_pais(v.get("pais", "")) if v.get("pais", "") in NOMES_PAISES else (v.get("pais") or "Remoto"),
                _exibir_cidade(v.get("cidade", "")),
                cargo,
                v.get("cargo_pt") or _traduzir_cargo(cargo),
                _empresa_exibir(v),
                _exibir(v.get("area", ""), AREAS_EXIBICAO),
                _exibir(v.get("exigencia_formacao", ""), {"superior declarado": "Diploma superior declarado", "sem diploma superior declarado": "Sem diploma declarado", "requisitos não citam diploma": "Requisitos sem citar diploma", "técnica ou experiência profissional": "Técnica ou experiência", "estágio": "Estágio", "indisponível na leitura": "Não analisado", "não informado no anúncio": "Não declarada no anúncio"}),
                v.get("fonte", ""),
                _link_vaga(v),
            ]
        )
    return _tabela(
        [
            "País", "Cidade", "Cargo (original)", "Cargo em português", "Empresa",
            "Área", "Exigência de formação", "Fonte", "Link",
        ],
        linhas,
    )


def _secao_vagas_curadas(vagas_curadas) -> str:
    if not vagas_curadas:
        return "_Base de referência vazia._"
    linhas = [
        [
            nome_pais(v.get("pais", "")),
            _exibir_cidade(v.get("cidade", "")),
            v.get("cargo", ""),
            _traduzir_cargo(v.get("cargo", "")),
            v.get("empresa", ""),
            _exibir(v.get("area", ""), AREAS_EXIBICAO),
            _exibir(v.get("modalidade", ""), MODALIDADE_EXIBICAO),
        ]
        for v in vagas_curadas
    ]
    return _tabela(["País", "Cidade", "Cargo", "Cargo em português", "Empresa", "Área", "Modalidade"], linhas)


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
    resultado = gerar_com_paginacao()
    print(f"Relatório gerado -> {resultado['md']}")
    print(f"Relatório gerado -> {resultado['docx']}")
    print(f"Sumário com páginas: {os.path.join(RAW_DIR, 'paginas_sumario.json')}")
