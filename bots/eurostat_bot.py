import json
from itertools import product

import requests

from config import PAISES_ALVO
from utils import salvar_json, imprimir_resumo

API_BASE = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data"
FONTE = "Eurostat (API oficial da União Europeia)"

GEO_ALIAS = {"EL": "GR", "UK": "UK", "EU27_2020": "UE"}

SETORES_NACE = {
    "J": {"rotulo": "Tecnologia da informação e comunicação", "perfil": "Ciencia da Computacao"},
    "M": {"rotulo": "Atividades profissionais, científicas e técnicas", "perfil": "Biotecnologia"},
    "C": {"rotulo": "Indústria transformadora (alimentos, fármacos e biotecnologia)", "perfil": "Biotecnologia"},
    "Q": {"rotulo": "Saúde humana e trabalho social", "perfil": "Biotecnologia"},
    "B-S_X_O": {"rotulo": "Indústria, construção e serviços (geral)", "perfil": "Geral"},
}


def _buscar(codigo: str, filtros: dict) -> dict | None:
    params = {"format": "JSON", "lang": "EN", **filtros}
    try:
        r = requests.get(f"{API_BASE}/{codigo}", params=params, timeout=60)
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None


def _extrair(d: dict) -> list:
    dims = list(d.get("dimension", {}).keys())
    if not dims:
        return []
    cats = {k: list(d["dimension"][k]["category"]["index"].keys()) for k in dims}
    labels = {k: d["dimension"][k]["category"].get("label", {}) for k in dims}
    idx = {k: d["dimension"][k]["category"]["index"] for k in dims}
    valores = d.get("value", {})

    linhas = []
    for combo in product(*[cats[k] for k in dims]):
        pos = 0
        for k, c in zip(dims, combo):
            pos = pos * len(cats[k]) + idx[k][c]
        chave = str(pos)
        if chave in valores:
            registro = {k: c for k, c in zip(dims, combo)}
            for k in dims:
                registro[f"{k}_label"] = labels[k].get(registro[k], registro[k])
            registro["valor"] = valores[chave]
            linhas.append(registro)
    return linhas


def _ultimo_por_pais(linhas: list, chave_geo: str = "geo", chave_tempo: str = "time") -> list:
    melhores = {}
    for l in linhas:
        pais = GEO_ALIAS.get(l[chave_geo], l[chave_geo])
        tempo = l.get(chave_tempo, "")
        if pais not in melhores or tempo > melhores[pais][chave_tempo]:
            melhores[pais] = {**l, "geo": pais, "geo_original": l[chave_geo]}
    return list(melhores.values())


def coletar_salarios_minimos() -> list:
    d = _buscar("earn_mw_cur", {"currency": "EUR"})
    if not d:
        print("[eurostat_bot] falha na coleta de salarios minimos")
        return []
    linhas = _extrair(d)
    recentes = _ultimo_por_pais(linhas)
    registros = []
    for r in recentes:
        if r["geo"] not in PAISES_ALVO:
            continue
        registros.append(
            {
                "pais": r["geo"],
                "salario_minimo_eur_mes": round(r["valor"], 0) if r.get("valor") else None,
                "periodo": r.get("time"),
                "fonte": FONTE,
                "dataset": "earn_mw_cur",
                "coleta": "online",
                "origem": "online",
            }
        )
    registros.sort(key=lambda x: x["pais"])
    caminho = salvar_json("eurostat_salarios_minimos.json", registros)
    imprimir_resumo("eurostat_bot[salario_minimo]", len(registros), caminho, "online")
    return registros


def coletar_taxas_efetivas() -> list:
    d = _buscar("earn_nt_taxrate", {"ecase": "P1_NCH_AW100"})
    if not d:
        print("[eurostat_bot] falha na coleta de taxas")
        return []
    linhas = _extrair(d)
    recentes = _ultimo_por_pais(linhas)
    registros = []
    for r in recentes:
        if r["geo"] not in PAISES_ALVO:
            continue
        registros.append(
            {
                "pais": r["geo"],
                "taxa_imposto_renda_efetiva_pct": round(r["valor"], 1) if r.get("valor") else None,
                "perfil_tributario": r.get("ecase_label", ""),
                "ano": r.get("time"),
                "fonte": FONTE,
                "dataset": "earn_nt_taxrate",
                "coleta": "online",
                "origem": "online",
            }
        )
    registros.sort(key=lambda x: x["pais"])
    caminho = salvar_json("eurostat_taxas.json", registros)
    imprimir_resumo("eurostat_bot[taxas]", len(registros), caminho, "online")
    return registros


def coletar_salarios_por_setor() -> list:
    d = _buscar("earn_ses_pub2n", {"unit": "EUR"})
    if not d:
        print("[eurostat_bot] falha na coleta de setores")
        return []

    anos = sorted({l["time"] for l in _extrair(d)})
    ultimo_ano = anos[-1] if anos else None
    if not ultimo_ano:
        return []

    linhas = _extrair(d)
    registros = []
    vistos = set()
    for l in linhas:
        pais = GEO_ALIAS.get(l["geo"], l["geo"])
        nace = l["nace_r2"]
        if pais not in PAISES_ALVO or nace not in SETORES_NACE:
            continue
        if l["time"] != ultimo_ano:
            continue
        chave = (pais, nace)
        if chave in vistos:
            continue
        vistos.add(chave)
        info = SETORES_NACE[nace]
        registros.append(
            {
                "pais": pais,
                "setor_nace": nace,
                "setor": info["rotulo"],
                "perfil": info["perfil"],
                "salario_mediano_hora_eur": round(l["valor"], 2) if l.get("valor") else None,
                "ano": ultimo_ano,
                "fonte": FONTE,
                "dataset": "earn_ses_pub2n",
                "coleta": "online",
                "origem": "online",
            }
        )
    registros.sort(key=lambda x: (x["pais"], x["setor_nace"]))
    caminho = salvar_json("eurostat_setores.json", registros)
    imprimir_resumo(f"eurostat_bot[setores:{ultimo_ano}]", len(registros), caminho, "online")
    return registros


def coletar_tudo() -> dict:
    return {
        "salarios_minimos": coletar_salarios_minimos(),
        "taxas": coletar_taxas_efetivas(),
        "setores": coletar_salarios_por_setor(),
    }


if __name__ == "__main__":
    resultado = coletar_tudo()
    print("Totais:", {k: len(v) for k, v in resultado.items()})