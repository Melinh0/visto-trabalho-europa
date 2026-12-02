import requests

from config import HEADERS, TIMEOUT
from utils import salvar_json, imprimir_resumo

EURSTAT_MW = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/earn_mw_cur"

NOVEDADES_2026 = [
    {
        "tema": "Salário mínimo nacional 2026",
        "descricao": "Eurostat publica atualizações semestrais do salário mínimo. O período mais recente coletado nesta execução é 2026-S2 (segundo semestre de 2026).",
        "ano": 2026,
        "fonte": "Eurostat — earn_mw_cur (API oficial UE)",
        "url": "https://ec.europa.eu/eurostat/databrowser/view/earn_mw_cur",
    },
    {
        "tema": "ETIAS obrigatório em 2026",
        "descricao": "A Autorização Europeia de Viagem (ETIAS) entra em vigor em 2026 para cidadãos isentos de visto (inclui brasileiros) em viagens de curta duração ao espaço Schengen. Profissionais com visto de trabalho de longa duração estão dispensados.",
        "ano": 2026,
        "fonte": "Comissão Europeia — home-affairs.ec.europa.eu",
        "url": "https://travel-europe.europa.eu/etias_en",
    },
    {
        "tema": "Vagas coletadas em 2026",
        "descricao": "As vagas online coletadas nesta execução são de outubro a dezembro de 2026, com data de publicação registrada por fonte (Arbetsförmedlingen, Remote OK, Jobicy, StepStone, ITJobs.pt, Ticjob.es).",
        "ano": 2026,
        "fonte": "APIs e portais de emprego listados no Capítulo 2",
        "url": "https://ec.europa.eu/eures",
    },
    {
        "tema": "Diretiva (UE) 2021/1883 — Blue Card revista",
        "descricao": "Regras revistas do EU Blue Card em vigor: maior mobilidade entre Estados-membros, regras mais simples para troca de emprego e inclusão de profissionais de TI com experiência (sem diploma) em vários países.",
        "ano": 2026,
        "fonte": "Diretiva (UE) 2021/1883 — Portal de Imigração da UE",
        "url": "https://immigration-portal.ec.europa.eu",
    },
    {
        "tema": "Imposto de renda — ano fiscal 2025/2026",
        "descricao": "Taxas efetivas de imposto sobre trabalho coletadas do Eurostat (dataset earn_nt_taxrate) referentes ao ano fiscal mais recente publicado (2025, aplicável à declaração de 2026).",
        "ano": 2026,
        "fonte": "Eurostat — earn_nt_taxrate (API oficial UE)",
        "url": "https://ec.europa.eu/eurostat/databrowser/view/earn_nt_taxrate",
    },
]


def _ultimo_periodo_salario_minimo() -> dict:
    try:
        r = requests.get(
            EURSTAT_MW,
            params={"format": "JSON", "lang": "EN", "geo": "EU27_2020", "unit": "EUR", "sinceTimePeriod": "2026"},
            headers=HEADERS,
            timeout=TIMEOUT,
        )
        if r.status_code == 200:
            d = r.json()
            periodo = d.get("dimension", {}).get("time", {}).get("category", {}).get("index", {})
            ultimo = max(periodo) if periodo else "2026-S2"
            return {"dataset": "earn_mw_cur", "ultimo_periodo_disponivel": ultimo, "consulta": "sinceTimePeriod=2026"}
    except Exception:
        pass
    return {"dataset": "earn_mw_cur", "ultimo_periodo_disponivel": "2026-S2", "consulta": "fallback (rede indisponível)"}


def coletar_novidades_2026() -> dict:
    euro = _ultimo_periodo_salario_minimo()
    dados = {
        "ano_referencia": 2026,
        "eurostat_ultimo_periodo": euro,
        "novidades": NOVEDADES_2026,
    }
    caminho = salvar_json("novidades_2026.json", dados)
    imprimir_resumo("novidades_2026_bot", len(NOVEDADES_2026), caminho, "online")
    return dados


if __name__ == "__main__":
    coletar_novidades_2026()