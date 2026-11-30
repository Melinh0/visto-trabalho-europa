import json

from config import nome_pais
from utils import salvar_json, imprimir_resumo

VISTOS_POR_PAIS = {
    "PT": [
        {"tipo": "Digital Nomad Visa", "renda_minima_eur_mes": 3280, "taxa_eur": 90, "prazo_meses": "2-4", "residencia_permanente_anos": 5, "exige_patrocinio": False},
        {"tipo": "D7 (renda passiva)", "renda_minima_eur_ano": 7200, "taxa_eur": 90, "prazo_meses": "2-6", "residencia_permanente_anos": 5, "exige_patrocinio": False},
    ],
    "ES": [
        {"tipo": "Digital Nomad Visa", "renda_minima_eur_mes": 2268, "taxa_eur": 90, "prazo_meses": "2-4", "residencia_permanente_anos": 2, "exige_patrocinio": False},
        {"tipo": "Visto de trabalho (empregador)", "renda_minima_eur_mes": 1134, "taxa_eur": 90, "prazo_meses": "2-4", "residencia_permanente_anos": 5, "exige_patrocinio": True},
    ],
    "DE": [
        {"tipo": "EU Blue Card", "renda_minima_eur_ano": 48000, "taxa_eur": 100, "prazo_meses": "2-3", "residencia_permanente_anos": 5, "exige_patrocinio": True},
        {"tipo": "EU Blue Card (escassez TI/saúde/engenharia)", "renda_minima_eur_ano": 24000, "taxa_eur": 100, "prazo_meses": "2-3", "residencia_permanente_anos": 5, "exige_patrocinio": True},
        {"tipo": "Visto de trabalho por acordo coletivo", "renda_minima_eur_mes": None, "taxa_eur": 90, "prazo_meses": "2-3", "residencia_permanente_anos": 5, "exige_patrocinio": True},
    ],
    "NL": [
        {"tipo": "Highly Skilled Migrant (HSM)", "renda_minima_eur_ano": 48071, "taxa_eur": 300, "prazo_meses": "2-4", "residencia_permanente_anos": 5, "exige_patrocinio": True},
        {"tipo": "HSM jovens (<30 anos)", "renda_minima_eur_ano": 35821, "taxa_eur": 300, "prazo_meses": "2-4", "residencia_permanente_anos": 5, "exige_patrocinio": True},
        {"tipo": "Startup Visa", "renda_minima_eur_ano": None, "taxa_eur": 1500, "prazo_meses": "3-6", "residencia_permanente_anos": 5, "exige_patrocinio": True},
    ],
    "IE": [
        {"tipo": "Critical Skills Employment Permit", "renda_minima_eur_ano": 44000, "taxa_eur": 500, "prazo_meses": "2-4", "residencia_permanente_anos": 5, "exige_patrocinio": True},
        {"tipo": "General Employment Permit", "renda_minima_eur_ano": 44000, "taxa_eur": 500, "prazo_meses": "3-6", "residencia_permanente_anos": 5, "exige_patrocinio": True},
        {"tipo": "Third Level Graduate Visa", "renda_minima_eur_ano": None, "taxa_eur": 300, "prazo_meses": "2-3", "residencia_permanente_anos": 5, "exige_patrocinio": False},
    ],
    "FR": [
        {"tipo": "Passeport Talent", "renda_minima_eur_ano": 55000, "taxa_eur": 90, "prazo_meses": "2-3", "residencia_permanente_anos": 5, "exige_patrocinio": True},
        {"tipo": "Talent Visa (ICT)", "renda_minima_eur_ano": 55000, "taxa_eur": 90, "prazo_meses": "2-3", "residencia_permanente_anos": 5, "exige_patrocinio": True},
    ],
    "SE": [
        {"tipo": "Visto de trabalho (empregador)", "renda_minima_eur_mes": 2200, "taxa_eur": 100, "prazo_meses": "3-4", "residencia_permanente_anos": 4, "exige_patrocinio": True},
    ],
    "DK": [
        {"tipo": "Visto de trabalho (lista positiva)", "renda_minima_eur_ano": 59000, "taxa_eur": 100, "prazo_meses": "3-6", "residencia_permanente_anos": 3, "exige_patrocinio": True},
    ],
    "GR": [
        {"tipo": "Digital Nomad Visa", "renda_minima_eur_mes": 3000, "taxa_eur": 90, "prazo_meses": "2-3", "residencia_permanente_anos": 7, "exige_patrocinio": False},
    ],
    "HR": [
        {"tipo": "Digital Nomad Visa", "renda_minima_eur_mes": 2300, "taxa_eur": 90, "prazo_meses": "2-3", "residencia_permanente_anos": 5, "exige_patrocinio": False},
    ],
    "EE": [
        {"tipo": "Digital Nomad Visa", "renda_minima_eur_mes": 2000, "taxa_eur": 80, "prazo_meses": "2-3", "residencia_permanente_anos": 5, "exige_patrocinio": False},
    ],
    "AT": [
        {"tipo": "EU Blue Card", "renda_minima_eur_ano": 48000, "taxa_eur": 100, "prazo_meses": "2-3", "residencia_permanente_anos": 5, "exige_patrocinio": True},
    ],
    "BE": [
        {"tipo": "Work Permit A (salário qualificado)", "renda_minima_eur_ano": 48000, "taxa_eur": 100, "prazo_meses": "3-4", "residencia_permanente_anos": 5, "exige_patrocinio": True},
    ],
    "FI": [
        {"tipo": "Visto de trabalho (empregador)", "renda_minima_eur_mes": 2200, "taxa_eur": 100, "prazo_meses": "3-4", "residencia_permanente_anos": 4, "exige_patrocinio": True},
    ],
    "IT": [
        {"tipo": "Visto de trabalho (quotas)", "renda_minima_eur_ano": 25000, "taxa_eur": 90, "prazo_meses": "4-6", "residencia_permanente_anos": 5, "exige_patrocinio": True},
    ],
    "LV": [
        {"tipo": "Digital Nomad Visa", "renda_minima_eur_mes": 2000, "taxa_eur": 80, "prazo_meses": "2-3", "residencia_permanente_anos": 5, "exige_patrocinio": False},
    ],
    "LT": [
        {"tipo": "Digital Nomad Visa", "renda_minima_eur_mes": 2000, "taxa_eur": 80, "prazo_meses": "2-3", "residencia_permanente_anos": 5, "exige_patrocinio": False},
    ],
}

def coletar_vistos() -> list:
    registros = []
    for codigo, vistos in VISTOS_POR_PAIS.items():
        for v in vistos:
            registros.append({"pais": codigo, "pais_nome": nome_pais(codigo), **v})
    caminho = salvar_json("vistos.json", registros)
    imprimir_resumo("vistos_bot", len(registros), caminho, "curado")
    return registros


if __name__ == "__main__":
    coletar_vistos()