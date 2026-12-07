from config import PAISES_ALVO
from utils import salvar_json, imprimir_resumo

SALARIOS_POR_PAIS = {
    "PT": {"minimo_nacional_eur_mes": 870, "media_ti_eur_mes": 2100, "media_bio_eur_mes": 1800, "fonte": "INE Portugal / SalaryExplorer"},
    "ES": {"minimo_nacional_eur_mes": 1134, "media_ti_eur_mes": 2400, "media_bio_eur_mes": 2100, "fonte": "INE Espanha / SalaryExplorer"},
    "DE": {"minimo_nacional_eur_mes": 1681, "media_ti_eur_mes": 4200, "media_bio_eur_mes": 3800, "fonte": "Destatis / StepStone Gehaltsreport"},
    "NL": {"minimo_nacional_eur_mes": 2201, "media_ti_eur_mes": 3400, "media_bio_eur_mes": 3000, "fonte": "CBS Netherlands / Arbeidsmarkt"},
    "IE": {"minimo_nacional_eur_mes": 2400, "media_ti_eur_mes": 3900, "media_bio_eur_mes": 3400, "fonte": "CSO Ireland"},
    "FR": {"minimo_nacional_eur_mes": 1801, "media_ti_eur_mes": 2900, "media_bio_eur_mes": 2600, "fonte": "INSEE França"},
    "SE": {"minimo_nacional_eur_mes": 2200, "media_ti_eur_mes": 3400, "media_bio_eur_mes": 3100, "fonte": "SCB Suécia"},
    "DK": {"minimo_nacional_eur_mes": 2400, "media_ti_eur_mes": 4300, "media_bio_eur_mes": 3900, "fonte": "Danmarks Statistik"},
    "AT": {"minimo_nacional_eur_mes": 1600, "media_ti_eur_mes": 3200, "media_bio_eur_mes": 2900, "fonte": "Statistik Austria"},
    "BE": {"minimo_nacional_eur_mes": 2029, "media_ti_eur_mes": 3100, "media_bio_eur_mes": 2800, "fonte": "Statbel Bélgica"},
    "FI": {"minimo_nacional_eur_mes": 1600, "media_ti_eur_mes": 2900, "media_bio_eur_mes": 2600, "fonte": "Tilastokeskus Finlândia"},
    "IT": {"minimo_nacional_eur_mes": 1300, "media_ti_eur_mes": 2300, "media_bio_eur_mes": 2100, "fonte": "ISTAT Itália"},
    "GR": {"minimo_nacional_eur_mes": 830, "media_ti_eur_mes": 1600, "media_bio_eur_mes": 1500, "fonte": "ELSTAT Grécia"},
    "HR": {"minimo_nacional_eur_mes": 700, "media_ti_eur_mes": 1500, "media_bio_eur_mes": 1400, "fonte": "DZS Croácia"},
    "EE": {"minimo_nacional_eur_mes": 840, "media_ti_eur_mes": 2300, "media_bio_eur_mes": 2100, "fonte": "Statistikaamet Estônia"},
    "LV": {"minimo_nacional_eur_mes": 700, "media_ti_eur_mes": 1500, "media_bio_eur_mes": 1400, "fonte": "CSB Letônia"},
    "LT": {"minimo_nacional_eur_mes": 730, "media_ti_eur_mes": 1400, "media_bio_eur_mes": 1300, "fonte": "Statistics Lituânia"},
}

FAIXAS_SETORIAIS = {
    "Ciencia da Computacao": {
        "Desenvolvedor Full-Stack": (2000, 5500),
        "Engenheiro de Dados": (2500, 5500),
        "Machine Learning Engineer": (3500, 7000),
        "DevOps / SRE": (2500, 6500),
        "Engenheiro de Segurança": (2500, 6000),
        "Engenheiro de Plataforma": (3000, 7000),
    },
    "Biotecnologia": {
        "Técnico de Laboratório (Microbiologia)": (1500, 2800),
        "Microbiologista de Alimentos": (2200, 4200),
        "Analista de Controle de Qualidade (QC)": (2000, 4000),
        "Especialista em Segurança Alimentar (HACCP)": (2800, 5000),
        "Engenheiro de Processos de Alimentos": (3000, 5500),
        "Engenheiro de Bioprocessos (Fermentação)": (3000, 6000),
    },
}


def coletar_salarios(paises: list | None = None) -> list:
    paises = paises or PAISES_ALVO
    registros = []
    for pais in paises:
        dados = SALARIOS_POR_PAIS.get(pais)
        if not dados:
            continue
        registros.append({"pais": pais, **dados})
    caminho = salvar_json("salarios.json", registros)
    imprimir_resumo("salarios_bot", len(registros), caminho, "curado")
    return registros


def coletar_faixas() -> list:
    registros = []
    for area, cargos in FAIXAS_SETORIAIS.items():
        for cargo, (minimo, maximo) in cargos.items():
            registros.append(
                {
                    "area": area,
                    "cargo": cargo,
                    "salario_minimo_eur_mes": minimo,
                    "salario_maximo_eur_mes": maximo,
                }
            )
    caminho = salvar_json("faixas_salariais.json", registros)
    imprimir_resumo("salarios_bot[faixas]", len(registros), caminho, "curado")
    return registros


if __name__ == "__main__":
    coletar_salarios()
    coletar_faixas()