import re
import time

import requests
from bs4 import BeautifulSoup

from fontes_online_bot import _classificar
from utils import salvar_json, imprimir_resumo

HEADERS_BASE = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

STEPSTONE_TERMOS_TI = [
    "software-entwickler", "softwareentwickler", "data-engineer", "devops-engineer",
    "fullstack-developer", "machine-learning-engineer", "cloud-engineer",
    "cybersecurity", "it-consultant", "sap-berater", "anwendungsentwickler",
    "datenbank-entwickler", "systemadministrator", "system-administrator",
    "webentwickler", "frontend-engineer", "backend-entwickler", "java-entwickler",
    "python-developer", "ki-ingenieur", "informatiker", "it-support",
    "it-projektmanager", "erp-berater", "big-data", "data-scientist",
]
STEPSTONE_TERMOS_BIO = [
    "biotechnologe", "biotechnologin", "laborant", "laboranten", "bioinformatiker",
    "pharmazeut", "laboringenieur", "qc-analyst", "naturwissenschaftler",
    "chemisch-technischer-assistent", "cta", "lebensmitteltechnologe",
    "bioanalytiker", "mikrobiologe", "biologielaborant", "labormanager",
    "probenahme", "verfahrenstechniker", "microbiology", "biotech",
    "pharmakant", "mta", "validierung-mitarbeiter", "quality-manager",
    "qualitaetsmanager", "qualitaetspruefer", "steriltechniker",
]

ITJOBS_SLUGS = [
    "devops", "java", "data", "cloud", "bi", "qa", "security",
    "frontend", "backend", "python", "android", "ios", "sap", "arquitetura",
    "gestao", "redes", "suporte", "erp", "quality-assurance", "analytics",
    "big-data", "ciberseguranca", "machine-learning", "powerbi", "sharepoint",
]

TICJOB_SLUGS = [
    "ingeniero-devops", "cloud", "backend", "frontend", "data-analyst",
    "programador", "sap", "soporte-helpdesk", "consultor", "tecnico-sistemas",
    "biotecnologia", "laboratorio", "calidad", "php", "devops", "mobile",
    "arquitecto", "java", "python", "inteligencia-artificial", "big-data",
    "ciberseguridad", "qa", "testing", "sql", "oracle", "salesforce",
]

MESES_PT = {
    "jan": "01", "fev": "02", "mar": "03", "abr": "04", "mai": "05", "jun": "06",
    "jul": "07", "ago": "08", "set": "09", "out": "10", "nov": "11", "dez": "12",
}


def _limpar_texto(texto: str) -> str:
    if not texto:
        return ""
    return re.sub(r"\s+", " ", str(texto)).strip()


def _sopa(url: str, idioma: str = "") -> BeautifulSoup | None:
    hdrs = {**HEADERS_BASE}
    if idioma:
        hdrs["Accept-Language"] = idioma
    try:
        r = requests.get(url, headers=hdrs, timeout=40)
        if r.status_code != 200:
            return None
        return BeautifulSoup(r.text, "lxml")
    except Exception:
        return None


MESES_TEXTO = {"jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"}
MODALIDADES = {"Híbrido", "Presencial", "Remoto"}

REGIOES_ES = {
    "Madrid", "Cataluña", "Andalucía", "Comunidad Valenciana", "País Vasco",
    "Galicia", "Aragón", "Castilla y León", "Castilla-La Mancha", "Canarias",
    "Baleares", "Murcia", "Asturias", "Navarra", "Cantabria", "Extremadura",
    "La Rioja", "Melilla", "Ceuta", "España", "Remoto España",
}
CIDADES_PT = {
    "lisboa", "porto", "braga", "aveiro", "coimbra", "leiria", "faro",
    "setúbal", "viseu", "guimarães", "barcelos", "covilhã", "évora",
    "santarem", "madeira", "açores", "bragança", "portalegre", "viana do castelo",
    "estoril", "oeiras", "sintra", "cascais", "almada", "barreiro", "figueira da foz",
    "ponta delgada", "funchal", "mares", "quias",
}


def _chave_normalizada(texto: str) -> str:
    return re.sub(r"[^a-z0-9]", "", texto.lower())


def _normalizar_data_pt(partes: list) -> str:
    for i, p in enumerate(partes[:-1]):
        if p.strip().isdigit() and partes[i + 1].strip().lower() in MESES_TEXTO:
            mes = MESES_PT.get(partes[i + 1].strip().lower(), "")
            if mes:
                return f"{p.strip().zfill(2)}/{mes}/2026"
    return ""


def _itjobs_campos(titulo: str, contexto: str) -> dict:
    partes_brutas = [p.strip() for p in contexto.split("|") if p.strip()]
    chave_titulo = _chave_normalizada(titulo)

    empresa, cidade = "", ""
    for i, p in enumerate(partes_brutas):
        chave_p = _chave_normalizada(p)
        if chave_p and (chave_p in chave_titulo or chave_titulo in chave_p):
            for q in partes_brutas[i + 1 :]:
                ql = q.lower()
                if (
                    q in MODALIDADES
                    or ql in MESES_TEXTO
                    or q.isdigit()
                    or ql in CIDADES_PT
                    or not _chave_normalizada(q)
                ):
                    continue
                empresa = q
                break
            if empresa:
                break

    for p in partes_brutas:
        pl = p.lower()
        if pl in CIDADES_PT:
            if " - " in p:
                cidade = p.split(" - ")[0].strip()
            else:
                cidade = p
            if cidade:
                break

    return {"empresa": empresa or "não informado", "cidade": cidade or "não informado"}


def _stepstone(pais: str, dominio: str, idioma: str, termos: list, paginas: int = 2) -> list:
    vagas = []
    vistas = set()

    for termo in termos:
        for pagina in range(1, paginas + 1):
            url = (
                f"https://www.{dominio}/jobs/{termo}"
                if pagina == 1
                else f"https://www.{dominio}/jobs/{termo}?page={pagina}"
            )
            sopa = _sopa(url, idioma)
            if sopa is None:
                continue
            cards = sopa.select('article[data-testid="job-item"]')
            if not cards:
                break

            for card in cards:
                h2 = card.find(["h2", "h3"])
                titulo = _limpar_texto(h2.get_text()) if h2 else ""
                if not titulo:
                    continue
                partes = [
                    _limpar_texto(p)
                    for p in card.get_text(" | ", strip=True).split("|")
                    if _limpar_texto(p)
                ]
                empresa = partes[1] if len(partes) > 1 else "não informado"
                cidade = partes[2] if len(partes) > 2 else "não informado"
                resumo = _limpar_texto(" ".join(partes[3:]))[:200]

                href = ""
                for a in card.find_all("a", href=True):
                    h = a["href"]
                    if "stellenangebote" in h or "-inline.html" in h or "/job/" in h:
                        href = h
                        break
                if not href:
                    link = card.find("a", href=True)
                    href = link["href"] if link else ""

                chave = (titulo.lower(), empresa.lower())
                if chave in vistas:
                    continue
                vistas.add(chave)

                vagas.append(
                    {
                        "fonte": f"StepStone ({dominio})",
                        "fonte_url": f"https://www.{dominio}",
                        "vaga_url": href if href.startswith("http") else f"https://www.{dominio}{href}",
                        "pais": pais,
                        "cidade": cidade,
                        "cargo": titulo,
                        "empresa": empresa,
                        "resumo": resumo,
                        "publicacao": "",
                        "perfil": _classificar(" ".join([titulo, resumo])),
                        "origem": "online",
                        "coleta": "online",
                    }
                )
            time.sleep(0.6)

    return vagas


def _itjobs(slugs: list, paginas: int = 3) -> list:
    vagas = []
    vistas = set()

    for slug in slugs:
        for pagina in range(1, paginas + 1):
            if pagina == 1:
                url = f"https://www.itjobs.pt/emprego/{slug}"
            else:
                url = f"https://www.itjobs.pt/emprego/{slug}/{pagina}"
            sopa = _sopa(url)
            if sopa is None:
                continue
        if sopa is None:
            continue
        for a in sopa.select('a[href*="/oferta/"]'):
            titulo = a.get_text(strip=True)
            href = a.get("href", "")
            if not titulo or not href:
                continue
            chave = (titulo.lower(), href)
            if chave in vistas:
                continue
            vistas.add(chave)

            pai = a.parent
            for _ in range(4):
                if pai is None or len(pai.get_text(strip=True)) > 60:
                    break
                pai = pai.parent
            contexto = pai.get_text(" | ", strip=True) if pai else ""
            partes_brutas = [p.strip() for p in contexto.split("|") if p.strip()]
            campos = _itjobs_campos(titulo, contexto)

            modalidade = next((p for p in partes_brutas if p in MODALIDADES), "")
            if not modalidade:
                for p in partes_brutas:
                    if " - " in p and p.split(" - ")[1].strip() in MODALIDADES:
                        modalidade = p.split(" - ")[1].strip()
                        break

            vagas.append(
                {
                    "fonte": "ITJobs.pt",
                    "fonte_url": "https://www.itjobs.pt",
                    "vaga_url": f"https://www.itjobs.pt{href}" if href.startswith("/") else href,
                    "pais": "PT",
                    "cidade": campos["cidade"],
                    "cargo": titulo,
                    "empresa": campos["empresa"],
                    "modalidade": modalidade,
                    "publicacao": _normalizar_data_pt(partes_brutas),
                    "perfil": _classificar(" ".join([titulo, contexto[:250]])),
                    "origem": "online",
                    "coleta": "online",
                }
            )
            time.sleep(0.5)

    return vagas


def _ticjob(slugs: list) -> list:
    vagas = []
    vistas = set()

    for slug in slugs:
        sopa = _sopa(
            f"https://ticjob.es/esp/ofertas-trabajo-it/{slug}",
            "es-ES,es;q=0.9",
        )
        if sopa is None:
            continue
        for a in sopa.select('a[href*="/esp/trabajo/"]'):
            titulo = a.get_text(strip=True)
            href = a.get("href", "")
            if not titulo or titulo.lower() in ("leer más", "leer mas..."):
                continue
            chave = (titulo.lower(), href)
            if chave in vistas:
                continue
            vistas.add(chave)

            pai = a
            for _ in range(3):
                if pai.parent is not None and len(pai.get_text(strip=True)) > 40:
                    pai = pai.parent
                else:
                    break
            contexto = pai.get_text(" | ", strip=True) if pai else ""
            partes = [p.strip() for p in contexto.split("|") if p.strip()]

            empresa, regiao, data = "", "", ""
            for i, p in enumerate(partes):
                if re.match(r"^\d{2}/\d{2}/\d{4}$", p):
                    data = p
                    if not empresa and i > 0:
                        empresa = partes[i - 1]
                    for q in partes[i + 1 :]:
                        if q in REGIOES_ES:
                            regiao = q
                            break
                    break
            if not empresa:
                for i, p in enumerate(partes[1:], start=1):
                    if p not in REGIOES_ES and not re.match(r"^\d{2}/\d{2}/\d{4}$", p) and p != titulo:
                        empresa = p
                        break
            if not data:
                data = next((p for p in partes if re.match(r"^\d{2}/\d{2}/\d{4}$", p)), "")
            if not regiao:
                regiao = next((p for p in partes if p in REGIOES_ES), "")

            data_iso = ""
            m = re.match(r"^(\d{2})/(\d{2})/(\d{4})$", data)
            if m:
                data_iso = f"{m.group(3)}-{m.group(2)}-{m.group(1)}"

            vagas.append(
                {
                    "fonte": "Ticjob.es",
                    "fonte_url": "https://ticjob.es",
                    "vaga_url": href if href.startswith("http") else f"https://ticjob.es{href}",
                    "pais": "ES",
                    "cidade": regiao or "não informado",
                    "cargo": titulo,
                    "empresa": empresa or "não informado",
                    "publicacao": data_iso,
                    "perfil": _classificar(" ".join([titulo, contexto[:250]])),
                    "origem": "online",
                    "coleta": "online",
                }
            )
        time.sleep(0.5)

    return vagas


def coletar_portais_html() -> list:
    vagas = []
    print("   StepStone Alemanha...")
    vagas += _stepstone(
        "DE", "stepstone.de", "de-DE,de;q=0.9,en;q=0.8",
        STEPSTONE_TERMOS_TI + STEPSTONE_TERMOS_BIO, paginas=3,
    )

    print("   StepStone Belgica...")
    vagas += _stepstone(
        "BE", "stepstone.be", "nl-BE,nl;q=0.9,en;q=0.8",
        ["softwareontwikkelaar", "data-engineer", "devops-engineer", "cloud-engineer", "biotechnoloog"],
        paginas=1,
    )

    print("   ITJobs Portugal...")
    vagas += _itjobs(ITJOBS_SLUGS + ["sap", "arquitetura", "gestao", "redes", "suporte", "erp"])

    print("   Ticjob Espanha...")
    vagas += _ticjob(TICJOB_SLUGS + ["biotecnologia", "laboratorio", "calidad", "php", "devops", "mobile"])

    vistos = set()
    unicos = []
    for v in vagas:
        chave = (v["cargo"].lower()[:70], v["empresa"].lower())
        if chave in vistos:
            continue
        vistos.add(chave)
        unicos.append(v)

    caminho = salvar_json("vagas_portais_html.json", unicos)
    imprimir_resumo("portais_html_bot", len(unicos), caminho, "online")
    por_fonte = {}
    por_pais = {}
    for v in unicos:
        por_fonte[v["fonte"]] = por_fonte.get(v["fonte"], 0) + 1
        por_pais[v["pais"]] = por_pais.get(v["pais"], 0) + 1
    print("   por fonte:", por_fonte)
    print("   por pais :", por_pais)
    return unicos


if __name__ == "__main__":
    coletar_portais_html()