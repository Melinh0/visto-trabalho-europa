import time

from config import FONTES
from utils import salvar_json, buscar_url, imprimir_resumo

EURES_BASE = FONTES["eures"]

VAGAS_CURADAS = {
    "PT": [
        {"cargo": "Senior Software Engineer", "empresa": "Farfetch", "cidade": "Porto", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Data Scientist", "empresa": "Feedzai", "cidade": "Lisboa", "area": "Dados", "remoto": "presencial"},
        {"cargo": "DevOps Engineer", "empresa": "Talkdesk", "cidade": "Lisboa", "area": "Infraestrutura", "remoto": "remoto"},
        {"cargo": "Machine Learning Engineer", "empresa": "Critical Software", "cidade": "Coimbra", "area": "IA", "remoto": "hibrido"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "Lactogal", "cidade": "Porto", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Microbiologia)", "empresa": "Competro", "cidade": "Lisboa", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Engenheiro de Processos de Alimentos", "empresa": "Sumol+Compal", "cidade": "Alcochete", "area": "Alimentos", "remoto": "presencial"},
        {"cargo": "Especialista em Segurança Alimentar (HACCP)", "empresa": "Sonae MC", "cidade": "Matosinhos", "area": "Alimentos", "remoto": "hibrido"},
        {"cargo": "Técnico de Laboratório de Microbiologia", "empresa": "Frulact", "cidade": "Maia", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Customer Success Manager", "empresa": "Cloudflare", "cidade": "Lisboa", "area": "Geral", "remoto": "hibrido"},
    ],
    "ES": [
        {"cargo": "Full Stack Developer", "empresa": "Cabify", "cidade": "Madri", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "QA Automation Engineer", "empresa": "Glovo", "cidade": "Barcelona", "area": "Qualidade", "remoto": "remoto"},
        {"cargo": "Platform Engineer", "empresa": "Typeform", "cidade": "Barcelona", "area": "Infraestrutura", "remoto": "remoto"},
        {"cargo": "Engenheiro de Processos de Alimentos", "empresa": "Grupo Siro", "cidade": "Venta de Baños", "area": "Alimentos", "remoto": "presencial"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "Calidad Pascual", "cidade": "Aranda de Duero", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Controle de Qualidade", "empresa": "Hero España", "cidade": "Granollers", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Especialista em Segurança Alimentar", "empresa": "Gallina Blanca", "cidade": "Sant Joan les Fonts", "area": "Alimentos", "remoto": "hibrido"},
        {"cargo": "Technical Writer", "empresa": "Typeform", "cidade": "Barcelona", "area": "Geral", "remoto": "remoto"},
    ],
    "DE": [
        {"cargo": "Backend Engineer", "empresa": "Zalando", "cidade": "Berlim", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Data Engineer", "empresa": "Siemens Healthineers", "cidade": "Erlangen", "area": "Dados", "remoto": "hibrido"},
        {"cargo": "Site Reliability Engineer", "empresa": "SAP", "cidade": "Walldorf", "area": "Infraestrutura", "remoto": "hibrido"},
        {"cargo": "Engenheiro de Bioprocessos (Fermentação)", "empresa": "Hochwald Foods", "cidade": "Thalfang", "area": "Bioprocessos", "remoto": "presencial"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "Dr. Oetker", "cidade": "Bielefeld", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Laboratório)", "empresa": "Müller Group", "cidade": "Aretsried", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Engenheiro de Processos de Alimentos", "empresa": "Südzucker", "cidade": "Mannheim", "area": "Alimentos", "remoto": "hibrido"},
        {"cargo": "HR Business Partner", "empresa": "Siemens", "cidade": "Erlangen", "area": "Geral", "remoto": "hibrido"},
    ],
    "NL": [
        {"cargo": "Senior Java Developer", "empresa": "Adyen", "cidade": "Amesterdão", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Engineering Manager", "empresa": "Picnic", "cidade": "Amesterdão", "area": "Gestao", "remoto": "hibrido"},
        {"cargo": "MedTech Software Engineer", "empresa": "Philips", "cidade": "Eindhoven", "area": "HealthTech", "remoto": "hibrido"},
        {"cargo": "Data Platform Engineer", "empresa": "Booking.com", "cidade": "Amesterdão", "area": "Dados", "remoto": "remoto"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "FrieslandCampina", "cidade": "Amersfoort", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (QC)", "empresa": "Vion Food Group", "cidade": "Boxtel", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Especialista em Segurança Alimentar", "empresa": "Refresco", "cidade": "Roterdã", "area": "Alimentos", "remoto": "hibrido"},
        {"cargo": "Scrum Master", "empresa": "ASML", "cidade": "Eindhoven", "area": "Geral", "remoto": "hibrido"},
    ],
    "IE": [
        {"cargo": "Software Engineer", "empresa": "Stripe", "cidade": "Dublin", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Cybersecurity Analyst", "empresa": "Mastercard", "cidade": "Dublin", "area": "Seguranca", "remoto": "hibrido"},
        {"cargo": "Frontend Engineer", "empresa": "Workhuman", "cidade": "Dublin", "area": "Frontend", "remoto": "remoto"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "Glanbia", "cidade": "Kilkenny", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Ingredientes)", "empresa": "Kerry Group", "cidade": "Tralee", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Engenheiro de Processos de Alimentos", "empresa": "Dairygold", "cidade": "Mitchelstown", "area": "Alimentos", "remoto": "presencial"},
        {"cargo": "Operations Analyst", "empresa": "Stripe", "cidade": "Dublin", "area": "Geral", "remoto": "hibrido"},
    ],
    "FR": [
        {"cargo": "Software Engineer", "empresa": "Sanofi", "cidade": "Paris", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "DevSecOps Engineer", "empresa": "BNP Paribas", "cidade": "Paris", "area": "Seguranca", "remoto": "hibrido"},
        {"cargo": "AI Research Engineer", "empresa": "Owkin", "cidade": "Paris", "area": "IA", "remoto": "hibrido"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "Lactalis", "cidade": "Laval", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Microbiologia)", "empresa": "Bonduelle", "cidade": "Villeneuve-d'Ascq", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Engenheiro de Processos de Alimentos", "empresa": "Savencia Fromage & Dairy", "cidade": "Viroflay", "area": "Alimentos", "remoto": "hibrido"},
        {"cargo": "Sales Development Representative", "empresa": "Doctolib", "cidade": "Paris", "area": "Geral", "remoto": "hibrido"},
    ],
    "AT": [
        {"cargo": "Software Engineer", "empresa": "Bitmovin", "cidade": "Viena", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Cloud Engineer", "empresa": "Dynatrace", "cidade": "Linz", "area": "Infraestrutura", "remoto": "remoto"},
        {"cargo": "Laboratory Analyst (Biotechnology)", "empresa": "Boehringer Ingelheim", "cidade": "Viena", "area": "Laboratorio", "remoto": "presencial"},
        {"cargo": "Engenheiro de Processos de Alimentos", "empresa": "Agrana", "cidade": "Tulln", "area": "Alimentos", "remoto": "presencial"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "Mautner Markhof", "cidade": "Viena", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Bebidas)", "empresa": "Spitz", "cidade": "Attnang-Puchheim", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Financial Analyst", "empresa": "Andritz", "cidade": "Graz", "area": "Geral", "remoto": "hibrido"},
    ],
    "BE": [
        {"cargo": "RegTech Developer", "empresa": "Epidemic", "cidade": "Bruxelas", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Data Engineer", "empresa": "NGDATA", "cidade": "Gante", "area": "Dados", "remoto": "hibrido"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "Puratos", "cidade": "Groot-Bijgaarden", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Padaria)", "empresa": "Lotus Bakeries", "cidade": "Lembeke", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Engenheiro de Processos de Alimentos", "empresa": "Meurens", "cidade": "Aubel", "area": "Alimentos", "remoto": "presencial"},
        {"cargo": "Marketing Manager", "empresa": "Barco", "cidade": "Cortrique", "area": "Geral", "remoto": "hibrido"},
    ],
    "SE": [
        {"cargo": "Backend Engineer", "empresa": "Spotify", "cidade": "Estocolmo", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Cientista de Pesquisa em Alimentos", "empresa": "Lantmännen Research", "cidade": "Upsália", "area": "Pesquisa", "remoto": "presencial"},
        {"cargo": "Site Reliability Engineer", "empresa": "Klarna", "cidade": "Estocolmo", "area": "Infraestrutura", "remoto": "remoto"},
        {"cargo": "Engenheiro de Processos de Alimentos (Bebidas vegetais)", "empresa": "Oatly", "cidade": "Landskrona", "area": "Alimentos", "remoto": "presencial"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "Findus", "cidade": "Bjuv", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Laticínios)", "empresa": "Lantmännen", "cidade": "Estocolmo", "area": "Qualidade", "remoto": "hibrido"},
        {"cargo": "Customer Success Manager", "empresa": "Spotify", "cidade": "Estocolmo", "area": "Geral", "remoto": "remoto"},
    ],
    "DK": [
        {"cargo": "Software Engineer", "empresa": "Lunar", "cidade": "Copenhague", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Microbiologista de Alimentos (Laticínios)", "empresa": "Arla Foods", "cidade": "Viby", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Carne)", "empresa": "Danish Crown", "cidade": "Randers", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Especialista em Fermentação (Cervejaria)", "empresa": "Carlsberg", "cidade": "Copenhague", "area": "Bioprocessos", "remoto": "hibrido"},
        {"cargo": "Technical Writer", "empresa": "Unity", "cidade": "Copenhague", "area": "Geral", "remoto": "remoto"},
    ],
    "FI": [
        {"cargo": "Software Engineer", "empresa": "Reaktor", "cidade": "Helsínquia", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "Valio", "cidade": "Helsínquia", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Panificação)", "empresa": "Fazer", "cidade": "Vantaa", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Engenheiro de Processos de Alimentos", "empresa": "Atria", "cidade": "Seinäjoki", "area": "Alimentos", "remoto": "presencial"},
        {"cargo": "HR Business Partner", "empresa": "Wärtsilä", "cidade": "Helsínquia", "area": "Geral", "remoto": "hibrido"},
    ],
    "IT": [
        {"cargo": "Full Stack Developer", "empresa": "Bending Spoons", "cidade": "Milão", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Data Analyst", "empresa": "Reply", "cidade": "Roma", "area": "Dados", "remoto": "hibrido"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "Parmalat", "cidade": "Collecchio", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Massas)", "empresa": "Barilla", "cidade": "Parma", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Engenheiro de Processos de Alimentos", "empresa": "Granarolo", "cidade": "Bolonha", "area": "Alimentos", "remoto": "hibrido"},
        {"cargo": "Sales Development Representative", "empresa": "Bending Spoons", "cidade": "Milão", "area": "Geral", "remoto": "hibrido"},
    ],
    "GR": [
        {"cargo": "Software Engineer", "empresa": "Beat", "cidade": "Atenas", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Microbiologista de Alimentos (Iogurte)", "empresa": "FAGE", "cidade": "Atenas", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Bebidas)", "empresa": "Kyknos", "cidade": "Tessalônica", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Engenheiro de Processos de Alimentos", "empresa": "Chipita", "cidade": "Atenas", "area": "Alimentos", "remoto": "hibrido"},
        {"cargo": "Customer Success Manager", "empresa": "PeopleCert", "cidade": "Atenas", "area": "Geral", "remoto": "hibrido"},
    ],
    "HR": [
        {"cargo": "Backend Developer", "empresa": "Rimac Technology", "cidade": "Zagreb", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "Zvijezda", "cidade": "Zagreb", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Conservas)", "empresa": "Podravka", "cidade": "Koprivnica", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Engenheiro de Processos de Alimentos", "empresa": "Vindija", "cidade": "Zagreb", "area": "Alimentos", "remoto": "hibrido"},
        {"cargo": "Operations Analyst", "empresa": "Rimac Technology", "cidade": "Zagreb", "area": "Geral", "remoto": "hibrido"},
    ],
    "EE": [
        {"cargo": "Software Engineer", "empresa": "Bolt", "cidade": "Tallinn", "area": "Backend", "remoto": "remoto"},
        {"cargo": "Cloud Engineer", "empresa": "Veriff", "cidade": "Tallinn", "area": "Infraestrutura", "remoto": "hibrido"},
        {"cargo": "Microbiologista de Alimentos (Laticínios)", "empresa": "Tere", "cidade": "Tartu", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Bebidas)", "empresa": "A. Le Coq", "cidade": "Tartu", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Technical Writer", "empresa": "Bolt", "cidade": "Tallinn", "area": "Geral", "remoto": "remoto"},
    ],
    "LV": [
        {"cargo": "Full Stack Developer", "empresa": "Printful", "cidade": "Riga", "area": "Backend", "remoto": "remoto"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "Food Union", "cidade": "Riga", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Sorvete)", "empresa": "Food Union Riga", "cidade": "Riga", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Customer Success Manager", "empresa": "Printful", "cidade": "Riga", "area": "Geral", "remoto": "remoto"},
    ],
    "LT": [
        {"cargo": "Data Engineer", "empresa": "Vinted", "cidade": "Vilnius", "area": "Dados", "remoto": "hibrido"},
        {"cargo": "Backend Developer", "empresa": "Tesonet", "cidade": "Vilnius", "area": "Backend", "remoto": "remoto"},
        {"cargo": "Microbiologista de Alimentos (Laticínios)", "empresa": "Rokiškio sūris", "cidade": "Rokiškis", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Laticínios)", "empresa": "Žemaitijos pieninė", "cidade": "Šiauliai", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Scrum Master", "empresa": "Vinted", "cidade": "Vilnius", "area": "Geral", "remoto": "hibrido"},
    ],
    "UK": [
        {"cargo": "Software Engineer", "empresa": "Revolut", "cidade": "Londres", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Data Scientist", "empresa": "AstraZeneca", "cidade": "Cambridge", "area": "Dados", "remoto": "hibrido"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "Müller UK", "cidade": "Market Drayton", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Laticínios)", "empresa": "Arla UK", "cidade": "Leeds", "area": "Qualidade", "remoto": "hibrido"},
        {"cargo": "Engenheiro de Processos de Alimentos", "empresa": "Greencore", "cidade": "Northampton", "area": "Alimentos", "remoto": "presencial"},
        {"cargo": "Customer Success Manager", "empresa": "Google DeepMind", "cidade": "Londres", "area": "Geral", "remoto": "hibrido"},
    ],
    "CH": [
        {"cargo": "Software Engineer", "empresa": "Google Zurich", "cidade": "Zurique", "area": "Backend", "remoto": "hibrido"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "Emmi", "cidade": "Lucerna", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Biscoitos)", "empresa": "Hero Group", "cidade": "Lenzburg", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Especialista em Chocolate e Cacau", "empresa": "Barry Callebaut", "cidade": "Dübendorf", "area": "Alimentos", "remoto": "presencial"},
        {"cargo": "Operations Analyst", "empresa": "Nestlé", "cidade": "Lausanne", "area": "Geral", "remoto": "hibrido"},
    ],
    "LU": [
        {"cargo": "Software Engineer", "empresa": "Amazon Luxembourg", "cidade": "Luxemburgo", "area": "Backend", "remoto": "presencial"},
        {"cargo": "Microbiologista de Alimentos", "empresa": "Luxlait", "cidade": "Roeser", "area": "Microbiologia", "remoto": "presencial"},
        {"cargo": "Analista de Qualidade (Laticínios)", "empresa": "Groupe Cactus", "cidade": "Bascharage", "area": "Qualidade", "remoto": "presencial"},
        {"cargo": "Financial Analyst", "empresa": "POST Luxembourg", "cidade": "Luxemburgo", "area": "Geral", "remoto": "hibrido"},
    ],
}

AREAS_INTERESSE = {
    "Ciencia da Computacao": ["Backend", "Frontend", "Dados", "IA", "Infraestrutura", "Seguranca", "Qualidade", "Produto", "Gestao", "HealthTech"],
    "Biotecnologia": ["Alimentos", "Microbiologia", "Qualidade", "Bioprocessos", "Pesquisa", "Laboratorio"],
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