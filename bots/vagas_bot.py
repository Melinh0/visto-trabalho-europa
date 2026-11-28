"""
Bot de pesquisa web — Coleta de vagas de emprego na Europa.

Fonte principal: EURES — Portal Europeu de Mobilidade Laboral
(https://ec.europa.eu/eures)

Fonte complementar (opcional): EuroJobs, LinkedIn, Glassdoor, StepStone,
Indeed e portais nacionais de empregos.
"""

import json
import os
import time

import requests
from bs4 import BeautifulSoup

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
os.makedirs(RAW_DIR, exist_ok=True)

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.8",
}

EURES_BASE_URL = "https://ec.europa.eu/eures"
TIMEOUT = 30


def _get(url, params=None):
    resp = requests.get(url, params=params, headers=HEADERS, timeout=TIMEOUT)
    resp.raise_for_status()
    return resp.text


def _salvar(nome: str, dados: list) -> str:
    caminho = os.path.join(RAW_DIR, nome)
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2, default=str)
    return caminho


def coletar_vagas(pais: str, max_results: int = 25) -> list:
    """Coleta vagas do EURES para a regiao/pais informado."""
    vagas = []
    page = 1
    while len(vagas) < max_results and page <= 5:
        html = _get(
            f"{EURES_BASE_URL}/portal",
            params={"geo": pais, "page": page},
        )
        soup = BeautifulSoup(html, "lxml")
        cards = soup.select(".job-offer, .search-result-item, article")
        if not cards:
            break
        for card in cards[: max_results - len(vagas)]:
            texto = card.get_text(" ", strip=True)
            vagas.append(
                {"fonte": "EURES", "regiao": pais, "trecho": texto[:500]}
            )
        page += 1
        time.sleep(1)

    caminho = _salvar(f"vagas_{pais.lower()}.json", vagas)
    print(f"[vagas_bot] {len(vagas)} vagas coletadas -> {caminho}")
    return vagas


if __name__ == "__main__":
    coletar_vagas("PT")
