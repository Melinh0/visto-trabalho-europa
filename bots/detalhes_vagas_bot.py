import json
import os
import re
import time

import requests
from bs4 import BeautifulSoup

from config import RAW_DIR
from utils import salvar_json, imprimir_resumo

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "pt-PT,pt;q=0.9,es;q=0.8,de;q=0.7,en;q=0.6",
}

LIMITE = 90
ALVOS = ("Ciencia da Computacao", "Biotecnologia", "Interseccao")

COM_DIPLOMA = [
    "licenciatura", "mestrado", "bacharelado", "doutorado", "formação superior em",
    "diploma de", "graduação em", "candidatos com formação superior",
    "bachelor", "master's degree", "masters degree", "m.sc", "b.sc", "ph.d",
    "degree in", "university degree", "academic qualification", "abgeschlossenes studium",
    "hochschulabschluss", "studienabschluss", "universitätsabschluss", "kandidatexamen",
    "civilingenjörsexamen", "högskoleexamen", "university exam",
    "estudios universitarios", "título universitario", "titulo universitario",
    "estudios superiores", "cycle d'ingénieur", "master en sciences",
]

SEM_DIPLOMA = [
    "sem necessidade de formação superior", "não é necessária formação superior",
    "não requer formação superior", "sem formação superior", "sem diploma",
    "não é necessário diploma", "aceita candidatos sem experiência",
    "aceitam-se candidatos sem experiência", "sem exigência de grau",
    "no degree required", "degree not required", "without a degree",
    "no formal qualification", "self-taught", "equivalent experience",
    "or equivalent professional experience", "apprenticeship", "entry-level",
    "quereinsteiger", "ohne studium", "auch ohne abschluss", "berufsanfänger",
    "ausbildung", "praktikum", "valoriza-se experiência", "erfarenhet meriterande",
]


def _texto_pagina(url: str) -> str:
    try:
        r = requests.get(url, headers=HEADERS, timeout=25)
        if r.status_code != 200:
            return ""
        sopa = BeautifulSoup(r.text, "lxml")
        for tag in sopa(["script", "style", "noscript", "header", "footer", "nav"]):
            tag.decompose()
        return re.sub(r"\s+", " ", sopa.get_text(" ", strip=True))[:16000]
    except Exception:
        return ""


def _selecionar(vagas: list, ja_analisadas: set) -> list:
    escolhidas = []
    vistas = set()
    for vaga in vagas:
        if not isinstance(vaga, dict) or not vaga.get("vaga_url"):
            continue
        if vaga.get("area") not in ALVOS:
            continue
        chave = (vaga.get("cargo", "")[:40], vaga.get("empresa", "")[:30])
        if chave in vistas or chave in ja_analisadas:
            continue
        if vaga.get("detalhe_lido"):
            ja_analisadas.add(chave)
            continue
        vistas.add(chave)
        escolhidas.append(vaga)
        if len(escolhidas) >= LIMITE:
            break
    return escolhidas


def _classificar(vaga: dict) -> tuple:
    texto = vaga.get("resumo") or vaga.get("descricao") or ""
    if len(texto) < 120:
        texto = _texto_pagina(vaga["vaga_url"]) or texto
    baixo = (texto or "").lower()
    if not baixo:
        return ("indisponível na leitura", texto)
    if any(t in baixo for t in COM_DIPLOMA):
        return ("superior declarado", texto)
    if any(t in baixo for t in SEM_DIPLOMA):
        return ("sem diploma superior declarado", texto)
    return ("requisitos não citam diploma", texto)


def executar() -> dict:
    resumo = {
        "analisadas": 0,
        "sem_diploma_declarado": 0,
        "superior_declarado": 0,
        "sem_mencao_diploma": 0,
    }

    for nome in ("vagas_online.json", "vagas_portais_html.json"):
        caminho = os.path.join(RAW_DIR, nome)
        if not os.path.exists(caminho):
            continue
        with open(caminho, encoding="utf-8") as f:
            vagas = json.load(f)
        if not isinstance(vagas, list):
            continue

        escolhidas = _selecionar(vagas, set())
        for vaga in escolhidas:
            classificacao, _ = _classificar(vaga)
            vaga["exigencia_formacao"] = classificacao
            vaga["detalhe_lido"] = True
            resumo["analisadas"] += 1
            if classificacao == "sem diploma superior declarado":
                resumo["sem_diploma_declarado"] += 1
            elif classificacao == "superior declarado":
                resumo["superior_declarado"] += 1
            else:
                resumo["sem_mencao_diploma"] += 1
            time.sleep(0.25)

        if escolhidas:
            salvar_json(nome, vagas)

    imprimir_resumo(
        "detalhes_vagas_bot",
        resumo["analisadas"],
        "data/raw",
        (
            f"{resumo['sem_diploma_declarado']} sem diploma, "
            f"{resumo['superior_declarado']} com diploma, {resumo['sem_mencao_diploma']} sem menção"
        ),
    )
    return resumo


if __name__ == "__main__":
    executar()