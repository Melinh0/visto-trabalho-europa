import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOTS_DIR = os.path.join(BASE_DIR, "bots")
DATA_DIR = os.path.join(BASE_DIR, "data")
RAW_DIR = os.path.join(DATA_DIR, "raw")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

for _d in (DATA_DIR, RAW_DIR, REPORTS_DIR):
    os.makedirs(_d, exist_ok=True)

TIMEOUT = 30
DATA_REFERENCIA = "2026"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.8",
}

FONTES = {
    "eures": "https://ec.europa.eu/eures",
    "eurostat": "https://ec.europa.eu/eurostat",
    "eurojobs": "https://eurojobs.eu",
    "linkedin": "https://linkedin.com/jobs",
    "indeed": "https://indeed.com",
    "glassdoor": "https://glassdoor.com",
    "stepstone": "https://stepstone.com",
    "nature_jobs": "https://nature.jobs",
    "eures_portal": "https://ec.europa.eu/eures/portal",
    "taxas_nacionais": "https://taxation-customs.ec.europa.eu",
    "eu_blue_card": "https://www.eu-bluecard.com",
}

PAISES_ALVO = [
    "PT", "ES", "DE", "NL", "IE", "FR", "SE", "DK",
    "AT", "BE", "FI", "IT", "GR", "HR", "EE", "LV", "LT",
]

NOMES_PAISES = {
    "PT": "Portugal", "ES": "Espanha", "DE": "Alemanha", "NL": "Países Baixos",
    "IE": "Irlanda", "FR": "França", "SE": "Suécia", "DK": "Dinamarca",
    "GR": "Grécia", "HR": "Croácia", "EE": "Estônia", "AT": "Áustria",
    "BE": "Bélgica", "FI": "Finlândia", "IT": "Itália", "LV": "Letônia",
    "LT": "Lituânia", "CH": "Suíça", "UK": "Reino Unido", "LU": "Luxemburgo",
    "NO": "Noruega", "PL": "Polônia", "CZ": "República Tcheca", "HU": "Hungria",
    "SK": "Eslováquia", "SI": "Eslovênia", "RO": "Romênia", "BG": "Bulgária",
    "RU": "Rússia",
}


def nome_pais(codigo: str) -> str:
    return NOMES_PAISES.get(codigo, codigo)