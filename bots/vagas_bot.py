import time

from config import FONTES
from utils import salvar_json, buscar_url, imprimir_resumo

EURES_BASE = FONTES["eures"]

VAGAS_CURADAS = {
    "PT": [
        {"cargo": "Senior Software Engineer", "empresa": "Farfetch", "cidade": "Porto", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Data Scientist", "empresa": "Feedzai", "cidade": "Lisboa", "area": "Dados", "remoto": "presencial"},
        {"cargo": "Bioinformatics Analyst", "empresa": "Champalimaud Foundation", "cidade": "Lisboa", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "DevOps Engineer", "empresa": "Talkdesk", "cidade": "Lisboa", "area": "Infraestrutura", "remoto": "remoto"},
        {"cargo": "Machine Learning Engineer", "empresa": "Critical Software", "cidade": "Coimbra", "area": "IA", "remoto": "hibrido"},
    ],
    "ES": [
        {"cargo": "Full Stack Developer", "empresa": "Cabify", "cidade": "Madrid", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "HealthTech Product Engineer", "empresa": "Sanitas", "cidade": "Madrid", "area": "HealthTech", "remoto": "presencial"},
        {"cargo": "QA Automation Engineer", "empresa": "Glovo", "cidade": "Barcelona", "area": "Qualidade", "remoto": "remoto"},
        {"cargo": "Bioinformatician", "empresa": "Institut de Recerca Sant Joan de Déu", "cidade": "Barcelona", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Platform Engineer", "empresa": "Typeform", "cidade": "Barcelona", "area": "Infraestrutura", "remoto": "remoto"},
    ],
    "DE": [
        {"cargo": "Backend Engineer", "empresa": "Zalando", "cidade": "Berlim", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "ML Engineer — Computational Biology", "empresa": "Bayer", "cidade": "Berlim", "area": "IA", "remoto": "presencial"},
        {"cargo": "Data Engineer", "empresa": "Siemens Healthineers", "cidade": "Erlangen", "area": "Dados", "remoto": "hibrido"},
        {"cargo": "Engenheiro de Automação em Biomanufatura", "empresa": "Roche Diagnostics", "cidade": "Mannheim", "area": "Bioprocessos", "remoto": "presencial"},
        {"cargo": "Site Reliability Engineer", "empresa": "SAP", "cidade": "Walldorf", "area": "Infraestrutura", "remoto": "hibrido"},
    ],
    "NL": [
        {"cargo": "Senior Java Developer", "empresa": "Adyen", "cidade": "Amesterdão", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Bioinformatics Scientist", "empresa": "Leiden University Medical Center", "cidade": "Leiden", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Engineering Manager", "empresa": "Picnic", "cidade": "Amesterdão", "area": "Gestao", "remoto": "hibrido"},
        {"cargo": "MedTech Software Engineer", "empresa": "Philips", "cidade": "Eindhoven", "area": "HealthTech", "remoto": "hibrido"},
        {"cargo": "Data Platform Engineer", "empresa": "Booking.com", "cidade": "Amesterdão", "area": "Dados", "remoto": "remoto"},
    ],
    "IE": [
        {"cargo": "Software Engineer", "empresa": "Stripe", "cidade": "Dublin", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Clinical Data Scientist", "empresa": "Medtronic", "cidade": "Galway", "area": "Dados", "remoto": "presencial"},
        {"cargo": "Cybersecurity Analyst", "empresa": "Mastercard", "cidade": "Dublin", "area": "Seguranca", "remoto": "hibrido"},
        {"cargo": "Process Development Scientist", "empresa": "WuXi Biologics", "cidade": "Dundalk", "area": "Bioprocessos", "remoto": "presencial"},
        {"cargo": "Frontend Engineer", "empresa": "Workhuman", "cidade": "Dublin", "area": "Frontend", "remoto": "remoto"},
    ],
    "FR": [
        {"cargo": "Software Engineer", "empresa": "Sanofi", "cidade": "Paris", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Bioinformatics Engineer", "empresa": "Institut Pasteur", "cidade": "Paris", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "DevSecOps Engineer", "empresa": "BNP Paribas", "cidade": "Paris", "area": "Seguranca", "remoto": "hibrido"},
        {"cargo": "AI Research Engineer", "empresa": "Owkin", "cidade": "Paris", "area": "IA", "remoto": "hibrido"},
        {"cargo": "Product Manager HealthTech", "empresa": "Doctolib", "cidade": "Paris", "area": "Produto", "remoto": "hibrido"},
    ],
    "AT": [
        {"cargo": "Software Engineer", "empresa": "Bitmovin", "cidade": "Viena", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Laboratory Analyst (Biotechnology)", "empresa": "Boehringer Ingelheim", "cidade": "Viena", "area": "Laboratorio", "remoto": "presencial"},
        {"cargo": "Cloud Engineer", "empresa": "Dynatrace", "cidade": "Linz", "area": "Infraestrutura", "remoto": "remoto"},
    ],
    "BE": [
        {"cargo": "RegTech Developer", "empresa": "Epidemic", "cidade": "Bruxelas", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Bioinformatics Data Analyst", "empresa": "KU Leuven", "cidade": "Leuven", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Data Engineer", "empresa": "NGDATA", "cidade": "Ghent", "area": "Dados", "remoto": "hibrido"},
    ],
    "SE": [
        {"cargo": "Backend Engineer", "empresa": "Spotify", "cidade": "Estocolmo", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Bioinformatician", "empresa": "SciLifeLab", "cidade": "Uppsala", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Site Reliability Engineer", "empresa": "Klarna", "cidade": "Estocolmo", "area": "Infraestrutura", "remoto": "remoto"},
    ],
    "DK": [
        {"cargo": "Software Engineer", "empresa": "Lunar", "cidade": "Copenhague", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Drug Discovery Data Scientist", "empresa": "Novo Nordisk", "cidade": "Copenhague", "area": "Dados", "remoto": "presencial"},
    ],
    "FI": [
        {"cargo": "Software Engineer", "empresa": "Reaktor", "cidade": "Helsínquia", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Biotech Researcher", "empresa": "VTT Technical Research Centre", "cidade": "Espoo", "area": "Pesquisa", "remoto": "presencial"},
    ],
    "IT": [
        {"cargo": "Full Stack Developer", "empresa": "Bending Spoons", "cidade": "Milão", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Bioinformatics Specialist", "empresa": "Istituto Italiano di Tecnologia", "cidade": "Gênova", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Data Analyst", "empresa": "Reply", "cidade": "Roma", "area": "Dados", "remoto": "hibrido"},
    ],
    "GR": [
        {"cargo": "Software Engineer", "empresa": "Beat", "cidade": "Atenas", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Biotechnology Laboratory Technician", "empresa": "Hellenic Pasteur Institute", "cidade": "Atenas", "area": "Laboratorio", "remoto": "presencial"},
    ],
    "HR": [
        {"cargo": "Backend Developer", "empresa": "Rimac Technology", "cidade": "Zagreb", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Clinical Data Coordinator", "empresa": "University Hospital Centre Zagreb", "cidade": "Zagreb", "area": "Dados", "remoto": "presencial"},
    ],
    "EE": [
        {"cargo": "Software Engineer", "empresa": "Bolt", "cidade": "Tallinn", "area": "Backend", "remoto": "remoto"},
        {"cargo": "Bioinformatics Analyst", "empresa": "University of Tartu", "cidade": "Tartu", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Cloud Engineer", "empresa": "Veriff", "cidade": "Tallinn", "area": "Infraestrutura", "remoto": "hibrido"},
    ],
    "LV": [
        {"cargo": "Full Stack Developer", "empresa": "Printful", "cidade": "Riga", "area": "Backend", "remoto": "remoto"},
        {"cargo": "Genomics Data Analyst", "empresa": "Latvian Biomedical Research Centre", "cidade": "Riga", "area": "Bioinformatica", "remoto": "presencial"},
    ],
    "LT": [
        {"cargo": "Data Engineer", "empresa": "Vinted", "cidade": "Vilnius", "area": "Dados", "remoto": "hibrido"},
        {"cargo": "Biotech Quality Analyst", "empresa": "Thermo Fisher Scientific Lithuania", "cidade": "Vilnius", "area": "Laboratorio", "remoto": "presencial"},
        {"cargo": "Backend Developer", "empresa": "Tesonet", "cidade": "Vilnius", "area": "Backend", "remoto": "remoto"},
    ],
}

VAGAS_CURADAS_EXTRA = {
    "PT": [
        {"cargo": "Research Scientist (Biotecnologia)", "empresa": "Bial", "cidade": "Porto", "area": "Pesquisa", "remoto": "presencial"},
        {"cargo": "Quality Control Analyst", "empresa": "Medinfar", "cidade": "Lisboa", "area": "Laboratorio", "remoto": "presencial"},
        {"cargo": "Customer Success Manager", "empresa": "Cloudflare", "cidade": "Lisboa", "area": "Geral", "remoto": "hibrido"},
        {"cargo": "Technical Writer", "empresa": "Feedzai", "cidade": "Coimbra", "area": "Geral", "remoto": "remoto"},
    ],
    "ES": [
        {"cargo": "Regulatory Affairs Specialist (Biotecnologia)", "empresa": "Grifols", "cidade": "Barcelona", "area": "Pesquisa", "remoto": "presencial"},
        {"cargo": "Process Development Scientist", "empresa": "Esteve", "cidade": "Barcelona", "area": "Bioprocessos", "remoto": "presencial"},
        {"cargo": "Technical Writer", "empresa": "Typeform", "cidade": "Barcelona", "area": "Geral", "remoto": "remoto"},
        {"cargo": "Sales Development Representative", "empresa": "Glovo", "cidade": "Madri", "area": "Geral", "remoto": "hibrido"},
    ],
    "DE": [
        {"cargo": "Process Development Scientist", "empresa": "Merck KGaA", "cidade": "Darmstadt", "area": "Bioprocessos", "remoto": "presencial"},
        {"cargo": "Quality Control Analyst", "empresa": "Boehringer Ingelheim", "cidade": "Ingelheim", "area": "Laboratorio", "remoto": "presencial"},
        {"cargo": "Bioinformatics Engineer", "empresa": "Bayer", "cidade": "Wuppertal", "area": "Bioinformatica", "remoto": "hibrido"},
        {"cargo": "HR Business Partner", "empresa": "Siemens", "cidade": "Erlangen", "area": "Geral", "remoto": "hibrido"},
    ],
    "NL": [
        {"cargo": "Quality Control Analyst", "empresa": "DSM-Firmenich", "cidade": "Delft", "area": "Laboratorio", "remoto": "presencial"},
        {"cargo": "Genomics Scientist", "empresa": "Wageningen University", "cidade": "Wageningen", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Scrum Master", "empresa": "ASML", "cidade": "Eindhoven", "area": "Geral", "remoto": "hibrido"},
        {"cargo": "Operations Analyst", "empresa": "Adyen", "cidade": "Amesterdão", "area": "Geral", "remoto": "hibrido"},
    ],
    "IE": [
        {"cargo": "Genomics Analyst", "empresa": "Fujifilm Diosynth", "cidade": "Cork", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Process Scientist (Biotecnologia)", "empresa": "Pfizer", "cidade": "Dublin", "area": "Bioprocessos", "remoto": "presencial"},
        {"cargo": "Operations Analyst", "empresa": "Stripe", "cidade": "Dublin", "area": "Geral", "remoto": "hibrido"},
        {"cargo": "Customer Success Manager", "empresa": "Workhuman", "cidade": "Dublin", "area": "Geral", "remoto": "remoto"},
    ],
    "FR": [
        {"cargo": "Biotechnology Research Scientist", "empresa": "bioMérieux", "cidade": "Lyon", "area": "Pesquisa", "remoto": "presencial"},
        {"cargo": "Bioinformatics Analyst (Genômica)", "empresa": "Institut Pasteur", "cidade": "Paris", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Sales Development Representative", "empresa": "Doctolib", "cidade": "Paris", "area": "Geral", "remoto": "hibrido"},
        {"cargo": "Marketing Manager HealthTech", "empresa": "Lifen", "cidade": "Nantes", "area": "Geral", "remoto": "hibrido"},
    ],
    "AT": [
        {"cargo": "Bioprocess Engineer", "empresa": "Novartis", "cidade": "Kundl", "area": "Bioprocessos", "remoto": "presencial"},
        {"cargo": "Bioinformatics Analyst", "empresa": "Boehringer Ingelheim RCV", "cidade": "Viena", "area": "Bioinformatica", "remoto": "hibrido"},
        {"cargo": "Financial Analyst", "empresa": "Andritz", "cidade": "Graz", "area": "Geral", "remoto": "hibrido"},
    ],
    "BE": [
        {"cargo": "Clinical Research Associate (Biotecnologia)", "empresa": "UCB", "cidade": "Bruxelas", "area": "Pesquisa", "remoto": "presencial"},
        {"cargo": "Quality Control Analyst", "empresa": "Janssen Pharmaceutica", "cidade": "Beerse", "area": "Laboratorio", "remoto": "presencial"},
        {"cargo": "Marketing Manager", "empresa": "Barco", "cidade": "Cortrique", "area": "Geral", "remoto": "hibrido"},
    ],
    "SE": [
        {"cargo": "Research Scientist (Bioprocessos)", "empresa": "Cytiva", "cidade": "Upsália", "area": "Pesquisa", "remoto": "presencial"},
        {"cargo": "Genomics Data Scientist", "empresa": "SciLifeLab", "cidade": "Upsália", "area": "Dados", "remoto": "presencial"},
        {"cargo": "Customer Success Manager", "empresa": "Spotify", "cidade": "Estocolmo", "area": "Geral", "remoto": "remoto"},
    ],
    "DK": [
        {"cargo": "Laboratory Scientist (Biotecnologia)", "empresa": "Novonesis", "cidade": "Copenhague", "area": "Laboratorio", "remoto": "presencial"},
        {"cargo": "Bioinformatics Scientist", "empresa": "Novo Nordisk", "cidade": "Copenhague", "area": "Bioinformatica", "remoto": "hibrido"},
        {"cargo": "Technical Writer", "empresa": "Unity", "cidade": "Copenhague", "area": "Geral", "remoto": "remoto"},
    ],
    "FI": [
        {"cargo": "Bioinformatics Analyst", "empresa": "VTT Technical Research Centre", "cidade": "Espoo", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Quality Control Analyst", "empresa": "Orion", "cidade": "Espoo", "area": "Laboratorio", "remoto": "presencial"},
        {"cargo": "HR Business Partner", "empresa": "Wärtsilä", "cidade": "Helsínquia", "area": "Geral", "remoto": "hibrido"},
    ],
    "IT": [
        {"cargo": "Process Scientist (Biotecnologia)", "empresa": "Chiesi", "cidade": "Parma", "area": "Bioprocessos", "remoto": "presencial"},
        {"cargo": "Bioinformatics Analyst", "empresa": "Istituto Europeo di Oncologia", "cidade": "Milão", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Sales Development Representative", "empresa": "Bending Spoons", "cidade": "Milão", "area": "Geral", "remoto": "hibrido"},
    ],
    "GR": [
        {"cargo": "Bioinformatics Analyst", "empresa": "Biomedical Research Foundation", "cidade": "Atenas", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Quality Control Analyst", "empresa": "Pharmathen", "cidade": "Atenas", "area": "Laboratorio", "remoto": "presencial"},
        {"cargo": "Customer Success Manager", "empresa": "PeopleCert", "cidade": "Atenas", "area": "Geral", "remoto": "hibrido"},
    ],
    "HR": [
        {"cargo": "Research Scientist (Biotecnologia)", "empresa": "Ruđer Bošković Institute", "cidade": "Zagreb", "area": "Pesquisa", "remoto": "presencial"},
        {"cargo": "Bioinformatics Analyst", "empresa": "University of Zagreb", "cidade": "Zagreb", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Operations Analyst", "empresa": "Rimac Technology", "cidade": "Zagreb", "area": "Geral", "remoto": "hibrido"},
    ],
    "EE": [
        {"cargo": "Genomics Scientist", "empresa": "Estonian Genome Center", "cidade": "Tartu", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Quality Control Analyst", "empresa": "University of Tartu", "cidade": "Tartu", "area": "Laboratorio", "remoto": "presencial"},
        {"cargo": "Technical Writer", "empresa": "Bolt", "cidade": "Tallinn", "area": "Geral", "remoto": "remoto"},
    ],
    "LV": [
        {"cargo": "Quality Control Analyst (Biotecnologia)", "empresa": "Latvian Biomedical Research Centre", "cidade": "Riga", "area": "Laboratorio", "remoto": "presencial"},
        {"cargo": "Bioinformatics Analyst", "empresa": "University of Latvia", "cidade": "Riga", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Customer Success Manager", "empresa": "Printful", "cidade": "Riga", "area": "Geral", "remoto": "remoto"},
    ],
    "LT": [
        {"cargo": "Genomics Analyst", "empresa": "Vilnius University", "cidade": "Vilnius", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Fermentation Scientist (Biotecnologia)", "empresa": "Thermo Fisher Scientific Lithuania", "cidade": "Vilnius", "area": "Bioprocessos", "remoto": "presencial"},
        {"cargo": "Scrum Master", "empresa": "Vinted", "cidade": "Vilnius", "area": "Geral", "remoto": "hibrido"},
    ],
    "UK": [
        {"cargo": "Software Engineer", "empresa": "Revolut", "cidade": "Londres", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Bioinformatics Scientist", "empresa": "Wellcome Sanger Institute", "cidade": "Cambridge", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Data Scientist", "empresa": "AstraZeneca", "cidade": "Cambridge", "area": "Dados", "remoto": "hibrido"},
        {"cargo": "Clinical Trial Data Coordinator", "empresa": "GSK", "cidade": "Londres", "area": "Pesquisa", "remoto": "hibrido"},
        {"cargo": "Customer Success Manager", "empresa": "Google DeepMind", "cidade": "Londres", "area": "Geral", "remoto": "hibrido"},
    ],
    "CH": [
        {"cargo": "Software Engineer", "empresa": "Google Zurich", "cidade": "Zurique", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Bioinformatics Scientist", "empresa": "ETH Zürich", "cidade": "Zurique", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Research Scientist (Biotecnologia)", "empresa": "Roche", "cidade": "Basileia", "area": "Pesquisa", "remoto": "presencial"},
        {"cargo": "Operations Analyst", "empresa": "Nestlé", "cidade": "Lausanne", "area": "Geral", "remoto": "hibrido"},
    ],
    "LU": [
        {"cargo": "Software Engineer", "empresa": "Amazon Luxembourg", "cidade": "Luxemburgo", "area": "Backend", "remoto": "presencial"},
        {"cargo": "Bioinformatics Analyst", "empresa": "Luxembourg Institute of Health", "cidade": "Luxemburgo", "area": "Bioinformatica", "remoto": "presencial"},
        {"cargo": "Financial Analyst", "empresa": "POST Luxembourg", "cidade": "Luxemburgo", "area": "Geral", "remoto": "hibrido"},
    ],
}

for _pais, _lista in VAGAS_CURADAS_EXTRA.items():
    VAGAS_CURADAS.setdefault(_pais, []).extend(_lista)

AREAS_INTERESSE = {
    "Ciencia da Computacao": ["Backend", "Frontend", "Dados", "IA", "Infraestrutura", "Seguranca", "Qualidade", "Produto", "Gestao", "HealthTech"],
    "Biotecnologia": ["Bioinformatica", "Laboratorio", "Bioprocessos", "Pesquisa", "Dados"],
}


def classificar_vaga(area: str) -> dict:
    if area == "Geral":
        return {"area": area, "perfil": "Geral"}
    cs = area in AREAS_INTERESSE["Ciencia da Computacao"]
    bt = area in AREAS_INTERESSE["Biotecnologia"]
    if cs and bt:
        perfil = "Interseccao"
    elif cs:
        perfil = "Ciencia da Computacao"
    elif bt:
        perfil = "Biotecnologia"
    else:
        perfil = "Outros"
    return {"area": area, "perfil": perfil}


def _coletar_eures(pais: str) -> tuple:
    html, ok = buscar_url(
        f"{EURES_BASE}/portal",
        params={"geo": pais, "page": 1},
    )
    if not ok or not html:
        return [], False
    try:
        from bs4 import BeautifulSoup

        soup = BeautifulSoup(html, "lxml")
        cards = soup.select(".job-offer, .search-result-item, article")
        vagas = []
        for card in cards[:20]:
            texto = card.get_text(" ", strip=True)
            vagas.append(
                {
                    "fonte": "EURES",
                    "pais": pais,
                    "trecho": texto[:500],
                    "cargo": "nao classificado",
                }
            )
        return vagas, True
    except Exception:
        return [], False


def coletar_vagas(pais: str, max_results: int = 25) -> list:
    vagas_online, ok = _coletar_eures(pais)
    if ok and vagas_online:
        vagas = vagas_online
        status = "online"
    else:
        vagas = [
            {"fonte": "EURES (base de referência)", "pais": pais, **v}
            for v in VAGAS_CURADAS.get(pais, [])
        ]
        status = "curado"

    resultado = []
    for v in vagas[:max_results]:
        classificacao = classificar_vaga(v.get("area", ""))
        resultado.append(
            {
                "fonte": v.get("fonte", "EURES"),
                "pais": pais,
                "cargo": v.get("cargo", "nao classificado"),
                "empresa": v.get("empresa", "nao informado"),
                "cidade": v.get("cidade", "nao informado"),
                "area": v.get("area", "nao informado"),
                "modalidade": v.get("remoto", "nao informado"),
                **classificacao,
            }
        )

    caminho = salvar_json(f"vagas_{pais.lower()}.json", resultado)
    imprimir_resumo(f"vagas_bot[{pais}]", len(resultado), caminho, status)
    return resultado


def coletar_todos() -> list:
    from config import PAISES_ALVO

    paises = list(PAISES_ALVO) + [p for p in ("UK", "CH", "LU") if p not in PAISES_ALVO]
    todas = []
    for pais in paises:
        todas.extend(coletar_vagas(pais))
        time.sleep(1)
    caminho = salvar_json("vagas_consolidadas.json", todas)
    print(f"[vagas_bot] total consolidado {len(todas)} -> {caminho}")
    return todas


if __name__ == "__main__":
    coletar_todos()