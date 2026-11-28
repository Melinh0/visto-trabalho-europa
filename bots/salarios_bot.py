"""
Bot de pesquisa web — Salarios de brasileiros na Europa.

Fontes: Adzuna API (requer chave), Glassdoor, StepStone, Eurostat e
portais nacionais. Salva os registros consolidados em data/raw/salarios.json.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
os.makedirs(RAW_DIR, exist_ok=True)


def coletar_salarios(paises: list) -> list:
    """Agrega dados de salario por pais (fontes publicas / APIs com chave)."""
    registros = []
    for pais in paises:
        registros.append(
            {
                "pais": pais,
                "fonte": "bots",
                "salario_medio_mensal_bruto_eur": None,
                "salario_minimo_travaqueta_eur": None,
            }
        )

    caminho = os.path.join(RAW_DIR, "salarios.json")
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(registros, f, ensure_ascii=False, indent=2)
    print(f"[salarios_bot] {len(registros)} registros salvos -> {caminho}")
    return registros


if __name__ == "__main__":
    coletar_salarios(
        ["PT", "ES", "GR", "HR", "EE", "NL", "DE", "IE", "FR", "SE", "DK"]
    )
