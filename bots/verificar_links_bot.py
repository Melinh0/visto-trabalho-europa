import json
import os
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

from config import HEADERS, RAW_DIR, TIMEOUT
from utils import salvar_json, imprimir_resumo

ARQUIVOS_DADOS = [
    "academico.json",
    "adequacao_pais_perfil.json",
    "bolsas_pos.json",
    "carga_horaria.json",
    "cursos_stem.json",
    "formacoes.json",
    "ingresso_graduados.json",
    "novidades_2026.json",
    "plataformas.json",
    "processo_visto.json",
    "red_flags.json",
    "salarios.json",
    "transferencia_curso.json",
    "universidades_publicas.json",
    "upv_admissao.json",
    "vagas_online.json",
    "vagas_portais_html.json",
    "verificacoes_recomendadas.json",
    "vistos.json",
    "curriculos_outras.json",
    "transferencia_universidades.json",
    "upv_curriculos.json",
    "cursos_gratuitos.json",
]

CAMPOS_URL = ("url", "link", "fonte_url", "url_formulario", "url_curso", "vaga_url", "endpoint", "href")


def _eh_chave_url(chave: str) -> bool:
    chave = chave.lower()
    return chave in CAMPOS_URL or chave.endswith("_url") or chave.endswith("url") or chave.endswith("_link") or chave.endswith("link")


def _urls_de_dados(caminho_json: str) -> set:
    try:
        with open(caminho_json, encoding="utf-8") as f:
            dados = json.load(f)
    except Exception:
        return set()

    urls = set()

    def adicionar(valor):
        if isinstance(valor, str) and re.match(r"^https?://", valor.strip()):
            urls.add(valor.strip())

    def visitar(valor):
        if isinstance(valor, dict):
            for chave, item in valor.items():
                if _eh_chave_url(chave):
                    adicionar(item)
                if chave == "fonte" and isinstance(item, str):
                    dominio = item.strip()
                    if dominio and " " not in dominio and "." in dominio:
                        adicionar("https://" + dominio)
                visitar(item)
        elif isinstance(valor, list):
            for item in valor:
                visitar(item)

    visitar(dados)
    return urls


def _testar(url: str, tentativas: int = 2) -> dict:
    for _ in range(tentativas):
        try:
            r = requests.get(url, headers=HEADERS, timeout=TIMEOUT + 10, allow_redirects=True)
            return {"status": r.status_code, "ok": r.status_code == 200}
        except Exception as e:
            erro = str(e)[:80]
    return {"status": erro, "ok": False}


def coletar_verificacao() -> dict:
    urls = set()
    for nome in ARQUIVOS_DADOS:
        caminho = os.path.join(RAW_DIR, nome)
        if os.path.exists(caminho):
            urls |= _urls_de_dados(caminho)

    links = {}
    with ThreadPoolExecutor(max_workers=10) as executor:
        futuros = {executor.submit(_testar, u): u for u in sorted(urls)}
        for futuro in as_completed(futuros):
            url = futuros[futuro]
            try:
                links[url] = futuro.result()
            except Exception as e:
                links[url] = {"status": str(e)[:80], "ok": False}
            time.sleep(0.05)

    dados = {
        "ano_referencia": 2026,
        "testado_em": time.strftime("%Y-%m-%d"),
        "total_urls": len(links),
        "total_ok": sum(1 for v in links.values() if v.get("ok")),
        "links": links,
    }
    caminho = salvar_json("status_links.json", dados)
    imprimir_resumo("verificar_links_bot", dados["total_ok"], caminho, f"{dados['total_ok']}/{dados['total_urls']} com HTTP 200")
    return dados


if __name__ == "__main__":
    coletar_verificacao()