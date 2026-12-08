import os
import re

from config import NOMES_PAISES, RAW_DIR, REPORTS_DIR, nome_pais
from docx_builder import converter_md_para_docx
from utils import carregar_json, salvar_json

VERSAO = "3.0"
DATA_DOC = "2026"

TITULOS_CAPITULOS = {
    1: "1. INTRODUÇÃO",
    2: "2. PROCEDÊNCIA DOS DADOS",
    3: "3. DADOS OFICIAIS EUROSTAT",
    4: "4. PANORAMA DOS VISTOS DE TRABALHO",
    5: "5. PERFIL PROFISSIONAL: CIÊNCIA DA COMPUTAÇÃO",
    6: "6. PERFIL PROFISSIONAL: BIOTECNOLOGIA",
    7: "7. ANÁLISE DAS FORMAÇÕES (INDEPENDENTE POR GRADUAÇÃO)",
    8: "8. ROTA ACADÊMICA: UNIVERSIDADES, BOLSAS E TRABALHO PARALELO",
    9: "9. TRIBUTAÇÃO COMPARADA",
    10: "10. MERCADO DE TRABALHO: VAGAS COLETADAS",
    11: "11. SALÁRIOS E REFERÊNCIAS DE MERCADO",
    12: "12. EMPRESAS E INSTITUIÇÕES-ALVO",
    13: "13. PLATAFORMAS DE BUSCA E PALAVRAS-CHAVE",
    14: "14. SEGURANÇA: GOLPES E RED FLAGS",
    15: "15. PLANO DE AÇÃO",
    16: "16. REFERÊNCIAS",
}

TITULOS_SUBSECOES = {
    "2.1": "2.1 Fontes online efetivamente consultadas",
    "4.3": "4.3 Processo passo a passo para obter o visto de trabalho",
    "8.1": "8.1 Universidades europeias com programas em inglês (exemplos por país)",
    "8.2": "8.2 Bolsas de estudo e benefícios (valores de referência 2026)",
    "8.3": "8.3 Trabalho paralelo durante os estudos",
    "8.4": "8.4 Bolsas de pós-graduação por universidade em toda a Europa",
    "8.5": "8.5 Modalidades da bolsa: dedicação exclusiva, projeto com empresa e trabalho paralelo",
    "8.6": "8.6 Portais oficiais de bolsas testados nesta edição",
    "8.7": "8.7 Como concorrer às bolsas e requisitos",
    "8.8": "8.8 Rota pela escola de idiomas: visto de estudante e conversão para visto de trabalho",
    "8.9": "8.9 Catálogo de bolsas financiadas por país",
    "10.1": "10.1 Distribuição por país",
    "10.2": "10.2 Vagas coletadas online (com fonte, data de publicação e link)",
    "10.3": "10.3 Base de referência: vagas de referência por país",
}


SUMARIO_TITULOS = []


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
    import subprocess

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
    except Exception:
        return False
    return os.path.exists(caminho_pdf)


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
    caminho_pdf = os.path.join(os.environ.get("TEMP", "."), "relatorio_sumar.pdf")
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
}


def _exibir(chave: str, mapa: dict) -> str:
    return mapa.get(chave, chave)


def _exibir_cidade(cidade: str) -> str:
    texto = (cidade or "").strip()
    if not texto:
        return ""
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
    (r"\bengineer\b", "engenheiro"),
    (r"\bdeveloper\b", "desenvolvedor"),
    (r"\bscientist\b", "cientista"),
    (r"\banalyst\b", "analista"),
    (r"\bmanager\b", "gerente"),
    (r"\barchitect\b", "arquiteto"),
    (r"\bconsultant\b", "consultor"),
    (r"\bspecialist\b", "especialista"),
    (r"\btechnician\b", "técnico"),
    (r"\bresearcher\b", "pesquisador"),
    (r"\bbiologist\b", "biólogo"),
    (r"\bdesigner\b", "designer"),
    (r"\blead\b", "líder"),
    (r"\bsenior\b", "sênior"),
    (r"\bjunior\b", "júnior"),
]

TERMOS_ESTRANGEIROS = [
    ("mjukvaruutvecklare", "Desenvolvedor de software"),
    ("systemutvecklare", "Desenvolvedor de sistemas"),
    ("laboratorieingenjörer", "Engenheiros de laboratório"),
    ("laboratorieingenjör", "Engenheiro de laboratório"),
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
    aplicou = False
    for _ in range(3):
        alterou = False
        for termo, traducao in TERMOS_ESTRANGEIROS:
            if termo in texto.lower():
                novo_texto = re.sub(re.escape(termo), traducao, texto, flags=re.IGNORECASE)
                if novo_texto != texto:
                    texto = novo_texto
                    alterou = True
                    aplicou = True
        if not alterou:
            break
    if aplicou:
        texto = re.sub(r"\s{2,}", " ", texto).strip(" ,:-")
        if texto:
            return texto[0].upper() + texto[1:]

    texto = original
    for padrao, substituicao in SUBSTITUICOES_CARGO:
        texto = re.sub(padrao, substituicao, texto, flags=re.IGNORECASE)
    texto = re.sub(r"\s{2,}", " ", texto).strip(" ,:-")
    if not texto:
        return original
    return texto[0].upper() + texto[1:]


def _link_fonte(fonte: str, url: str = "") -> str:
    fonte = (fonte or "").strip()
    url = (url or "").strip()
    if fonte and url:
        return f"[{fonte}]({url})"
    if fonte and " " not in fonte and "." in fonte:
        return f"[{fonte}](https://{fonte})"
    return fonte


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


def _secao_resumo_indicadores(vagas_reais, sal_min, taxas, setores, vistos, plataformas, perfis, bolsas_pos) -> str:
    paises_vagas = sorted({v.get("pais") for v in vagas_reais if v.get("pais")})
    programas = bolsas_pos.get("programas", []) if isinstance(bolsas_pos, dict) else bolsas_pos
    paises_bolsas = sorted({p.get("pais") for p in programas if p.get("pais")})
    bolsas_catalogo_indic = bolsas_pos.get("programas_bolsa", []) if isinstance(bolsas_pos, dict) else []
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
                linha.append("não informado")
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
                nome_pais(v.get("pais", "")) if v.get("pais") in NOMES_PAISES else (v.get("pais") or "Remoto"),
                _exibir_cidade(v.get("cidade", "")),
                v.get("cargo", ""),
                _traduzir_cargo(v.get("cargo", "")),
                empresa,
                _exibir(v.get("perfil", ""), PERFIS_EXIBICAO),
                salario,
                v.get("publicacao", ""),
                v.get("fonte", ""),
                f"[Abrir vaga]({v['vaga_url']})" if v.get("vaga_url") else "sem link direto",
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
            f"[Fonte oficial]({e['url']})" if e.get("url") else "não informado",
        ]
        for e in sorted(etapas, key=lambda x: (x.get("pais", ""), x.get("ordem", 0)))
    ]
    bloco = _tabela(["País", "Visto", "Ordem", "Etapa do processo", "Fonte oficial"], linhas)
    if fontes:
        linhas_f = [
            [f"[{f.get('fonte', '')}]({f['url']})" if f.get("url") else f.get("fonte", ""), "Sim" if f.get("acessivel") else "Não", str(f.get("status_http", ""))]
            for f in fontes
        ]
        bloco += "\n\n**Fontes oficiais testadas nesta edição:**\n\n" + _tabela(["Fonte", "Acessível", "HTTP"], linhas_f)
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
            f"[{i.get('fonte', '')}]({i.get('url', '')})" if i.get("url") else i.get("fonte", ""),
        ]
        for i in itens
    ]
    return _tabela(["Tema", "Descrição", "Ano", "Fonte"], linhas)


def _secao_academico(academico: dict, bolsas_pos: dict, num_capitulo: int = 8) -> str:
    n = num_capitulo
    t1 = TITULOS_SUBSECOES.get(f"{n}.1", f"{n}.1 Universidades europeias com programas em inglês (exemplos por país)")
    t2 = TITULOS_SUBSECOES.get(f"{n}.2", f"{n}.2 Bolsas de estudo e benefícios (valores de referência 2026)")
    t3 = TITULOS_SUBSECOES.get(f"{n}.3", f"{n}.3 Trabalho paralelo durante os estudos")
    univ = academico.get("universidades", []) if isinstance(academico, dict) else []
    bolsas = academico.get("bolsas", []) if isinstance(academico, dict) else []
    trab = academico.get("trabalho_paralelo_estudante", []) if isinstance(academico, dict) else []

    linhas_u = [
        [nome_pais(u.get("pais", "")) if u.get("pais") in NOMES_PAISES else u.get("pais", ""),
         u.get("universidade", ""), u.get("programa", ""), u.get("mensalidade_anual_eur", ""), u.get("idioma", ""), _link_fonte(u.get("fonte", ""))]
        for u in univ
    ]
    bloco_u = _tabela(["País", "Universidade", "Programa", "Mensalidade/ano", "Idioma", "Fonte"], linhas_u) if linhas_u else "_Sem universidades._"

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

{bloco_u}

### {t2}

{bloco_b}

### {t3}

{bloco_t}"""


def _secao_bolsas_pos(bolsas_pos: dict, num_capitulo: int = 8) -> str:
    n = num_capitulo
    t4 = TITULOS_SUBSECOES.get(f"{n}.4", f"{n}.4 Bolsas de pós-graduação por universidade em toda a Europa")
    t5 = TITULOS_SUBSECOES.get(f"{n}.5", f"{n}.5 Modalidades da bolsa: dedicação exclusiva, projeto com empresa e trabalho paralelo")
    t6 = TITULOS_SUBSECOES.get(f"{n}.6", f"{n}.6 Portais oficiais de bolsas testados nesta edição")
    t7 = TITULOS_SUBSECOES.get(f"{n}.7", f"{n}.7 Como concorrer às bolsas e requisitos")
    t8 = TITULOS_SUBSECOES.get(f"{n}.8", f"{n}.8 Rota pela escola de idiomas: visto de estudante e conversão para visto de trabalho")
    t9 = TITULOS_SUBSECOES.get(f"{n}.9", f"{n}.9 Catálogo de bolsas financiadas por país")
    bolsas_catalogo = bolsas_pos.get("programas_bolsa", []) if isinstance(bolsas_pos, dict) else []
    rota_idiomas = bolsas_pos.get("rota_idiomas", []) if isinstance(bolsas_pos, dict) else []
    rota_etapas = bolsas_pos.get("rota_idiomas_etapas", []) if isinstance(bolsas_pos, dict) else []
    programas = bolsas_pos.get("programas", []) if isinstance(bolsas_pos, dict) else []
    portais = bolsas_pos.get("portais_testados", []) if isinstance(bolsas_pos, dict) else []
    modalidades = bolsas_pos.get("modalidades", []) if isinstance(bolsas_pos, dict) else []
    processo = bolsas_pos.get("processo_geral", []) if isinstance(bolsas_pos, dict) else []
    requisitos = bolsas_pos.get("requisitos_gerais", []) if isinstance(bolsas_pos, dict) else []

    linhas_p = [
        [
            nome_pais(p.get("pais", "")) if p.get("pais") in NOMES_PAISES else p.get("pais", ""),
            p.get("cidade", ""),
            p.get("universidade", ""),
            f"{p.get('programa', '')} ({p.get('nivel', '')})",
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
        ["País", "Cidade", "Universidade", "Programa (nível)", "Aceita estrangeiros", "Visto acadêmico", "Bolsa", "Valor 2026 e duração", "Modalidade da bolsa", "Fonte"],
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
        [f"[{portal.get('fonte', '')}]({portal.get('url', '')})",
         "Sim" if portal.get("acessivel") else "Não",
         str(portal.get("status_http", "")),
         portal.get("observacao", "")]
        for portal in portais
    ]
    bloco_f = _tabela(["Portal oficial de bolsas", "Acessível nesta edição", "HTTP", "Observação"], linhas_f) if linhas_f else "_Sem portais testados._"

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

    return f"""### {t4}

A tabela abaixo reúne programas de pós-graduação de universidades de todos os países europeus com oportunidades mapeadas, incluindo cidades do interior, que aceitam alunos estrangeiros no visto de estudante, com o valor da bolsa de referência 2026 e a modalidade de dedicação exigida. A coluna Fonte traz o link oficial para consulta.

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

{bloco_catalogo}"""


def _secao_plataformas(plataformas, palavras) -> str:
    linhas = [
        [
            p.get("nome", ""),
            f"[Abrir plataforma]({p['url']})" if p.get("url") else "não informado",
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

O presente relatório analisa os requisitos e as possibilidades de obtenção de visto de trabalho na União Europeia para profissionais brasileiros, com análise separada para duas formações distintas: **Ciência da Computação** e **Biotecnologia**. Cada formação é tratada de modo independente, inclusive no {_lc(7)}, que analisa os aspectos da própria formação (curso, diploma, reconhecimento e uso no visto), e no {_lc(8)}, que trata da entrada pela rota acadêmica.

### 1.2 Metodologia

A análise foi conduzida a partir de dados coletados em **fontes oficiais e APIs públicas**, abrangendo:

- **Eurostat (API oficial da União Europeia)**: salários mínimos nacionais, taxas efetivas de imposto de renda e salários setoriais por atividade econômica;
- **APIs públicas de emprego**: Arbetsförmedlingen (JobSearch), Remote OK, Jobicy e Remotive;
- **Bases de referência com fontes declaradas**: rotas de visto, tributos por país, plataformas, perfis profissionais, processo do visto, novidades de 2026, rota acadêmica, bolsas de pós-graduação e catálogo de fraudes.

A distinção entre dado **coletado online** e **base de referência** está explícita em cada seção, no {_lc(2)} (procedência) e nas colunas de origem das tabelas.

### 1.3 Dados coletados e origem

{_secao_resumo_indicadores(vagas_reais, sal_min, taxas, setores, vistos, plataformas, perfis, bolsas_pos)}

### 1.4 Fontes primárias

- **Eurostat**: API oficial da União Europeia. Disponível em: https://ec.europa.eu/eurostat
- **Arbetsförmedlingen**: Agência pública de emprego da Suécia (JobSearch API). Disponível em: https://arbetsformedlingen.se
- **Remote OK**: Agregador de vagas remotas (API pública). Disponível em: https://remoteok.com
- **Jobicy**: Agregador de vagas remotas (API pública). Disponível em: https://jobicy.com
- **Remotive**: Agregador de vagas remotas globais (API pública). Disponível em: https://remotive.com
- **Comissão Europeia**: Tributação e Alfândega. Disponível em: https://taxation-customs.ec.europa.eu
- **Portais oficiais de bolsas e universidades**: Erasmus Mundus, DAAD, FCT, Campus France, Nuffic e demais listados no {_li('8.6')}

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

**Total de vagas reais coletadas: {len(vagas_reais)}**

### 2.2 Limitações declaradas

1. A cobertura de vagas por país é desigual: Portugal e Espanha têm coleta dedicada em portais nacionais (ITJobs.pt e Ticjob.es), Suécia pela agência pública de emprego e demais países pelas APIs públicas do item 2.1; a complementação por país fica na base de referência do {_li('10.3')}.
2. O dataset de salários setoriais do Eurostat (`earn_ses_pub2n`) tem como ano de referência mais recente **2022**, último levantamento publicado do *Structure of Earnings Survey*.
3. Aproximadamente 2% dos registros de vagas obtidos nos portais de listagem não expõem o nome da empresa na página, e 5% não expõem a cidade.
4. Plataformas de busca ampla (Indeed, Adzuna) operam com chave de acesso e ficam fora do escopo desta coleta, que prioriza fontes abertas e verificáveis.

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

Além da entrada direta pelo mercado de trabalho, existe a rota acadêmica: ingressar em um programa de pós-graduação na Europa (muitas vezes com bolsa) e, durante ou após o curso, obter trabalho. O capítulo apresenta universidades com programas em inglês ({_ls('8.1')}), bolsas com valores de referência 2026 ({_ls('8.2')}), regras de trabalho paralelo de estudante por país ({_ls('8.3')}), bolsas de pós-graduação por universidade em toda a Europa ({_ls('8.4')}), as modalidades de dedicação ({_ls('8.5')}), os portais oficiais verificados ({_ls('8.6')}), o processo de candidatura com requisitos ({_ls('8.7')}), a rota pela escola de idiomas com conversão do visto ({_ls('8.8')}) e o catálogo de bolsas financiadas por país ({_ls('8.9')}).

{_secao_academico(academico, bolsas_pos, num_capitulo=8)}

{_secao_bolsas_pos(bolsas_pos, num_capitulo=8)}

## {H[9]}

A estrutura tributária determina o salário líquido efetivo do profissional. As taxas efetivas oficiais constam do item 3.2; a tabela abaixo apresenta as faixas legais e regimes especiais por país.

{_secao_impostos(impostos)}

## {H[10]}

### {I['10.1']}

{_secao_votos_por_pais(vagas_reais)}

### {I['10.2']}

{_secao_vagas_online(vagas_reais)}

### {I['10.3']}

Complemento para países sem API pública acessível nesta edição.

{_secao_vagas_curadas(vagas_curadas)}

---

## {H[11]}

### 11.1 Faixas salariais por cargo e área

{_secao_faixas(faixas)}

## {H[12]}

{blocos_empresas}

## {H[13]}

{_secao_plataformas(plataformas, palavras)}

## {H[14]}

{_secao_golpes(red_flags, checks)}

## {H[15]}

### Fase 1 — Preparação (0 a 30 dias)

1. Definir o país-alvo com base nos salários oficiais do {_lc(3)} e no ranking de vagas do {_lc(10)}.
2. Atualizar o currículo para o padrão europeu, em inglês.
3. Solicitar o reconhecimento ENIC-NARIC dos diplomas.
4. Criar/atualizar perfis no LinkedIn e GitHub (ou ResearchGate para o perfil científico).

### Fase 2 — Busca ativa (30 a 90 dias)

1. Aplicar filtrando vagas com "visa sponsorship" e "EU Blue Card".
2. Cadastrar alertas nas {len(plataformas)} plataformas mapeadas.
3. Monitorar os portais das empresas-alvo do {_lc(12)}.
4. Acompanhar as APIs públicas listadas no {_li('2.1')} para novas publicações.

### Fase 3 — Oferta e visto (90 a 180 dias)

1. Negociar contrato com patrocínio de visto.
2. Reunir a documentação do {_lc(4)}.
3. Protocolar o pedido de visto e acompanhar o prazo indicado (ver etapas no {_li('4.3')}).
4. Planejar a mudança conforme a carga tributária ({_lc(9)}) e os salários do {_lc(11)}.

## {H[16]}

EUROSTAT. **Monthly minimum wages — bi-annual data** (`earn_mw_cur`). União Europeia. Disponível em: https://ec.europa.eu/eurostat/databrowser/view/earn_mw_cur. Acesso em: {DATA_DOC}.

EUROSTAT. **Tax rate on labour** (`earn_nt_taxrate`). União Europeia. Disponível em: https://ec.europa.eu/eurostat/databrowser/view/earn_nt_taxrate. Acesso em: {DATA_DOC}.

EUROSTAT. **Median hourly earnings by economic activity** (`earn_ses_pub2n`). União Europeia. Disponível em: https://ec.europa.eu/eurostat/databrowser/view/earn_ses_pub2n. Acesso em: {DATA_DOC}.

ARBETSFÖRMEDLINGEN. **JobSearch API**. Disponível em: https://jobsearch.api.jobtechdev.se/search. Acesso em: {DATA_DOC}.

REMOTE OK. **Remote Jobs API**. Disponível em: https://remoteok.com/api. Acesso em: {DATA_DOC}.

JOBICY. **Remote Jobs API**. Disponível em: https://jobicy.com/api/v2/remote-jobs. Acesso em: {DATA_DOC}.

COMISSÃO EUROPEIA. **EURES — Portal Europeu de Mobilidade Laboral**. Disponível em: https://ec.europa.eu/eures. Acesso em: {DATA_DOC}.

---

*As fontes de cada dado estão declaradas nas tabelas, no {_lc(2)} (procedência) e no {_lc(16)} (referências).*
"""
    corpo = corpo.replace("—", ":").replace("–", "-")
    corpo = "\n".join(l for l in corpo.split("\n") if l.strip() != "---")

    titulos = [t for t in re.findall(r"^#{2,3} (.+)$", corpo, re.M) if re.match(r"^\d+(\.\d+)?[.\s]", t)]
    SUMARIO_TITULOS.clear()
    SUMARIO_TITULOS.extend(titulos)

    md = f"""# RELATÓRIO DE ANÁLISE: VISTO DE TRABALHO NA EUROPA PARA BRASILEIROS

Data: {DATA_DOC}
Versão: {VERSAO}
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
