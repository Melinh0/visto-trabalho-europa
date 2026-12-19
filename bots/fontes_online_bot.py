import json
import re
import xml.etree.ElementTree as ET

import requests

from config import PAISES_ALVO
from utils import salvar_json, carregar_json, imprimir_resumo

ARBETSFORMEDLINGEN_URL = "https://jobsearch.api.jobtechdev.se/search"
REMOTEOK_URL = "https://remoteok.com/api"
JOBICY_URL = "https://jobicy.com/api/v2/remote-jobs"
REMOTIVE_URL = "https://remotive.com/api/remote-jobs?limit=100"
HIMALAYAS_URL = "https://himalayas.app/jobs/api"
ARBEITNOW_URL = "https://www.arbeitnow.com/api/job-board-api"
WWR_RSS_URL = "https://weworkremotely.com/categories/remote-programming-jobs.rss"

FONTE_AF = "Arbetsförmedlingen (JobSearch API)"
FONTE_ROK = "Remote OK"
FONTE_JOBICY = "Jobicy"
FONTE_AN = "Remotive"
FONTE_HIMALAIAS = "Himalayas"
FONTE_ARBEITNOW = "Arbeitnow"
FONTE_WWR = "We Work Remotely"

GEO_EUROPA = {
    "germany": "DE", "deutschland": "DE", "berlin": "DE", "munich": "DE",
    "netherlands": "NL", "holland": "NL", "amsterdam": "NL",
    "portugal": "PT", "lisbon": "PT", "porto": "PT",
    "spain": "ES", "madrid": "ES", "barcelona": "ES",
    "france": "FR", "paris": "FR",
    "ireland": "IE", "dublin": "IE",
    "sweden": "SE", "stockholm": "SE",
    "norway": "NO", "oslo": "NO",
    "finland": "FI", "helsinki": "FI",
    "denmark": "DK", "copenhagen": "DK",
    "austria": "AT", "vienna": "AT",
    "belgium": "BE", "brussels": "BE", "leuven": "BE",
    "italy": "IT", "rome": "IT", "milan": "IT",
    "greece": "GR", "athens": "GR",
    "croatia": "HR", "estonia": "EE", "lithuania": "LT", "latvia": "LV",
    "poland": "PL", "czechia": "CZ", "czech republic": "CZ",
    "romania": "RO", "hungary": "HU", "bulgaria": "BG",
    "united kingdom": "UK", "uk": "UK", "london": "UK", "england": "UK",
    "switzerland": "CH", "zurich": "CH", "geneva": "CH",
    "europe": "Europe", "european union": "Europe", "eu": "Europe",
    "emea": "Europe", "worldwide": "Remoto", "anywhere": "Remoto",
    "remote": "Remoto", "global": "Remoto",
}

INDUSTRIAS_RELEVANTES = [
    "software", "engineering", "data", "ai", "machine learning", "it",
    "technology", "science", "biotech", "pharma", "health", "medical",
    "bioinformatics", "research", "cloud", "devops", "security",
]

TERMOS_TI = [
    "developer", "utvecklare", "engineer", "data", "devops", "backend",
    "frontend", "fullstack", "full stack", "software", "systemutvecklare",
    "cloud", "machine learning", "ai ", "security", "architect", "sre",
    "programmer", "mjukvaru", "it-", "tech lead",
]

TERMOS_BIO = [
    "biolog", "laborator", "lab ", "forskning", "research",
    "pharma", "medicin", "klinisk", "clinical", "qc",
    "quality", "mikrobiolog", "microbiolog", "molekyl", "biotec",
    "diagnos", "life science", "biotech", "analytical", "cell",
    "food", "livsmedel", "mejeri", "dairy", "kvalitet", "haccp",
    "bryggeri", "processingenj", "matvare",
]

PAISES_POR_CIDADE = {
    "stockholm": "SE", "göteborg": "SE", "goteborg": "SE", "malmö": "SE", "malmo": "SE",
    "uppsala": "SE", "linköping": "SE", "linkoping": "SE", "lund": "SE", "örebro": "SE",
    "berlin": "DE", "munich": "DE", "münchen": "DE", "hamburg": "DE", "frankfurt": "DE",
    "köln": "DE", "cologne": "DE", "stuttgart": "DE", "düsseldorf": "DE",
    "amsterdam": "NL", "rotterdam": "NL", "the hague": "NL", "den haag": "NL", "eindhoven": "NL",
    "lisbon": "PT", "lisboa": "PT", "porto": "PT",
    "madrid": "ES", "barcelona": "ES", "valencia": "ES",
    "paris": "FR", "lyon": "FR", "nantes": "FR",
    "dublin": "IE", "cork": "IE", "galway": "IE",
    "copenhagen": "DK", "aarhus": "DK",
    "oslo": "NO", "bergen": "NO",
    "helsinki": "FI", "espoo": "FI", "tampere": "FI",
    "vienna": "AT", "wien": "AT", "graz": "AT",
    "brussels": "BE", "bruxelles": "BE", "leuven": "BE", "ghent": "BE", "antwerp": "BE",
    "rome": "IT", "roma": "IT", "milan": "IT", "milano": "IT", "turin": "IT",
    "athens": "GR", "thessaloniki": "GR",
    "zagreb": "HR", "split": "HR",
    "tallinn": "EE", "tartu": "EE",
    "vilnius": "LT", "kaunas": "LT",
    "riga": "LV",
}


def _classificar(texto: str) -> tuple:
    t = f" {texto.lower()} "
    if "bioinforma" in t or "genomic" in t or "genetik" in t:
        return "Outros"
    ti = any(termo in t for termo in TERMOS_TI)
    bio = any(termo in t for termo in TERMOS_BIO)
    if ti and bio:
        return "Interseccao"
    if ti:
        return "Ciencia da Computacao"
    if bio:
        return "Biotecnologia"
    return "Outros"


def _inferir_pais_por_termo(texto: str, padrao: str = "Remoto") -> str:
    t = texto.lower()
    for termo, cod in GEO_EUROPA.items():
        if termo in t:
            return cod
    return padrao


HEADERS_JSON = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json",
}


def _inferir_pais(texto: str, padrao: str = "Remoto") -> str:
    t = texto.lower()
    for cidade, cod in PAISES_POR_CIDADE.items():
        if cidade in t:
            return cod
    return padrao


def _coletar_arbetsformedlingen(termos: list, limite_por_termo: int = 20) -> list:
    vagas = []
    vistas = set()
    for termo in termos:
        try:
            r = requests.get(
                ARBETSFORMEDLINGEN_URL,
                params={"q": termo, "offset": 0, "limit": limite_por_termo},
                timeout=30,
                headers={"Accept": "application/json"},
            )
            if r.status_code != 200:
                continue
            d = r.json()
        except Exception:
            continue

        for h in d.get("hits", []):
            vid = h.get("id")
            if not vid or vid in vistas:
                continue
            vistas.add(vid)

            headline = (h.get("headline") or "").strip()
            empresa = (h.get("employer") or {}).get("name", "não informado")
            endereco = h.get("workplace_address") or {}
            cidade = endereco.get("city") or endereco.get("municipality") or "não informado"
            regiao = endereco.get("region", "")
            ocupacao = (h.get("occupation") or {}).get("label", "")
            descricao = h.get("description", {}).get("text", "") or ""
            if isinstance(descricao, dict):
                descricao = descricao.get("text", "") or ""
            texto_base = " ".join([headline, ocupacao, descricao[:250]])

            vagas.append(
                {
                    "fonte": FONTE_AF,
                    "fonte_url": "https://arbetsformedlingen.se",
                    "vaga_url": h.get("webpage_url", ""),
                    "pais": "SE",
                    "cidade": cidade,
                    "regiao": regiao,
                    "cargo": headline or ocupacao,
                    "ocupacao_classificada": ocupacao,
                    "empresa": empresa,
                    "vagas_abertas": h.get("number_of_vacancies", 1),
                    "publicacao": (h.get("publication_date") or "")[:10],
                    "tipo_contratacao": (h.get("employment_type") or {}).get("label", ""),
                    "modalidade": (h.get("scope_of_work") or {}).get("label", ""),
                    "perfil": _classificar(texto_base),
                    "area": _classificar(texto_base),
                    "resumo": re.sub(r"\s+", " ", descricao)[:800],
                    "origem": "online",
                }
            )
    return vagas


def _coletar_remoteok(limite: int = 120) -> list:
    vagas = []
    vistas = set()
    try:
        r = requests.get(REMOTEOK_URL, timeout=40, headers={"Accept": "application/json"})
        if r.status_code != 200:
            return []
        dados = r.json()
    except Exception:
        return []

    for item in dados:
        if not isinstance(item, dict) or not item.get("position"):
            continue
        vid = item.get("id")
        if not vid or vid in vistas:
            continue
        vistas.add(vid)

        position = item.get("position", "")
        company = item.get("company", "não informado")
        location = item.get("location", "") or ""
        tags = item.get("tags") or []
        texto_base = " ".join([position] + [f" {t} " for t in tags])

        vagas.append(
            {
                "fonte": FONTE_ROK,
                "fonte_url": "https://remoteok.com",
                "vaga_url": item.get("url", ""),
                "pais": _inferir_pais(" ".join([location, position]), "Remoto"),
                "cidade": location or "Remoto",
                "cargo": position,
                "empresa": company,
                "tags": tags,
                "salario_min_usd": item.get("salary_min") or None,
                "salario_max_usd": item.get("salary_max") or None,
                "publicacao": (item.get("date") or "")[:10],
                "perfil": _classificar(texto_base),
                "area": _classificar(texto_base),
                "origem": "online",
            }
        )
        if len(vagas) >= limite:
            break
    return vagas


TERMOS_AF = [
    "utvecklare", "mjukvaruutvecklare", "data engineer", "devops", "systemutvecklare",
    "biolog", "laboratorieingenjör", "bioinformatiker", "företagsläkare",
    "laboratorieassistent", "laboratorietekniker", "mikrobiolog", "kvalitetssäkring",
    "slaktaretekniker", "livsmedelstekniker", "kemiingenjör", "provtagare",
]


def _limpar_html(texto: str) -> str:
    if not texto:
        return ""
    import re
    import html

    texto = re.sub(r"<[^>]+>", " ", texto)
    texto = html.unescape(texto)
    return re.sub(r"\s+", " ", texto).strip()


def _industria_relevante(industrias: list) -> bool:
    if not industrias:
        return True
    texto = " ".join(i.lower() for i in industrias)
    return any(termo in texto for termo in INDUSTRIAS_RELEVANTES)


def _pais_jobicy(job: dict) -> str:
    geo = (job.get("jobGeo") or "").lower()
    for termo, cod in GEO_EUROPA.items():
        if termo in geo:
            return cod
    return "Fora do escopo"


def _coletar_jobicy(limite: int = 100) -> list:
    vagas = []
    try:
        r = requests.get(f"{JOBICY_URL}?count=100", headers=HEADERS_JSON, timeout=30)
        if r.status_code != 200:
            return []
        dados = r.json()
    except Exception:
        return []

    for item in dados.get("jobs", []):
        pais = _pais_jobicy(item)
        if pais == "Fora do escopo":
            continue
        industrias = item.get("jobIndustry") or []
        if not _industria_relevante(industrias):
            continue

        titulo = (item.get("jobTitle") or "").strip()
        descricao = _limpar_html(item.get("jobExcerpt") or "")
        texto_base = " ".join([titulo, descricao[:600]] + industrias)

        vagas.append(
            {
                "fonte": FONTE_JOBICY,
                "fonte_url": "https://jobicy.com",
                "vaga_url": item.get("url", ""),
                "pais": pais,
                "cidade": item.get("jobGeo", "") or "Remoto",
                "cargo": titulo,
                "empresa": item.get("companyName", "não informado"),
                "industrias": item.get("jobIndustry") or [],
                "publicacao": (item.get("pubDate") or "")[:10],
                "perfil": _classificar(texto_base),
                "area": _classificar(texto_base),
                "origem": "online",
            }
        )
        if len(vagas) >= limite:
            break
    return vagas


def _coletar_remotive(limite: int = 100) -> list:
    vagas = []
    try:
        r = requests.get(REMOTIVE_URL, headers=HEADERS_JSON, timeout=25)
        if r.status_code != 200:
            return []
        dados = r.json()
    except Exception:
        return []

    for item in dados.get("jobs", [])[:limite]:
        local = (item.get("candidate_required_location") or "").strip()
        pais = _inferir_pais_por_termo(local or (item.get("title") or ""))
        if pais == "Remoto" and not local:
            continue
        titulo = (item.get("title") or "").strip()
        tags = item.get("tags") or []
        texto_base = " ".join([titulo] + [f" {t} " for t in tags])

        vagas.append(
            {
                "fonte": FONTE_AN,
                "fonte_url": "https://remotive.com",
                "vaga_url": item.get("url", ""),
                "pais": pais,
                "cidade": local or "Remoto",
                "cargo": titulo,
                "empresa": item.get("company_name", "não informado"),
                "tags": tags,
                "remoto": True,
                "publicacao": (item.get("publication_date") or "")[:10],
                "perfil": _classificar(texto_base),
                "area": _classificar(texto_base),
                "origem": "online",
            }
        )
    return vagas


def _data_iso(valor) -> str:
    from datetime import datetime, timezone

    if valor is None:
        return ""
    if isinstance(valor, (int, float)):
        try:
            return datetime.fromtimestamp(valor, tz=timezone.utc).strftime("%Y-%m-%d")
        except Exception:
            return ""
    return str(valor)[:10]


def _coletar_himalayas(limite: int = 200) -> list:
    vagas = []
    offset = 0
    while len(vagas) < limite:
        try:
            r = requests.get(
                HIMALAYAS_URL,
                params={"limit": 100, "offset": offset},
                headers=HEADERS_JSON,
                timeout=30,
            )
            if r.status_code != 200:
                break
            dados = r.json()
        except Exception:
            break
        jobs = dados.get("jobs", []) if isinstance(dados, dict) else (dados if isinstance(dados, list) else [])
        if not jobs:
            break
        for item in jobs:
            titulo = (item.get("title") or "").strip()
            if not titulo:
                continue
            restricoes = [str(x) for x in (item.get("locationRestrictions") or [])]
            texto_loc = " ".join(restricoes)
            pais = _inferir_pais_por_termo(texto_loc, "Remoto")
            if restricoes and pais == "Remoto":
                baixo = texto_loc.lower()
                if "worldwide" not in baixo and "anywhere" not in baixo and "remote" not in baixo:
                    continue
            texto_base = " ".join([titulo] + [str(c) for c in (item.get("categories") or [])])
            vagas.append(
                {
                    "fonte": FONTE_HIMALAIAS,
                    "fonte_url": "https://himalayas.app",
                    "vaga_url": item.get("applicationLink", ""),
                    "pais": pais,
                    "cidade": texto_loc or "Remoto",
                    "cargo": titulo,
                    "empresa": item.get("companyName", "não informado"),
                    "salario_min": item.get("minSalary"),
                    "salario_max": item.get("maxSalary"),
                    "moeda": item.get("currency"),
                    "tipo_contratacao": item.get("employmentType", ""),
                    "publicacao": _data_iso(item.get("pubDate")),
                    "perfil": _classificar(texto_base),
                    "area": _classificar(texto_base),
                    "origem": "online",
                }
            )
            if len(vagas) >= limite:
                break
        offset += len(jobs)
        total = dados.get("totalCount") if isinstance(dados, dict) else None
        if total is not None and offset >= total:
            break
        if len(jobs) == 0:
            break
    return vagas


def _coletar_arbeitnow(limite: int = 300) -> list:
    vagas = []
    try:
        r = requests.get(ARBEITNOW_URL, headers=HEADERS_JSON, timeout=30)
        if r.status_code != 200:
            return []
        dados = r.json()
    except Exception:
        return []

    for item in dados.get("data", [])[:limite]:
        titulo = (item.get("title") or "").strip()
        if not titulo:
            continue
        local = (item.get("location") or "").strip()
        pais = _inferir_pais(local, "DE")
        tags = item.get("tags") or []
        texto_base = " ".join([titulo, local] + [str(t) for t in tags])
        vagas.append(
            {
                "fonte": FONTE_ARBEITNOW,
                "fonte_url": "https://www.arbeitnow.com",
                "vaga_url": item.get("url", ""),
                "pais": pais,
                "cidade": local or "Remoto",
                "cargo": titulo,
                "empresa": item.get("company_name", "não informado"),
                "remoto": bool(item.get("remote")),
                "tipo_contratacao": ", ".join(str(t) for t in (item.get("job_types") or [])),
                "publicacao": _data_iso(item.get("created_at")),
                "perfil": _classificar(texto_base),
                "area": _classificar(texto_base),
                "origem": "online",
            }
        )
    return vagas


def _coletar_wwr(limite: int = 100) -> list:
    vagas = []
    try:
        r = requests.get(WWR_RSS_URL, headers=HEADERS_JSON, timeout=30)
        if r.status_code != 200:
            return []
        raiz = ET.fromstring(r.content)
    except Exception:
        return []

    for item in raiz.iter("item"):
        titulo = (item.findtext("title") or "").strip()
        if not titulo:
            continue
        empresa, _, cargo = titulo.partition(":")
        cargo = (cargo or empresa).strip()
        empresa = empresa.strip() or "não informado"
        regiao = (item.findtext("region") or "").strip()
        pais = _inferir_pais_por_termo(regiao, "Remoto")
        categoria = (item.findtext("category") or "").strip()
        link = (item.findtext("link") or item.findtext("guid") or "").strip()
        vagas.append(
            {
                "fonte": FONTE_WWR,
                "fonte_url": "https://weworkremotely.com",
                "vaga_url": link,
                "pais": pais,
                "cidade": regiao or "Remoto",
                "cargo": cargo,
                "empresa": empresa,
                "categoria_rss": categoria,
                "publicacao": (item.findtext("pubDate") or "")[:10],
                "perfil": _classificar(" ".join([titulo, categoria])),
                "area": _classificar(" ".join([titulo, categoria])),
                "origem": "online",
            }
        )
        if len(vagas) >= limite:
            break
    return vagas


def coletar_vagas_online() -> list:
    vagas = []
    fontes_ok = []
    fontes_falha = []

    for nome, func in [
        (FONTE_AF, lambda: _coletar_arbetsformedlingen(TERMOS_AF)),
        (FONTE_ROK, _coletar_remoteok),
        (FONTE_JOBICY, _coletar_jobicy),
        (FONTE_AN, _coletar_remotive),
        (FONTE_HIMALAIAS, _coletar_himalayas),
        (FONTE_ARBEITNOW, _coletar_arbeitnow),
        (FONTE_WWR, _coletar_wwr),
    ]:
        try:
            lote = func()
            if lote:
                vagas += lote
                fontes_ok.append(f"{nome} ({len(lote)})")
            else:
                fontes_falha.append(nome)
        except Exception:
            fontes_falha.append(nome)

    vistos = set()
    unicos = []
    for v in vagas:
        chave = (v.get("cargo", "").lower(), v.get("empresa", "").lower())
        if chave in vistos:
            continue
        vistos.add(chave)
        unicos.append(v)

    filtrados = [v for v in unicos if v["pais"] in PAISES_ALVO or v["pais"] in ("Remoto", "Europe")]

    caminho = salvar_json("vagas_online.json", filtrados)
    imprimir_resumo("fontes_online_bot", len(filtrados), caminho, "online")
    print(f"   fontes ativas: {', '.join(fontes_ok) if fontes_ok else 'nenhuma'}")
    if fontes_falha:
        print(f"   fontes indisponiveis: {', '.join(fontes_falha)}")
    print(f"   paises/regioes cobertos: {sorted({v['pais'] for v in filtrados})}")
    return filtrados


if __name__ == "__main__":
    v = coletar_vagas_online()
    print(json.dumps(v[:3], indent=2, ensure_ascii=True)[:1500])